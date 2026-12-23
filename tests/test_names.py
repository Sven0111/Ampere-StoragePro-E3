import pytest

from custom_components.ampere_storagepro_e3.names import NAMES_DE
from custom_components.ampere_storagepro_e3.sensors import SENSOR_DEFINITIONS

from test_descriptions import coordinator, entities


def test_every_visible_sensor_has_a_german_name():
    assert [sd[0] for sd in SENSOR_DEFINITIONS if sd[9] and sd[0] not in NAMES_DE] == []


def test_component_prefix_is_kept():
    # sensor.py entfernt nicht verbundene BMS/Meter anhand dieses Namensanfangs
    for english, german in NAMES_DE.items():
        for prefix in ("BMS1", "BMS2", "Meter1", "Meter2"):
            assert german.startswith(prefix) == english.startswith(prefix), english


@pytest.mark.parametrize("language", ["de", "en"])
def test_names_are_unique_per_platform(language):
    hidden = {sd[1] for sd in SENSOR_DEFINITIONS if not sd[9]}
    names = [
        (type(e).__module__, e.name)
        for e in entities(coordinator(language))
        if e._description_address not in hidden
    ]
    assert len(names) == len(set(names))


def test_language_changes_name_but_not_ids():
    german = list(entities(coordinator("de")))
    english = list(entities(coordinator("en")))
    assert [e.unique_id for e in german] == [e.unique_id for e in english]
    for de, en in zip(german, english):
        assert de.name == NAMES_DE.get(en.name, en.name)
        if de.entity_id:
            assert de.entity_id.split(".")[1].startswith("ampere_storagepro_e3_")
            assert de.entity_id.isascii()
