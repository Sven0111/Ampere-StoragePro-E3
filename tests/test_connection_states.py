import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from custom_components.ampere_storagepro_e3 import sensor
from custom_components.ampere_storagepro_e3.sensors import SENSOR_DEFINITIONS

ROOT = Path(sensor.__file__).parent


def build(name, data):
    coordinator = SimpleNamespace(uid="x", language="de", data=data, last_update_success=True)
    definition = next(sd for sd in SENSOR_DEFINITIONS if sd[0] == name)
    return sensor.AmpereModbusSensor(coordinator, None, definition)


@pytest.mark.parametrize("name", sorted(sensor._CONNECTION_SENSORS))
def test_connection_sensors_report_text_states(name):
    assert build(name, {name: 1}).native_value == "connected"
    assert build(name, {name: 0}).native_value == "not_connected"
    assert build(name, {name: 7}).native_value is None
    assert build(name, {}).options == ["not_connected", "connected"]


def test_other_sensors_keep_numbers():
    assert build("BMS1 SoC", {"BMS1 SoC": 1}).native_value == 1


@pytest.mark.parametrize(
    "file", ["strings.json", "translations/de.json", "translations/en.json"]
)
def test_every_state_is_translated(file):
    states = json.loads((ROOT / file).read_text(encoding="utf-8"))["entity"]["sensor"]
    assert set(states["connection"]["state"]) == set(sensor._CONNECTION_STATE.values())
    assert set(states["network_status"]["state"]) == set(
        sensor._NETWORK_STATUS_STATE.values()
    )
