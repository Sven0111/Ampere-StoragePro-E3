import pytest

from custom_components.ampere_storagepro_e3.bit_definitions import (
    BIT_TEXTS,
    BIT_TEXTS_DE,
)
from custom_components.ampere_storagepro_e3.coordinator import _decode_bits


def test_german_and_english_cover_the_same_bits():
    assert {n: set(m) for n, m in BIT_TEXTS_DE.items()} == {
        n: set(m) for n, m in BIT_TEXTS.items()
    }
    for name, texts in BIT_TEXTS.items():
        for bit, text in texts.items():
            assert (text == "Reserved") == (BIT_TEXTS_DE[name][bit] == "Reserviert")


@pytest.mark.parametrize(
    ("language", "expected"),
    [("de", "Netzausfall"), ("en", "Grid power outage"), ("fr", "Grid power outage")],
)
def test_text_follows_language(language, expected):
    assert _decode_bits(1 << 7, 16, "Alarm 1", language) == expected


@pytest.mark.parametrize("language", ["de", "en"])
def test_state_never_exceeds_home_assistant_limit(language):
    for name in BIT_TEXTS:
        assert len(_decode_bits(0xFFFF, 16, name, language)) <= 255
    assert _decode_bits(0, 16, "Alarm 1", language) == "OK"
