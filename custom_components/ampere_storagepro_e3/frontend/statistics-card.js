// Statistikseite
import { ART_CSS, block, stroke, tileArt } from "./pictures.js";
import { TEXTS } from "./texts.js";
import { ENERGY_KEYS } from "./views.js";

// Reihenfolge, Farbe und Symbol wie in der Hersteller-App
const SERIES = [
  ["made", "#5cb98f"],
  ["used", "#f4900c"],
  ["imported", "#f2c928"],
  ["exported", "#6c8cf5"],
  ["drawn", "#8a8f98"],
  ["stored", "#7a55b0"],
];

const STATISTICS_STYLE = `
  ${ART_CSS}
  ha-card { padding: 16px; }
  h2 { margin: 0 0 12px; font-size: 24px; }
  h3 { margin: 20px 0 8px; font-size: 18px; color: var(--secondary-text-color); }
  button { font: inherit; color: inherit; border: 0; background: none; cursor: pointer; }
  button:disabled { opacity: .3; cursor: default; }
  .seg { display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 4px; padding: 4px;
         border-radius: 28px; background: var(--divider-color); }
  .seg button { padding: 10px 4px; border-radius: 24px; font-weight: 600; }
  .seg button.active { background: var(--card-background-color, #fff); }
  .date { display: flex; align-items: center; justify-content: space-between; margin-top: 12px; }
  .date button { font-size: 28px; padding: 0 16px; }
  .when { position: relative; display: flex; align-items: center; gap: 4px; }
  .date .calendar { padding: 4px 8px; font-size: 16px; }
  .when input { position: absolute; right: 0; bottom: 0; width: 1px; height: 1px; opacity: 0;
                pointer-events: none; color-scheme: light dark; }
  svg { width: 100%; height: auto; display: block; }
  svg text { fill: var(--secondary-text-color); font-size: 11px; }
  .gridline { stroke: var(--divider-color); stroke-width: 1; }
  .curve { fill: none; stroke-width: 2; stroke-linejoin: round; }
  .switch { display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 10px; }
  .mode { flex: 1; max-width: 280px; }
  .switch > button { font-size: 22px; padding: 4px; color: var(--secondary-text-color); }
  /* Info-Fenster bleibt innerhalb der Kachel, direkt beim ⓘ */
  ha-card { display: block; position: relative; touch-action: pan-y; }
  .usage { position: relative; }
  .shade { position: absolute; inset: 0; z-index: 1; border-radius: inherit;
           background: rgba(0, 0, 0, .6); }
  .info { position: absolute; left: 0; right: 0; bottom: 0; z-index: 2; box-sizing: border-box;
          padding: 16px; border: 1px solid var(--divider-color); border-radius: 16px; line-height: 1.5;
          background: var(--card-background-color, #fff); }
  .info h2 { font-size: 20px; margin: 0; }
  .info h4 { margin: 14px 0 4px; font-size: 16px; }
  .info p { margin: 0; }
  .info .close { width: 100%; margin-top: 16px; padding: 12px; border-radius: 12px; font-weight: 600;
                 background: var(--warning-color, #f4900c); color: #fff; }
  .tiles { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 16px; }
  .tile { display: flex; align-items: center; gap: 10px; padding: 10px 12px; text-align: left;
          border: 1px solid var(--divider-color); border-radius: 12px; }
  .tile.off { opacity: .4; }
  .tile b { display: block; font-size: 17px; white-space: nowrap; }
  .tile b i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; }
  .summary { margin: 14px 0 0; line-height: 1.6; color: var(--secondary-text-color); }
  .note { text-align: center; color: var(--secondary-text-color); padding: 48px 0; }
  .chart { touch-action: pan-y; cursor: crosshair; }
  .marker { stroke: var(--secondary-text-color); stroke-width: 1; stroke-dasharray: 3 3; }
  .readout { min-height: 20px; margin: 6px 0 0; display: flex; flex-wrap: wrap; gap: 4px 12px;
             justify-content: center; font-size: 13px; color: var(--secondary-text-color); }
  .readout i { display: inline-block; width: 9px; height: 9px; border-radius: 2px; margin-right: 4px; }
  .readout strong { width: 100%; text-align: center; }
  .costs div { display: flex; justify-content: space-between; gap: 12px; padding: 10px 14px;
               border: 1px solid var(--divider-color); border-radius: 12px; margin-bottom: 8px; }
  .costs .sum { border-style: dashed; }
  .costs .net { font-size: 1.1em; border-width: 2px; }
  .small { color: var(--secondary-text-color); font-size: 12px; margin: 0; }
`;

// Anfang und Ende eines Zeitraums; offset 0 ist der laufende, -1 der davor
export function periodRange(period, offset, now) {
  const start = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  if (period === "week") start.setDate(start.getDate() - ((start.getDay() + 6) % 7));
  if (period === "month") start.setDate(1);
  if (period === "year") start.setMonth(0, 1);
  const shift = (date, steps) => {
    const result = new Date(date);
    if (period === "day") result.setDate(result.getDate() + steps);
    if (period === "week") result.setDate(result.getDate() + 7 * steps);
    if (period === "month") result.setMonth(result.getMonth() + steps);
    if (period === "year") result.setFullYear(result.getFullYear() + steps);
    return result;
  };
  const from = shift(start, offset);
  return { start: from, end: shift(from, 1) };
}

export const isoDate = (d) =>
  `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;

// Wie viele Zeiträume liegt das gewählte Datum zurück? (0 = laufender)
export function offsetFor(period, picked, now) {
  const day = (d) => Math.round(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000);
  const monday = (d) => day(d) - ((d.getDay() + 6) % 7);
  const months = (d) => d.getFullYear() * 12 + d.getMonth();
  const offset = {
    day: () => day(picked) - day(now),
    week: () => Math.round((monday(picked) - monday(now)) / 7),
    month: () => months(picked) - months(now),
    year: () => picked.getFullYear() - now.getFullYear(),
  }[period]();
  return Math.min(0, offset);
}

const total = (values) => values.reduce((sum, value) => sum + value, 0);

// Verbrauch wie in der Übersicht: Erzeugung + Netzbezug - Einspeisung
export function energyPoints(stats, ids) {
  const points = new Map();
  for (const [name, id] of Object.entries(ids)) {
    for (const row of stats[id] ?? []) {
      const time = new Date(row.start).getTime();
      if (!points.has(time)) {
        points.set(time, { time, made: 0, imported: 0, exported: 0, drawn: 0, stored: 0 });
      }
      points.get(time)[name] = Math.max(0, row.change ?? 0);
    }
  }
  return [...points.values()]
    .sort((a, b) => a.time - b.time)
    .map((p) => ({ ...p, used: Math.max(0, p.made + p.imported - p.exported) }));
}

// Netz: positiv = Einspeisung. Batterie: negativ = Laden
export function powerPoints(stats, ids) {
  const points = new Map();
  for (const [name, id] of Object.entries(ids)) {
    for (const row of stats[id] ?? []) {
      const time = new Date(row.start).getTime();
      if (!points.has(time)) points.set(time, { time, pv: 0, grid: 0, battery: 0 });
      points.get(time)[name] = row.mean ?? 0;
    }
  }
  return [...points.values()]
    .sort((a, b) => a.time - b.time)
    .map(({ time, pv, grid, battery }) => ({
      time,
      made: Math.max(0, pv),
      used: Math.max(0, pv + battery - grid),
      imported: Math.max(0, -grid),
      exported: Math.max(0, grid),
      drawn: Math.max(0, battery),
      stored: Math.max(0, -battery),
    }));
}

class AmpereStatisticsCard extends HTMLElement {
  setConfig(config) {
    if (!config.energy || !config.power) throw new Error("energy und power fehlen");
    this._config = config;
    this._period = "day";
    this._mode = "power";
    this._offset = 0;
    this._hidden = new Set(["drawn", "stored"]);
    this._points = null;
    this._request = 0;
    if (!this._swipeBound) {
      this._swipeBound = true;
      this._bindSwipe();
    }
  }

  // Kurzes, waagerechtes Wischen blättert; langsames Ziehen liest Werte ab
  _bindSwipe() {
    let start = null;
    this.addEventListener("pointerdown", (event) => {
      start = event.pointerType === "mouse"
        ? null
        : { x: event.clientX, y: event.clientY, time: event.timeStamp };
    });
    this.addEventListener("pointercancel", () => { start = null; });
    this.addEventListener("pointerup", (event) => {
      if (!start || this._info) return;
      const dx = event.clientX - start.x;
      const dy = event.clientY - start.y;
      const quick = event.timeStamp - start.time < 400;
      start = null;
      if (quick && Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) {
        this._step(dx > 0 ? -1 : 1);
      }
    });
  }

  _step(steps) {
    const offset = Math.min(0, this._offset + steps);
    if (offset !== this._offset) this._change({ _offset: offset });
  }

  getCardSize() {
    return 12;
  }

  set hass(hass) {
    const first = !this._hass;
    this._hass = hass;
    // Laufender Zeitraum: alle 5 Minuten neu lesen, so oft zeichnet HA auf
    const stale = this._offset === 0 && Date.now() - this._loadedAt > 300000;
    if (first || stale) {
      this._load();
      this._loadTotals();
      return;
    }
    const shown = this._liveValues();
    // Ein offener Kalender darf nicht durch Neuzeichnen verschwinden
    const picking = this.shadowRoot?.activeElement?.tagName === "INPUT";
    if (shown !== this._shown && !picking) this._render();
  }

  _liveValues() {
    return [...Object.values(this._config.energy), ...Object.values(this._config.prices ?? {})]
      .map((id) => this._hass.states[id]?.state).join();
  }

  _showsPower() {
    return this._mode === "power";
  }

  async _load() {
    const request = ++this._request;
    const power = this._showsPower();
    const ids = power ? this._config.power : this._config.energy;
    const range = periodRange(this._period, this._offset, new Date());
    this._loadedAt = Date.now();
    this._failed = false;
    this._render();
    const bucket = power
      ? { day: "5minute", week: "hour", month: "hour", year: "day" }[this._period]
      : { day: "hour", week: "day", month: "day", year: "month" }[this._period];
    const read = (period) => this._hass.callWS({
      type: "recorder/statistics_during_period",
      start_time: range.start.toISOString(),
      end_time: range.end.toISOString(),
      statistic_ids: Object.values(ids),
      period,
      types: [power ? "mean" : "change"],
      units: { power: "kW", energy: "kWh" },
    });
    try {
      let stats = await read(bucket);
      // 5-Minuten-Werte löscht Home Assistant nach einigen Tagen
      if (bucket === "5minute" && !Object.values(stats).some((rows) => rows.length)) {
        stats = await read("hour");
      }
      if (request !== this._request) return;
      this._points = power ? powerPoints(stats, ids) : energyPoints(stats, ids);
      this._range = range;
    } catch (err) {
      if (request !== this._request) return;
      this._failed = true;
      this._points = [];
    }
    this._render();
  }

  _change(values) {
    this._selected = undefined;
    Object.assign(this, values);
    this._points = null;
    this._totals = null;
    this._load();
    this._loadTotals();
  }

  async _loadTotals() {
    const range = periodRange(this._period, this._offset, new Date());
    const key = `${this._period}${this._offset}`;
    this._totalsKey = key;
    const stats = await this._hass.callWS({
      type: "recorder/statistics_during_period",
      start_time: range.start.toISOString(),
      end_time: range.end.toISOString(),
      statistic_ids: Object.values(this._config.energy),
      period: { day: "hour", week: "day", month: "day", year: "month" }[this._period],
      types: ["change"],
      units: { energy: "kWh" },
    }).catch(() => null);
    if (!stats || key !== this._totalsKey) return;
    const points = energyPoints(stats, this._config.energy);
    this._totals = points.length
      ? Object.fromEntries(SERIES.map(([name]) => [name, total(points.map((p) => p[name]))]))
      : null;
    this._render();
  }

  // Heute zählen die aktuellen Zähler, die Aufzeichnung hinkt etwas nach
  _shownTotals() {
    if (this._period !== "day" || this._offset !== 0) return this._totals;
    const live = {};
    for (const name of Object.keys(ENERGY_KEYS)) {
      const value = Number.parseFloat(this._hass.states[this._config.energy[name]]?.state);
      live[name] = Number.isNaN(value) ? 0 : value;
    }
    live.used = Math.max(0, live.made + live.imported - live.exported);
    return live;
  }

  _format(value) {
    if (value === null || value === undefined) return "–";
    return value.toLocaleString(this._hass.language, { maximumFractionDigits: 1 });
  }

  // Kosten des angezeigten Zeitraums mit den heute eingetragenen Preisen
  _costs(totals, t) {
    const cents = (name) =>
      Number.parseFloat(this._hass.states[this._config.prices?.[name]]?.state) || 0;
    const price = cents("price");
    const feedIn = cents("feedIn");
    if (!price && !feedIn) return `<p class="note">${t.priceHint}</p>`;
    const euro = (value) => totals
      ? value.toLocaleString(this._hass.language, { style: "currency", currency: "EUR" })
      : "–";
    const paid = (totals?.imported ?? 0) * price / 100;
    const earned = (totals?.exported ?? 0) * feedIn / 100;
    const saved = Math.max(0, (totals?.used ?? 0) - (totals?.imported ?? 0)) * price / 100;
    const row = (label, value, cls = "") =>
      `<div class="${cls}"><span>${label}</span><b>${value}</b></div>`;
    return `<div class="costs">
      ${row(t.without, euro(paid + saved))}
      ${row(t.saved, `− ${euro(saved)}`)}
      ${row(t.paid, `= ${euro(paid)}`, "sum")}
      ${row(t.earned, `− ${euro(earned)}`)}
      ${row(paid >= earned ? t.netCost : t.netGain, euro(Math.abs(paid - earned)), "net")}
    </div><p class="small">${t.costNote}</p>`;
  }

  _dateLabel(t) {
    const { start, end } = periodRange(this._period, this._offset, new Date());
    const date = (d, options) => d.toLocaleDateString(this._hass.language, options);
    const full = { day: "2-digit", month: "2-digit", year: "numeric" };
    if (this._period === "day") {
      return `${this._offset === 0 ? `${t.today_} - ` : ""}${date(start, full)}`;
    }
    if (this._period === "week") {
      const last = new Date(end.getTime() - 1);
      return `${date(start, { day: "2-digit", month: "2-digit" })} - ${date(last, full)}`;
    }
    if (this._period === "month") return date(start, { month: "long", year: "numeric" });
    return String(start.getFullYear());
  }

  _axisText(time) {
    const d = new Date(time);
    return {
      day: `${d.getHours()}:00`,
      week: d.toLocaleDateString(this._hass.language, { weekday: "short" }),
      month: `${d.getDate()}.`,
      year: d.toLocaleDateString(this._hass.language, { month: "narrow" }),
    }[this._period];
  }

  _chart(t) {
    if (this._failed) return `<p class="note">${t.failed}</p>`;
    if (this._points === null) return `<p class="note">${t.loading}</p>`;
    if (!this._points.length) return `<p class="note">${t.empty}</p>`;

    const visible = SERIES.filter(([name]) => !this._hidden.has(name));
    const peak = Math.max(0.1, ...this._points.flatMap((p) => visible.map(([name]) => p[name])));
    // runde Schrittweite, höchstens fünf Hilfslinien
    const power10 = 10 ** Math.floor(Math.log10(peak / 4));
    const step = [1, 2, 5, 10].map((f) => f * power10).find((s) => peak / s <= 5);
    const top = Math.ceil(peak / step) * step;
    const width = 360, base = 200;
    const left = 40; // Platz für die Beschriftung der Hilfslinien
    const plot = width - left;
    const y = (value) => base - (value / top) * 180;
    const unit = this._showsPower() ? "kW" : "kWh";

    let svg = "";
    for (let v = 0; v <= top + step / 2; v += step) {
      svg += `<line class="gridline" x1="0" x2="${width}" y1="${y(v)}" y2="${y(v)}"/>` +
        `<text x="0" y="${y(v) - 3}">${this._format(Number(v.toFixed(3)))} ${unit}</text>`;
    }
    const label = (x, text) =>
      `<text x="${x}" y="216" text-anchor="middle">${text}</text>`;

    this._marks = [];
    if (this._showsPower()) {
      const { start, end } = this._range;
      // heute bis jetzt, sonst der ganze Tag
      const until = this._offset === 0 && this._period === "day"
        ? Math.max(this._points.at(-1).time, start.getTime() + 3600000)
        : end.getTime();
      const x = (time) => left + ((time - start.getTime()) / (until - start.getTime())) * plot;
      this._marks = this._points.map((p) => ({ x: x(p.time), p }));
      for (const [name, color] of [...visible].reverse()) {
        const points = this._points.map((p) => `${x(p.time).toFixed(1)},${y(p[name]).toFixed(1)}`);
        svg += `<polyline class="curve" stroke="${color}" points="${points.join(" ")}"/>`;
      }
      if (this._period === "day") {
        const hours = (until - start.getTime()) / 3600000;
        const every = hours > 16 ? 4 : hours > 8 ? 2 : 1;
        for (let h = every; h < hours; h += every) {
          svg += label(x(start.getTime() + h * 3600000), `${h}:00`);
        }
      } else {
        const every = { week: 1, month: 5, year: 1 }[this._period];
        const d = new Date(start);
        for (let i = 0; d < end; i++) {
          const from = d.getTime();
          if (this._period === "year") d.setMonth(d.getMonth() + 1);
          else d.setDate(d.getDate() + 1);
          // Beschriftung in der Mitte des Tages bzw. Monats
          if (i % every === 0) svg += label(x((from + d.getTime()) / 2), this._axisText(from));
        }
      }
    } else {
      // Balken: je Zeitschritt ein Feld, auch wenn noch nichts aufgezeichnet ist
      const { start, end } = this._range;
      const slots = [];
      for (const d = new Date(start); d < end; ) {
        slots.push(d.getTime());
        if (this._period === "day") d.setHours(d.getHours() + 1);
        else if (this._period === "year") d.setMonth(d.getMonth() + 1);
        else d.setDate(d.getDate() + 1);
      }
      const slot = plot / slots.length;
      const bar = (slot * 0.8) / Math.max(1, visible.length);
      for (const p of this._points) {
        const index = slots.indexOf(p.time);
        if (index < 0) continue;
        this._marks.push({ x: left + (index + 0.5) * slot, p });
        visible.forEach(([name, color], n) => {
          svg += `<rect fill="${color}" x="${(left + index * slot + slot * 0.1 + n * bar).toFixed(1)}" ` +
            `y="${y(p[name]).toFixed(1)}" width="${bar.toFixed(1)}" ` +
            `height="${(base - y(p[name])).toFixed(1)}"/>`;
        });
      }
      const every = { day: 4, week: 1, month: 5, year: 1 }[this._period];
      slots.forEach((time, index) => {
        if (index % every) return;
        svg += label(left + (index + 0.5) * slot, this._axisText(time));
      });
    }
    return `<svg class="chart" viewBox="0 0 ${width} 222">${svg}
      <line class="marker" y1="14" y2="${base}" visibility="hidden"/></svg>
      <p class="readout">${t.tapHint}</p>`;
  }

  // Senkrechte Linie und Werte zum nächstgelegenen Messpunkt
  _showAt(time, t) {
    const mark = this._marks?.find((m) => m.p.time === time);
    const line = this.shadowRoot.querySelector(".marker");
    if (!mark || !line) return;
    line.setAttribute("x1", mark.x);
    line.setAttribute("x2", mark.x);
    line.setAttribute("visibility", "visible");

    const date = new Date(time);
    const lang = this._hass.language;
    const clock = date.toLocaleTimeString(lang, { hour: "2-digit", minute: "2-digit" });
    let when = {
      day: clock,
      week: date.toLocaleDateString(lang, { weekday: "long", day: "2-digit", month: "2-digit" }),
      month: date.toLocaleDateString(lang, { day: "2-digit", month: "2-digit" }),
      year: date.toLocaleDateString(lang, { month: "long" }),
    }[this._period];
    if (this._showsPower() && this._period !== "day") {
      when = this._period === "year"
        ? date.toLocaleDateString(lang, { day: "2-digit", month: "2-digit" })
        : `${when}, ${clock}`;
    }
    const unit = this._showsPower() ? "kW" : "kWh";
    const digits = this._showsPower() ? 2 : 1;
    this.shadowRoot.querySelector(".readout").innerHTML = `<strong>${when}</strong>` +
      SERIES.filter(([name]) => !this._hidden.has(name)).map(([name, color]) =>
        `<span><i style="background:${color}"></i>${t[name]} ${mark.p[name].toLocaleString(lang, { maximumFractionDigits: digits })} ${unit}</span>`
      ).join("");
  }

  _bindChart(t) {
    const svg = this.shadowRoot.querySelector(".chart");
    if (!svg) return;
    const pick = (event) => {
      if (!this._marks.length) return;
      const box = svg.getBoundingClientRect();
      const x = ((event.clientX - box.left) / box.width) * 360;
      const near = this._marks.reduce((a, b) => (Math.abs(b.x - x) < Math.abs(a.x - x) ? b : a));
      this._selected = near.p.time;
      this._showAt(this._selected, t);
    };
    svg.addEventListener("pointerdown", pick);
    svg.addEventListener("pointermove", pick);
    // Nach dem Neuzeichnen die Auswahl behalten
    if (this._selected !== undefined) this._showAt(this._selected, t);
  }

  _render() {
    const t = String(this._hass.language).startsWith("de") ? TEXTS.de : TEXTS.en;
    this._shown = this._liveValues();
    const totals = this._shownTotals();
    const button = (attr, value, text, active) =>
      `<button data-${attr}="${value}" class="${active ? "active" : ""}">${text}</button>`;
    const names = {
      made: t.made, used: t.used, imported: t.imported,
      exported: t.exported, drawn: t.drawn, stored: t.stored,
    };
    const share = (part, whole) => whole > 0
      ? Math.round(Math.min(1, Math.max(0, part / whole)) * 100)
      : null;
    const autarky = totals ? share(totals.used - totals.imported, totals.used) : null;
    const ownUse = totals ? share(totals.made - totals.exported, totals.made) : null;

    if (!this.shadowRoot) this.attachShadow({ mode: "open" });
    this.shadowRoot.innerHTML = `
      <style>${STATISTICS_STYLE}</style>
      <ha-card>
        <h2>${t.system}</h2>
        <div class="seg">${["day", "week", "month", "year"]
          .map((p) => button("period", p, t[p], p === this._period)).join("")}</div>
        <div class="date">
          <button data-step="-1">‹</button>
          <span class="when">${this._dateLabel(t)}
            <button class="calendar" aria-label="${t.pickDate}"><ha-icon icon="mdi:calendar"></ha-icon></button>
            <input type="date" tabindex="-1" max="${isoDate(new Date())}"
              value="${isoDate(periodRange(this._period, this._offset, new Date()).start)}">
          </span>
          <button data-step="1" ${this._offset === 0 ? "disabled" : ""}>›</button>
        </div>
        <h3>${t.usage}</h3>
        <div class="usage">
        ${this._chart(t)}
        <div class="switch">
          <div class="seg mode">
            ${button("mode", "power", t.powerTab, this._mode === "power")}
            ${button("mode", "energy", t.energyTab, this._mode === "energy")}
          </div>
          <button data-info="open" aria-label="${t.infoTitle}">ⓘ</button>
        </div>
        ${this._info ? `<div class="info" role="dialog" aria-label="${t.infoTitle}">
          <h2>${t.infoTitle}</h2>
          <h4>${t.powerTab}</h4><p>${t.powerText}</p>
          <h4>${t.energyTab}</h4><p>${t.energyText}</p>
          <button class="close" data-info="close">${t.close}</button>
        </div>` : ""}
        </div>
        <div class="tiles">${SERIES.map(([name, color]) => `
          <button class="tile ${this._hidden.has(name) ? "off" : ""}" data-series="${name}">
            ${tileArt(name)}
            <span><b><i style="background:${color}"></i>${this._format(totals?.[name])} kWh</b>${names[name]}</span>
          </button>`).join("")}
        </div>
        <p class="summary">${this._format(autarky)} % ${t.autarky}<br>${this._format(ownUse)} % ${t.ownUse}</p>
        <h3>${t.costs}</h3>
        ${this._costs(totals, t)}
        ${this._info ? `<div class="shade" data-info="close"></div>` : ""}
      </ha-card>`;

    const on = (selector, action) => {
      for (const el of this.shadowRoot.querySelectorAll(selector)) {
        el.addEventListener("click", () => action(el.dataset));
      }
    };
    this._bindChart(t);
    on("[data-period]", (d) => this._change({ _period: d.period, _offset: 0 }));
    on("[data-step]", (d) => this._step(Number(d.step)));
    const input = this.shadowRoot.querySelector('input[type="date"]');
    this.shadowRoot.querySelector(".calendar").addEventListener("click", () => {
      if (input.showPicker) input.showPicker();
      else input.click();
      input.focus();
    });
    input.addEventListener("change", () => {
      input.blur();
      if (!input.value) return;
      const [year, month, day] = input.value.split("-").map(Number);
      const offset = offsetFor(this._period, new Date(year, month - 1, day), new Date());
      this._change({ _offset: offset });
    });
    on("[data-mode]", (d) => this._change({ _mode: d.mode }));
    on("[data-info]", (d) => {
      this._info = d.info === "open";
      this._render();
    });
    on("[data-series]", (d) => {
      if (!this._hidden.delete(d.series)) this._hidden.add(d.series);
      this._render();
    });
  }
}

customElements.define("ampere-statistics-card", AmpereStatisticsCard);
