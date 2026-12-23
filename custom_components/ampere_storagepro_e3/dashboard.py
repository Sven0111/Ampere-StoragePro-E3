"""Stellt die Dashboard-Vorlage im Frontend von Home Assistant bereit."""
from __future__ import annotations

import logging
from pathlib import Path

from homeassistant.core import HomeAssistant
from homeassistant.loader import async_get_integration

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

FRONTEND = Path(__file__).parent / "frontend"
SCRIPT = FRONTEND / "ampere-dashboard.js"
_LOADED = f"{DOMAIN}_dashboard"


async def async_register_dashboard(hass: HomeAssistant) -> None:
    """Skripte einmal ausliefern und im Frontend laden.

    Ein Fehler hier darf die Integration nicht am Start hindern.
    """
    if hass.data.get(_LOADED):
        return
    try:
        from homeassistant.components.frontend import add_extra_js_url
        from homeassistant.components.http import StaticPathConfig

        integration = await async_get_integration(hass, DOMAIN)
        # Versionsnummer im Pfad, damit der Browser nach einem Update auch die
        # nachgeladenen Module neu holt
        url = f"/{DOMAIN}/{integration.version}"
        await hass.http.async_register_static_paths(
            [StaticPathConfig(url, str(FRONTEND), False)]
        )
        add_extra_js_url(hass, f"{url}/{SCRIPT.name}")
    except Exception:  # noqa: BLE001
        _LOGGER.warning("Dashboard-Vorlage nicht verfuegbar", exc_info=True)
        return
    hass.data[_LOADED] = True
