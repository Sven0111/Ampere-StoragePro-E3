"""DataUpdateCoordinator für die Ampere StoragePro E3 Integration."""
from __future__ import annotations

import asyncio
import logging
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from pymodbus.client import AsyncModbusTcpClient

from .bit_definitions import BIT_TEXTS, BIT_TEXTS_DE
from .const import DEFAULT_INTERVAL, DOMAIN
from .sensors import SENSOR_DEFINITIONS

_LOGGER = logging.getLogger(__name__)

_MAX_REGS_PER_BATCH = 120  # Maximal 120 Register pro Batch
# So viele Lesefehler (Timeout/Verbindung) in Folge brechen einen Durchlauf ab
_MAX_CONSECUTIVE_FAILURES = 3
# Home Assistant lehnt laengere Zustaende ab
_MAX_STATE_LENGTH = 255
_SOC_REGISTER = 37612  # BMS1 SoC

# Holding-Register (0x03/0x06), deren Ist-Wert für Steuer-/Status-Entitäten gelesen wird
_CONTROL_REGISTERS = (
    46001,  # Remote control
    46003,  # Remote power, High Word
    46004,  # Remote power, Low Word
    46607,  # Max. charge current (Gain 10)
    46608,  # Max. discharge current (Gain 10)
    46609,  # Minimum SoC
    46610,  # Maximum SoC
    46611,  # Minimum SoC on grid
    49079,  # Grid standard code
    49203,  # Work mode
    49209,  # Buzzer
    49221,  # Brightness
    49228,  # System Power State (RO)
    49240,  # Network status (RO)
    49242,  # Trigger Signal K1-K4 (RO)
    49249,  # GFCI Current (RO)
)


# ----------------------------- Dekodier-Helfer -----------------------------
def _decode_string(regs: list[int]) -> str | None:
    """Register als ASCII-String dekodieren."""
    if not regs:
        return None
    raw_bytes = b"".join(reg.to_bytes(2, "big") for reg in regs)
    return raw_bytes.decode("ascii", errors="ignore").strip("\x00").strip()


def _decode_bits(reg: int, bit_count: int, name: str, language: str = "en") -> str:
    """Bit-Register in Klartext übersetzen (nutzt BIT_TEXTS, sonst generisch)."""
    active_bits = [bit for bit in range(bit_count) if reg & (1 << bit)]

    if not active_bits:
        return "OK"

    texts = BIT_TEXTS_DE if language == "de" else BIT_TEXTS
    if name in texts:
        result = ", ".join(texts[name].get(b, f"Bit {b}") for b in active_bits)
    else:
        result = ", ".join(f"Bit{b}" for b in active_bits)

    if len(result) > _MAX_STATE_LENGTH:
        result = result[: _MAX_STATE_LENGTH - 1] + "…"
    return result


def _decode_number(regs: list[int], data_type: str, scale: float) -> float:
    """uint16/int16/uint32/int32 dekodieren und skalieren."""
    raw_value = 0
    for reg in regs:
        raw_value = (raw_value << 16) + reg

    if data_type == "int16":
        raw_value = (raw_value + 2**15) % 2**16 - 2**15
    elif data_type == "int32":
        raw_value = (raw_value + 2**31) % 2**32 - 2**31

    return round(raw_value * scale, 2)


def _decode_definition(sd: tuple, regs: list[int], language: str = "en") -> Any:
    """Eine Sensor-Definition anhand der gelesenen Register dekodieren."""
    name, _addr, _count, scale, _unit, dtype, _cat, _dc, _en, _vis = sd
    regs = [r if r is not None else 0 for r in regs]

    if dtype == "str":
        return _decode_string(regs)
    if dtype.startswith("bit"):
        bit_count = int(dtype.replace("bit", ""))
        value = 0
        for reg in regs:  # High Word zuerst
            value = (value << 16) | reg
        if name == "Status 3":
            if language == "de":
                return "Inselbetrieb" if value & 1 else "Netzbetrieb"
            return "Off-grid" if value & 1 else "Not off-grid"
        return _decode_bits(value, bit_count, name, language)
    # Leerer dtype -> wie bisher als unsigned-Zahl behandeln
    return _decode_number(regs, dtype, scale)


# ----------------------------- Batch-Bildung -----------------------------
def create_batches(definitions: list[tuple]) -> list[tuple[int, int, list[tuple]]]:
    """Sensor-Definitionen in zusammenhängende Lesebatches gruppieren.

    Ein Batch endet bei einer Adress-Lücke oder beim Überschreiten von
    _MAX_REGS_PER_BATCH Registern.
    """
    defs_sorted = sorted(definitions, key=lambda sd: sd[1])  # nach Adresse
    batches: list[tuple[int, int, list[tuple]]] = []
    current: list[tuple] = []
    batch_start: int | None = None
    batch_end: int | None = None

    for sd in defs_sorted:
        addr = sd[1]
        count = sd[2]
        sensor_end = addr + count - 1

        if batch_start is None:
            batch_start, batch_end, current = addr, sensor_end, [sd]
            continue

        if addr > batch_end + 1 or (sensor_end - batch_start + 1) > _MAX_REGS_PER_BATCH:
            batches.append((batch_start, batch_end, current))
            batch_start, batch_end, current = addr, sensor_end, [sd]
        else:
            batch_end = max(batch_end, sensor_end)
            current.append(sd)

    if current:
        batches.append((batch_start, batch_end, current))

    return batches


# ----------------------------- Coordinator -----------------------------
class AmpereStorageProE3Coordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Hält die Modbus-Verbindung und pollt alle Register zentral."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        self.host: str = entry.data["host"]
        self.port: int = entry.data["port"]
        self.slave: int = entry.data["slave_id"]

        # Stabil ueber IP-Wechsel: Seriennummer (entry.unique_id), sonst entry_id
        self.uid: str = entry.unique_id or entry.entry_id

        # Sprache der Fehlertexte; ein Wechsel greift nach dem Neuladen
        self.language: str = hass.config.language

        interval = entry.options.get("update_interval", DEFAULT_INTERVAL)

        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=interval),
        )

        self._client: AsyncModbusTcpClient | None = None
        # pymodbus benannte den Slave-Parameter um: 3.x = "slave", 4.x = "device_id".
        # Wird beim ersten erfolgreichen Aufruf ermittelt und gemerkt.
        self._slave_kwarg: str | None = None
        # Serialisiert alle Modbus-IO (Polling + Schreibvorgänge) auf der
        # gemeinsamen, persistenten Verbindung.
        self._io_lock = asyncio.Lock()
        self._batches = create_batches(SENSOR_DEFINITIONS)
        # Rohwerte des letzten Durchlaufs (Startadresse -> Register), fuer die Diagnose
        self.last_raw: dict[int, list[int]] = {}
        self._failures = 0
        self.device_info_data: dict[str, str | None] = {
            "model": None,
            "serial": None,
            "manufacturer": None,
        }
        self.connected_flags: dict[str, int | None] = {
            "bms1": None,
            "bms2": None,
            "meter1": None,
            "meter2": None,
        }

    # -- Verbindung -------------------------------------------------------
    async def _ensure_connected(self) -> AsyncModbusTcpClient:
        """Stellt sicher, dass eine offene Verbindung existiert."""
        if self._client is None:
            # Höheres Timeout, damit Schreibzugriffe auch über einen ausgelasteten
            # Modbus-Proxy (mehrere Clients) zuverlässig eine Antwort erhalten.
            self._client = AsyncModbusTcpClient(
                host=self.host, port=self.port, timeout=10
            )
        if not self._client.connected:
            await self._client.connect()
        if not self._client.connected:
            raise UpdateFailed(f"Keine Verbindung zu {self.host}:{self.port}")
        return self._client

    async def _drop_connection(self) -> None:
        """Nach Timeout/Verbindungsfehler neu aufbauen statt weiterverwenden."""
        self._failures += 1
        await self.async_shutdown_client()

    async def _call_read(self, client: AsyncModbusTcpClient, start: int, count: int):
        """read_input_registers mit dem passenden slave/device_id-Keyword."""
        if self._slave_kwarg is not None:
            return await client.read_input_registers(
                address=start, count=count, **{self._slave_kwarg: self.slave}
            )
        # Erstaufruf: device_id (pymodbus >=4) bevorzugen, sonst slave (3.x)
        try:
            result = await client.read_input_registers(
                address=start, count=count, device_id=self.slave
            )
        except TypeError:
            result = await client.read_input_registers(
                address=start, count=count, slave=self.slave
            )
            self._slave_kwarg = "slave"
        else:
            self._slave_kwarg = "device_id"
        return result

    async def _read_block(
        self, client: AsyncModbusTcpClient, start: int, count: int, timeout: int = 5
    ) -> list[int] | None:
        """Einen Registerblock lesen (Input Register)."""
        try:
            rr = await asyncio.wait_for(
                self._call_read(client, start, count), timeout=timeout
            )
        except Exception as err:  # noqa: BLE001
            _LOGGER.debug("Fehler beim Lesen von Adresse %s: %s", start, err)
            await self._drop_connection()
            return None
        self._failures = 0
        if rr.isError():
            _LOGGER.debug("Modbus-Fehler beim Lesen von Adresse %s", start)
            return None
        return rr.registers

    # -- Holding-Register (0x03 / 0x06 / 0x10) ----------------------------
    async def _call_with_slave(self, func, **kwargs):
        """Modbus-Aufruf mit dem passenden slave/device_id-Keyword (3.x/4.x)."""
        if self._slave_kwarg is not None:
            return await func(**kwargs, **{self._slave_kwarg: self.slave})
        try:
            result = await func(**kwargs, device_id=self.slave)
        except TypeError:
            result = await func(**kwargs, slave=self.slave)
            self._slave_kwarg = "slave"
        else:
            self._slave_kwarg = "device_id"
        return result

    async def _read_holding(
        self, client: AsyncModbusTcpClient, address: int, count: int = 1, timeout: int = 5
    ) -> list[int] | None:
        """Holding-Register lesen (0x03)."""
        try:
            rr = await asyncio.wait_for(
                self._call_with_slave(
                    client.read_holding_registers, address=address, count=count
                ),
                timeout=timeout,
            )
        except Exception as err:  # noqa: BLE001
            _LOGGER.debug("Fehler beim Holding-Read %s: %s", address, err)
            await self._drop_connection()
            return None
        self._failures = 0
        if rr.isError():
            _LOGGER.debug("Modbus-Fehler beim Holding-Read %s", address)
            return None
        return rr.registers

    async def async_read_soc(self) -> int | None:
        """Ladestand sofort lesen, ohne auf den naechsten Abfragezyklus zu warten."""
        async with self._io_lock:
            try:
                client = await self._ensure_connected()
            except UpdateFailed:
                return None
            regs = await self._read_block(client, _SOC_REGISTER, 1)
        return regs[0] if regs else None

    async def async_write_holding(
        self, address: int, value: int, refresh: bool = True
    ) -> None:
        """Einzelnes Holding-Register schreiben (0x06) und danach aktualisieren."""
        async with self._io_lock:
            client = await self._ensure_connected()
            try:
                rr = await self._call_with_slave(
                    client.write_register, address=address, value=int(value)
                )
            except Exception as err:  # noqa: BLE001
                await self.async_shutdown_client()
                raise HomeAssistantError(
                    f"Schreiben auf Register {address} fehlgeschlagen: {err}"
                ) from err
            if rr.isError():
                raise HomeAssistantError(
                    f"Schreiben auf Register {address} fehlgeschlagen: {rr}"
                )
        if refresh:
            await self.async_request_refresh()

    async def async_write_holding_block(
        self, address: int, values: list[int], refresh: bool = True
    ) -> None:
        """Mehrere aufeinanderfolgende Holding-Register schreiben (0x10)."""
        async with self._io_lock:
            client = await self._ensure_connected()
            try:
                rr = await self._call_with_slave(
                    client.write_registers,
                    address=address,
                    values=[int(v) for v in values],
                )
            except Exception as err:  # noqa: BLE001
                await self.async_shutdown_client()
                raise HomeAssistantError(
                    f"Schreiben ab Register {address} fehlgeschlagen: {err}"
                ) from err
            if rr.isError():
                raise HomeAssistantError(
                    f"Schreiben ab Register {address} fehlgeschlagen: {rr}"
                )
        if refresh:
            await self.async_request_refresh()

    # -- Einmaliges Setup -------------------------------------------------
    async def _async_setup(self) -> None:
        """Einmalig vor dem ersten Refresh: Geräte-Info + Connect-Flags."""
        async def read(address: int, count: int) -> list[int] | None:
            client = await self._ensure_connected()
            return await self._read_block(client, address, count)

        model = await read(30000, 16)
        serial = await read(30016, 16)
        manufacturer = await read(30032, 16)

        self.device_info_data = {
            "model": _decode_string(model) if model else None,
            "serial": _decode_string(serial) if serial else None,
            "manufacturer": _decode_string(manufacturer) if manufacturer else None,
        }

        for key, addr in (
            ("bms1", 37002),
            ("bms2", 37700),
            ("meter1", 38801),
            ("meter2", 38901),
        ):
            regs = await read(addr, 1)
            self.connected_flags[key] = regs[0] if regs else None

        _LOGGER.debug(
            "Setup: device_info=%s, connected=%s",
            self.device_info_data,
            self.connected_flags,
        )

    # -- Periodisches Update ---------------------------------------------
    async def _async_update_data(self) -> dict[str, Any]:
        """Alle Batches lesen und dekodieren."""
        data: dict[str, Any] = {}
        raw: dict[int, list[int]] = {}
        read_any = False

        async with self._io_lock:
            self._failures = 0

            for start, end, defs in self._batches:
                if self._failures >= _MAX_CONSECUTIVE_FAILURES:
                    break
                client = await self._ensure_connected()
                count = end - start + 1
                regs = await self._read_block(client, start, count)
                if regs is None:
                    continue
                read_any = True
                raw[start] = regs
                for sd in defs:
                    addr, sd_count = sd[1], sd[2]
                    start_idx = addr - start
                    end_idx = start_idx + sd_count
                    if start_idx < 0 or end_idx > len(regs):
                        continue
                    try:
                        data[sd[0]] = _decode_definition(
                            sd, regs[start_idx:end_idx], self.language
                        )
                    except Exception as err:  # noqa: BLE001
                        _LOGGER.debug("Dekodierfehler für %s: %s", sd[0], err)

            if not read_any:
                raise UpdateFailed("Kein einziger Registerblock konnte gelesen werden")

            # Steuer-Register (Holding) lesen – Fehler hier sind nicht fatal,
            # die jeweilige Steuer-Entität wird dann nur "unavailable".
            for addr in _CONTROL_REGISTERS:
                if self._failures >= _MAX_CONSECUTIVE_FAILURES:
                    break
                try:
                    client = await self._ensure_connected()
                except UpdateFailed:
                    break
                regs = await self._read_holding(client, addr, 1)
                if regs:
                    data[f"ctrl_{addr}"] = regs[0]
                    raw[addr] = regs

        self.last_raw = raw
        return data

    # -- Aufräumen --------------------------------------------------------
    async def async_shutdown_client(self) -> None:
        """Verbindung schließen (beim Unload)."""
        if self._client is not None:
            self._client.close()
            self._client = None


def ampere_device_info(coordinator: AmpereStorageProE3Coordinator) -> dict[str, Any]:
    """Gemeinsame DeviceInfo für alle Plattformen dieser Integration."""
    info = coordinator.device_info_data
    return {
        "identifiers": {(DOMAIN, coordinator.uid)},
        "name": "Ampere StoragePro E3",
        "manufacturer": info.get("manufacturer") or "Ampere",
        "model": info.get("model") or "FoxESS",
        "serial_number": info.get("serial") or "N/A",
    }
