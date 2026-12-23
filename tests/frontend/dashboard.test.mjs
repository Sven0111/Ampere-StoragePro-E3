// Tests der Dashboard-Module: node --test tests/frontend/dashboard.test.mjs
import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { test } from "node:test";

const FRONTEND = new URL("../../custom_components/ampere_storagepro_e3/frontend/", import.meta.url);

// Gerade so viel Browser, dass die Karten sich zeichnen lassen
const cards = {};
const element = () => ({
  addEventListener() {}, setAttribute() {}, showPicker() {}, focus() {}, blur() {}, dataset: {},
});
globalThis.HTMLElement = class {
  attachShadow() {
    this.shadowRoot = { innerHTML: "", querySelectorAll: () => [], querySelector: element };
  }
  addEventListener() {}
  dispatchEvent() {}
};
globalThis.customElements = { define: (name, type) => { cards[name] = type; } };
globalThis.window = { customStrategies: [] };

const load = (file) => import(new URL(file, FRONTEND));
await load("ampere-dashboard.js");
const { TEXTS } = await load("texts.js");
const { buildViews } = await load("views.js");
const { sceneSentence } = await load("scene.js");
const { photo, withDefaults } = await load("photo.js");
const stats = await load("statistics-card.js");

const state = (value, unit = "") => ({
  state: String(value),
  attributes: { unit_of_measurement: unit, min: 0, max: 100, step: 1, options: [] },
  last_updated: "2026-01-02T12:00:00",
});
const format = (value) => (value === null ? "–" : String(value));
const words = { ...TEXTS.de.scene, wallboxText: "Wallbox" };
const scene = (extra = {}) => ({
  pv: 0, grid: 0, battery: 0, load: 0, soc: 50, sky: null, alarm: false, ...extra,
});

test("alle Karten und die Vorlage werden registriert", () => {
  assert.deepEqual(Object.keys(cards).sort(), [
    "ampere-nav-card", "ampere-settings-card", "ampere-statistics-card",
    "ampere-storage-card", "ll-strategy-dashboard-ampere-storagepro",
  ]);
  assert.equal(window.customStrategies[0].type, "ampere-storagepro");
});

test("jedes benutzte Modul-Element ist importiert", () => {
  // Ein fehlender Import faellt sonst erst beim Zeichnen im Browser auf
  const files = readdirSync(FRONTEND).filter((name) => name.endsWith(".js"));
  const source = Object.fromEntries(files.map((name) => [name,
    readFileSync(new URL(name, FRONTEND), "utf8").replace(/^\s*\/\/.*$/gm, "")]));
  const exported = files.flatMap((name) =>
    [...source[name].matchAll(/^export (?:const|function|class) (\w+)/gm)].map((m) => [m[1], name]));
  for (const [symbol, home] of exported) {
    const used = new RegExp(`(\\$\\{|\\.\\.\\.|[\\s(\\[,!])${symbol}(?=[(.\\[}\`,);?])`);
    for (const name of files) {
      if (name === home || !used.test(source[name])) continue;
      assert.match(source[name], new RegExp(`import \\{[^}]*\\b${symbol}\\b[^}]*\\}`),
        `${name} benutzt ${symbol} ohne Import`);
    }
  }
});

test("Zeiträume und Blättern", () => {
  const now = new Date(2026, 2, 18); // Mittwoch
  const week = stats.periodRange("week", 0, now);
  assert.equal(stats.isoDate(week.start), "2026-03-16");
  assert.equal(stats.isoDate(week.end), "2026-03-23");
  assert.equal(stats.offsetFor("day", new Date(2026, 2, 16), now), -2);
  assert.equal(stats.offsetFor("month", new Date(2025, 11, 31), now), -3);
  assert.equal(stats.offsetFor("day", new Date(2026, 2, 20), now), 0, "nie in die Zukunft");
});

test("Statistikwerte: Verbrauch und Vorzeichen", () => {
  const rows = (key, value) => [{ start: "2026-01-02T12:00:00", [key]: value }];
  const [energy] = stats.energyPoints(
    { m: rows("change", 8), i: rows("change", 3), e: rows("change", 1) },
    { made: "m", imported: "i", exported: "e" });
  assert.equal(energy.used, 10);
  const [power] = stats.powerPoints(
    { p: rows("mean", 2), g: rows("mean", -1), b: rows("mean", -0.5) },
    { pv: "p", grid: "g", battery: "b" });
  assert.equal(power.imported, 1);
  assert.equal(power.stored, 0.5, "negative Batterieleistung ist Laden");
  assert.equal(power.used, 2.5);
});

const ENTRIES = ["BMS1_SoC", "Total_PV_input_Power", "Power_Generation_Today", "work_mode",
  "electricity_price", "Alarm_1"].map((key) => ({ unique_id: `x_${key}`, entity_id: `sensor.${key}` }));

test("drei Seiten; Wallbox und Bilder nur, wenn eingetragen", () => {
  const plain = buildViews(ENTRIES, TEXTS.de, {}, "");
  assert.equal(plain.length, 3);
  const overview = plain[0].sections[0].cards[0];
  assert.equal(overview.entities.soc, "sensor.BMS1_SoC");
  assert.equal("wallbox" in overview.entities, false);
  const own = buildViews(ENTRIES, TEXTS.de,
    { wallbox_entity: "sensor.box", background_image: "/local/a.webp" }, "-2");
  assert.equal(own[0].sections[0].cards[0].entities.wallbox, "sensor.box");
  assert.equal(own[0].sections[0].cards[0].images.house, "/local/a.webp");
  assert.equal(own[1].path.endsWith("-2"), true);
});

test("Satz über der Szene folgt dem Stromfluss", () => {
  assert.notEqual(sceneSentence(scene({ pv: 2, load: 1 }), words),
    sceneSentence(scene({ grid: -1, load: 1 }), words));
});

test("Bilder werden mitgeliefert und lassen sich ersetzen", () => {
  const images = withDefaults({ house: undefined });
  for (const url of Object.values(images)) assert.ok(existsSync(new URL(url)), url);
  assert.equal(withDefaults({ house: "/local/a.webp" }).wallbox, "/local/a.webp");
  const html = photo(scene({ wallbox: 1 }), words, format, String, {});
  assert.match(html, /images\/haus-wallbox\.webp/);
  assert.match(html, /data-more="wallbox"/);
  assert.doesNotMatch(photo(scene(), words, format, String, {}), /data-more="wallbox"/);
});

test("Fotoansicht: Lichtpunkte nur bei Stromfluss, schneller bei mehr Leistung", () => {
  const images = { house: "h.webp", wallbox: "w.webp" };
  const draw = (extra) => photo(scene(extra), words, format, String, images);
  assert.doesNotMatch(draw(), /class="dots/);
  const seconds = (kw) => Number(draw({ load: kw, grid: kw }).match(/animation-duration:([\d.]+)s/)[1]);
  assert.ok(seconds(5) < seconds(0.5));
  assert.match(draw({ wallbox: 0 }), /href="w\.webp"/);
  assert.match(draw(), /href="h\.webp"/);
});

function render(name, config, states, language = "de") {
  const card = new cards[name]();
  card.setConfig(config);
  card.hass = { language, states, callWS: async () => ({}), callService: async () => {} };
  return card.shadowRoot.innerHTML;
}

test("Übersicht zeichnet Werte und warnt bei Alarm", () => {
  const entities = { soc: "a.soc", pv: "a.pv", alarm1: "a.alarm", charge: "switch.c" };
  const states = { "a.soc": state(62, "%"), "a.pv": state(1500, "W"),
    "a.alarm": state("Netzausfall"), "switch.c": state("off") };
  const html = render("ampere-storage-card", { entities }, states);
  assert.match(html, /notice bad/);
  assert.match(html, /1,5 kW/);
  assert.doesNotMatch(html, /undefined|NaN/);
});

test("Statistikseite zeigt Kosten oder den Hinweis", () => {
  const energy = Object.fromEntries(
    ["made", "imported", "exported", "drawn", "stored"].map((n) => [n, `a.${n}`]));
  const states = Object.fromEntries(Object.values(energy).map((id) => [id, state(4, "kWh")]));
  states["a.made"] = state(8, "kWh"); // 4 kWh davon selbst verbraucht oder eingespeist
  const config = { energy, power: {}, prices: { price: "n.price", feedIn: "n.feed" } };
  assert.match(render("ampere-statistics-card", config, states), /class="note">Trage unter/);
  states["n.price"] = state(30);
  states["n.feed"] = state(8);
  const html = render("ampere-statistics-card", config, states);
  assert.match(html, /1,20\s€/, "4 kWh zu 30 ct");
  // ohne eigenen Strom (2,40) - gespart (1,20) = bezahlt (1,20); - Einspeisung (0,32)
  const amounts = [...html.match(/class="costs">[\s\S]*?<p/)[0].matchAll(/(\d+,\d\d)\s€/g)]
    .map((m) => m[1]);
  assert.deepEqual(amounts, ["2,40", "1,20", "1,20", "0,32", "0,88"]);
  assert.doesNotMatch(html, /undefined|NaN/);
});

test("Betriebsarten werden auf Wunsch erklärt", () => {
  const groups = [{ title: "Einstellungen", art: "battery", tone: "settings",
    items: [{ entity: "select.m", name: "Betriebsart" }] }];
  const mode = state("Self Use");
  mode.attributes.options = ["Self Use", "Back-up"];
  const card = new cards["ampere-settings-card"]();
  card.setConfig({ groups });
  card.hass = { language: "de", states: { "select.m": mode } };
  assert.doesNotMatch(card.shadowRoot.innerHTML, /class="info"/);
  card._info = true;
  card._render();
  assert.match(card.shadowRoot.innerHTML, /<h4>Notstromreserve<\/h4>/);
  assert.doesNotMatch(card.shadowRoot.innerHTML, /<h4>Spitzenkappung/, "nur vorhandene Arten");
});

test("Seite Mehr und Menü", () => {
  const groups = [{ title: "Preise", art: "grid", tone: "prices",
    items: [{ entity: "number.p", name: "<Preis>" }] }];
  const html = render("ampere-settings-card", { groups }, { "number.p": state(30, "ct/kWh") });
  assert.match(html, /data-number="number\.p"/);
  assert.match(html, /&lt;Preis&gt;/, "Namen werden entschärft");
  const nav = new cards["ampere-nav-card"]();
  nav.setConfig({ active: "a", items: [{ path: "a", icon: "mdi:home", label: "Übersicht" }] });
  assert.match(nav.shadowRoot.innerHTML, /class="active"/);
});
