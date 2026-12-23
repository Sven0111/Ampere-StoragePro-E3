// Hausansicht: Bild mit Live-Werten
import { FLOWING } from "./scene.js";
import { escapeHtml } from "./texts.js";

// Mitgelieferte Bilder; einzelne lassen sich in der Dashboard-Konfiguration ersetzen
const file = (name) => new URL(`./images/${name}.webp`, import.meta.url).href;
const DEFAULT_IMAGES = {
  house: file("haus"),
  wallbox: file("haus-wallbox"),
  sun: file("sonne"),
  rays: file("strahlen"),
  moon: file("mond"),
};

export function withDefaults(own = {}) {
  const set = Object.fromEntries(Object.entries(own).filter(([, value]) => value));
  // Eigenes Haus ohne eigenes Wallbox-Bild: nicht plötzlich das mitgelieferte zeigen
  if (set.house && !set.wallbox) set.wallbox = set.house;
  return { ...DEFAULT_IMAGES, ...set };
}

// Bogen im Bild, von Aufgang (links) bis Untergang (rechts)
const ARC = [[115, 310], [150, 276], [200, 237], [270, 200], [350, 176], [430, 168],
  [500, 174], [576, 194], [650, 229], [700, 264], [745, 308]];
const SUN_HOME = [576, 192]; // Sonne im Strahlenbild
const ROOF = [470, 515];

function onArc(t) {
  const x = ARC[0][0] + t * (ARC[ARC.length - 1][0] - ARC[0][0]);
  const i = Math.max(1, ARC.findIndex((point) => point[0] >= x));
  const [x0, y0] = ARC[i - 1];
  const [x1, y1] = ARC[i];
  return [x, y0 + ((x - x0) / (x1 - x0)) * (y1 - y0)];
}

// Dreht und streckt die Strahlen so, dass sie von der Sonne aufs Dach fallen
function rayTransform([x, y]) {
  const angle = (fx, fy) => Math.atan2(ROOF[1] - fy, ROOF[0] - fx);
  const length = (fx, fy) => Math.hypot(ROOF[0] - fx, ROOF[1] - fy);
  const turn = ((angle(x, y) - angle(...SUN_HOME)) * 180) / Math.PI;
  const scale = length(x, y) / length(...SUN_HOME);
  return `translate(${x} ${y}) rotate(${turn.toFixed(1)}) scale(${scale.toFixed(3)}) translate(${-SUN_HOME[0]} ${-SUN_HOME[1]})`;
}

// Je mehr Leistung, desto schneller: 0,2 kW etwa 3 s je Punktabstand, 8 kW etwa 0,35 s
function dotSeconds(kw) {
  return Math.min(3.5, Math.max(0.35, 2.2 / (0.5 + Math.abs(kw ?? 0)))).toFixed(2);
}

// Himmel hinter dem freigestellten Haus, dazu Sonne oder Mond auf dem Bogen
function skyLayer(d, images) {
  const night = d.sky?.night ?? false;
  const stars = [[70, 90], [180, 60], [300, 110], [520, 70], [640, 130], [760, 80], [820, 220], [60, 260], [400, 40]]
    .map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2.2" fill="#fff" fill-opacity=".8"/>`).join("");
  return `<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="${night ? "#081030" : "#5f9bd5"}"/>
      <stop offset="1" stop-color="${night ? "#2a3d66" : "#e4f0f9"}"/></linearGradient></defs>
    <rect width="864" height="1152" fill="url(#sky)"/>${night ? stars : ""}
    <image href="${escapeHtml(images.house)}" width="864" height="1152" class="${night ? "dim" : ""}"/>`;
}

function skyBody(d, images) {
  if (!d.sky) return "";
  const [x, y] = onArc(d.sky.t);
  if (d.sky.night) {
    return `<image href="${escapeHtml(images.moon)}" x="${x - 52}" y="${y - 52}" width="104" height="104"/>`;
  }
  const rays = d.pv > FLOWING
    ? `<image href="${escapeHtml(images.rays)}" width="864" height="1152" transform="${rayTransform([x, y])}"/>` : "";
  // Lichtpunkte von der Sonne aufs Dach, beginnend knapp unterhalb der Sonne
  let dots = "";
  if (d.pv > FLOWING) {
    const length = Math.hypot(ROOF[0] - x, ROOF[1] - y);
    const start = [x + ((ROOF[0] - x) * 34) / length, y + ((ROOF[1] - y) * 34) / length];
    dots = `<g class="wire on"><path d="M${start[0].toFixed(1)} ${start[1].toFixed(1)}L${ROOF[0]} ${ROOF[1]}" class="dots" style="animation-duration:${dotSeconds(d.pv)}s"/></g>`;
  }
  return rays + dots +
    `<image href="${escapeHtml(images.sun)}" x="${x - 90}" y="${y - 90}" width="180" height="180"/>`;
}

// Alle Koordinaten passen zu einem Bild im Format 864 x 1152 mit Haus in der Mitte,
// Speicher links, Wallbox vorn und Strommast rechts
export function photo(d, w, format, clock, own) {
  const images = withDefaults(own);
  const kw = (value) => `${format(value === null ? null : Math.abs(value))} kW`;
  const night = d.sky?.night ?? false;
  const car = d.wallbox !== undefined;
  // Mit eingetragener Wallbox das Bild mit Auto, falls vorhanden
  const house = car ? images.wallbox : images.house;
  const chip = (name, x, y, width, height, title, text) => `
    <g class="tap" data-more="${name}" role="button" tabindex="0">
      <rect class="chip" x="${x - width / 2}" y="${y}" width="${width}" height="${height}" rx="14"/>
      <text class="head" x="${x}" y="${y + 33}">${escapeHtml(title)}</text>
      <text class="sub" x="${x}" y="${y + height - 13}">${escapeHtml(text)}</text></g>`;
  const time = (x, value) => `
    <rect class="chip" x="${x - 42}" y="318" width="84" height="36" rx="10"/>
    <text class="sub" x="${x}" y="343">${clock(value)}</text>`;
  // Die Leitung ist immer zu sehen, Lichtpunkte laufen nur, wo gerade Strom fließt
  const flow = (path, value, back) => {
    const on = Math.abs(value ?? 0) > FLOWING;
    const speed = dotSeconds(value);
    const ends = `<path d="${path}" class="ends"/>`;
    return `<g class="wire ${on ? "on" : ""}"><path d="${path}" class="halo"/><path d="${path}" class="core"/>${ends}
      ${on ? `<path d="${path}" class="dots ${back ? "back" : ""}" style="animation-duration:${speed}s"/>` : ""}</g>`;
  };
  const storeText = d.battery < -FLOWING ? `${w.charging} ${kw(d.battery)}`
    : d.battery > FLOWING ? `${w.discharging} ${kw(d.battery)}` : w.rests;
  const gridText = d.grid > FLOWING ? w.toGrid : d.grid < -FLOWING ? w.fromGrid : w.net;

  return `<svg class="photo" viewBox="0 0 864 1152" role="img">
    ${skyLayer(d, { ...images, house })}
    ${skyBody(d, images)}
    ${d.alarm ? '<rect width="864" height="1152" fill="#c0291f" fill-opacity=".18"/>' : ""}
    ${flow("M354 716V740Q353 746 348 748L297 768Q272 779 262 779Q254 778 228 763", d.battery, d.battery > 0)}
    ${car ? flow("M212 767L313 823Q328 833 315 842L248 872Q231 882 242 892L312 936", d.wallbox, false) +
      flow("M345 912C346 950 347 974 368 975C392 974 389 955 387 920C387 900 393 898 403 892", d.wallbox, false) : ""}
    ${flow("M550 724L640 756Q654 762 668 756L733 714", d.grid, d.grid < 0)}
    ${d.sky ? time(108, d.sky.from) + time(757, d.sky.to) : ""}
    ${chip("pv", 431, 354, 124, 76, kw(d.pv), w.roof)}
    <g class="tap" data-more="soc" role="button" tabindex="0">
      <rect class="chip" x="50" y="788" width="200" height="104" rx="14"/>
      <text class="sub" x="150" y="816">${escapeHtml(w.storage)}</text>
      <text class="head" x="150" y="851">${format(d.soc, 0)} %</text>
      <text class="sub" x="150" y="880">${escapeHtml(storeText)}</text></g>
    ${car ? chip("wallbox", 433, 772, 190, 72, kw(d.wallbox), w.wallboxText) : ""}
    ${chip("load", 556, 620, 132, 72, kw(d.load), w.inHouse)}
    ${chip("grid", 738, 747, 140, 72, kw(d.grid), gridText)}
  </svg>`;
}
