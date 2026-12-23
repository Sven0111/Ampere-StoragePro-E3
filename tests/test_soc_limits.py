import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from homeassistant.exceptions import ServiceValidationError

from custom_components.ampere_storagepro_e3 import number
from custom_components.ampere_storagepro_e3.coordinator import _CONTROL_REGISTERS

# Werte wie am Geraet gelesen
DATA = {"ctrl_46609": 0, "ctrl_46610": 100, "ctrl_46611": 5}


def limit(register, data=DATA):
    coordinator = SimpleNamespace(
        uid="x", language="de",
        data=dict(data),
        last_update_success=True,
        async_write_holding=AsyncMock(),
    )
    definition = next(d for d in number._SOC_LIMITS if d[0] == register)
    return number.AmpereSocLimitNumber(coordinator, *definition), coordinator


@pytest.mark.parametrize("register", [46609, 46610, 46611])
def test_limit_is_read_and_written_to_its_register(register):
    assert register in _CONTROL_REGISTERS
    entity, coordinator = limit(register)
    assert entity.native_value == DATA[f"ctrl_{register}"]

    asyncio.run(entity.async_set_native_value(50.0))
    coordinator.async_write_holding.assert_awaited_once_with(register, 50)


@pytest.mark.parametrize(
    ("register", "value", "data"),
    [
        (46609, 90, {**DATA, "ctrl_46610": 80}),
        (46611, 90, {**DATA, "ctrl_46610": 80}),
        (46610, 20, {**DATA, "ctrl_46611": 30}),
    ],
)
def test_lower_limit_above_upper_limit_is_rejected(register, value, data):
    entity, coordinator = limit(register, data)
    with pytest.raises(ServiceValidationError):
        asyncio.run(entity.async_set_native_value(value))
    coordinator.async_write_holding.assert_not_awaited()


def test_unavailable_when_register_was_not_read():
    entity, _ = limit(46609, {})
    assert not entity.available
