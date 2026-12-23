"""Diagnose-Download fuer die Ampere StoragePro E3 Integration."""
from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .sensors import SENSOR_DEFINITIONS

_REDACTED = "**REDACTED**"

# Seriennummern: Namen der Sensoren, die eine SN enthalten
_SERIAL_DEFINITIONS = [
    sd for sd in SENSOR_DEFINITIONS if "SN" in sd[0].split()
]
_TO_REDACT = {"host", "serial", "serial_number", *(sd[0] for sd in _SERIAL_DEFINITIONS)}


def _redact_raw(raw: dict[int, list[int]]) -> dict[str, list[int]]:
    """Register, in denen Seriennummern stehen, in den Rohwerten nullen."""
    hidden = {
        address
        for sd in _SERIAL_DEFINITIONS
        for address in range(sd[1], sd[1] + sd[2])
    }
    return {
        str(start): [
            0 if start + offset in hidden else value
            for offset, value in enumerate(regs)
        ]
        for start, regs in raw.items()
    }


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Konfiguration, dekodierte Werte und Rohregister ohne Seriennummern."""
    coordinator = entry.runtime_data
    return {
        "entry": async_redact_data(dict(entry.data), _TO_REDACT),
        "options": dict(entry.options),
        "device_info": async_redact_data(coordinator.device_info_data, _TO_REDACT),
        "connected": coordinator.connected_flags,
        "last_update_success": coordinator.last_update_success,
        "data": async_redact_data(coordinator.data or {}, _TO_REDACT),
        "raw_registers": _redact_raw(coordinator.last_raw),
    }
