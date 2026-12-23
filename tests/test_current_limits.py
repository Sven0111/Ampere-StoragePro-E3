import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from custom_components.ampere_storagepro_e3 import number
from custom_components.ampere_storagepro_e3.coordinator import _CONTROL_REGISTERS


def limit(register, data):
    coordinator = SimpleNamespace(
        uid="x", language="de",
        data=data,
        last_update_success=True,
        async_write_holding=AsyncMock(),
    )
    definition = next(d for d in number._CURRENT_LIMITS if d[0] == register)
    return number.AmpereCurrentLimitNumber(coordinator, *definition), coordinator


@pytest.mark.parametrize("register", [46607, 46608])
def test_current_is_scaled_by_ten_in_both_directions(register):
    assert register in _CONTROL_REGISTERS
    entity, coordinator = limit(register, {f"ctrl_{register}": 500})
    assert entity.native_value == 50.0
    assert entity.native_max_value == 50

    # 32.3 * 10 ergibt 322.999..., es muss gerundet werden
    asyncio.run(entity.async_set_native_value(32.3))
    coordinator.async_write_holding.assert_awaited_once_with(register, 323)


def test_unavailable_when_register_was_not_read():
    entity, _ = limit(46607, {})
    assert not entity.available
