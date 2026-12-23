import re

from custom_components.ampere_storagepro_e3 import dashboard

from test_descriptions import coordinator, entities


def test_every_dashboard_key_belongs_to_an_entity():
    # Sonst fehlt die Kachel ohne Fehlermeldung
    script = (dashboard.FRONTEND / "views.js").read_text(encoding="utf-8")
    block = script[script.index("const CARD_KEYS") : script.index("// Die drei Seiten")]
    # unique_id-Endungen enthalten "_" oder sind Sensornamen; Ueberschriften nicht
    keys = {
        key
        for key in re.findall(r'"([A-Za-z0-9_]+)"', block)
        # Abschnittsnamen und Zeichnungen sind keine Entitaeten
        if key not in ("charge", "settings", "state", "grid", "battery", "house", "prices")
    }
    ids = [entity.unique_id for entity in entities(coordinator())]

    assert len(keys) > 20
    for key in keys:
        assert sum(uid == f"x_{key}" for uid in ids) == 1, key
