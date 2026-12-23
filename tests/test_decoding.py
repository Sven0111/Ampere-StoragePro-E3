import pytest

from custom_components.ampere_storagepro_e3.coordinator import (
    _MAX_REGS_PER_BATCH,
    _decode_definition,
    _decode_number,
    _decode_string,
    create_batches,
)
from custom_components.ampere_storagepro_e3.sensors import SENSOR_DEFINITIONS


def definition(name, addr=0, count=1, scale=1, dtype="uint16"):
    return (name, addr, count, scale, "", dtype, None, None, True, True)


def test_numbers_signed_unsigned_and_scaled():
    assert _decode_number([0xFFFF], "uint16", 1) == 65535
    assert _decode_number([0xFFFF], "int16", 0.1) == -0.1
    assert _decode_number([0xFFFF, 0xFFFE], "int32", 1) == -2
    assert _decode_number([1, 0], "uint32", 0.001) == 65.54


def test_string_is_stripped():
    assert _decode_string([0x4142, 0x4300]) == "ABC"
    assert _decode_string([]) is None


def test_status_3_is_read_as_32_bit_high_word_first():
    sd = definition("Status 3", count=2, dtype="bit32")
    assert _decode_definition(sd, [0, 1]) == "Off-grid"
    assert _decode_definition(sd, [1, 0]) == "Not off-grid"


def test_bits_without_texts():
    sd = definition("Unknown flags", dtype="bit16")
    assert _decode_definition(sd, [0]) == "OK"
    assert _decode_definition(sd, [0b101]) == "Bit0, Bit2"


def test_batches_split_on_gap_and_size():
    batches = create_batches(
        [definition("c", 20), definition("a", 0), definition("b", 1)]
    )
    assert [(start, end) for start, end, _ in batches] == [(0, 1), (20, 20)]

    long = [definition(str(i), i) for i in range(_MAX_REGS_PER_BATCH + 1)]
    assert len(create_batches(long)) == 2


def test_real_definitions_are_all_batched_within_limit():
    batches = create_batches(SENSOR_DEFINITIONS)
    assert sum(len(defs) for _, _, defs in batches) == len(SENSOR_DEFINITIONS)
    assert all(end - start + 1 <= _MAX_REGS_PER_BATCH for start, end, _ in batches)


@pytest.mark.parametrize(
    ("name", "raw", "expected"),
    [
        # Rohwerte vom Geraet; Faktoren laut Modbus-Protokoll V1.05.03.00
        ("Grid Frequency", 5000, 50.0),
        ("EPS Frequency", 4999, 49.99),
        ("INV Frequency R", 5000, 50.0),
        ("Internal Temperature", 343, 34.3),
        ("BMS1 Design Energy", 1658, 16580),
        ("BMS1 Remain Energy", 1612, 16120),
    ],
)
def test_scaling_of_device_values(name, raw, expected):
    sd = next(sd for sd in SENSOR_DEFINITIONS if sd[0] == name)
    assert _decode_definition(sd, [raw]) == expected


def test_only_state_of_charge_is_a_battery_level():
    # Home Assistant zeigt device_class battery oben auf der Geraeteseite an
    from homeassistant.components.sensor import SensorDeviceClass

    from custom_components.ampere_storagepro_e3.sensors import SENSOR_DEFINITIONS

    assert [
        sd[0] for sd in SENSOR_DEFINITIONS if sd[7] == SensorDeviceClass.BATTERY
    ] == ["BMS1 SoC", "BMS2 SoC"]
