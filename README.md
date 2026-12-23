<p align="center">
  <img src="custom_components/ampere_storagepro_e3/image/logo.png" alt="Ampere StoragePro E3" width="200">
</p>

<h1 align="center">Ampere StoragePro E3</h1>

<p align="center">
  Home-Assistant-Integration für den <b>Ampere StoragePro E3</b> Hybrid-Wechselrichter / Batteriespeicher (FoxESS-basiert) – komplett lokal über <b>Modbus TCP</b>, ohne Cloud.
</p>

<p align="center">
  <a href="https://github.com/hacs/integration"><img src="https://img.shields.io/badge/HACS-Custom-41BDF5.svg" alt="HACS Custom"></a>
  <img src="https://img.shields.io/github/v/release/Sven0111/Ampere-StoragePro-E3" alt="Release">
  <img src="https://img.shields.io/github/issues/Sven0111/Ampere-StoragePro-E3" alt="Issues">
  <img src="https://img.shields.io/badge/Modbus-TCP-orange.svg" alt="Modbus TCP">
</p>

---

## ✨ Features

- 🔌 **Lokal über Modbus TCP** – keine Cloud, keine Zugangsdaten nötig
- ⚡ **Umfangreiche Sensorik**: PV-Strings & MPPTs, Netz, Last, EPS/Notstrom, Wechselrichter-Leistungen
- 🔋 **Batterie / BMS**: SoC, SOH, Spannung, Strom, Temperaturen und BMS-Fehlerbits
- 📊 **Native Energiezähler** (kWh) direkt aus dem Gerät – ideal fürs **Energie-Dashboard**
- 🧩 **Automatische Erkennung** von BMS1/BMS2 und Meter1/Meter2 – nicht verbundene Komponenten werden ausgeblendet
- ⚙️ **Effizientes Polling** über einen zentralen Coordinator mit persistenter Verbindung
- 🔌⚡ **Netzladen** mit einstellbarer Leistung und Ziel-Ladestand
- 🎛️ **Ladegrenzen** (SoC) sowie maximaler Lade- und Entladestrom einstellbar
- 💬 **Beschreibung an jeder Entität** (Attribut `Beschreibung` bzw. `Description`)
- 🖥️ **Eigenes Dashboard** mit Energiefluss, Statistik, Kosten in Euro und Einstellungen
- 🩺 **Diagnose-Download** ohne Host und Seriennummern
- 🌐 Entitätsnamen, Alarme, Status und Einrichtung auf **Deutsch & Englisch**

## 📦 Installation

### Über HACS (empfohlen)

1. HACS öffnen → **⋮** → **Benutzerdefinierte Repositories**
2. Repository `Sven0111/Ampere-StoragePro-E3` hinzufügen, Kategorie **Integration**
3. **Ampere StoragePro E3** herunterladen
4. **Home Assistant neu starten**

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Sven0111&repository=Ampere-StoragePro-E3&category=integration)

### Manuell

1. Ordner `custom_components/ampere_storagepro_e3` in das `config/custom_components`-Verzeichnis deiner HA-Installation kopieren
2. **Home Assistant neu starten**

## ⚙️ Einrichtung

*Einstellungen → Geräte & Dienste → Integration hinzufügen* → **Ampere StoragePro E3**

| Feld | Beschreibung | Standard |
|------|--------------|----------|
| **Host / IP-Adresse** | IP des Wechselrichters bzw. Modbus-Gateways | – |
| **Port** | Modbus-TCP-Port | `502` |
| **Modbus Slave-ID** | Geräteadresse auf dem Bus | `247` |

> 💡 Modell, Seriennummer und Hersteller werden beim Einrichten automatisch ausgelesen.

### Optionen

Nachträglich änderbar unter *Konfigurieren*:

- **Aktualisierungsintervall**: 10 / 30 / 60 / 120 Sekunden
- **Diagnose-Sensoren** aktivieren/deaktivieren

## 🔗 Verbindung über Modbus Proxy (empfohlen)

Der StoragePro E3 bedient in der Regel nur **eine** Modbus-TCP-Verbindung gleichzeitig (im Test bekam eine direkte Verbindung neben dem laufenden Proxy keine Antwort). Eine Ampere-Box bzw. Hersteller-App kann trotzdem parallel auf das Gerät zugreifen und steuern. Damit mehrere Dienste parallel zugreifen können und die Verbindung stabil bleibt, wird ein **Modbus Proxy** vorgeschaltet – die Integration verbindet sich dann mit dem Proxy statt direkt mit dem Gerät.

Getestetes Setup mit dem Home-Assistant-Add-on **[Modbus Proxy](https://github.com/TCzerny/ha-modbusproxy)** (Version **2.2.8**): Der Proxy lauscht lokal auf **Port `502`** und leitet an den Wechselrichter weiter. In der Integration werden dann diese Werte eingetragen:

| Feld | Wert |
|------|------|
| **Host** | `127.0.0.1` (bzw. die Adresse des Proxy-Hosts) |
| **Port** | `502` |
| **Slave-ID** | `247` |

Beispiel-Konfiguration des Add-ons:

```yaml
modbus_devices:
  - name: Solar Inverter 1
    protocol: tcp
    host: <IP-des-Wechselrichters>   # echte IP des StoragePro E3
    port: 502
    bind_port: 502                   # lokaler Port, mit dem sich HA verbindet
    device: "247"                    # Modbus Slave-/Unit-ID
    timeout: 4
```

## 📋 Die wichtigsten Werte

> Angegeben sind die Namen bei deutscher Systemsprache. Bei anderen Sprachen erscheinen die englischen Namen (z. B. `BMS1 SoC`, `Grid Charge`); die Entitäts-IDs sind immer englisch.

| Was | Leistung (aktuell) | Energie (gesamt) |
|-----|--------------------|------------------|
| PV | `PV Leistung gesamt` (kW) | `PV Erzeugung gesamt` |
| Netz | `Meter1 Wirkleistung gesamt` (W) | `Netzbezug gesamt` / `Netzeinspeisung gesamt` |
| Batterie | `Batterie Leistung gesamt` (W) | `Batterie geladen gesamt` / `Batterie entladen gesamt` |
| Haus | `Hausverbrauch Leistung gesamt` (W) | `Hausverbrauch gesamt` |

Ladestand: `BMS1 Ladestand`. Bei bestehenden Installationen ggf. deaktivierte Entitäten von Hand aktivieren.

## 🎛️ Steuerung

| Entität | Funktion |
|---------|----------|
| `Betriebsart` | Self Use, Feed-in First, Back-up, Peak Shaving |
| `Wechselrichter Ein/Aus` | Wechselrichter ein/aus (standardmäßig deaktiviert) |
| `Min. Ladestand`, `Min. Ladestand am Netz`, `Max. Ladestand` | Entlade- und Ladegrenzen der Batterie in % |
| `Max. Ladestrom`, `Max. Entladestrom` | Maximaler Lade-/Entladestrom (0–50 A) |
| `Netzladen` | Batterie aus dem Netz laden (siehe unten) |
| `Summer`, `Displayhelligkeit` | Summer und Display-Helligkeit |
| `Uhrzeit synchronisieren` | Uhrzeit von Home Assistant übernehmen |

`Ländernorm` wird nur angezeigt, nicht geändert.

> ⚠️ Die Regler schreiben direkt in den Wechselrichter. Eine Hersteller-App oder Cloud-Steuerung kann Werte wieder überschreiben.
>
> Am Gerät getestet: `Min. Ladestand am Netz` lässt sich ändern. Die übrigen Ladegrenzen und die Ströme sind noch nicht geprüft.

## 🖥️ Dashboard

Die Integration bringt eine Dashboard-Vorlage mit: *Einstellungen → Dashboards → Dashboard hinzufügen* → unter **Community-Dashboards** **Ampere StoragePro E3** wählen. Danach die Seite im Browser einmal neu laden, falls die Vorlage fehlt.

Es hat drei Seiten mit einem Menü am unteren Rand: **Übersicht** (Energiefluss, Tageswerte, Solarbasiert oder Netzladen), **Statistik** (Tag, Woche, Monat oder Jahr mit Leistungskurven, Energiebalken, Autarkie, Eigenverbrauch und Kosten; Datum wählen, wischen, Werte antippen) und **Mehr** (Netzladen, Einstellungen, Preise, Zustand; Änderungen außer den Preisen werden direkt in den Speicher geschrieben). Das ⓘ bei **Betriebsart** erklärt die vier Betriebsarten, das ⓘ auf der Statistikseite den Unterschied zwischen Leistung und Arbeit. Deaktivierte Entitäten werden ausgelassen. Von Hand geht es mit dem Raw-Konfigurationseditor:

```yaml
strategy:
  type: custom:ampere-storagepro
  # wallbox_entity: sensor.meine_wallbox_leistung   # optional
```

**Hausansicht:** Die Übersicht zeigt ein Haus mit den Live-Werten, Sonne oder Mond auf dem Bogen und Lichtpunkten auf den Leitungen, durch die Strom fließt. Die Bilder sind eine Illustration und nicht dein Haus. Du kannst sie ersetzen: `background_image` (Haus), `background_image_wallbox` (Variante mit Auto, bei eingetragener Wallbox), `sun_image`, `moon_image` und `rays_image`, z. B. `background_image: /local/ampere/haus.webp`. Die Werte sitzen an festen Stellen, passend zum Format 864 × 1152 mit Haus in der Mitte, Speicher links, Wallbox vorn und Strommast rechts.

| Übersicht | Statistik | Mehr |
|---|---|---|
| <img src="docs/screenshots/uebersicht.png" width="260" alt="Übersicht mit Energiefluss und Tageswerten"> | <img src="docs/screenshots/statistik.png" width="260" alt="Statistik mit Leistungskurven und Kosten"> | <img src="docs/screenshots/mehr.png" width="260" alt="Netzladen, Einstellungen, Preise und Zustand"> |

*Die Bilder zeigen Beispielwerte.*

**Entwicklung:** Das Dashboard liegt als JavaScript-Module in `frontend/`. Tests: `node --test tests/frontend/dashboard.test.mjs`

## 💶 Kosten in Euro

Trage `Strompreis` und `Einspeisevergütung` (ct/kWh) im Dashboard unter *Mehr* → *Preise* ein. Die Statistikseite rechnet damit den angezeigten Zeitraum:

| Zeile | Rechnung |
|-------|----------|
| Ohne eigenen Strom wären es | gesamter Verbrauch × Strompreis |
| Durch eigenen Strom gespart | − (Verbrauch − Netzbezug) × Strompreis |
| Netzbezug bezahlt | = Netzbezug × Strompreis |
| Einspeisung erhalten | − Einspeisung × Einspeisevergütung |
| Unterm Strich | bezahlt − erhalten |

Gerechnet wird mit den heute eingetragenen Preisen, auch für vergangene Zeiträume, und ohne Grundgebühr. Die Preise werden nicht ins Gerät geschrieben.

## ⚡ Netzladen

| Entität | Bedeutung | Bereich | Voreinstellung |
|---------|-----------|---------|----------------|
| `Netzladen` | Netzladen starten und beenden | ein / aus | aus |
| `Netzladen Leistung` | Ladeleistung | 500–11000 W | 1000 W |
| `Netzladen bis` | Ladestand, bei dem das Laden endet | 10–100 % | 80 % |

Die Integration nutzt die Fernsteuerung des Geräts (Register 46001–46004, siehe [Issue #2](https://github.com/Sven0111/Ampere-StoragePro-E3/issues/2)) und erneuert die Vorgabe alle 10 Sekunden. Das Laden beginnt deshalb mit etwa 10 Sekunden Verzögerung.

**Das Netzladen endet**, wenn der Ziel-Ladestand erreicht ist, der Ladestand nicht gelesen werden kann, ein Schreibzugriff fehlschlägt oder Home Assistant beendet bzw. die Integration neu geladen wird. Während des Ladens wird der Ladestand alle 10 Sekunden gelesen.

**Wenn Home Assistant ausfällt:** Ohne Erneuerung stoppte das Laden im Test nach spätestens 35 Sekunden. Die Fernsteuerung selbst bleibt dabei eingeschaltet; die Integration schaltet sie beim nächsten Start aus, sofern die Leistungsvorgabe dann 0 W ist. Ob der Speicher in der Zwischenzeit normal arbeitet, ist nicht geprüft.

**Vor dem Einsatz:** Lade- oder Preissteuerungen der Ampere-Box bzw. Hersteller-App abschalten (sonst steuern zwei Systeme gleichzeitig), mit kleiner Leistung testen und die Leistung passend zum Hausanschluss wählen.

Beispiel für eine Automation (Strompreis-Sensor anpassen):

```yaml
alias: Netzladen bei günstigem Strom
triggers:
  - trigger: numeric_state
    entity_id: sensor.strompreis
    below: 0.20
  - trigger: numeric_state
    entity_id: sensor.strompreis
    above: 0.20
actions:
  - action: >-
      {{ 'switch.turn_on' if trigger.to_state.state | float < 0.20
         else 'switch.turn_off' }}
    target:
      entity_id: switch.ampere_storagepro_e3_grid_charge
```

## ⬆️ Hinweise zum Update von 2.9.1

Bitte Automationen und Dashboards prüfen:

- Die Anzeigenamen sind bei deutscher Systemsprache deutsch. Bestehende Entitäts-IDs und der Verlauf bleiben; selbst vergebene Namen werden nicht überschrieben.
- Verbindungs- und Netzwerkstatus liefern Text statt `0`/`1` (intern `connected`, `not_connected`, `disconnected`).
- Bei deutscher Systemsprache sind Alarm- und Statustexte deutsch (z. B. `Netzbetrieb` statt `Not off-grid`).
- Korrigierte Skalierungen: Netz-, EPS- und Wechselrichterfrequenzen, Innentemperatur sowie `BMS1 Verbleibende Energie` und `BMS1 Nennenergie`. Im Verlauf entsteht einmalig ein Sprung.

Die Texte von `BMS1 Fehler 1` sind nicht durch das Modbus-Protokoll belegt; die übrigen BMS-Fehlerregister zeigen nur Bitnummern.

## 📈 Energie-Dashboard

Für das HA-Energie-Dashboard eignen sich die nativen kumulativen Zähler:

| Bereich | Sensor |
|---------|--------|
| ☀️ Solarerzeugung | `PV Erzeugung gesamt` |
| 🔋 Batterie laden | `Batterie geladen gesamt` |
| 🔋 Batterie entladen | `Batterie entladen gesamt` |
| ⬇️ Netzbezug | `Netzbezug gesamt` |
| ⬆️ Netzeinspeisung | `Netzeinspeisung gesamt` |
| 🏠 Hausverbrauch | `Hausverbrauch gesamt` |

## 🧰 Voraussetzungen

- Home Assistant mit Zugriff auf den **Modbus-TCP-Endpunkt** des Geräts (direkt oder via Gateway)
- Der StoragePro E3 muss Modbus TCP bereitstellen (Standardport `502`)

## ❓ Troubleshooting

| Symptom | Hinweis |
|---------|---------|
| *„not ready" / keine Verbindung* | Host/Port/Slave-ID prüfen; ist der Modbus-Endpunkt erreichbar (z. B. `telnet <host> 502`)? |
| Werte aktualisieren langsam | Aktualisierungsintervall in den Optionen verringern (erhöht die Buslast) |
| BMS2/Meter2 fehlen | Werden nur angezeigt, wenn die Komponente angeschlossen und erkannt ist |
| `Netzladen` lässt sich nicht einschalten | Der Ladestand muss bekannt sein und unter dem Ziel-Ladestand liegen |
| Beschreibung fehlt | Deaktivierte Entitäten haben keine Attribute, erst aktivieren |

## 📖 Registerbeschreibung

Alle Modbus-Register mit Erklärung auf Deutsch und Englisch: **[docs/REGISTER.md](docs/REGISTER.md)**

> Hinweis: Die Beschreibungen sind teilweise nur aus den Registernamen gedeutet und nicht am Gerät geprüft. Das gilt auch für das Attribut `Beschreibung` an den Entitäten.

## 🐛 Probleme & Wünsche

Hilfreich ist die Diagnose-Datei: *Einstellungen → Geräte & Dienste → Ampere StoragePro E3 → ⋮ → Diagnose herunterladen*.

Bitte als **Issue** melden: [github.com/Sven0111/Ampere-StoragePro-E3/issues](https://github.com/Sven0111/Ampere-StoragePro-E3/issues)

## 📄 Lizenz

[MIT](LICENSE)

## 🙏 Credits

Entwickelt von [@Sven0111](https://github.com/Sven0111). Basiert auf dem öffentlichen Modbus-Registerprotokoll des Geräts.

---

<p align="center"><sub>Diese Integration steht in keiner Verbindung zu Ampere, FoxESS oder verbundenen Unternehmen.</sub></p>
