import asyncio
from types import SimpleNamespace
from unittest.mock import MagicMock

import custom_components.ampere_storagepro_e3 as integration

OLD = "1.2.3.4_502_247"


def migrate(monkeypatch, *, minor_version=1, unique_id="SERIAL", taken=()):
    entry = SimpleNamespace(
        version=1,
        minor_version=minor_version,
        unique_id=unique_id,
        entry_id="ENTRY",
        data={"host": "1.2.3.4", "port": 502, "slave_id": 247},
    )
    hass = MagicMock()
    registry = MagicMock()
    registry.async_get_entity_id.side_effect = lambda domain, platform, uid: (
        "select.grid" if domain == "select" else (uid if uid in taken else None)
    )
    devices = MagicMock()
    devices.async_get_device_by_identifier.return_value = SimpleNamespace(id="dev")
    renamed = {}

    async def fake_migrate_entries(hass_, entry_id, callback):
        for uid in (f"{OLD}_SN", f"{OLD}_buzzer", "something_else"):
            result = callback(SimpleNamespace(unique_id=uid, domain="sensor"))
            if result:
                renamed[uid] = result["new_unique_id"]

    monkeypatch.setattr(integration.er, "async_get", lambda _: registry)
    monkeypatch.setattr(integration.er, "async_migrate_entries", fake_migrate_entries)
    monkeypatch.setattr(integration.dr, "async_get", lambda _: devices)

    assert asyncio.run(integration.async_migrate_entry(hass, entry))
    return hass, registry, devices, renamed


def test_ids_move_to_serial_number(monkeypatch):
    hass, registry, devices, renamed = migrate(monkeypatch)

    assert renamed == {f"{OLD}_SN": "SERIAL_SN", f"{OLD}_buzzer": "SERIAL_buzzer"}
    registry.async_remove.assert_called_once_with("select.grid")
    devices.async_update_device.assert_called_once_with(
        "dev", new_identifiers={(integration.DOMAIN, "SERIAL")}
    )
    hass.config_entries.async_update_entry.assert_called_once()


def test_existing_target_id_is_not_overwritten(monkeypatch):
    *_, renamed = migrate(monkeypatch, taken=("SERIAL_SN",))
    assert renamed == {f"{OLD}_buzzer": "SERIAL_buzzer"}


def test_without_serial_the_entry_id_is_used(monkeypatch):
    *_, renamed = migrate(monkeypatch, unique_id=None)
    assert renamed[f"{OLD}_SN"] == "ENTRY_SN"


def test_already_migrated_entry_is_left_alone(monkeypatch):
    hass, registry, _, renamed = migrate(monkeypatch, minor_version=2)
    assert not renamed
    registry.async_remove.assert_not_called()
    hass.config_entries.async_update_entry.assert_not_called()
