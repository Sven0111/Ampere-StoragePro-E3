"""Netzladen ueber die Fernsteuerung des Wechselrichters.

Ablauf und Register wurden in Issue #2 an einem E3 beschrieben. Die Vorgabe hat
ein Zeitlimit und muss laufend erneuert werden: Faellt Home Assistant aus, kehrt
das Geraet damit von selbst in den Normalbetrieb zurueck.
"""
from __future__ import annotations

import asyncio
import logging
from datetime import timedelta

from homeassistant.core import CALLBACK_TYPE, HomeAssistant
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers.event import async_track_time_interval

_LOGGER = logging.getLogger(__name__)

_ENABLE_REGISTER = 46001
_TIMEOUT_REGISTER = 46002
_POWER_REGISTER = 46003  # I32 ueber 46003/46004, High Word zuerst
_ENABLE_BATTERY = 5  # Bit 0 = ein, Bits 2-3 = 01 (Ziel Batterie)

TIMEOUT_SECONDS = 30
REFRESH_INTERVAL = timedelta(seconds=10)
MIN_POWER = 500
MAX_POWER = 11000


def power_registers(watt: int) -> list[int]:
    """Watt als I32 in zwei Register; negativ bedeutet Laden."""
    raw = watt & 0xFFFFFFFF
    return [raw >> 16, raw & 0xFFFF]


class GridCharger:
    """Haelt das Netzladen aktiv, bis Ziel-Ladestand oder Abschalten."""

    def __init__(self, hass: HomeAssistant, coordinator) -> None:
        self.hass = hass
        self.coordinator = coordinator
        self.power: int = 1000
        self.target_soc: int = 80
        self.active = False
        self._cancel_timer: CALLBACK_TYPE | None = None
        # Verhindert, dass ein Erneuern das Abschalten ueberholt
        self._lock = asyncio.Lock()

    @property
    def _soc(self) -> float | None:
        if not self.coordinator.last_update_success:
            return None
        return (self.coordinator.data or {}).get("BMS1 SoC")

    async def async_start(self) -> None:
        async with self._lock:
            soc = self._soc
            if soc is None:
                raise ServiceValidationError(
                    "Netzladen nicht moeglich: Ladestand unbekannt"
                )
            if soc >= self.target_soc:
                raise ServiceValidationError(
                    f"Ladestand {soc} % hat das Ziel von {self.target_soc} % erreicht"
                )
            try:
                await self._send()
            except HomeAssistantError:
                await self._release()
                raise
            self.active = True
            if self._cancel_timer is None:
                self._cancel_timer = async_track_time_interval(
                    self.hass, self._async_tick, REFRESH_INTERVAL
                )
        self.coordinator.async_update_listeners()

    async def async_release_leftover(self) -> None:
        """Nach einem Ausfall liegengebliebene Fernsteuerung ausschalten.

        Das Zeitlimit setzt nur die Vorgabe auf 0, die Fernsteuerung bleibt an.
        Nur unser eigener Zustand wird angefasst: steuert jemand anderes mit
        anderem Modus oder mit Leistung, bleibt das unberuehrt.
        """
        data = self.coordinator.data or {}
        state = tuple(
            data.get(f"ctrl_{register}")
            for register in (_ENABLE_REGISTER, _POWER_REGISTER, _POWER_REGISTER + 1)
        )
        async with self._lock:
            if self.active or state != (_ENABLE_BATTERY, 0, 0):
                return
            _LOGGER.warning("Liegengebliebene Fernsteuerung wird ausgeschaltet")
            await self._release()

    async def async_stop(self) -> None:
        async with self._lock:
            await self._stop_locked()
        self.coordinator.async_update_listeners()

    async def async_apply_power(self, power: int) -> None:
        """Neue Leistung merken und bei laufendem Laden sofort senden."""
        async with self._lock:
            self.power = max(MIN_POWER, min(MAX_POWER, int(power)))
            if self.active:
                await self._send()

    async def _async_tick(self, _now=None) -> None:
        async with self._lock:
            if not self.active:
                return
            soc = self._soc
            if soc is not None:
                # Frisch lesen (alle 10 s); klappt das nicht, gilt der letzte Abfragewert
                fresh = await self.coordinator.async_read_soc()
                soc = soc if fresh is None else fresh
            if soc is None or soc >= self.target_soc:
                _LOGGER.info("Netzladen beendet, Ladestand: %s", soc)
                await self._stop_locked()
            else:
                try:
                    await self._send()
                    return
                except HomeAssistantError as err:
                    _LOGGER.warning("Netzladen abgebrochen: %s", err)
                    await self._stop_locked()
        self.coordinator.async_update_listeners()

    async def _send(self) -> None:
        write = self.coordinator.async_write_holding
        await write(_TIMEOUT_REGISTER, TIMEOUT_SECONDS, refresh=False)
        await self.coordinator.async_write_holding_block(
            _POWER_REGISTER, power_registers(-self.power), refresh=False
        )
        await write(_ENABLE_REGISTER, _ENABLE_BATTERY, refresh=False)

    async def _stop_locked(self) -> None:
        if self._cancel_timer is not None:
            self._cancel_timer()
            self._cancel_timer = None
        if not self.active:
            return
        self.active = False
        await self._release()

    async def _release(self) -> None:
        """Erst die Fernsteuerung aus, dann die Vorgabe auf 0."""
        try:
            await self.coordinator.async_write_holding(
                _ENABLE_REGISTER, 0, refresh=False
            )
            await self.coordinator.async_write_holding_block(
                _POWER_REGISTER, power_registers(0), refresh=False
            )
        except HomeAssistantError as err:
            _LOGGER.warning(
                "Fernsteuerung nicht abschaltbar, endet nach %s s von selbst: %s",
                TIMEOUT_SECONDS,
                err,
            )
