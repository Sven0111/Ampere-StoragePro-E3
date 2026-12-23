import asyncio
from types import SimpleNamespace

import pytest

from custom_components.ampere_storagepro_e3 import coordinator as module
from homeassistant.helpers.update_coordinator import UpdateFailed


class FakeClient:
    """Modbus-Client; `fail` entscheidet je Lesezugriff ueber einen Timeout."""

    created: list = []
    fail = staticmethod(lambda address: False)
    reachable = True

    def __init__(self, **kwargs):
        self.connected = False
        self.broken = False
        self.reads: list[int] = []
        FakeClient.created.append(self)

    async def connect(self):
        self.connected = FakeClient.reachable

    def close(self):
        self.connected = False

    async def read_input_registers(self, address, count, device_id):
        assert self.connected
        self.reads.append(address)
        if FakeClient.fail(address):
            raise TimeoutError
        return SimpleNamespace(isError=lambda: False, registers=[0] * count)

    read_holding_registers = read_input_registers


@pytest.fixture
def coordinator(monkeypatch):
    FakeClient.created = []
    FakeClient.fail = staticmethod(lambda address: False)
    FakeClient.reachable = True
    monkeypatch.setattr(module, "AsyncModbusTcpClient", FakeClient)

    # ohne laufendes Home Assistant: nur die Felder, die das Update braucht
    obj = module.AmpereStorageProE3Coordinator.__new__(
        module.AmpereStorageProE3Coordinator
    )
    obj.host, obj.port, obj.slave = "host", 502, 247
    obj._client, obj._slave_kwarg, obj._failures = None, None, 0
    obj._io_lock = asyncio.Lock()
    obj._batches = module.create_batches(module.SENSOR_DEFINITIONS)
    obj.last_raw = {}
    obj.language = "de"
    return obj


def update(coordinator):
    return asyncio.run(coordinator._async_update_data())


def test_healthy_update_keeps_one_connection(coordinator):
    data = update(coordinator)
    assert len(FakeClient.created) == 1
    assert "SN" in data and "ctrl_49203" in data
    assert 30000 in coordinator.last_raw


def test_timeout_reconnects_and_reads_the_rest(coordinator):
    first = coordinator._batches[1][0]
    FakeClient.fail = staticmethod(lambda address: address == first)

    data = update(coordinator)

    assert len(FakeClient.created) == 2
    assert not FakeClient.created[0].connected
    assert "SN" in data and "ctrl_49203" in data


def test_hanging_device_stops_after_three_failures(coordinator):
    good = coordinator._batches[0][0]
    FakeClient.fail = staticmethod(lambda address: address != good)

    data = update(coordinator)

    assert sum(len(c.reads) for c in FakeClient.created) == 4
    assert "SN" in data and "ctrl_49203" not in data


def test_unreachable_device_fails_the_update(coordinator):
    FakeClient.reachable = False
    with pytest.raises(UpdateFailed):
        update(coordinator)
