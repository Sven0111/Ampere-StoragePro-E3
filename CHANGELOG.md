# Änderungen

## 2.10.0

### Neu
- **Netzladen:** Schalter `Netzladen` mit einstellbarer Leistung (500–8000 W) und Ziel-Ladestand, inklusive Abschalten einer liegengebliebenen Fernsteuerung beim Start.
- **Regler** für minimalen und maximalen Ladestand, minimalen Ladestand am Netz sowie maximalen Lade- und Entladestrom.
- **Deutsche Entitätsnamen**, Alarm-, Status- und Fehlertexte bei deutscher Systemsprache.
- **Beschreibung** als Attribut an jeder Entität (Deutsch/Englisch).
- **Diagnose-Download** ohne Host und Seriennummern.
- **Registerbeschreibung** in [docs/REGISTER.md](docs/REGISTER.md). Die Beschreibungen sind teilweise nur aus den Registernamen gedeutet.

### Behoben
- Skalierung von Netz-, EPS- und Wechselrichterfrequenzen, Innentemperatur sowie BMS-Energiewerten.
- Die Geräteseite zeigte den Batteriezustand (SoH) als Batteriestand an.
- Nach Lesefehlern wird die Modbus-Verbindung neu aufgebaut.
- Veralteter Aufruf der Geräteregistrierung in der Migration.

### ⚠️ Beim Update beachten
- Verbindungs- und Netzwerkstatus liefern Text statt `0`/`1` (intern `connected`, `not_connected`, `disconnected`).
- Automationen, die auf englische Alarm- oder Statustexte prüfen, müssen bei deutscher Systemsprache angepasst werden.
- Korrigierte Werte erzeugen im Verlauf einmalig einen Sprung.
- Entitäts-IDs und Verlauf bleiben erhalten.

### Getestet
An einem E3 erprobt: Netzladen starten und stoppen sowie Ändern von `Min. Ladestand am Netz`. Die übrigen Regler sind nicht am Gerät geprüft. Die Regler schreiben direkt in den Wechselrichter.
