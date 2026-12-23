// Welche Entität wo erscheint und wie die drei Seiten entstehen

export const DOMAIN = "ampere_storagepro_e3";

// Werte der Übersichtskarte: Name -> unique_id-Endung
const CARD_KEYS = {
  soc: "BMS1_SoC",
  pv: "Total_PV_input_Power",
  grid: "Meter1_Combined_Active_Power",
  battery: "Battery_Combined_Power_",
  load: "Load_Combined_Power",
  made: "Power_Generation_Today",
  exported: "Feeder_Power_Today",
  imported: "Electricity_Consumption_Today",
  stored: "Charging_Capacity_Today",
  drawn: "Discharge_Power_Today",
  capacity: "BMS1_Remain_Energy",
  maxSoc: "max_soc",
  minSoc: "min_soc_on_grid",
  alarm1: "Alarm_1",
  alarm2: "Alarm_2",
  alarm3: "Alarm_3",
  charge: "grid_charge",
  chargePower: "grid_charge_power",
  chargeTarget: "grid_charge_target_soc",
};

// Vom Nutzer eingetragene Preise in ct/kWh
const PRICE_KEYS = {
  price: "electricity_price",
  feedIn: "feed_in_tariff",
};

// Abschnitte neben der Karte: [Überschrift, Symbol, unique_id-Endungen]
const SECTIONS = [
  ["charge", "grid", [
    "grid_charge",
    "grid_charge_power",
    "grid_charge_target_soc",
  ]],
  ["settings", "battery", [
    "work_mode",
    "min_soc",
    "min_soc_on_grid",
    "max_soc",
    "max_charge_current",
    "max_discharge_current",
  ]],
  ["prices", "grid", [
    "electricity_price",
    "feed_in_tariff",
  ]],
  ["state", "house", [
    "Status_1",
    "Status_3",
    "Alarm_1",
    "Alarm_2",
    "Alarm_3",
    "BMS1_SOH",
    "BMS1_Ambient_Temperature",
  ]],
];

// Statistikseite: Tageszähler (Energie) und Momentanwerte (Leistung)
export const ENERGY_KEYS = {
  made: "Power_Generation_Today",
  imported: "Electricity_Consumption_Today",
  exported: "Feeder_Power_Today",
  drawn: "Discharge_Power_Today",
  stored: "Charging_Capacity_Today",
};
const POWER_KEYS = {
  pv: "Total_PV_input_Power",
  grid: "Meter1_Combined_Active_Power",
  battery: "Battery_Combined_Power_",
};

// Symbol je Zeile der Seite „Mehr“, nach unique_id-Endung
const ROW_ICONS = {
  grid_charge: "mdi:transmission-tower-import",
  grid_charge_power: "mdi:lightning-bolt",
  electricity_price: "mdi:currency-eur",
  feed_in_tariff: "mdi:cash-plus",
  grid_charge_target_soc: "mdi:battery-charging-80",
  work_mode: "mdi:tune-variant",
  min_soc: "mdi:battery-low",
  min_soc_on_grid: "mdi:battery-lock",
  max_soc: "mdi:battery-high",
  max_charge_current: "mdi:battery-arrow-up",
  max_discharge_current: "mdi:battery-arrow-down",
  Status_1: "mdi:information-outline",
  Status_3: "mdi:transmission-tower",
  Alarm_1: "mdi:alert-circle-outline",
  Alarm_2: "mdi:alert-circle-outline",
  Alarm_3: "mdi:alert-circle-outline",
  BMS1_SOH: "mdi:heart-pulse",
  BMS1_Ambient_Temperature: "mdi:thermometer",
};

export const MODE_ICONS = {
  "Self Use": "mdi:home-lightning-bolt",
  "Feed-in First": "mdi:transmission-tower-export",
  "Back-up": "mdi:shield-home",
  "Peak Shaving": "mdi:chart-bell-curve",
};

// Die drei Seiten wie in der Hersteller-App, unten das Menü
const PAGES = [
  ["overview", "uebersicht", "mdi:home"],
  ["statistics", "statistik", "mdi:chart-bar"],
  ["more", "mehr", "mdi:dots-horizontal"],
];

export function buildViews(entries, texts, config, suffix) {
  const find = (key) => {
    const hit = entries.find((e) => e.unique_id.endsWith(`_${key}`));
    return hit && hit.entity_id;
  };
  const entities = {};
  for (const [name, key] of Object.entries(CARD_KEYS)) {
    const id = find(key);
    if (id) entities[name] = id;
  }
  // Eine Wallbox gehört nicht zum Speicher; wer eine hat, trägt sie selbst ein
  if (config.wallbox_entity) entities.wallbox = config.wallbox_entity;

  const overview = [
    { type: "grid", cards: [{ type: "custom:ampere-storage-card", entities, images: {
      house: config.background_image,
      wallbox: config.background_image_wallbox,
      sun: config.sun_image,
      rays: config.rays_image,
      moon: config.moon_image,
    } }] },
  ];

  const pick = (keys) => Object.fromEntries(
    Object.entries(keys).map(([name, key]) => [name, find(key)]).filter(([, id]) => id)
  );
  const statistics = [
    {
      type: "grid",
      cards: [{
        type: "custom:ampere-statistics-card",
        energy: pick(ENERGY_KEYS),
        power: pick(POWER_KEYS),
        prices: pick(PRICE_KEYS),
      }],
    },
  ];

  const groups = SECTIONS.map(([name, art, keys]) => ({
    title: texts[name],
    art,
    tone: name,
    items: keys
      .map((key) => [key, entries.find((e) => e.unique_id.endsWith(`_${key}`))])
      .filter(([, e]) => e)
      .map(([key, e]) => ({
        entity: e.entity_id,
        name: e.name || e.original_name || e.entity_id,
        icon: ROW_ICONS[key],
        alarm: key.startsWith("Alarm"),
      })),
  })).filter((group) => group.items.length);
  const more = [
    { type: "grid", cards: [{ type: "custom:ampere-settings-card", groups }] },
  ];

  const sections = { overview, statistics, more };
  const items = PAGES.map(([name, path, icon]) => ({
    path: `${path}${suffix}`,
    icon,
    label: texts[name],
  }));
  return PAGES.map(([name, path, icon]) => ({
    type: "sections",
    path: `${path}${suffix}`,
    icon,
    // Nur die Übersicht oben als Reiter; die anderen erreicht man über das Menü
    subview: name !== "overview",
    max_columns: 1,
    sections: sections[name],
    footer: {
      card: { type: "custom:ampere-nav-card", active: `${path}${suffix}`, items },
    },
  }));
}
