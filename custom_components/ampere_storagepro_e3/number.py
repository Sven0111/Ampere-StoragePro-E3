"""Number-Plattform der Ampere StoragePro E3 (Helligkeit, Ladestand- und Stromgrenzen)."""
from __future__ import annotations

from typing import Any

from homeassistant.components.number import (
    NumberDeviceClass,
    NumberEntity,
    NumberMode,
    RestoreNumber,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE, UnitOfElectricCurrent, UnitOfPower
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import AmpereStorageProE3Coordinator, ampere_device_info
from .descriptions import DescribedEntity
from .grid_charge import MAX_POWER, MIN_POWER
from .names import apply_name

_BRIGHTNESS_REGISTER = 49221
_MIN_SOC_REGISTER = 46609
_MAX_SOC_REGISTER = 46610
_MIN_SOC_ON_GRID_REGISTER = 46611

# (Register, Name, unique_id-Endung, kleinster Wert)
# Das Protokoll nennt 10-100 %, das Geraet liefert bei den Untergrenzen aber
# auch 0 und 5 %. Ob es einen Wert annimmt, entscheidet das Geraet.
_SOC_LIMITS = (
    (_MIN_SOC_REGISTER, "Min SoC", "min_soc", 0),
    (_MAX_SOC_REGISTER, "Max SoC", "max_soc", 10),
    (_MIN_SOC_ON_GRID_REGISTER, "Min SoC On Grid", "min_soc_on_grid", 0),
)


# (Register, Name, unique_id-Endung); Register in 0,1 A, H3Pro: 0-50 A
_CURRENT_LIMITS = (
    (46607, "Max Charge Current", "max_charge_current"),
    (46608, "Max Discharge Current", "max_discharge_current"),
)


# (Name, unique_id-Endung, (Deutsch, English))
_PRICES = (
    (
        "Electricity Price",
        "electricity_price",
        (
            "Dein Preis je Kilowattstunde aus dem Netz; nur fuer die Kostenanzeige",
            "Your price per kilowatt hour from the grid; only used to show costs",
        ),
    ),
    (
        "Feed-in Tariff",
        "feed_in_tariff",
        (
            "Verguetung je eingespeister Kilowattstunde; nur fuer die Kostenanzeige",
            "Payment per kilowatt hour fed into the grid; only used to show costs",
        ),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Number-Entitäten anlegen."""
    coordinator: AmpereStorageProE3Coordinator = entry.runtime_data
    async_add_entities(
        [
            AmpereBrightnessNumber(coordinator),
            AmpereGridChargePowerNumber(coordinator),
            AmpereGridChargeTargetNumber(coordinator),
            *(AmperePriceNumber(coordinator, *price) for price in _PRICES),
            *(AmpereSocLimitNumber(coordinator, *limit) for limit in _SOC_LIMITS),
            *(
                AmpereCurrentLimitNumber(coordinator, *limit)
                for limit in _CURRENT_LIMITS
            ),
        ]
    )


class AmpereBrightnessNumber(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], NumberEntity
):
    """Display-Helligkeit in Prozent (Holding-Register 49221)."""

    _attr_name = "Brightness"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_min_value = 0
    _attr_native_max_value = 100
    _attr_native_step = 1
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_mode = NumberMode.SLIDER

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator)
        self._key = f"ctrl_{_BRIGHTNESS_REGISTER}"
        self._description_address = _BRIGHTNESS_REGISTER
        self._attr_unique_id = (
            f"{coordinator.uid}_brightness"
        )
        apply_name(self, "number", self._attr_name, coordinator.language)

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data

    @property
    def native_value(self) -> float | None:
        return self.coordinator.data.get(self._key)

    async def async_set_native_value(self, value: float) -> None:
        await self.coordinator.async_write_holding(_BRIGHTNESS_REGISTER, int(value))


class AmpereSocLimitNumber(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], NumberEntity
):
    """Lade-/Entladegrenze der Batterie in Prozent."""

    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_max_value = 100
    _attr_native_step = 1
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_mode = NumberMode.BOX

    def __init__(
        self,
        coordinator: AmpereStorageProE3Coordinator,
        register: int,
        name: str,
        suffix: str,
        minimum: int,
    ) -> None:
        super().__init__(coordinator)
        self._register = register
        self._description_address = register
        self._key = f"ctrl_{register}"
        apply_name(self, "number", name, coordinator.language)
        self._attr_native_min_value = minimum
        self._attr_unique_id = f"{coordinator.uid}_{suffix}"

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data

    @property
    def native_value(self) -> float | None:
        return self.coordinator.data.get(self._key)

    async def async_set_native_value(self, value: float) -> None:
        self._check_order(int(value))
        await self.coordinator.async_write_holding(self._register, int(value))

    def _check_order(self, value: int) -> None:
        """Untergrenzen duerfen nicht ueber der Obergrenze liegen."""
        data = self.coordinator.data
        if self._register == _MAX_SOC_REGISTER:
            lower = max(
                data.get(f"ctrl_{_MIN_SOC_REGISTER}", 0),
                data.get(f"ctrl_{_MIN_SOC_ON_GRID_REGISTER}", 0),
            )
            if value < lower:
                raise ServiceValidationError(
                    f"Max SoC darf nicht unter der Untergrenze von {lower} % liegen"
                )
            return
        upper = data.get(f"ctrl_{_MAX_SOC_REGISTER}", 100)
        if value > upper:
            raise ServiceValidationError(
                f"Die Untergrenze darf nicht ueber Max SoC ({upper} %) liegen"
            )


class AmpereCurrentLimitNumber(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], NumberEntity
):
    """Maximaler Lade- bzw. Entladestrom der Batterie."""

    _attr_entity_category = EntityCategory.CONFIG
    _attr_device_class = NumberDeviceClass.CURRENT
    _attr_native_min_value = 0
    _attr_native_max_value = 50
    _attr_native_step = 0.1
    _attr_native_unit_of_measurement = UnitOfElectricCurrent.AMPERE
    _attr_mode = NumberMode.BOX

    def __init__(
        self,
        coordinator: AmpereStorageProE3Coordinator,
        register: int,
        name: str,
        suffix: str,
    ) -> None:
        super().__init__(coordinator)
        self._register = register
        self._description_address = register
        self._key = f"ctrl_{register}"
        apply_name(self, "number", name, coordinator.language)
        self._attr_unique_id = f"{coordinator.uid}_{suffix}"

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data

    @property
    def native_value(self) -> float | None:
        value = self.coordinator.data.get(self._key)
        return None if value is None else value / 10

    async def async_set_native_value(self, value: float) -> None:
        await self.coordinator.async_write_holding(self._register, round(value * 10))


class _LocalSetting(
    DescribedEntity, CoordinatorEntity[AmpereStorageProE3Coordinator], RestoreNumber
):
    """Einstellung, die nur in Home Assistant lebt und nie ins Geraet geschrieben wird."""

    _attr_entity_category = EntityCategory.CONFIG
    _attr_mode = NumberMode.BOX

    def __init__(
        self, coordinator: AmpereStorageProE3Coordinator, suffix: str
    ) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.uid}_{suffix}"
        apply_name(self, "number", self._attr_name, coordinator.language)

    @property
    def device_info(self) -> dict[str, Any]:
        return ampere_device_info(self.coordinator)

    @property
    def available(self) -> bool:
        return True

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        last = await self.async_get_last_number_data()
        if last and last.native_value is not None:
            await self.async_set_native_value(last.native_value)


class AmpereGridChargePowerNumber(_LocalSetting):
    """Ladeleistung beim Netzladen."""

    _attr_name = "Grid Charge Power"
    _attr_device_class = NumberDeviceClass.POWER
    _attr_native_unit_of_measurement = UnitOfPower.WATT
    _attr_native_min_value = MIN_POWER
    _attr_native_max_value = MAX_POWER
    _attr_native_step = 100
    _description = (
        "Leistung, mit der beim Netzladen geladen wird",
        "Power used while charging from the grid",
    )

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, "grid_charge_power")

    @property
    def native_value(self) -> float:
        return self.coordinator.grid_charge.power

    async def async_set_native_value(self, value: float) -> None:
        await self.coordinator.grid_charge.async_apply_power(int(value))
        self.async_write_ha_state()


class AmpereGridChargeTargetNumber(_LocalSetting):
    """Ladestand, bei dem das Netzladen endet."""

    _attr_name = "Grid Charge Target SoC"
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_native_min_value = 10
    _attr_native_max_value = 100
    _attr_native_step = 1
    _description = (
        "Ladestand, bei dem das Netzladen von selbst endet",
        "State of charge at which grid charging stops",
    )

    def __init__(self, coordinator: AmpereStorageProE3Coordinator) -> None:
        super().__init__(coordinator, "grid_charge_target_soc")

    @property
    def native_value(self) -> float:
        return self.coordinator.grid_charge.target_soc

    async def async_set_native_value(self, value: float) -> None:
        self.coordinator.grid_charge.target_soc = int(value)
        self.async_write_ha_state()


class AmperePriceNumber(_LocalSetting):
    """Strompreis bzw. Einspeiseverguetung in Cent; 0 = nicht eingetragen."""

    _attr_native_unit_of_measurement = "ct/kWh"
    _attr_native_min_value = 0
    _attr_native_max_value = 200
    _attr_native_step = 0.01

    def __init__(
        self,
        coordinator: AmpereStorageProE3Coordinator,
        name: str,
        suffix: str,
        description: tuple[str, str],
    ) -> None:
        self._attr_name = name
        self._description = description
        self._attr_native_value = 0.0
        super().__init__(coordinator, suffix)

    async def async_set_native_value(self, value: float) -> None:
        self._attr_native_value = float(value)
        self.async_write_ha_state()
