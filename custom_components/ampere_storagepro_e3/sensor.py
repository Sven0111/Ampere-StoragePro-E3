"""Sensor-Plattform für die Ampere StoragePro E3 Integration."""
from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import AmpereStorageProE3Coordinator, ampere_device_info
from .descriptions import DescribedEntity
from .names import apply_name
from .sensors import SENSOR_DEFINITIONS

_LOGGER = logging.getLogger(__name__)

# Status-Holding-Register (RO), die der Coordinator als ctrl_<addr> bereitstellt
_NETWORK_STATUS_REGISTER = 49240
_GFCI_CURRENT_REGISTER = 49249
_TRIGGER_SIGNAL_REGISTER = 49242
_GRID_CODE_REGISTER = 49079

# Netz-Standard-Codes (Register 49079), siehe Modbus-Protokoll Tabelle 4-2.
# Enumerationswert -> Standardname (technischer Code lt. Spezifikation).
_GRID_CODE_VALUE_TO_NAME = {
    0: "AS4777_AU", 1: "AS4777_NZ", 2: "G98_UK", 3: "G99_UK", 4: "EN50549_NL",
    5: "CEI021_A", 6: "VDE0126", 7: "VDE4105_DE", 8: "NBR-220_BR", 9: "NBR-240_BR",
    10: "IEC61727", 11: "Philippines", 12: "NRS_SA", 13: "Vietnam", 14: "EN50549_PL",
    15: "EN50549_PT", 16: "PPDS_CR", 17: "UNE-206_SP", 18: "RD1699_SP", 19: "Belgium",
    20: "VFR2019_FR", 21: "UTE_FR", 22: "Singapore", 23: "Indonesia", 24: "Malaysia",
    25: "Cambodia", 26: "PEA_TH", 27: "MEA_TH", 28: "Sri Lanka", 29: "Pakistan",
    30: "Ireland", 31: "Denmark 3.2.1", 32: "Slovakia", 33: "Austria", 34: "Switzerland",
    35: "Slovenia", 36: "Hungary", 37: "Serbia", 38: "Croatia", 39: "Turkey",
    40: "Cyprus", 41: "Bulgaria", 42: "Romania", 43: "Greece", 44: "Latvia",
    45: "Lithuania", 46: "Estonia", 47: "Sweden", 48: "Norway", 49: "Finland",
    50: "Argentina", 51: "Chile BT", 52: "Mexico", 53: "USA", 54: "Hawaii",
    55: "CQC_CN", 56: "Japan", 57: "CQC_CN-1", 58: "Local", 59: "Saudi Arabia",
    60: "AS4777_AU-2020A", 61: "AS4777_AU-2020B", 62: "AS4777_AU-2020C",
    63: "AS4777_NZ-2020", 64: "CQC_CN-2", 65: "CEI021_B", 66: "CEI021_Areti_A",
    67: "CEI021_Areti_B", 68: "NBR-220_BR2022", 69: "Spain", 70: "CQC_CN-3",
    71: "Puerto Rico", 72: "G98_NI", 73: "G99_NI", 74: "USA-208", 75: "VDE4110_DE",
    76: "KSC8564", 77: "KSC8565", 78: "PR-LUMA", 79: "CEI016", 80: "DUBAI",
    81: "Denmark3.2.2", 82: "TR 3.3.1-DK1", 83: "TR 3.3.1-DK2", 84: "Chile MT-A",
    85: "Chile MT-B", 86: "EN50549_FR", 87: "NBR-127_BR2022", 88: "NBR-W220BR2022",
    89: "TWN-T", 90: "TWN-S", 91: "Israel", 92: "EN50549_FR_W", 93: "Test-50Hz",
    94: "Test-60Hz", 95: "CQC_CN-4", 96: "EN 50549-2", 97: "CQC_CN-5",
}

# Zustaende als Schluessel; die Anzeigetexte stehen in translations/*.json
_NETWORK_STATUS_STATE = {
    0: "not_connected",
    1: "disconnected",
    2: "connected",
}

# Sensoren, die 0/1 fuer die Verbindung liefern
_CONNECTION_SENSORS = {
    "BMS1 Connected",
    "BMS2 Connected",
    "Meter1 Connect State",
    "Meter2 Connect State",
}
_CONNECTION_STATE = {0: "not_connected", 1: "connected"}

# Präfix -> Schlüssel in coordinator.connected_flags
_CONNECT_PREFIX = {
    "BMS1": "bms1",
    "BMS2": "bms2",
    "Meter1": "meter1",
    "Meter2": "meter2",
}

# Device-Classes, die einen momentanen Messwert darstellen -> state_class measurement
_MEASUREMENT_DEVICE_CLASSES = {
    SensorDeviceClass.POWER,
    SensorDeviceClass.REACTIVE_POWER,
    SensorDeviceClass.VOLTAGE,
    SensorDeviceClass.CURRENT,
    SensorDeviceClass.TEMPERATURE,
    SensorDeviceClass.FREQUENCY,
    SensorDeviceClass.BATTERY,
    SensorDeviceClass.ENERGY_STORAGE,
}

_ENERGY_UNITS = {"kWh", "Wh"}

# Schlüsselwörter, die einen Metadaten-/Info-Sensor kennzeichnen
_DIAGNOSTIC_KEYWORDS = (
    "version", "connect", "flag", "mfg", "model",
    "number of", "protocol", "reserve", "sn", "pn",
)


def _is_diagnostic(name: str, dtype: str) -> bool:
    """Metadaten-/Info-Sensoren als Diagnose einstufen (String- und Versions-/ID-Werte)."""
    if dtype == "str":
        return True
    lname = name.lower()
    return any(keyword in lname for keyword in _DIAGNOSTIC_KEYWORDS)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Sensoren anhand der Definitionen anlegen."""
    coordinator: AmpereStorageProE3Coordinator = entry.runtime_data
    enable_diag = entry.options.get("enable_diagnostics", True)
    flags = coordinator.connected_flags

    # Entitäten für nicht verbundene Komponenten aus der Registry entfernen
    # (nur Einträge DIESES Config-Entries betrachten).
    entity_registry = er.async_get(hass)
    for reg_entry in er.async_entries_for_config_entry(entity_registry, entry.entry_id):
        name = reg_entry.original_name or reg_entry.name or ""
        for prefix, flag_key in _CONNECT_PREFIX.items():
            if flags.get(flag_key) == 0 and name.startswith(prefix):
                entity_registry.async_remove(reg_entry.entity_id)
                break

    entities: list[AmpereModbusSensor] = []
    for sd in SENSOR_DEFINITIONS:
        name, _addr, _count, _scale, _unit, dtype, _cat, _dc, _enabled, visible = sd

        if not visible:
            continue
        if not enable_diag and _is_diagnostic(name, dtype):
            continue

        # Nicht verbundene BMS/Meter überspringen
        skip = False
        for prefix, flag_key in _CONNECT_PREFIX.items():
            if name.startswith(prefix) and flags.get(flag_key) == 0:
                skip = True
                break
        if skip:
            continue

        entities.append(AmpereModbusSensor(coordinator, entry, sd))

    # Status-Sensoren aus Holding-Registern (unabhängig von SENSOR_DEFINITIONS)
    status_entities: list[CoordinatorEntity] = [
        AmpereNetworkStatusSensor(coordinator),
        AmpereGfciCurrentSensor(coordinator),
        AmpereTriggerSignalSensor(coordinator),
        AmpereGridCodeSensor(coordinator),
    ]

    async_add_entities([*entities, *status_entities])


class AmpereModbusSensor(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], SensorEntity
):
    """Ein einzelner Sensor, dessen Wert aus den Coordinator-Daten stammt."""

    def __init__(
        self,
        coordinator: AmpereStorageProE3Coordinator,
        entry: ConfigEntry,
        definition: tuple,
    ) -> None:
        super().__init__(coordinator)
        name, _addr, _count, _scale, unit, dtype, _cat, device_class, enabled, _vis = (
            definition
        )

        self._key = name
        self._description_address = _addr
        self._dtype = dtype

        is_diagnostic = _is_diagnostic(name, dtype)

        apply_name(self, "sensor", name, coordinator.language)
        # unique_id-Schema unverändert beibehalten (keine History-Verluste)
        self._attr_unique_id = f"{coordinator.uid}_{name.replace(' ', '_')}"
        self._attr_native_unit_of_measurement = unit or None
        self._attr_entity_category = (
            EntityCategory.DIAGNOSTIC if is_diagnostic else None
        )
        self._attr_entity_registry_enabled_default = enabled

        # Bit-Sensoren sind reine Text-Sensoren (kein enum mit leeren options)
        if not dtype.startswith("bit"):
            self._attr_device_class = device_class

            if device_class == SensorDeviceClass.ENERGY:
                self._attr_state_class = SensorStateClass.TOTAL_INCREASING
            elif device_class in _MEASUREMENT_DEVICE_CLASSES:
                self._attr_state_class = SensorStateClass.MEASUREMENT
            elif (
                device_class is None
                and unit
                and unit not in _ENERGY_UNITS
                and not is_diagnostic
            ):
                # numerische Messwerte ohne passende device_class (z. B. Var, VA, Ah)
                self._attr_state_class = SensorStateClass.MEASUREMENT

        if name in _CONNECTION_SENSORS:
            self._attr_device_class = SensorDeviceClass.ENUM
            self._attr_options = list(_CONNECTION_STATE.values())
            self._attr_translation_key = "connection"

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def native_value(self) -> Any:
        value = self.coordinator.data.get(self._key)
        if self._key in _CONNECTION_SENSORS:
            return _CONNECTION_STATE.get(value)
        return value

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data


class _AmpereStatusSensorBase(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], SensorEntity
):
    """Basis für Status-Sensoren, die aus einem Holding-Register (ctrl_<addr>) stammen."""

    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(
        self, coordinator: AmpereStorageProE3Coordinator, register: int, suffix: str
    ) -> None:
        super().__init__(coordinator)
        self._key = f"ctrl_{register}"
        self._description_address = register
        self._attr_unique_id = (
            f"{coordinator.uid}_{suffix}"
        )
        apply_name(self, "sensor", self._attr_name, coordinator.language)

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data


class AmpereNetworkStatusSensor(_AmpereStatusSensorBase):
    """Netzwerk-/Cloud-Verbindungsstatus (Register 49240)."""

    _attr_name = "Network Status"
    _attr_device_class = SensorDeviceClass.ENUM
    _attr_options = list(_NETWORK_STATUS_STATE.values())
    _attr_translation_key = "network_status"

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, _NETWORK_STATUS_REGISTER, "network_status")

    @property
    def native_value(self) -> str | None:
        value = self.coordinator.data.get(self._key)
        return _NETWORK_STATUS_STATE.get(value)


class AmpereGfciCurrentSensor(_AmpereStatusSensorBase):
    """Fehlerstrom (GFCI Current, Register 49249, I16, Gain 100)."""

    _attr_name = "GFCI Current"
    _attr_device_class = SensorDeviceClass.CURRENT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_native_unit_of_measurement = "A"

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, _GFCI_CURRENT_REGISTER, "gfci_current")

    @property
    def native_value(self) -> float | None:
        value = self.coordinator.data.get(self._key)
        if value is None:
            return None
        # I16: vorzeichenbehaftet interpretieren
        if value >= 0x8000:
            value -= 0x10000
        return round(value / 100, 2)


class AmpereTriggerSignalSensor(_AmpereStatusSensorBase):
    """Trigger-Signale K1–K4 als Klartext (Register 49242, Bitfeld)."""

    _attr_name = "Trigger Signal"

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, _TRIGGER_SIGNAL_REGISTER, "trigger_signal")

    @property
    def native_value(self) -> str | None:
        value = self.coordinator.data.get(self._key)
        if value is None:
            return None
        active = [f"K{bit + 1}" for bit in range(4) if value & (1 << bit)]
        return ", ".join(active) if active else "None"


class AmpereGridCodeSensor(_AmpereStatusSensorBase):
    """Netz-Standard-Code (Register 49079), bewusst nur lesend.

    Die Einstellung ist zulassungsrelevant und gehoert in die Hand einer
    Elektrofachkraft.
    """

    _attr_name = "Grid Standard Code"

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, _GRID_CODE_REGISTER, "grid_standard_code")

    @property
    def native_value(self) -> str | None:
        value = self.coordinator.data.get(self._key)
        if value is None:
            return None
        return _GRID_CODE_VALUE_TO_NAME.get(value, f"Unknown ({value})")
