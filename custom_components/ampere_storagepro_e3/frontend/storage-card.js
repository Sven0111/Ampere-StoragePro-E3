// Übersichtskarte
import { sceneSentence, skyPosition } from "./scene.js";
import { photo } from "./photo.js";
import { ART_CSS, block, tileArt } from "./pictures.js";
import { TEXTS, escapeHtml } from "./texts.js";

const STYLE = `
  ha-card { padding: 16px; }
  .sentence { margin: 0 0 4px; font-size: 18px; font-weight: 600; line-height: 1.35; }
  ${ART_CSS}
  .photo { display: block; width: 100%; max-width: 560px; margin: 0 auto; border-radius: 14px; }
  .photo text { text-anchor: middle; fill: #fff; }
  .photo .dim { filter: brightness(.5) saturate(.7); }
  .photo .chip { fill: #3c423c; stroke: rgba(255,255,255,.5); stroke-width: 1.5; }
  .photo .head { font-size: 30px; font-weight: 700; }
  .photo .sub { font-size: 21px; }
  .photo .tap { cursor: pointer; }
  .photo .wire path { fill: none; stroke-linecap: round; stroke-linejoin: round; }
  .photo .wire { opacity: .6; }
  .photo .wire.on { opacity: 1; }
  .photo .wire .halo { stroke: #ffc94d; stroke-width: 9; stroke-opacity: .28; filter: blur(3px); }
  .photo .wire .core { stroke: #ffe7a8; stroke-width: 3; }
  .photo .wire .ends { stroke: #fff3cf; stroke-width: 9; stroke-dasharray: 0 100000; marker-start: none; }
  .photo .wire .dots { stroke: #fff8e0; stroke-width: 10; stroke-dasharray: 0.1 62;
                       animation: dots 1.4s linear infinite; filter: drop-shadow(0 0 5px #ffc94d); }
  .photo .wire .dots.back { animation-direction: reverse; }
  @keyframes dots { to { stroke-dashoffset: -62.1; } }
  @media (prefers-reduced-motion: reduce) { .photo .dots { animation: none !important; } }
  h3 { margin: 24px 0 8px; font-size: 18px; }
  .bar { height: 14px; border-radius: 7px; background: var(--divider-color); overflow: hidden; }
  .bar i { display: block; height: 100%; background: var(--warning-color, #f4900c); }
  .legend { display: flex; justify-content: space-between; margin: 6px 0 12px; }
  .tiles { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .tile { display: flex; align-items: center; gap: 12px; padding: 10px 12px; cursor: pointer;
          border: 1px solid var(--divider-color); border-radius: 12px; background: none;
          color: inherit; font: inherit; text-align: left; }
  .tile b { display: block; font-size: 18px; }
  .modes { display: grid; grid-template-columns: 1fr 1fr; gap: 4px; padding: 4px;
           border-radius: 28px; background: var(--divider-color); }
  .modes button { border: 0; border-radius: 24px; padding: 12px; font: inherit; font-weight: 600;
                  cursor: pointer; background: none; color: inherit; }
  .modes button.active { background: var(--card-background-color, #fff); }
  .hint { margin: 8px 0 0; text-align: center; font-size: 13px; }
  .notice { display: flex; align-items: center; gap: 10px; width: 100%; box-sizing: border-box;
            margin-bottom: 12px; padding: 10px 12px; border-radius: 12px; border: 0; cursor: pointer;
            font: inherit; text-align: left; color: #fff; background: #b8641a; }
  .notice.bad { background: #b3372c; }
  .stamp { margin: 0 0 12px; font-size: 13px; color: var(--secondary-text-color); }
  .eta { margin: 12px 0 0; text-align: center; color: var(--secondary-text-color); }
`;

// Übersicht im Stil der Hersteller-App: Energiefluss, Tageswerte, Lademodus
class AmpereStorageCard extends HTMLElement {
  setConfig(config) {
    if (!config.entities) throw new Error("entities fehlt");
    this._config = config;
    this._shown = undefined;
  }

  getCardSize() {
    return 10;
  }

  set hass(hass) {
    this._hass = hass;
    // Nur neu zeichnen, wenn sich ein angezeigter Wert geändert hat
    const shown = JSON.stringify(
      Object.values(this._config.entities).map((id) => hass.states[id]?.state)
    ) + hass.language + hass.states["sun.sun"]?.state + Math.floor(Date.now() / 300000);
    if (shown !== this._shown) {
      this._shown = shown;
      this._render();
    }
  }

  _number(name) {
    const state = this._hass.states[this._config.entities[name]];
    const value = state ? Number.parseFloat(state.state) : NaN;
    if (Number.isNaN(value)) return null;
    return { value, unit: state.attributes.unit_of_measurement };
  }

  // Leistung in kW, egal ob der Sensor W oder kW liefert
  _power(name) {
    const n = this._number(name);
    if (!n) return null;
    return n.unit === "W" ? n.value / 1000 : n.value;
  }

  _format(value, digits = 1) {
    if (value === null) return "–";
    return value.toLocaleString(this._hass.language, { maximumFractionDigits: digits });
  }

  _render() {
    const t = String(this._hass.language).startsWith("de") ? TEXTS.de : TEXTS.en;
    const has = (name) => Boolean(this._config.entities[name]);
    const pv = this._power("pv");
    const grid = this._power("grid"); // positiv = Einspeisung
    const battery = this._power("battery"); // negativ = Laden
    const load = this._power("load");
    const wallbox = this._power("wallbox");
    const soc = this._number("soc");

    const scene = {
      pv, grid, battery, load,
      soc: soc ? soc.value : null,
      // undefined: keine Wallbox eingetragen
      wallbox: has("wallbox") ? wallbox : undefined,
      sky: skyPosition(this._hass.states["sun.sun"], Date.now()),
      alarm: ["alarm1", "alarm2", "alarm3"].some((name) => {
        const value = this._hass.states[this._config.entities[name]]?.state;
        return value && !["OK", "unknown", "unavailable"].includes(value);
      }),
    };
    const words = { ...t.scene, wallboxText: t.wallbox };
    const clock = (time) => new Date(time).toLocaleTimeString(this._hass.language, { hour: "2-digit", minute: "2-digit" });

    // Wie in der Hersteller-App: Verbrauch = Erzeugung + Netzbezug - Einspeisung
    const made = this._number("made")?.value ?? null;
    const imported = this._number("imported")?.value ?? null;
    const exported = this._number("exported")?.value ?? null;
    const used = made === null || imported === null || exported === null
      ? null
      : Math.max(0, made + imported - exported);
    const self = used > 0
      ? Math.round(Math.min(1, Math.max(0, (used - imported) / used)) * 100)
      : null;
    const day = (name, value = this._number(name)?.value ?? null) => `
      <button class="tile" data-more="${name}">
        ${tileArt(name)}
        <span><b>${this._format(value)}</b>${t[name]}</span>
      </button>`;

    const charging = this._hass.states[this._config.entities.charge]?.state === "on";
    const target = this._number("chargeTarget")?.value ?? null;
    const power = this._number("chargePower")?.value ?? null;

    if (!this.shadowRoot) this.attachShadow({ mode: "open" });
    this.shadowRoot.innerHTML = `
      <style>${STYLE}</style>
      <ha-card>
        ${this._notices(t)}
        ${this._updated() ? `<p class="stamp">${t.updated}: ${this._updated()}</p>` : ""}
        <p class="sentence">${escapeHtml(sceneSentence(scene, words))}</p>
        ${photo(scene, words, (value, digits) => this._format(value, digits), clock, this._config.images)}
        ${this._remaining(t) ? `<p class="eta">${this._remaining(t)}</p>` : ""}

        <h3>${t.today}</h3>
        <div class="bar"><i style="width:${self ?? 0}%"></i></div>
        <div class="legend">
          <span>${t.self} ${this._format(self, 0)} %</span>
          <span>${t.grid} ${this._format(self === null ? null : 100 - self, 0)} %</span>
        </div>
        <div class="tiles">
          ${day("made")}${day("used", used)}
          ${day("exported")}${day("imported")}
          ${day("stored")}${day("drawn")}
        </div>
        <p class="hint">${t.note}</p>

        ${has("charge") ? `
        <h3>${t.device}</h3>
        <div class="modes">
          <button data-mode="off" class="${charging ? "" : "active"}">${t.solar}</button>
          <button data-mode="on" class="${charging ? "active" : ""}">${t.charge}</button>
        </div>
        <p class="hint">${t.until} ${this._format(target, 0)} % ${t.with} ${this._format(power, 0)} W</p>` : ""}
      </ha-card>`;

    for (const el of this.shadowRoot.querySelectorAll("[data-more]")) {
      el.addEventListener("click", () => this._moreInfo(el.dataset.more));
    }
    for (const el of this.shadowRoot.querySelectorAll("[data-mode]")) {
      el.addEventListener("click", () => this._setCharging(el.dataset.mode === "on", t));
    }
  }

  // Nur sichtbar, wenn es etwas zu sagen gibt
  _notices(t) {
    const state = (name) => this._hass.states[this._config.entities[name]]?.state;
    const notice = (cls, name, text) =>
      `<button class="notice ${cls}" data-more="${name}">⚠ ${escapeHtml(text)}</button>`;
    if (state("soc") === "unavailable") return notice("bad", "soc", t.offline);
    let html = "";
    for (const name of ["alarm1", "alarm2", "alarm3"]) {
      const value = state(name);
      if (value && !["OK", "unknown", "unavailable"].includes(value)) {
        html += notice("bad", name, `${t.alarm}: ${value}`);
      }
    }
    if (state("charge") === "on") {
      html += notice("", "charge", `${t.charging} ${this._format(this._number("chargeTarget")?.value ?? null, 0)} %`);
    }
    return html;
  }

  // Grobe Schätzung aus Ladestand, Kapazität und momentaner Leistung
  _remaining(t) {
    const soc = this._number("soc")?.value;
    const battery = this._power("battery"); // negativ = Laden
    const capacity = this._number("capacity");
    if (soc === undefined || battery === null || !capacity || Math.abs(battery) < 0.1) return "";
    const kwh = capacity.unit === "Wh" ? capacity.value / 1000 : capacity.value;
    let target;
    if (battery < 0) {
      target = this._number("maxSoc")?.value ?? 100;
      if (this._hass.states[this._config.entities.charge]?.state === "on") {
        target = Math.min(target, this._number("chargeTarget")?.value ?? 100);
      }
    } else {
      target = this._number("minSoc")?.value ?? 0;
    }
    const percent = battery < 0 ? target - soc : soc - target;
    if (percent <= 0 || kwh <= 0) return "";
    const minutes = Math.round(((percent / 100) * kwh / Math.abs(battery)) * 60);
    if (minutes > 48 * 60) return "";
    const time = minutes < 60
      ? `${minutes} min`
      : `${Math.floor(minutes / 60)} h ${String(minutes % 60).padStart(2, "0")} min`;
    return (battery < 0 ? t.fullIn : t.emptyIn)
      .replace("{soc}", this._format(target, 0))
      .replace("{time}", time);
  }

  // Zeitpunkt des neuesten angezeigten Werts
  _updated() {
    const times = Object.values(this._config.entities)
      .map((id) => Date.parse(this._hass.states[id]?.last_updated))
      .filter((time) => !Number.isNaN(time));
    if (!times.length) return "";
    const date = new Date(Math.max(...times));
    const lang = this._hass.language;
    return `${date.toLocaleDateString(lang, { day: "2-digit", month: "2-digit", year: "numeric" })} - ` +
      date.toLocaleTimeString(lang);
  }

  _moreInfo(name) {
    const entityId = this._config.entities[name];
    if (!entityId) return;
    this.dispatchEvent(new CustomEvent("hass-more-info", {
      detail: { entityId }, bubbles: true, composed: true,
    }));
  }

  _setCharging(on, t) {
    const entity_id = this._config.entities.charge;
    const active = this._hass.states[entity_id]?.state === "on";
    // Laden aus dem Netz kostet Geld: nicht durch versehentliches Tippen
    if (on === active || (on && !window.confirm(t.confirm))) return;
    this._hass.callService("switch", on ? "turn_on" : "turn_off", { entity_id });
  }
}

customElements.define("ampere-storage-card", AmpereStorageCard);
