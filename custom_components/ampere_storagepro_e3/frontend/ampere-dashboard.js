// Dashboard-Vorlage: Einstiegspunkt, den Home Assistant lädt
// Die Entitäten werden über ihre unique_id gefunden, deshalb funktioniert die
// Vorlage unabhängig von Sprache und umbenannten Entitäts-IDs.
// Die übrigen Dateien in diesem Ordner sind Module, die von hier geladen werden.
import { TEXTS } from "./texts.js";
import { DOMAIN, buildViews } from "./views.js";

import "./statistics-card.js";
import "./settings-card.js";
import "./nav-card.js";
import "./storage-card.js";

class AmpereDashboardStrategy extends HTMLElement {
  static async generate(config, hass) {
    const texts = String(hass.language).startsWith("de") ? TEXTS.de : TEXTS.en;
    const registry = await hass.callWS({ type: "config/entity_registry/list" });

    // Ein Reiter je eingerichtetem Gerät
    const devices = new Map();
    for (const entry of registry) {
      if (entry.platform !== DOMAIN || entry.disabled_by) continue;
      if (!devices.has(entry.config_entry_id)) devices.set(entry.config_entry_id, []);
      devices.get(entry.config_entry_id).push(entry);
    }

    const views = [...devices.values()].flatMap((entries, index) => {
      const pages = buildViews(entries, texts, config, index ? `-${index + 1}` : "");
      pages[0].title = devices.size > 1 ? `${texts.title} ${index + 1}` : texts.title;
      pages[1].title = texts.statistics;
      pages[2].title = texts.more;
      return pages;
    });

    if (!views.length) {
      return { views: [{ title: texts.title, cards: [{ type: "markdown", content: texts.none }] }] };
    }
    return { views };
  }
}

customElements.define(
  "ll-strategy-dashboard-ampere-storagepro",
  AmpereDashboardStrategy
);

window.customStrategies = window.customStrategies || [];
window.customStrategies.push({
  type: "ampere-storagepro",
  strategyType: "dashboard",
  name: "Ampere StoragePro E3",
  description: "Speicher, Netzladen und Einstellungen auf einer Seite",
});
