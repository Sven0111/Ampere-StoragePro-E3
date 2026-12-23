from types import SimpleNamespace

import pytest

from custom_components.ampere_storagepro_e3 import button, number, select, sensor, switch
from custom_components.ampere_storagepro_e3.descriptions import DESCRIPTIONS
from custom_components.ampere_storagepro_e3.sensors import SENSOR_DEFINITIONS


def coordinator(language="de"):
    return SimpleNamespace(uid="x", data={}, language=language)


def entities(c):
    yield from (sensor.AmpereModbusSensor(c, None, sd) for sd in SENSOR_DEFINITIONS)
    yield sensor.AmpereNetworkStatusSensor(c)
    yield sensor.AmpereGfciCurrentSensor(c)
    yield sensor.AmpereTriggerSignalSensor(c)
    yield sensor.AmpereGridCodeSensor(c)
    yield number.AmpereBrightnessNumber(c)
    yield from (number.AmpereSocLimitNumber(c, *d) for d in number._SOC_LIMITS)
    yield from (number.AmpereCurrentLimitNumber(c, *d) for d in number._CURRENT_LIMITS)
    yield switch.AmpereBuzzerSwitch(c)
    yield switch.AmpereGridChargeSwitch(c)
    yield number.AmpereGridChargePowerNumber(c)
    yield number.AmpereGridChargeTargetNumber(c)
    yield from (number.AmperePriceNumber(c, *d) for d in number._PRICES)
    yield switch.AmpereSystemPowerSwitch(c)
    yield select.AmpereWorkModeSelect(c)
    yield button.AmpereSyncTimeButton(c)


@pytest.mark.parametrize(
    ("language", "key"), [("de", "Beschreibung"), ("en", "Description")]
)
def test_every_entity_has_a_description(language, key):
    for entity in entities(coordinator(language)):
        assert entity.extra_state_attributes[key], entity.name


def test_description_is_not_recorded():
    combined = sensor.AmpereModbusSensor._Entity__combined_unrecorded_attributes
    assert {"Beschreibung", "Description"} <= combined


def test_descriptions_have_both_languages():
    assert all(de and en for de, en in DESCRIPTIONS.values())
