"""Ampere StoragePro E3 Integration."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .const import DOMAIN, PLATFORMS
from .coordinator import AmpereStorageProE3Coordinator
from .dashboard import async_register_dashboard
from .grid_charge import GridCharger

AmpereConfigEntry = ConfigEntry[AmpereStorageProE3Coordinator]


async def async_migrate_entry(hass: HomeAssistant, entry: AmpereConfigEntry) -> bool:
    """1.1 -> 1.2: IDs von Host/Port/Slave auf eine stabile Kennung umstellen."""
    if entry.version > 1:
        return False
    if entry.minor_version >= 2:
        return True

    old = f"{entry.data['host']}_{entry.data['port']}_{entry.data['slave_id']}"
    new = entry.unique_id or entry.entry_id
    registry = er.async_get(hass)

    # Grid Standard Code ist jetzt ein Sensor: alte Select-Entitaet entfernen
    select_id = registry.async_get_entity_id(
        "select", DOMAIN, f"{old}_grid_standard_code"
    )
    if select_id:
        registry.async_remove(select_id)

    @callback
    def _migrate(item: er.RegistryEntry) -> dict[str, str] | None:
        if old == new or not item.unique_id.startswith(f"{old}_"):
            return None
        new_unique_id = new + item.unique_id[len(old):]
        if registry.async_get_entity_id(item.domain, DOMAIN, new_unique_id):
            return None
        return {"new_unique_id": new_unique_id}

    await er.async_migrate_entries(hass, entry.entry_id, _migrate)

    devices = dr.async_get(hass)
    if hasattr(devices, "async_get_device_by_identifier"):
        device = devices.async_get_device_by_identifier((DOMAIN, old), entry.entry_id)
    else:  # aeltere HA-Versionen
        device = devices.async_get_device(identifiers={(DOMAIN, old)})
    if device and old != new:
        devices.async_update_device(device.id, new_identifiers={(DOMAIN, new)})

    hass.config_entries.async_update_entry(entry, minor_version=2)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: AmpereConfigEntry) -> bool:
    """Set up integration from ConfigEntry."""
    coordinator = AmpereStorageProE3Coordinator(hass, entry)
    try:
        await coordinator.async_config_entry_first_refresh()

        coordinator.grid_charge = GridCharger(hass, coordinator)
        entry.runtime_data = coordinator
        await coordinator.grid_charge.async_release_leftover()

        await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
        await async_register_dashboard(hass)
    except BaseException:
        # Sonst bleibt bei jedem Setup-Versuch eine Verbindung offen, und das
        # Geraet erlaubt in der Regel nur eine.
        await coordinator.async_shutdown_client()
        raise
    entry.async_on_unload(entry.add_update_listener(async_reload_entry))

    async def _stop_charging(_event: Event) -> None:
        await coordinator.grid_charge.async_stop()

    entry.async_on_unload(
        hass.bus.async_listen(EVENT_HOMEASSISTANT_STOP, _stop_charging)
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: AmpereConfigEntry) -> bool:
    """Unload integration."""
    await entry.runtime_data.grid_charge.async_stop()
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        await entry.runtime_data.async_shutdown_client()
    return unload_ok


async def async_reload_entry(hass: HomeAssistant, entry: AmpereConfigEntry) -> None:
    """Reload integration when options change."""
    await hass.config_entries.async_reload(entry.entry_id)
