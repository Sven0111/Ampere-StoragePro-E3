// Eigene Zeichnungen für Kacheln und Abschnitte

// Farben der Zeichnungen, für Übersicht und Statistik
export const ART_CSS = `
  .top { fill: #8b93a1; } .front { fill: #5b6473; } .side { fill: #434b58; }
  .roof { fill: #39414d; } .roofback { fill: #2c323c; }
  .cell { fill: #1f3a5f; stroke: #7ea4d4; stroke-width: .5; }
  .window { fill: #9fc3e8; } .slot { fill: #1f242c; }
  .accent, .level { fill: var(--warning-color, #f4900c); }
  .shadow { fill: rgba(0, 0, 0, .18); }
  .seam, .steel, .brace, .glow, .insulator, .cable { fill: none; stroke-linecap: round; }
  .seam { stroke: #2c323c; stroke-width: 1; }
  .steel { stroke: #8b93a1; stroke-width: 2.2; } .brace { stroke: #6b7280; stroke-width: 1.1; }
  .glow { stroke: var(--warning-color, #f4900c); stroke-width: 1.6; }
  .insulator { stroke: var(--warning-color, #f4900c); stroke-width: 3.6; }
  .cable { stroke: #5b6473; stroke-width: 3; }
  .art { position: relative; flex: none; width: 48px; }
  .art svg { display: block; width: 48px; height: 42px; overflow: visible; }
  .art i { position: absolute; right: -4px; bottom: -2px; width: 16px; height: 16px; border-radius: 50%;
           display: flex; align-items: center; justify-content: center; margin: 0;
           font: normal 700 11px/1 sans-serif; color: #fff; }
`;

// Eigene Zeichnungen in Schrägansicht. x läuft nach rechts vorne, y nach
// links vorne, z nach oben.
const iso = (x, y, z) => `${(48 + (x - y) * 0.87).toFixed(1)},${(52 + (x + y) * 0.5 - z).toFixed(1)}`;
export const face = (cls, ...points) =>
  `<polygon class="${cls}" points="${points.map((p) => iso(...p)).join(" ")}"/>`;
export const block = (x, y, z, w, d, h) =>
  face("top", [x, y, z + h], [x + w, y, z + h], [x + w, y + d, z + h], [x, y + d, z + h]) +
  face("front", [x, y + d, z], [x + w, y + d, z], [x + w, y + d, z + h], [x, y + d, z + h]) +
  face("side", [x + w, y, z], [x + w, y + d, z], [x + w, y + d, z + h], [x + w, y, z + h]);
export const stroke = (cls, ...points) =>
  `<polyline class="${cls}" points="${points.map((p) => iso(...p)).join(" ")}"/>`;
const shadow = `<ellipse class="shadow" cx="48" cy="70" rx="34" ry="11"/>`;

const PICTURES = {
  pv: () => {
    // geneigte Platte auf einem Mast, hinten hoch
    const at = (u, v) => [-22 + 44 * u, -15 + 30 * v, 46 - 24 * v];
    let cells = "";
    for (let col = 0; col < 3; col++) {
      for (let row = 0; row < 2; row++) {
        const u = 0.04 + col * 0.32, v = 0.06 + row * 0.46;
        cells += face("cell", at(u, v), at(u + 0.29, v), at(u + 0.29, v + 0.42), at(u, v + 0.42));
      }
    }
    return shadow + block(-3, -3, 0, 6, 6, 6) + block(-1.5, -1.5, 6, 3, 3, 27) +
      face("side", at(0, 1), at(1, 1), [22, 15, 19], [-22, 15, 19]) +
      face("front", at(0, 0), at(1, 0), at(1, 1), at(0, 1)) + cells +
      block(-3, -3, 6, 6, 6, 3).replace(/class="[a-z]+"/g, 'class="accent"');
  },
  battery: (soc) => {
    const level = 3 + 30 * Math.min(1, Math.max(0, (soc ?? 0) / 100));
    let modules = "";
    for (const z of [10, 19, 28]) {
      modules += stroke("seam", [-13, 9, z], [13, 9, z], [13, -9, z]);
    }
    return shadow + block(-13, -9, 0, 26, 18, 37) + modules +
      block(-13, -9, 37, 26, 18, 9) +
      stroke("glow", [-13, 9, 37], [13, 9, 37], [13, -9, 37]) +
      face("slot", [-7, 9, 3], [-3, 9, 3], [-3, 9, 33], [-7, 9, 33]) +
      face("level", [-7, 9, 3], [-3, 9, 3], [-3, 9, level], [-7, 9, level]);
  },
  house: () =>
    shadow + block(-18, -14, 0, 36, 28, 22) +
    face("side", [18, -14, 22], [18, 14, 22], [18, 0, 36]) +
    face("roofback", [-20, -16, 21], [20, -16, 21], [20, 0, 37], [-20, 0, 37]) +
    face("roof", [-20, 16, 21], [20, 16, 21], [20, 0, 37], [-20, 0, 37]) +
    face("accent", [-9, 11, 25.5], [7, 11, 25.5], [7, 4, 32.5], [-9, 4, 32.5]) +
    face("slot", [-2, 14, 0], [6, 14, 0], [6, 14, 14], [-2, 14, 14]) +
    face("window", [-14, 14, 7], [-7, 14, 7], [-7, 14, 15], [-14, 14, 15]) +
    face("window", [10, 14, 7], [15, 14, 7], [15, 14, 15], [10, 14, 15]) +
    face("window", [18, 6, 7], [18, -6, 7], [18, -6, 15], [18, 6, 15]),
  grid: () => {
    const foot = [[-12, -12], [12, -12], [12, 12], [-12, 12]];
    const top = [[-3, -3], [3, -3], [3, 3], [-3, 3]];
    let mast = "";
    for (let i = 0; i < 4; i++) {
      const j = (i + 1) % 4;
      mast += stroke("steel", [...foot[i], 0], [...top[i], 52]) +
        stroke("brace", [...foot[i], 0], [foot[j][0] * 0.62, foot[j][1] * 0.62, 22]) +
        stroke("brace", [foot[i][0] * 0.62, foot[i][1] * 0.62, 22],
          [foot[j][0] * 0.36, foot[j][1] * 0.36, 38]);
    }
    let arms = "";
    for (const [z, half] of [[40, 22], [50, 17]]) {
      arms += stroke("steel", [-half, 0, z], [half, 0, z]);
      for (const x of [-half, half]) {
        arms += stroke("insulator", [x, 0, z], [x, 0, z - 6]);
      }
    }
    return shadow + mast + arms;
  },
  wallbox: () =>
    shadow + block(-10, -5, 14, 20, 10, 30) +
    face("slot", [-6, 5, 28], [6, 5, 28], [6, 5, 40], [-6, 5, 40]) +
    stroke("glow", [-6, 5, 23], [6, 5, 23]) +
    `<path class="cable" d="M46 50 C44 70 62 74 62 62 L62 50"/>`,
};

// Verschiebung, damit alle Zeichnungen auf derselben Bodenlinie stehen
const DROP = { battery: 5, house: 0, grid: 4 };

export const picture = (name, soc) => {
  const art = PICTURES[name](soc).replace(shadow, "");
  return `<svg viewBox="0 0 96 84" aria-hidden="true">${shadow}` +
    `<g transform="translate(0 ${DROP[name] ?? 0})">${art}</g></svg>`;
};

// Kachelbild: Zeichnung, bei Netz und Speicher mit Pfeil wie in der App
const TILE_ART = {
  made: ["pv"],
  used: ["house"],
  imported: ["grid", "↓", "#d9483b"],
  exported: ["grid", "↑", "#3b9b6d"],
  drawn: ["battery", "↓", "#d9483b"],
  stored: ["battery", "↑", "#3b9b6d"],
};

export const tileArt = (name) => {
  const [drawing, arrow, color] = TILE_ART[name];
  const badge = arrow ? `<i style="background:${color}">${arrow}</i>` : "";
  return `<span class="art">${picture(drawing, 60)}${badge}</span>`;
};

// ---- Energie-Insel: eigene Zeichnung des Energieflusses ----
