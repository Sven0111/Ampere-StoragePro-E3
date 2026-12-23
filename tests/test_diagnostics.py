import asyncio
from types import SimpleNamespace

from custom_components.ampere_storagepro_e3.diagnostics import (
    async_get_config_entry_diagnostics,
)


def test_serial_numbers_and_host_are_hidden():
    coordinator = SimpleNamespace(
        device_info_data={"model": "H3", "serial": "SECRET", "manufacturer": "x"},
        connected_flags={"bms1": 1},
        last_update_success=True,
        data={"SN": "SECRET", "BMS1 Slave 1 SN": "SECRET", "BMS1 SoC": 50},
        last_raw={30000: [7] * 48},
    )
    entry = SimpleNamespace(
        data={"host": "SECRET", "serial_number": "SECRET", "port": 502},
        options={"update_interval": 30},
        runtime_data=coordinator,
    )

    result = asyncio.run(async_get_config_entry_diagnostics(None, entry))

    assert "SECRET" not in str(result)
    assert result["data"]["BMS1 SoC"] == 50
    registers = result["raw_registers"]["30000"]
    assert registers[:16] == [7] * 16  # Modellname
    assert registers[16:32] == [0] * 16  # Seriennummer
    assert registers[32:] == [7] * 16
