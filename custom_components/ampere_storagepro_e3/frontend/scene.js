// Was gerade passiert: Satz über dem Bild und Stand der Sonne

export const FLOWING = 0.05; // kW, darunter gilt eine Leitung als ruhig

// Ein Satz, der sagt, was gerade passiert
export function sceneSentence(d, w) {
  const sources = [];
  if (d.pv > FLOWING) sources.push(w.sun);
  if (d.battery > FLOWING) sources.push(w.battery);
  if (d.grid < -FLOWING) sources.push(w.gridSource);
  const many = sources.length > 1 ? 1 : 0;
  const parts = [];
  const sinks = [];
  if (d.load > FLOWING) sinks.push(w.house);
  if (d.wallbox > FLOWING) sinks.push(w.car);
  if (sinks.length) parts.push(`${w.supplies[many]} ${sinks.join(` ${w.and} `)}`);
  if (d.battery < -FLOWING) parts.push(`${w.charges[many]} ${w.store}`);
  if (d.grid > FLOWING) parts.push(w.feeds[many]);
  if (!sources.length || !parts.length) return w.idle;
  const last = parts.pop();
  const rest = parts.length ? `${parts.join(", ")} ${w.and} ${last}` : last;
  const text = `${sources.join(` ${w.and} `)} ${rest}.`;
  return text.charAt(0).toUpperCase() + text.slice(1);
}

// Stand von Sonne oder Mond auf dem Bogen, aus der Entität sun.sun
export function skyPosition(sun, now) {
  const rising = Date.parse(sun?.attributes?.next_rising);
  const setting = Date.parse(sun?.attributes?.next_setting);
  if (Number.isNaN(rising) || Number.isNaN(setting)) return null;
  const night = sun.state === "below_horizon";
  const day = 86400000;
  const from = night ? setting - day : rising - day;
  const to = night ? rising : setting;
  return { night, from, to, t: Math.min(1, Math.max(0, (now - from) / (to - from))) };
}
