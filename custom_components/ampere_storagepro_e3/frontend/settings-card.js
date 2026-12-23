// Seite „Mehr“
import { ART_CSS, block, picture } from "./pictures.js";
import { TEXTS, escapeHtml } from "./texts.js";
import { MODE_ICONS } from "./views.js";

const SETTINGS_STYLE = `
  ${ART_CSS}
  ha-card { display: block; padding: 16px; }
  h2 { margin: 0 0 12px; font-size: 24px; }
  h3 { display: flex; align-items: center; gap: 10px; margin: 22px 0 10px; font-size: 18px; }
  .lead { display: flex; align-items: center; gap: 12px; min-width: 0; }
  .badge { flex: none; display: flex; align-items: center; justify-content: center; width: 38px;
           height: 38px; border-radius: 50%; --mdc-icon-size: 22px; }
  .prices .badge { color: #b07ce8; background: rgba(176, 124, 232, .16); }
  .charge .badge { color: #f4900c; background: rgba(244, 144, 12, .16); }
  .settings .badge { color: #6c8cf5; background: rgba(108, 140, 245, .16); }
  .state .badge { color: #3fae7a; background: rgba(63, 174, 122, .16); }
  .state .badge.bad { color: #e5534b; background: rgba(229, 83, 75, .18); }
  .modes button { display: flex; flex-direction: column; align-items: center; gap: 4px; }
  .modes ha-icon { --mdc-icon-size: 26px; }
  .modes button.active ha-icon { color: #f4900c; }
  button, input { font: inherit; color: inherit; }
  button { border: 0; background: none; cursor: pointer; }
  .row { display: flex; align-items: center; justify-content: space-between; gap: 12px; width: 100%;
         box-sizing: border-box; margin-bottom: 8px; padding: 12px; text-align: left;
         border: 1px solid var(--divider-color); border-radius: 12px; }
  .row b { text-align: right; }
  .name { cursor: pointer; }
  .column { flex-direction: column; align-items: stretch; }
  .head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
  .help { padding: 4px 8px; font-size: 24px; color: var(--secondary-text-color); }
  .info h4 { margin: 12px 0 2px; font-size: 15px; }
  .info p { margin: 0; font-size: 14px; line-height: 1.45; }
  .info .small { margin-top: 12px; font-size: 12px; color: var(--secondary-text-color); }
  .field { display: flex; align-items: center; gap: 6px; white-space: nowrap; }
  input { width: 84px; padding: 8px; text-align: right; border: 0; border-radius: 10px;
          background: var(--divider-color); }
  .seg { display: grid; grid-template-columns: 1fr 1fr; gap: 4px; padding: 4px; border-radius: 22px;
         background: var(--divider-color); }
  .seg button { padding: 10px 4px; border-radius: 18px; font-weight: 600; }
  .seg button.active { background: var(--card-background-color, #fff); }
  .switch { position: relative; flex: none; width: 52px; height: 30px; border-radius: 15px;
            background: var(--divider-color); }
  .switch::after { content: ""; position: absolute; top: 3px; left: 3px; width: 24px; height: 24px;
                   border-radius: 50%; background: #fff; transition: left .2s; }
  .switch.on { background: var(--warning-color, #f4900c); }
  .switch.on::after { left: 25px; }
  .hint { margin: 16px 0 0; text-align: center; font-size: 13px; color: var(--secondary-text-color); }
`;


// Netzladen, Einstellungen und Zustand im selben Stil wie die anderen Seiten
class AmpereSettingsCard extends HTMLElement {
  setConfig(config) {
    if (!config.groups) throw new Error("groups fehlt");
    this._config = config;
    this._shown = undefined;
  }

  getCardSize() {
    return 14;
  }

  set hass(hass) {
    this._hass = hass;
    const shown = JSON.stringify(
      this._config.groups.flatMap((g) => g.items.map((i) => hass.states[i.entity]?.state))
    ) + hass.language;
    // Während einer Eingabe nicht neu zeichnen, sonst geht sie verloren
    const typing = this.shadowRoot?.activeElement?.tagName === "INPUT";
    if (shown !== this._shown && !typing) {
      this._shown = shown;
      this._render();
    }
  }

  _row({ entity, name, icon, alarm }, t) {
    const state = this._hass.states[entity];
    const domain = entity.split(".")[0];
    // Alarme: grüner Haken, solange nichts anliegt
    const quiet = alarm && state?.state === "OK";
    const bad = alarm && state && !["OK", "unknown", "unavailable"].includes(state.state);
    const symbol = quiet ? "mdi:check-circle-outline" : icon ?? "mdi:circle-small";
    const label = `<span class="lead"><span class="badge ${bad ? "bad" : ""}"><ha-icon icon="${symbol}"></ha-icon></span>` +
      `<span class="name" data-more="${entity}">${escapeHtml(name)}</span></span>`;
    const gone = !state || state.state === "unavailable";
    if (!gone && domain === "switch") {
      return `<div class="row">${label}<button class="switch ${state.state === "on" ? "on" : ""}"
        role="switch" aria-checked="${state.state === "on"}" aria-label="${escapeHtml(name)}"
        data-switch="${entity}"></button></div>`;
    }
    if (!gone && domain === "number") {
      const a = state.attributes;
      const value = Number.parseFloat(state.state);
      return `<div class="row">${label}<span class="field">
        <input type="number" inputmode="decimal" data-number="${entity}" aria-label="${escapeHtml(name)}"
          min="${a.min}" max="${a.max}" step="${a.step}" value="${Number.isNaN(value) ? "" : value}">
        ${escapeHtml(a.unit_of_measurement ?? "")}</span></div>`;
    }
    if (!gone && domain === "select") {
      // Angezeigt wird der deutsche Name, geschrieben der unveränderte Wert
      const info = this._info ? `<div class="info">
        ${state.attributes.options.filter((o) => t.modeTexts[o]).map((o) => `
          <h4>${escapeHtml(t.modes[o] ?? o)}</h4><p>${t.modeTexts[o]}</p>`).join("")}
        <p class="small">${t.modeNote}</p></div>` : "";
      return `<div class="row column"><div class="head">${label}<button class="help" data-info
        aria-expanded="${Boolean(this._info)}" aria-label="${t.modeInfo}">ⓘ</button></div><div class="seg modes">${state.attributes.options.map((o) =>
        `<button data-select="${entity}" data-option="${escapeHtml(o)}"
          class="${o === state.state ? "active" : ""}">
          <ha-icon icon="${MODE_ICONS[o] ?? "mdi:circle-small"}"></ha-icon>
          ${escapeHtml(t.modes[o] ?? o)}</button>`).join("")}</div>${info}</div>`;
    }
    const text = !state ? "–" : this._hass.formatEntityState
      ? this._hass.formatEntityState(state)
      : `${state.state} ${state.attributes.unit_of_measurement ?? ""}`;
    return `<div class="row">${label}<b>${escapeHtml(text)}</b></div>`;
  }

  _render() {
    const t = String(this._hass.language).startsWith("de") ? TEXTS.de : TEXTS.en;
    if (!this.shadowRoot) this.attachShadow({ mode: "open" });
    this.shadowRoot.innerHTML = `
      <style>${SETTINGS_STYLE}</style>
      <ha-card>
        <h2>${t.more}</h2>
        ${this._config.groups.map((group) => `
          <section class="${group.tone}">
            <h3><span class="art">${picture(group.art, 60)}</span>${group.title}</h3>
            ${group.items.map((item) => this._row(item, t)).join("")}
          </section>`).join("")}
        <p class="hint">${t.note_}</p>
      </ha-card>`;

    const each = (selector, type, action) => {
      for (const el of this.shadowRoot.querySelectorAll(selector)) {
        el.addEventListener(type, () => action(el));
      }
    };
    each("[data-more]", "click", (el) => this.dispatchEvent(new CustomEvent("hass-more-info", {
      detail: { entityId: el.dataset.more }, bubbles: true, composed: true,
    })));
    each("[data-info]", "click", () => {
      this._info = !this._info;
      this._render();
    });
    each("[data-switch]", "click", (el) => {
      const entity_id = el.dataset.switch;
      const on = this._hass.states[entity_id]?.state !== "on";
      // Laden aus dem Netz kostet Geld: nicht durch versehentliches Tippen
      if (on && !window.confirm(t.confirm)) return;
      this._call("switch", on ? "turn_on" : "turn_off", { entity_id });
    });
    each("[data-select]", "click", (el) => {
      const { select: entity_id, option } = el.dataset;
      if (option === this._hass.states[entity_id]?.state) return;
      if (!window.confirm(`${t.confirmMode} „${t.modes[option] ?? option}“?`)) return;
      this._call("select", "select_option", { entity_id, option });
    });
    each("[data-number]", "change", (el) => {
      const value = Number.parseFloat(el.value);
      el.blur();
      // Ungültige Eingaben nicht an den Speicher schicken
      if (Number.isNaN(value) || !el.checkValidity()) {
        this._render();
        return;
      }
      this._call("number", "set_value", { entity_id: el.dataset.number, value });
    });
  }

  // Home Assistant meldet Fehler selbst; danach wieder den echten Wert zeigen
  async _call(domain, service, data) {
    try {
      await this._hass.callService(domain, service, data);
    } catch (err) {
      this._render();
    }
  }
}

customElements.define("ampere-settings-card", AmpereSettingsCard);
