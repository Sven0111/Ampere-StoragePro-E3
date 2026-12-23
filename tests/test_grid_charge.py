import asyncio
from types import SimpleNamespace

import pytest
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError

from custom_components.ampere_storagepro_e3 import grid_charge


class FakeCoordinator(SimpleNamespace):
    def __init__(self, soc=20):
        super().__init__(data={"BMS1 SoC": soc}, last_update_success=True)
        self.writes = []
        self.fail_on = None
        self.fresh_soc = None

    async def async_write_holding(self, address, value, refresh=True):
        if address == self.fail_on:
            raise HomeAssistantError("nein")
        self.writes.append((address, value))

    async def async_write_holding_block(self, address, values, refresh=True):
        self.writes.append((address, values))

    async def async_read_soc(self):
        return self.fresh_soc

    def async_update_listeners(self):
        pass


@pytest.fixture
def timers(monkeypatch):
    running = []

    def track(hass, action, interval):
        running.append(action)
        return lambda: running.remove(action)

    monkeypatch.setattr(grid_charge, "async_track_time_interval", track)
    return running


def make(soc=20):
    coordinator = FakeCoordinator(soc)
    return grid_charge.GridCharger(None, coordinator), coordinator


START = [(46002, 30), (46003, [0xFFFF, 0xF060]), (46001, 5)]
STOP = [(46001, 0), (46003, [0, 0])]


def test_power_is_signed_32_bit():
    assert grid_charge.power_registers(-4000) == [0xFFFF, 0xF060]
    assert grid_charge.power_registers(0) == [0, 0]


def test_start_refresh_and_stop(timers):
    async def run():
        charger, coordinator = make()
        charger.power = 4000
        await charger.async_start()
        assert coordinator.writes == START and len(timers) == 1
        await charger._async_tick()
        assert coordinator.writes == START * 2
        await charger.async_stop()
        assert coordinator.writes == START * 2 + STOP
        assert not charger.active and not timers

    asyncio.run(run())


@pytest.mark.parametrize("change", ["full", "read_error"])
def test_stops_by_itself(timers, change):
    async def run():
        charger, coordinator = make()
        await charger.async_start()
        if change == "full":
            coordinator.data["BMS1 SoC"] = 80
        else:
            coordinator.last_update_success = False
        await charger._async_tick()
        assert not charger.active and not timers
        assert coordinator.writes[-2:] == STOP

    asyncio.run(run())


def test_stops_on_fresh_reading_before_next_poll(timers):
    async def run():
        charger, coordinator = make()
        await charger.async_start()
        coordinator.fresh_soc = 80
        await charger._async_tick()
        assert not charger.active
        assert coordinator.writes[-2:] == STOP

    asyncio.run(run())


@pytest.mark.parametrize("soc", [80, None])
def test_does_not_start_when_full_or_unknown(timers, soc):
    charger, coordinator = make(soc)
    with pytest.raises(ServiceValidationError):
        asyncio.run(charger.async_start())
    assert not coordinator.writes and not timers


def test_failed_start_releases_remote_control(timers):
    charger, coordinator = make()
    coordinator.fail_on = 46002
    with pytest.raises(HomeAssistantError):
        asyncio.run(charger.async_start())
    assert not charger.active and not timers
    assert coordinator.writes == STOP


def test_stop_without_start_writes_nothing(timers):
    charger, coordinator = make()
    asyncio.run(charger.async_stop())
    assert not coordinator.writes


def test_power_is_capped(timers):
    charger, coordinator = make()
    asyncio.run(charger.async_apply_power(20000))
    assert charger.power == 11000
    assert not coordinator.writes


@pytest.mark.parametrize(
    ("registers", "writes"),
    [
        ((5, 0, 0), STOP),  # Rest nach einem Ausfall
        ((5, 0xFFFF, 0xF060), []),  # laeuft mit Leistung
        ((1, 0, 0), []),  # anderer Modus, nicht unserer
        ((0, 0, 0), []),
        ((None, None, None), []),  # nicht gelesen
    ],
)
def test_only_own_leftover_is_released(timers, registers, writes):
    charger, coordinator = make()
    for address, value in zip((46001, 46003, 46004), registers):
        if value is not None:
            coordinator.data[f"ctrl_{address}"] = value
    asyncio.run(charger.async_release_leftover())
    assert coordinator.writes == writes
