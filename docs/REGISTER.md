# 📖 FoxESS-Register / Register reference

**Ampere StoragePro E3 (FoxESS H3 Pro)** · Modbus-Protokoll / protocol **V1.05.03.00**

[← Zurück zur README / back to README](../README.md)

> [!IMPORTANT]
> **Die Beschreibungen sind teilweise nur aus den Registernamen gedeutet.** Wo das Modbus-Protokoll keine Erklärung liefert, ist die Bedeutung eine Vermutung und nicht am Gerät geprüft. Vor dem Schreiben eines Registers selbst prüfen.
>
> ***Some descriptions are only interpreted from the register names.** Where the Modbus protocol gives no explanation, the meaning is an assumption and has not been verified on a device. Check for yourself before writing to a register.*

## 🔑 Legende / Legend

| Zeichen | Deutsch | English |
|:---:|---|---|
| 🔵 RO | nur lesen | read only |
| 🟠 RW | lesen und schreiben | read and write |
| 🔴 WO | nur schreiben | write only |
| ✅ | von der Integration genutzt | used by the integration |

## 🧭 Inhalt / Contents

| Bereich / Section | Adressen / Addresses | Zeilen / Rows |
|---|:---:|---:|
| [🏷️ Gerät / Device](#s1) | 30000 – 30032 | 3 |
| [🔢 Versionen und Zähler-Info / Versions and meter info](#s2) | 36001 – 36248 | 11 |
| [🔋 Batterie / Battery](#s3) | 37002 – 37811 | 38 |
| [🔋 Batterie 2 und Zähler / Battery 2 and meters](#s4) | 38307 – 38946 | 68 |
| [📊 Messwerte und Energie / Measurements and energy](#s5) | 39000 – 39631 | 141 |
| [⚠️ Gerätebefehle / Device commands](#s6) | 45000 – 45007 | 8 |
| [🎮 Fernsteuerung und Grenzwerte / Remote control and limits](#s7) | 46000 – 46619 | 39 |
| [🕒 Zeitpläne / Time schedules](#s8) | 48000 – 48019 | 21 |
| [⚙️ Einstellungen / Settings](#s9) | 49000 – 49249 | 63 |

<a id="s1"></a>

## 🏷️ Gerät / Device

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `30000` | **Model name** | 🔵 RO |  | Modellbezeichnung des Wechselrichters<br><sub>Inverter model name</sub> | ✅ |
| `30016` | **SN** | 🔵 RO |  | Seriennummer des Wechselrichters<br><sub>Inverter serial number</sub> | ✅ |
| `30032` | **MFG ID** | 🔵 RO |  | Herstellerkennung<br><sub>Manufacturer ID</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s2"></a>

## 🔢 Versionen und Zähler-Info / Versions and meter info

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `36001` | **Master Version** | 🔵 RO |  | Firmware-Version des Master-Prozessors<br><sub>Firmware version of the master processor</sub> | ✅ |
| `36002` | **Slave Version** | 🔵 RO |  | Firmware-Version des Slave-Prozessors<br><sub>Firmware version of the slave processor</sub> | ✅ |
| `36003` | **Manager Version** | 🔵 RO |  | Firmware-Version des Kommunikations-/Management-Moduls<br><sub>Firmware version of the manager module</sub> | ✅ |
| `36100` | **Meter1 SN** | 🔵 RO |  | Seriennummer von Stromzähler 1<br><sub>Serial number of meter 1</sub> | ✅ |
| `36116` | **Meter1 MFG ID** | 🔵 RO |  | Herstellerkennung von Stromzähler 1<br><sub>Manufacturer ID of meter 1</sub> | ✅ |
| `36132` | **Meter1 TYPE** | 🔵 RO |  | Typ von Stromzähler 1<br><sub>Type of meter 1</sub> | ✅ |
| `36148` | **Meter1 Version** | 🔵 RO |  | Firmware-Version von Stromzähler 1<br><sub>Firmware version of meter 1</sub> | ✅ |
| `36200` | **Meter2 SN** | 🔵 RO |  | Seriennummer von Stromzähler 2<br><sub>Serial number of meter 2</sub> | ✅ |
| `36216` | **Meter2 MFG ID** | 🔵 RO |  | Herstellerkennung von Stromzähler 2<br><sub>Manufacturer ID of meter 2</sub> | ✅ |
| `36232` | **Meter2 TYPE** | 🔵 RO |  | Typ von Stromzähler 2<br><sub>Type of meter 2</sub> | ✅ |
| `36248` | **Meter2 Version** | 🔵 RO |  | Firmware-Version von Stromzähler 2<br><sub>Firmware version of meter 2</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s3"></a>

## 🔋 Batterie / Battery

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `37002` | **BMS1 Connection Status** | 🔵 RO |  | Batterie 1: Verbindungsstatus: 0 = nicht verbunden, 1 = verbunden<br><sub>Battery 1: Connection status: 0 = offline, 1 = online</sub> | ✅ |
| `37003` | **BMS1 Master Version** | 🔵 RO |  | Batterie 1: Firmware-Version der Batteriesteuerung (Master)<br><sub>Battery 1: Firmware version of the battery master controller</sub> | ✅ |
| `37004` | **BMS1 Master Type** | 🔵 RO |  | Batterie 1: Typ der Batteriesteuerung (Master)<br><sub>Battery 1: Type of the battery master controller</sub> | ✅ |
| `37005` | **BMS1 Master SN** | 🔵 RO |  | Batterie 1: Seriennummer der Batteriesteuerung (Master)<br><sub>Battery 1: Serial number of the battery master controller</sub> | ✅ |
| `37032` | **BMS1 Slave Number** | 🔵 RO |  | Batterie 1: Anzahl der Batteriemodule (Slaves), 1 bis 32<br><sub>Battery 1: Number of battery modules (slaves), 1 to 32</sub> | ✅ |
| `37033` | **BMS1 Slave 1 Version** | 🔵 RO |  | Batterie 1: Firmware-Version von Batteriemodul 1<br><sub>Battery 1: Firmware version of battery module 1</sub> | ✅ |
| `37034` | **BMS1 Slave 2 Version** | 🔵 RO |  | Batterie 1: Firmware-Version von Batteriemodul 2 (Module 3–32 folgen fortlaufend)<br><sub>Battery 1: Firmware version of battery module 2 (modules 3–32 follow on)</sub> | ✅ |
| `37097` | **BMS1 Slave1 SN** | 🔵 RO |  | Batterie 1: Seriennummer von Batteriemodul 1; Modul n: Startadresse + 16×(n−1)<br><sub>Battery 1: Serial number of battery module 1; module n: start address + 16×(n−1)</sub> | ✅ |
| `37113` | **BMS1 Slave2 SN** | 🔵 RO |  | Batterie 1: Seriennummer von Batteriemodul 2<br><sub>Battery 1: Serial number of battery module 2</sub> | ✅ |
| `37609` | **BMS1 Voltage** | 🔵 RO | V | Batterie 1: Spannung der Batterie<br><sub>Battery 1: Battery voltage</sub> | ✅ |
| `37610` | **BMS1 Current** | 🔵 RO | A | Batterie 1: Strom der Batterie<br><sub>Battery 1: Battery current</sub> | ✅ |
| `37611` | **BMS1 Ambient Temperature** | 🔵 RO | ℃ | Batterie 1: Umgebungstemperatur der Batterie<br><sub>Battery 1: Battery ambient temperature</sub> | ✅ |
| `37612` | **BMS1 SoC** | 🔵 RO | % | Batterie 1: Ladestand in Prozent<br><sub>Battery 1: State of charge in percent</sub> | ✅ |
| `37617` | **BMS1 Max Temperature** | 🔵 RO | ℃ | Batterie 1: Höchste Temperatur in der Batterie<br><sub>Battery 1: Highest temperature inside the battery</sub> | ✅ |
| `37618` | **BMS1 Min Temperature** | 🔵 RO | ℃ | Batterie 1: Niedrigste Temperatur in der Batterie<br><sub>Battery 1: Lowest temperature inside the battery</sub> | ✅ |
| `37619` | **BMS1 Max Cell Voltage** | 🔵 RO | mV | Batterie 1: Höchste Zellspannung<br><sub>Battery 1: Highest cell voltage</sub> | ✅ |
| `37620` | **BMS1 Min Cell Voltage** | 🔵 RO | mV | Batterie 1: Niedrigste Zellspannung<br><sub>Battery 1: Lowest cell voltage</sub> | ✅ |
| `37624` | **BMS1 SOH** | 🔵 RO | % | Batterie 1: Gesundheitszustand (Restkapazität gegenüber neu)<br><sub>Battery 1: State of health (remaining capacity compared with new)</sub> | ✅ |
| `37626` | **BMS1 Fault1** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 1<br><sub>Battery 1: fault bits, group 1</sub> | ✅ |
| `37627` | **BMS1 Fault2** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 2<br><sub>Battery 1: fault bits, group 2</sub> | ✅ |
| `37628` | **BMS1 Fault3** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 3<br><sub>Battery 1: fault bits, group 3</sub> | ✅ |
| `37629` | **BMS1 Fault4** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 4<br><sub>Battery 1: fault bits, group 4</sub> | ✅ |
| `37630` | **BMS1 Fault5** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 5<br><sub>Battery 1: fault bits, group 5</sub> | ✅ |
| `37631` | **BMS1 Fault6** | 🔵 RO |  | Batterie 1: Fehlerbits, Gruppe 6<br><sub>Battery 1: fault bits, group 6</sub> | ✅ |
| `37632` | **BMS1 Remain Energy** | 🔵 RO | Wh | Batterie 1: Laut Protokoll verbleibende Energie. Am Gerät beobachtet: passt eher zur nutzbaren Gesamtkapazität als zur Restladung<br><sub>Battery 1: Remaining energy according to the protocol. Observed on the device: looks more like usable total capacity than remaining charge</sub> | ✅ |
| `37633` | **BMS1 FCC Capacity** | 🔵 RO | Ah | Batterie 1: Kapazität bei Vollladung<br><sub>Battery 1: Full charge capacity</sub> | ✅ |
| `37634` | **reserve** | 🔵 RO |  | Batterie 1: Reserviert<br><sub>Battery 1: Reserved</sub> | ✅ |
| `37635` | **BMS1 Design Energy** | 🔵 RO | Wh | Batterie 1: Nennenergie laut Auslegung<br><sub>Battery 1: Design energy</sub> | ✅ |
| `37636` | **BMS1 Force to Change battery Flag** | 🔵 RO |  | Batterie 1: 1 = Batterie soll zwangsgeladen werden, bis der Status zurückgesetzt wird<br><sub>Battery 1: 1 = battery requests forced charging until the status is reset</sub> | ✅ |
| `37700` | **BMS2 Connection Status** | 🔵 RO |  | Batterie 2: Verbindungsstatus: 0 = nicht verbunden, 1 = verbunden<br><sub>Battery 2: Connection status: 0 = offline, 1 = online</sub> | ✅ |
| `37701` | **BMS2 Master Version** | 🔵 RO |  | Batterie 2: Firmware-Version der Batteriesteuerung (Master)<br><sub>Battery 2: Firmware version of the battery master controller</sub> | ✅ |
| `37702` | **BMS2 Master Type** | 🔵 RO |  | Batterie 2: Typ der Batteriesteuerung (Master)<br><sub>Battery 2: Type of the battery master controller</sub> | ✅ |
| `37703` | **BMS2 Master SN** | 🔵 RO |  | Batterie 2: Seriennummer der Batteriesteuerung (Master)<br><sub>Battery 2: Serial number of the battery master controller</sub> | ✅ |
| `37730` | **BMS2 Slave Number** | 🔵 RO |  | Batterie 2: Anzahl der Batteriemodule (Slaves), 1 bis 32<br><sub>Battery 2: Number of battery modules (slaves), 1 to 32</sub> | ✅ |
| `37731` | **BMS2 Slave 1 Version** | 🔵 RO |  | Batterie 2: Firmware-Version von Batteriemodul 1<br><sub>Battery 2: Firmware version of battery module 1</sub> | ✅ |
| `37732` | **BMS2 Slave 2 Version** | 🔵 RO |  | Batterie 2: Firmware-Version von Batteriemodul 2 (Module 3–32 folgen fortlaufend)<br><sub>Battery 2: Firmware version of battery module 2 (modules 3–32 follow on)</sub> | ✅ |
| `37795` | **BMS2 Slave1 SN** | 🔵 RO |  | Batterie 2: Seriennummer von Batteriemodul 1; Modul n: Startadresse + 16×(n−1)<br><sub>Battery 2: Serial number of battery module 1; module n: start address + 16×(n−1)</sub> | ✅ |
| `37811` | **BMS2 Slave2 SN** | 🔵 RO |  | Batterie 2: Seriennummer von Batteriemodul 2<br><sub>Battery 2: Serial number of battery module 2</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s4"></a>

## 🔋 Batterie 2 und Zähler / Battery 2 and meters

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `38307` | **BMS2 Voltage** | 🔵 RO | V | Batterie 2: Spannung der Batterie<br><sub>Battery 2: Battery voltage</sub> | ✅ |
| `38308` | **BMS2 Current** | 🔵 RO | A | Batterie 2: Strom der Batterie<br><sub>Battery 2: Battery current</sub> | ✅ |
| `38309` | **BMS2 Ambient Temperature** | 🔵 RO | ℃ | Batterie 2: Umgebungstemperatur der Batterie<br><sub>Battery 2: Battery ambient temperature</sub> | ✅ |
| `38310` | **BMS2 SoC** | 🔵 RO | % | Batterie 2: Ladestand in Prozent<br><sub>Battery 2: State of charge in percent</sub> | ✅ |
| `38315` | **BMS2 Max Temperature** | 🔵 RO | ℃ | Batterie 2: Höchste Temperatur in der Batterie<br><sub>Battery 2: Highest temperature inside the battery</sub> | ✅ |
| `38316` | **BMS2 Min Temperature** | 🔵 RO | ℃ | Batterie 2: Niedrigste Temperatur in der Batterie<br><sub>Battery 2: Lowest temperature inside the battery</sub> | ✅ |
| `38317` | **BMS2 Max Cell Voltage** | 🔵 RO | mV | Batterie 2: Höchste Zellspannung<br><sub>Battery 2: Highest cell voltage</sub> | ✅ |
| `38318` | **BMS2 Min Cell Voltage** | 🔵 RO | mV | Batterie 2: Niedrigste Zellspannung<br><sub>Battery 2: Lowest cell voltage</sub> | ✅ |
| `38322` | **BMS2 SOH** | 🔵 RO | % | Batterie 2: Gesundheitszustand (Restkapazität gegenüber neu)<br><sub>Battery 2: State of health (remaining capacity compared with new)</sub> | ✅ |
| `38324` | **BMS2 Fault1** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 1<br><sub>Battery 2: fault bits, group 1</sub> | ✅ |
| `38325` | **BMS2 Fault2** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 2<br><sub>Battery 2: fault bits, group 2</sub> | ✅ |
| `38326` | **BMS2 Fault3** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 3<br><sub>Battery 2: fault bits, group 3</sub> | ✅ |
| `38327` | **BMS2 Fault4** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 4<br><sub>Battery 2: fault bits, group 4</sub> | ✅ |
| `38328` | **BMS2 Fault5** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 5<br><sub>Battery 2: fault bits, group 5</sub> | ✅ |
| `38329` | **BMS2 Fault6** | 🔵 RO |  | Batterie 2: Fehlerbits, Gruppe 6<br><sub>Battery 2: fault bits, group 6</sub> | ✅ |
| `38330` | **BMS2 Remain Energy** | 🔵 RO | Wh | Batterie 2: Laut Protokoll verbleibende Energie. Am Gerät beobachtet: passt eher zur nutzbaren Gesamtkapazität als zur Restladung<br><sub>Battery 2: Remaining energy according to the protocol. Observed on the device: looks more like usable total capacity than remaining charge</sub> | ✅ |
| `38331` | **BMS2 FCC Capacity** | 🔵 RO | Ah | Batterie 2: Kapazität bei Vollladung<br><sub>Battery 2: Full charge capacity</sub> | ✅ |
| `38332` | **reserve** | 🔵 RO |  | Batterie 2: Reserviert<br><sub>Battery 2: Reserved</sub> | ✅ |
| `38333` | **BMS2 Design Energy** | 🔵 RO | Wh | Batterie 2: Nennenergie laut Auslegung<br><sub>Battery 2: Design energy</sub> | ✅ |
| `38334` | **BMS2 Force to Change battery Flag** | 🔵 RO |  | Batterie 2: 1 = Batterie soll zwangsgeladen werden, bis der Status zurückgesetzt wird<br><sub>Battery 2: 1 = battery requests forced charging until the status is reset</sub> | ✅ |
| `38801` | **Meter1/CT1 Connection State** | 🔵 RO |  | Zähler/Stromwandler 1: 0 = getrennt, 1 = verbunden<br><sub>Meter/CT 1: 0 = disconnected, 1 = connected</sub> | ✅ |
| `38802` | **Meter1/CT1 R Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 1: Spannung auf Phase R<br><sub>Meter/CT 1: voltage on phase R</sub> | ✅ |
| `38804` | **Meter1/CT1 S Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 1: Spannung auf Phase S<br><sub>Meter/CT 1: voltage on phase S</sub> | ✅ |
| `38806` | **Meter1/CT1 T Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 1: Spannung auf Phase T<br><sub>Meter/CT 1: voltage on phase T</sub> | ✅ |
| `38808` | **Meter1/CT1 R Phase Current** | 🔵 RO | A | Zähler/Stromwandler 1: Strom auf Phase R<br><sub>Meter/CT 1: current on phase R</sub> | ✅ |
| `38810` | **Meter1/CT1 S Phase Current** | 🔵 RO | A | Zähler/Stromwandler 1: Strom auf Phase S<br><sub>Meter/CT 1: current on phase S</sub> | ✅ |
| `38812` | **Meter1/CT1 T Phase Current** | 🔵 RO | A | Zähler/Stromwandler 1: Strom auf Phase T<br><sub>Meter/CT 1: current on phase T</sub> | ✅ |
| `38814` | **Meter1/CT1 Combined Active Power** | 🔵 RO | W | Zähler/Stromwandler 1: Wirkleistung, Summe aller Phasen<br><sub>Meter/CT 1: active power, total of all phases</sub> | ✅ |
| `38816` | **Meter1/CT1 R Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 1: Wirkleistung auf Phase R<br><sub>Meter/CT 1: active power on phase R</sub> | ✅ |
| `38818` | **Meter1/CT1 S Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 1: Wirkleistung auf Phase S<br><sub>Meter/CT 1: active power on phase S</sub> | ✅ |
| `38820` | **Meter1/CT1 T Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 1: Wirkleistung auf Phase T<br><sub>Meter/CT 1: active power on phase T</sub> | ✅ |
| `38822` | **Meter1/CT1 Combined Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 1: Blindleistung, Summe aller Phasen<br><sub>Meter/CT 1: reactive power, total of all phases</sub> | ✅ |
| `38824` | **Meter1/CT1 R Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 1: Blindleistung auf Phase R<br><sub>Meter/CT 1: reactive power on phase R</sub> | ✅ |
| `38826` | **Meter1/CT1 S Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 1: Blindleistung auf Phase S<br><sub>Meter/CT 1: reactive power on phase S</sub> | ✅ |
| `38828` | **Meter1/CT1 T Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 1: Blindleistung auf Phase T<br><sub>Meter/CT 1: reactive power on phase T</sub> | ✅ |
| `38830` | **Meter1/CT1 Combined Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 1: Scheinleistung, Summe aller Phasen<br><sub>Meter/CT 1: apparent power, total of all phases</sub> | ✅ |
| `38832` | **Meter1/CT1 R Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 1: Scheinleistung auf Phase R<br><sub>Meter/CT 1: apparent power on phase R</sub> | ✅ |
| `38834` | **Meter1/CT1 S Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 1: Scheinleistung auf Phase S<br><sub>Meter/CT 1: apparent power on phase S</sub> | ✅ |
| `38836` | **Meter1/CT1 T Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 1: Scheinleistung auf Phase T<br><sub>Meter/CT 1: apparent power on phase T</sub> | ✅ |
| `38838` | **Meter1/CT1 Combined Power Factor** | 🔵 RO |  | Zähler/Stromwandler 1: Leistungsfaktor, Summe aller Phasen<br><sub>Meter/CT 1: power factor, total of all phases</sub> | ✅ |
| `38840` | **Meter1/CT1 R Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 1: Leistungsfaktor auf Phase R<br><sub>Meter/CT 1: power factor on phase R</sub> | ✅ |
| `38842` | **Meter1/CT1 S Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 1: Leistungsfaktor auf Phase S<br><sub>Meter/CT 1: power factor on phase S</sub> | ✅ |
| `38844` | **Meter1/CT1 T Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 1: Leistungsfaktor auf Phase T<br><sub>Meter/CT 1: power factor on phase T</sub> | ✅ |
| `38846` | **Meter1/CT1 Freq** | 🔵 RO | Hz | Zähler/Stromwandler 1: Netzfrequenz<br><sub>Meter/CT 1: grid frequency</sub> | ✅ |
| `38901` | **Meter2/CT2 Connection State** | 🔵 RO |  | Zähler/Stromwandler 2: 0 = getrennt, 1 = verbunden<br><sub>Meter/CT 2: 0 = disconnected, 1 = connected</sub> | ✅ |
| `38902` | **Meter2/CT2 R Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 2: Spannung auf Phase R<br><sub>Meter/CT 2: voltage on phase R</sub> | ✅ |
| `38904` | **Meter2/CT2 S Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 2: Spannung auf Phase S<br><sub>Meter/CT 2: voltage on phase S</sub> | ✅ |
| `38906` | **Meter2/CT2 T Phase Voltage** | 🔵 RO | V | Zähler/Stromwandler 2: Spannung auf Phase T<br><sub>Meter/CT 2: voltage on phase T</sub> | ✅ |
| `38908` | **Meter2/CT2 R Phase Current** | 🔵 RO | A | Zähler/Stromwandler 2: Strom auf Phase R<br><sub>Meter/CT 2: current on phase R</sub> | ✅ |
| `38910` | **Meter2/CT2 S Phase Current** | 🔵 RO | A | Zähler/Stromwandler 2: Strom auf Phase S<br><sub>Meter/CT 2: current on phase S</sub> | ✅ |
| `38912` | **Meter2/CT2 T Phase Current** | 🔵 RO | A | Zähler/Stromwandler 2: Strom auf Phase T<br><sub>Meter/CT 2: current on phase T</sub> | ✅ |
| `38914` | **Meter2/CT2 Combined Active Power** | 🔵 RO | W | Zähler/Stromwandler 2: Wirkleistung, Summe aller Phasen<br><sub>Meter/CT 2: active power, total of all phases</sub> | ✅ |
| `38916` | **Meter2/CT2 R Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 2: Wirkleistung auf Phase R<br><sub>Meter/CT 2: active power on phase R</sub> | ✅ |
| `38918` | **Meter2/CT2 S Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 2: Wirkleistung auf Phase S<br><sub>Meter/CT 2: active power on phase S</sub> | ✅ |
| `38920` | **Meter2/CT2 T Phase Active Power** | 🔵 RO | W | Zähler/Stromwandler 2: Wirkleistung auf Phase T<br><sub>Meter/CT 2: active power on phase T</sub> | ✅ |
| `38922` | **Meter2/CT2 Combined Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 2: Blindleistung, Summe aller Phasen<br><sub>Meter/CT 2: reactive power, total of all phases</sub> | ✅ |
| `38924` | **Meter2/CT2 R Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 2: Blindleistung auf Phase R<br><sub>Meter/CT 2: reactive power on phase R</sub> | ✅ |
| `38926` | **Meter2/CT2 S Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 2: Blindleistung auf Phase S<br><sub>Meter/CT 2: reactive power on phase S</sub> | ✅ |
| `38928` | **Meter2/CT2 T Phase Reactive Power** | 🔵 RO | Var | Zähler/Stromwandler 2: Blindleistung auf Phase T<br><sub>Meter/CT 2: reactive power on phase T</sub> | ✅ |
| `38930` | **Meter2/CT2 Combined Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 2: Scheinleistung, Summe aller Phasen<br><sub>Meter/CT 2: apparent power, total of all phases</sub> | ✅ |
| `38932` | **Meter2/CT2 R Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 2: Scheinleistung auf Phase R<br><sub>Meter/CT 2: apparent power on phase R</sub> | ✅ |
| `38934` | **Meter2/CT2 S Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 2: Scheinleistung auf Phase S<br><sub>Meter/CT 2: apparent power on phase S</sub> | ✅ |
| `38936` | **Meter2/CT2 T Phase Apparent Power** | 🔵 RO | VA | Zähler/Stromwandler 2: Scheinleistung auf Phase T<br><sub>Meter/CT 2: apparent power on phase T</sub> | ✅ |
| `38938` | **Meter2/CT2 Combined Power Factor** | 🔵 RO |  | Zähler/Stromwandler 2: Leistungsfaktor, Summe aller Phasen<br><sub>Meter/CT 2: power factor, total of all phases</sub> | ✅ |
| `38940` | **Meter2/CT2 R Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 2: Leistungsfaktor auf Phase R<br><sub>Meter/CT 2: power factor on phase R</sub> | ✅ |
| `38942` | **Meter2/CT2 S Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 2: Leistungsfaktor auf Phase S<br><sub>Meter/CT 2: power factor on phase S</sub> | ✅ |
| `38944` | **Meter2/CT2 T Phase Power Factor** | 🔵 RO |  | Zähler/Stromwandler 2: Leistungsfaktor auf Phase T<br><sub>Meter/CT 2: power factor on phase T</sub> | ✅ |
| `38946` | **Meter2/CT2 Freq** | 🔵 RO | Hz | Zähler/Stromwandler 2: Netzfrequenz<br><sub>Meter/CT 2: grid frequency</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s5"></a>

## 📊 Messwerte und Energie / Measurements and energy

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `39000` | **Protocol Version** | 🔵 RO |  | Version des Modbus-Protokolls, das das Gerät spricht (0x01020304 = V1.02.03.04)<br><sub>Modbus protocol version spoken by the device (0x01020304 = V1.02.03.04)</sub> | ✅ |
| `39002` | **Model name** | 🔵 RO |  | Modellbezeichnung<br><sub>Model name</sub> | ✅ |
| `39018` | **SN** | 🔵 RO |  | Seriennummer<br><sub>Serial number</sub> | ✅ |
| `39034` | **PN** | 🔵 RO |  | Teilenummer<br><sub>Part number</sub> | ✅ |
| `39050` | **Model ID** | 🔵 RO |  | Modellkennung<br><sub>Model ID</sub> | ✅ |
| `39051` | **Number of strings** | 🔵 RO |  | Anzahl der PV-Stränge<br><sub>Number of PV strings</sub> | ✅ |
| `39052` | **Number of MPPTs** | 🔵 RO |  | Anzahl der MPP-Tracker<br><sub>Number of MPP trackers</sub> | ✅ |
| `39053` | **Rated power (Pn)** | 🔵 RO | kW | Nennleistung<br><sub>Rated power</sub> | ✅ |
| `39055` | **Maximum active power (Pmax)** | 🔵 RO | kW | Maximale Wirkleistung<br><sub>Maximum active power</sub> | ✅ |
| `39057` | **Maximum apparent value (Smax)** | 🔵 RO | kVA | Maximale Scheinleistung<br><sub>Maximum apparent power</sub> | ✅ |
| `39059` | **Maximum reactive power (Qmax, fed into the grid)** | 🔵 RO | kVar | Maximale Blindleistung bei Einspeisung ins Netz<br><sub>Maximum reactive power fed into the grid</sub> | ✅ |
| `39061` | **Maximum reactive power (Qmax, absorbed from the grid)** | 🔵 RO | kVar | Maximale Blindleistung bei Bezug aus dem Netz<br><sub>Maximum reactive power drawn from the grid</sub> | ✅ |
| `39063` | **Status 1** | 🔵 RO |  | Betriebsstatus als Bits: Bit 0 = Standby, Bit 2 = Betrieb, Bit 6 = Fehler<br><sub>Operating status bits: bit 0 = standby, bit 2 = operating, bit 6 = fault</sub> | ✅ |
| `39064` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39065` | **Status 3** | 🔵 RO |  | Netzstatus: Bit 0 = Inselbetrieb (ohne Netz)<br><sub>Grid status: bit 0 = off-grid</sub> | ✅ |
| `39067` | **Alarm 1** | 🔵 RO |  | Alarmbits, Gruppe 1 (siehe Alarmtabelle)<br><sub>Alarm bits, group 1 (see alarm table)</sub> | ✅ |
| `39068` | **Alarm 2** | 🔵 RO |  | Alarmbits, Gruppe 2 (siehe Alarmtabelle)<br><sub>Alarm bits, group 2 (see alarm table)</sub> | ✅ |
| `39069` | **Alarm 3** | 🔵 RO |  | Alarmbits, Gruppe 3 (siehe Alarmtabelle)<br><sub>Alarm bits, group 3 (see alarm table)</sub> | ✅ |
| `39070` | **PV1 voltage** | 🔵 RO | V | Spannung von PV-Strang 1<br><sub>Voltage of PV string 1</sub> | ✅ |
| `39071` | **PV1 current** | 🔵 RO | A | Strom von PV-Strang 1<br><sub>Current of PV string 1</sub> | ✅ |
| `39072` | **PV2 voltage** | 🔵 RO | V | Spannung von PV-Strang 2<br><sub>Voltage of PV string 2</sub> | ✅ |
| `39073` | **PV2 current** | 🔵 RO | A | Strom von PV-Strang 2<br><sub>Current of PV string 2</sub> | ✅ |
| `39074` | **PV3 voltage** | 🔵 RO | V | Spannung von PV-Strang 3<br><sub>Voltage of PV string 3</sub> | ✅ |
| `39075` | **PV3 current** | 🔵 RO | A | Strom von PV-Strang 3<br><sub>Current of PV string 3</sub> | ✅ |
| `39076` | **PV4 voltage** | 🔵 RO | V | Spannung von PV-Strang 4<br><sub>Voltage of PV string 4</sub> | ✅ |
| `39077` | **PV4 current** | 🔵 RO | A | Strom von PV-Strang 4<br><sub>Current of PV string 4</sub> | ✅ |
| `39118` | **Total PV input power** | 🔵 RO | kW | Gesamte PV-Eingangsleistung<br><sub>Total PV input power</sub> | ✅ |
| `39120` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39121` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39122` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39123` | **Grid R phase voltage** | 🔵 RO | V | Netzspannung Phase R<br><sub>Grid voltage phase R</sub> | ✅ |
| `39124` | **Grid S- phase voltage** | 🔵 RO | V | Netzspannung Phase S<br><sub>Grid voltage phase S</sub> | ✅ |
| `39125` | **Grid T- phase voltage** | 🔵 RO | V | Netzspannung Phase T<br><sub>Grid voltage phase T</sub> | ✅ |
| `39126` | **Inverter R phase current** | 🔵 RO | A | Strom des Wechselrichters auf Phase R<br><sub>Inverter current on phase R</sub> | ✅ |
| `39128` | **Inverter S phase current** | 🔵 RO | A | Strom des Wechselrichters auf Phase S<br><sub>Inverter current on phase S</sub> | ✅ |
| `39130` | **Inverter T phase current** | 🔵 RO | A | Strom des Wechselrichters auf Phase T<br><sub>Inverter current on phase T</sub> | ✅ |
| `39132` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39134` | **Active power** | 🔵 RO | kW | Wirkleistung des Wechselrichters<br><sub>Inverter active power</sub> | ✅ |
| `39136` | **Reactive power** | 🔵 RO | kVar | Blindleistung des Wechselrichters<br><sub>Inverter reactive power</sub> | ✅ |
| `39138` | **power factor** | 🔵 RO |  | Leistungsfaktor<br><sub>Power factor</sub> | ✅ |
| `39139` | **Grid frequency** | 🔵 RO | Hz | Netzfrequenz<br><sub>Grid frequency</sub> | ✅ |
| `39140` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39141` | **internal temperature** | 🔵 RO | ℃ | Innentemperatur des Wechselrichters<br><sub>Internal temperature of the inverter</sub> | ✅ |
| `39142` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39143` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39144` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39145` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39147` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39149` | **Cumulative power generation** | 🔵 RO | kWh | Erzeugte Energie seit Inbetriebnahme<br><sub>Cumulative energy generated</sub> | ✅ |
| `39151` | **Power generation on the day** | 🔵 RO | kWh | Erzeugte Energie heute<br><sub>Energy generated today</sub> | ✅ |
| `39153` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39154` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39156` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39157` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39158` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39160` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39161` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39162` | **[Energy storage module 1] Charge and discharge power \*** | 🔵 RO | W | Lade-/Entladeleistung des Speichers: positiv = laden, negativ = entladen<br><sub>Storage charge/discharge power: positive = charging, negative = discharging</sub> | ✅ |
| `39164` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39166` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39168` | **[Meter collection] Active power \*** | 🔵 RO | W | Leistung am Netzanschluss: positiv = Einspeisung, negativ = Netzbezug<br><sub>Power at the grid connection: positive = feed-in, negative = import</sub> | ✅ |
| `39170` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39171` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39172` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39200` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39201` | **EPS R Phase Voltage** | 🔵 RO | V | Notstrom-Ausgang (EPS): Spannung Phase R<br><sub>Backup output (EPS): voltage phase R</sub> | ✅ |
| `39202` | **EPS S Phase Voltage** | 🔵 RO | V | Notstrom-Ausgang (EPS): Spannung Phase S<br><sub>Backup output (EPS): voltage phase S</sub> | ✅ |
| `39203` | **EPS T Phase Voltage** | 🔵 RO | V | Notstrom-Ausgang (EPS): Spannung Phase T<br><sub>Backup output (EPS): voltage phase T</sub> | ✅ |
| `39204` | **EPS R Phase Current** | 🔵 RO | A | Notstrom-Ausgang (EPS): Strom Phase R<br><sub>Backup output (EPS): current phase R</sub> | ✅ |
| `39206` | **EPS S Phase Current** | 🔵 RO | A | Notstrom-Ausgang (EPS): Strom Phase S<br><sub>Backup output (EPS): current phase S</sub> | ✅ |
| `39208` | **EPS T Phase Current** | 🔵 RO | A | Notstrom-Ausgang (EPS): Strom Phase T<br><sub>Backup output (EPS): current phase T</sub> | ✅ |
| `39210` | **EPS R Phase Power** | 🔵 RO | W | Notstrom-Ausgang (EPS): Leistung Phase R<br><sub>Backup output (EPS): power phase R</sub> | ✅ |
| `39212` | **EPS S Phase Power** | 🔵 RO | W | Notstrom-Ausgang (EPS): Leistung Phase S<br><sub>Backup output (EPS): power phase S</sub> | ✅ |
| `39214` | **EPS T Phase Power** | 🔵 RO | W | Notstrom-Ausgang (EPS): Leistung Phase T<br><sub>Backup output (EPS): power phase T</sub> | ✅ |
| `39216` | **EPS Combined Power** | 🔵 RO | W | Notstrom-Ausgang (EPS): Gesamtleistung<br><sub>Backup output (EPS): total power</sub> | ✅ |
| `39218` | **EPS Frequency** | 🔵 RO | Hz | Notstrom-Ausgang (EPS): Frequenz<br><sub>Backup output (EPS): frequency</sub> | ✅ |
| `39219` | **Load R Phase Power** | 🔵 RO | W | Verbrauch im Haus: Leistung Phase R<br><sub>Load: power on phase R</sub> | ✅ |
| `39221` | **Load S Phase Power** | 🔵 RO | W | Verbrauch im Haus: Leistung Phase S<br><sub>Load: power on phase S</sub> | ✅ |
| `39223` | **Load T Phase Power** | 🔵 RO | W | Verbrauch im Haus: Leistung Phase T<br><sub>Load: power on phase T</sub> | ✅ |
| `39225` | **Load Combined Power** | 🔵 RO | W | Gesamter Verbrauch im Haus (aktuelle Leistung)<br><sub>Total load (current power)</sub> | ✅ |
| `39227` | **Battery1 Voltage** | 🔵 RO | V | Batterieanschluss 1: Spannung<br><sub>Battery port 1: voltage</sub> | ✅ |
| `39228` | **Battery1 Current** | 🔵 RO | A | Batterieanschluss 1: Strom<br><sub>Battery port 1: current</sub> | ✅ |
| `39230` | **Battery1 Power** | 🔵 RO | W | Batterieanschluss 1: Leistung<br><sub>Battery port 1: power</sub> | ✅ |
| `39232` | **Battery2 Voltage** | 🔵 RO | V | Batterieanschluss 2: Spannung<br><sub>Battery port 2: voltage</sub> | ✅ |
| `39233` | **Battery2 Current** | 🔵 RO | A | Batterieanschluss 2: Strom<br><sub>Battery port 2: current</sub> | ✅ |
| `39235` | **Battery2 Power** | 🔵 RO | W | Batterieanschluss 2: Leistung<br><sub>Battery port 2: power</sub> | ✅ |
| `39237` | **Battery Combined Power** | 🔵 RO | W | Gesamtleistung beider Batterieanschlüsse<br><sub>Combined power of both battery ports</sub> | ✅ |
| `39239` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39240` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39241` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39242` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39244` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39246` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39248` | **INV R Phase Active Power** | 🔵 RO | W | Wechselrichter: Wirkleistung Phase R<br><sub>Inverter: active power phase R</sub> | ✅ |
| `39250` | **INV S Phase Active Power** | 🔵 RO | W | Wechselrichter: Wirkleistung Phase S<br><sub>Inverter: active power phase S</sub> | ✅ |
| `39252` | **INV T Phase Active Power** | 🔵 RO | W | Wechselrichter: Wirkleistung Phase T<br><sub>Inverter: active power phase T</sub> | ✅ |
| `39254` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39256` | **INV R Phase Reactive Power** | 🔵 RO | Var | Wechselrichter: Blindleistung Phase R<br><sub>Inverter: reactive power phase R</sub> | ✅ |
| `39258` | **INV S Phase Reactive Power** | 🔵 RO | Var | Wechselrichter: Blindleistung Phase S<br><sub>Inverter: reactive power phase S</sub> | ✅ |
| `39260` | **INV T Phase Reactive Power** | 🔵 RO | Var | Wechselrichter: Blindleistung Phase T<br><sub>Inverter: reactive power phase T</sub> | ✅ |
| `39262` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39264` | **INV R Phase Apparent Power** | 🔵 RO | VA | Wechselrichter: Scheinleistung Phase R<br><sub>Inverter: apparent power phase R</sub> | ✅ |
| `39266` | **INV S Phase Apparent Power** | 🔵 RO | VA | Wechselrichter: Scheinleistung Phase S<br><sub>Inverter: apparent power phase S</sub> | ✅ |
| `39268` | **INV T Phase Apparent Power** | 🔵 RO | VA | Wechselrichter: Scheinleistung Phase T<br><sub>Inverter: apparent power phase T</sub> | ✅ |
| `39270` | **INV Combined Apparent Power** | 🔵 RO | VA | Wechselrichter: gesamte Scheinleistung<br><sub>Inverter: total apparent power</sub> | ✅ |
| `39272` | **INV Frequency R** | 🔵 RO | Hz | Wechselrichter: Ausgangsfrequenz Phase R<br><sub>Inverter: output frequency phase R</sub> | ✅ |
| `39273` | **INV Frequency S** | 🔵 RO | Hz | Wechselrichter: Ausgangsfrequenz Phase S<br><sub>Inverter: output frequency phase S</sub> | ✅ |
| `39274` | **INV Frequency T** | 🔵 RO | Hz | Wechselrichter: Ausgangsfrequenz Phase T<br><sub>Inverter: output frequency phase T</sub> | ✅ |
| `39275` | **Available Import Power** | 🔵 RO | W | Derzeit möglicher Netzbezug<br><sub>Currently available import power</sub> | ✅ |
| `39277` | **Available Export Power** | 🔵 RO | W | Derzeit mögliche Einspeisung<br><sub>Currently available export power</sub> | ✅ |
| `39279` | **PV1 Power** | 🔵 RO | W | Leistung von PV-Strang 1<br><sub>Power of PV string 1</sub> | ✅ |
| `39281` | **PV2 Power** | 🔵 RO | W | Leistung von PV-Strang 2<br><sub>Power of PV string 2</sub> | ✅ |
| `39283` | **PV3 Power** | 🔵 RO | W | Leistung von PV-Strang 3<br><sub>Power of PV string 3</sub> | ✅ |
| `39285` | **PV4 Power** | 🔵 RO | W | Leistung von PV-Strang 4<br><sub>Power of PV string 4</sub> | ✅ |
| `39327` | **MPPT1 Voltage** | 🔵 RO | V | Spannung von MPP-Tracker 1<br><sub>Voltage of MPP tracker 1</sub> | ✅ |
| `39328` | **MPPT1 Current** | 🔵 RO | A | Strom von MPP-Tracker 1<br><sub>Current of MPP tracker 1</sub> | ✅ |
| `39329` | **MPPT1 Power** | 🔵 RO | W | Leistung von MPP-Tracker 1<br><sub>Power of MPP tracker 1</sub> | ✅ |
| `39331` | **MPPT2 Voltage** | 🔵 RO | V | Spannung von MPP-Tracker 2<br><sub>Voltage of MPP tracker 2</sub> | ✅ |
| `39332` | **MPPT2 Current** | 🔵 RO | A | Strom von MPP-Tracker 2<br><sub>Current of MPP tracker 2</sub> | ✅ |
| `39333` | **MPPT2 Power** | 🔵 RO | W | Leistung von MPP-Tracker 2<br><sub>Power of MPP tracker 2</sub> | ✅ |
| `39335` | **MPPT3 Voltage** | 🔵 RO | V | Spannung von MPP-Tracker 3<br><sub>Voltage of MPP tracker 3</sub> | ✅ |
| `39336` | **MPPT3 Current** | 🔵 RO | A | Strom von MPP-Tracker 3<br><sub>Current of MPP tracker 3</sub> | ✅ |
| `39337` | **MPPT3 Power** | 🔵 RO | W | Leistung von MPP-Tracker 3<br><sub>Power of MPP tracker 3</sub> | ✅ |
| `39423` | **System SoC** | 🔵 RO | % | Ladestand des gesamten Speichersystems<br><sub>State of charge of the whole storage system</sub> |  |
| `39600` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> | ✅ |
| `39601` | **PV total power** | 🔵 RO | kWh | PV-Erzeugung, gesamt<br><sub>PV generation, total</sub> | ✅ |
| `39603` | **Total PV power today** | 🔵 RO | kWh | PV-Erzeugung, heute<br><sub>PV generation, today</sub> | ✅ |
| `39605` | **Total charging capacity** | 🔵 RO | kWh | In die Batterie geladene Energie, gesamt<br><sub>Energy charged into the battery, total</sub> | ✅ |
| `39607` | **Today’s total charging capacity** | 🔵 RO | kWh | In die Batterie geladene Energie, heute<br><sub>Energy charged into the battery, today</sub> | ✅ |
| `39609` | **Total discharge power** | 🔵 RO | kWh | Aus der Batterie entladene Energie, gesamt<br><sub>Energy discharged from the battery, total</sub> | ✅ |
| `39611` | **Today’s total discharge power** | 🔵 RO | kWh | Aus der Batterie entladene Energie, heute<br><sub>Energy discharged from the battery, today</sub> | ✅ |
| `39613` | **Total power of feeder network** | 🔵 RO | kWh | Ins Netz eingespeiste Energie, gesamt<br><sub>Energy fed into the grid, total</sub> | ✅ |
| `39615` | **Today’s total feeder power** | 🔵 RO | kWh | Ins Netz eingespeiste Energie, heute<br><sub>Energy fed into the grid, today</sub> | ✅ |
| `39617` | **Total power taken** | 🔵 RO | kWh | Aus dem Netz bezogene Energie, gesamt<br><sub>Energy drawn from the grid, total</sub> | ✅ |
| `39619` | **Today’s total electricity consumption** | 🔵 RO | kWh | Aus dem Netz bezogene Energie, heute<br><sub>Energy drawn from the grid, today</sub> | ✅ |
| `39621` | **Output total power** | 🔵 RO | kWh | Vom Wechselrichter ausgegebene Energie, gesamt<br><sub>Energy output by the inverter, total</sub> | ✅ |
| `39623` | **Total power output today** | 🔵 RO | kWh | Vom Wechselrichter ausgegebene Energie, heute<br><sub>Energy output by the inverter, today</sub> | ✅ |
| `39625` | **Enter total power** | 🔵 RO | kWh | In den Wechselrichter aufgenommene Energie, gesamt<br><sub>Energy taken in by the inverter, total</sub> | ✅ |
| `39627` | **Enter total power today** | 🔵 RO | kWh | In den Wechselrichter aufgenommene Energie, heute<br><sub>Energy taken in by the inverter, today</sub> | ✅ |
| `39629` | **Total load power** | 🔵 RO | kWh | Verbrauch im Haus, gesamt<br><sub>Load consumption, total</sub> | ✅ |
| `39631` | **Total load power today** | 🔵 RO | kWh | Verbrauch im Haus, heute<br><sub>Load consumption, today</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s6"></a>

## ⚠️ Gerätebefehle / Device commands

> [!CAUTION]
> Diese Befehle greifen direkt ins Gerät ein, z. B. Werkseinstellungen (45002). Nicht zum Ausprobieren.
> *These commands act directly on the device, e.g. factory reset. Do not try them out.*

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `45000` | **reserve** | 🔴 WO |  | Reserviert<br><sub>Reserved</sub> |  |
| `45001` | **reserve** | 🔴 WO |  | Reserviert<br><sub>Reserved</sub> |  |
| `45002` | **Factory Reset** | 🔴 WO |  | 1 schreiben setzt das Gerät auf Werkseinstellungen zurück. Vorsicht!<br><sub>Writing 1 resets the device to factory settings. Caution!</sub> |  |
| `45003` | **Battery power active** | 🔴 WO |  | 1 schreiben schaltet die Batterieleistung aktiv (nur H3 Smart)<br><sub>Writing 1 activates battery power (H3 Smart only)</sub> |  |
| `45004` | **reserve** | 🔴 WO |  | Reserviert<br><sub>Reserved</sub> |  |
| `45005` | **Battery power shut-dowm** | 🔴 WO |  | 1 schreiben schaltet die Batterieleistung ab (nur H3 Smart)<br><sub>Writing 1 shuts down battery power (H3 Smart only)</sub> |  |
| `45006` | **Battery power ON/OFF** | 🔵 RO |  | Batterie ein (1) oder aus (0)<br><sub>Battery power on (1) or off (0)</sub> |  |
| `45007` | **Battery Connect Enable** | 🟠 RW |  | Batterieverbindung freigeben: 0 = gesperrt, 1 = frei (nur H3 Smart)<br><sub>Enable battery connection: 0 = disabled, 1 = enabled (H3 Smart only)</sub> |  |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s7"></a>

## 🎮 Fernsteuerung und Grenzwerte / Remote control and limits

> [!NOTE]
> An einem E3 erprobt / tested on one E3 (46001–46004): Die Leistungsvorgabe griff erst beim zweiten Schreiben. Ohne Erneuerung ging sie nach Ablauf des Zeitlimits auf 0 W, die Fernsteuerung blieb aber eingeschaltet.
> *The power setpoint took effect on the second write. Without renewal it dropped to 0 W after the timeout, but remote control stayed enabled.*

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `46000` | **reserve** | 🔵 RO |  | Reserviert<br><sub>Reserved</sub> |  |
| `46001` | **Remote Control** | 🟠 RW |  | Fernsteuerung. Bit 0 = ein; Bit 1 = Zählrichtung (0 Erzeuger, 1 Verbraucher); Bit 2–3 = Ziel (00 AC, 01 Batterie, 10 Netz, 11 AC mit Netzvorrang)<br><sub>Remote control. Bit 0 = enable; bit 1 = sign convention (0 generator, 1 consumer); bits 2–3 = target (00 AC, 01 battery, 10 grid, 11 AC with grid first)</sub> | ✅ |
| `46002` | **Remote Timeout_Set** | 🟠 RW | s | Zeitlimit der Fernsteuerung<br><sub>Remote control timeout</sub> | ✅ |
| `46003` | **Remote Control Active Power Command** | 🟠 RW | W | Vorgabe der Wirkleistung bei Fernsteuerung<br><sub>Active power command for remote control</sub> | ✅ |
| `46005` | **Remote Control Reactive Power Command** | 🟠 RW | Var | Vorgabe der Blindleistung bei Fernsteuerung<br><sub>Reactive power command for remote control</sub> |  |
| `46007` | **Remote Timeout Countdown** | 🔵 RO | s | Restzeit bis zum Ende der Fernsteuerung<br><sub>Time left until remote control times out</sub> |  |
| `46018` | **Pwr_limit Bat_Up** | 🔵 RO | W | Maximal verfügbare Entladeleistung der Batterie<br><sub>Maximum available battery discharge power</sub> |  |
| `46020` | **Pwr_limit Bat_Dn** | 🔵 RO | W | Maximal verfügbare Ladeleistung der Batterie<br><sub>Maximum available battery charge power</sub> |  |
| `46500` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46501` | **Import Power Limit \*** | 🟠 RW | W | Grenze für den Netzbezug (Leistung)<br><sub>Grid import power limit</sub> |  |
| `46503` | **Threshold SOC \*** | 🟠 RW | % | Ladestand-Schwelle (laut Name; im Protokoll nicht näher erklärt)<br><sub>State of charge threshold (by name; not explained further)</sub> |  |
| `46504` | **Export P eak L imit \*** | 🟠 RW | W | Grenze für die Spitzenkappung (laut Name „Export Peak Limit“)<br><sub>Peak limit (named "Export Peak Limit")</sub> |  |
| `46506` | **ChrInLowIm port \*** | 🟠 RW |  | Netzbezug beim Laden im Niedertarif (laut Name)<br><sub>Grid import while charging at low tariff (by name)</sub> |  |
| `46507` | **ChrInLowTi me1-StartHo ur \*** | 🟠 RW |  | Niedertarif-Ladefenster 1: Startstunde<br><sub>Low-tariff charging window 1: start hour</sub> |  |
| `46508` | **ChrInLowTi me1-StartMi nute \*** | 🟠 RW |  | Niedertarif-Ladefenster 1: Startminute<br><sub>Low-tariff charging window 1: start minute</sub> |  |
| `46509` | **ChrInLowTi me1-EndHou r \*** | 🟠 RW |  | Niedertarif-Ladefenster 1: Endstunde<br><sub>Low-tariff charging window 1: end hour</sub> |  |
| `46510` | **ChrInLowTi me1-EndMin ute \*** | 🟠 RW |  | Niedertarif-Ladefenster 1: Endminute<br><sub>Low-tariff charging window 1: end minute</sub> |  |
| `46511` | **ChrInLowTi me2-StartHo ur \*** | 🟠 RW |  | Niedertarif-Ladefenster 2: Startstunde<br><sub>Low-tariff charging window 2: start hour</sub> |  |
| `46512` | **ChrInLowTi me2-StartMi nute \*** | 🟠 RW |  | Niedertarif-Ladefenster 2: Startminute<br><sub>Low-tariff charging window 2: start minute</sub> |  |
| `46513` | **ChrInLowTi me2 -EndHour \*** | 🟠 RW |  | Niedertarif-Ladefenster 2: Endstunde<br><sub>Low-tariff charging window 2: end hour</sub> |  |
| `46514` | **ChrInLowTi me2-EndMin ute \*** | 🟠 RW |  | Niedertarif-Ladefenster 2: Endminute<br><sub>Low-tariff charging window 2: end minute</sub> |  |
| `46601` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46602` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46603` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46604` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46605` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46606` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `46607` | **Battery maximum charging current \*** | 🟠 RW | A | Maximaler Ladestrom der Batterie (H3Pro: 0–50 A)<br><sub>Maximum battery charging current (H3Pro: 0–50 A)</sub> | ✅ |
| `46608` | **Battery maximum discharge current \*** | 🟠 RW | A | Maximaler Entladestrom der Batterie (H3Pro: 0–50 A)<br><sub>Maximum battery discharge current (H3Pro: 0–50 A)</sub> | ✅ |
| `46609` | **Minimum SoC \*** | 🟠 RW | % | Minimaler Ladestand (10–100 %)<br><sub>Minimum state of charge (10–100 %)</sub> | ✅ |
| `46610` | **Maximum SoC \*** | 🟠 RW | % | Maximaler Ladestand (10–100 %)<br><sub>Maximum state of charge (10–100 %)</sub> | ✅ |
| `46611` | **Minimum SoC OnGrid \*** | 🟠 RW | % | Minimaler Ladestand bei Netzbetrieb (10–100 %)<br><sub>Minimum state of charge while on grid (10–100 %)</sub> | ✅ |
| `46612` | **EPS Frequency Select \* _** | 🟠 RW |  | Frequenz des Notstrom-Ausgangs: 1 = 50 Hz, 2 = 60 Hz<br><sub>Backup output frequency: 1 = 50 Hz, 2 = 60 Hz</sub> |  |
| `46613` | **EPS Output \* _** | 🟠 RW |  | Notstrom-Ausgang: 0 = aus, 2 = EPS-Betrieb, 3 = USV-Betrieb<br><sub>Backup output: 0 = off, 2 = EPS mode, 3 = UPS mode</sub> |  |
| `46614` | **Balance Load \*** | 🟠 RW |  | Schieflast-Ausgleich: 0 = aus, 1 = ein<br><sub>Load balancing across phases: 0 = off, 1 = on</sub> |  |
| `46615` | **Balance Logic First \*** | 🟠 RW |  | Vorrang der Ausgleichslogik: 0 = aus, 1 = ein<br><sub>Balance logic first: 0 = off, 1 = on</sub> |  |
| `46616` | **Export Power L imit** | 🟠 RW | W | Grenze der Einspeiseleistung<br><sub>Export power limit</sub> |  |
| `46618` | **Import Current Limit** | 🟠 RW | A | Grenze für den Bezugsstrom<br><sub>Import current limit</sub> |  |
| `46619` | **Export Current Limit** | 🟠 RW | A | Grenze für den Einspeisestrom<br><sub>Export current limit</sub> |  |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s8"></a>

## 🕒 Zeitpläne / Time schedules

N = 1…24, Adresse = Basisadresse + 10×(N−1) / address = base address + 10×(N−1)

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `48000` | **Time Mode Flag** | 🟠 RW |  | Zeitplan-Betrieb: 0 = aus, 1 = ein<br><sub>Time period mode: 0 = off, 1 = on</sub> |  |
| `48001` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48002` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48003` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48004` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48005` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48006` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48007` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48008` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48009` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48010 + 10*(N-1)` | **Time Group ( N ) Disable / Enable** | 🟠 RW |  | Zeitfenster ein (1) oder aus (0)<br><sub>Time window enabled (1) or disabled (0)</sub> |  |
| `48011 + 10*(N-1)` | **Time Group ( N ) Start Time –Hour Minute** | 🟠 RW |  | Startzeit (High-Byte Stunde, Low-Byte Minute)<br><sub>Start time (high byte hour, low byte minute)</sub> |  |
| `48012 + 10*(N-1)` | **Time Group ( N ) End Time – Hour Minute** | 🟠 RW |  | Endzeit (High-Byte Stunde, Low-Byte Minute)<br><sub>End time (high byte hour, low byte minute)</sub> |  |
| `48013 + 10*(N-1)` | **Time Group ( N ) Work Mode** | 🟠 RW |  | Betriebsart im Fenster: 1 Eigenverbrauch, 2 Einspeisung zuerst, 3 Notreserve, 4 Spitzenkappung, 5 Kraftwerk, 6 Zwangsladen, 7 Zwangsentladen<br><sub>Mode in the window: 1 self-use, 2 feed-in first, 3 backup, 4 peak shaving, 5 power station, 6 force charge, 7 force discharge</sub> |  |
| `48014 + 10*(N-1)` | **Time Group ( N ) MaxSoC** | 🟠 RW | % | Maximaler Ladestand im Fenster<br><sub>Maximum state of charge in the window</sub> |  |
| ″ | **Time Group ( N ) MinSoC OnGrid** | 🟠 RW | % | Minimaler Ladestand am Netz im Fenster (selbes Register wie die Zeile darüber)<br><sub>Minimum on-grid state of charge in the window (same register as the row above)</sub> |  |
| `48015 + 10*(N-1)` | **Time Group ( N ) FDSOC** | 🟠 RW | % | Ziel-Ladestand beim Zwangsladen/-entladen<br><sub>Target state of charge for forced charge/discharge</sub> |  |
| `48016 + 10*(N-1)` | **Time Group ( N ) FDPWR** | 🟠 RW | W | Leistung beim Zwangsladen/-entladen<br><sub>Power for forced charge/discharge</sub> |  |
| `48017 + 10*(N-1)` | **Time Group ( N ) reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48018 + 10*(N-1)` | **Time Group ( N ) reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `48019 + 10*(N-1)` | **Time Group ( N ) reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>

<a id="s9"></a>

## ⚙️ Einstellungen / Settings

> [!WARNING]
> Vorsicht bei 49078 (Herunterfahren) und 49079 (Ländernorm).
> *Take care with 49078 (shutdown) and 49079 (grid code).*

| Adresse | Name | Zugriff | Einheit | Beschreibung / Description | HA |
|---:|---|:---:|:---:|---|:---:|
| `49000` | **System Time** | 🟠 RW |  | Systemzeit als Unix-Zeitstempel (Ortszeit)<br><sub>System time as Unix timestamp (local time)</sub> |  |
| `49002` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49003` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49004` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49005` | **[ Power Grid Scheduling ] None Power compensatio n (PF)** | 🟠 RW |  | Netzsteuerung: Vorgabe des Leistungsfaktors<br><sub>Grid scheduling: power factor setpoint</sub> |  |
| `49006` | **[Power Grid Scheduling] None Power compensatio n (Q/S)** | 🟠 RW |  | Netzsteuerung: Blindleistung als Anteil Q/S (−1 bis +1)<br><sub>Grid scheduling: reactive power as Q/S ratio (−1 to +1)</sub> |  |
| `49007` | **[Power grid dispatch] Active power percentage derating (0.1%)** | 🟠 RW | % | Netzbetreiber-Vorgabe: Wirkleistung prozentual drosseln<br><sub>Grid dispatch: active power derating in percent</sub> |  |
| `49008` | **[Power grid dispatch] Fixed Active power derated (W)** | 🟠 RW | W | Netzbetreiber-Vorgabe: Wirkleistung fest in Watt begrenzen<br><sub>Grid dispatch: fixed active power derating in watts</sub> |  |
| `49010` | **[Power grid dispatch] Night Reactive power compensatio n (kVar)** | 🟠 RW | kVar | Netzbetreiber-Vorgabe: Blindleistungsausgleich bei Nacht<br><sub>Grid dispatch: night-time reactive power compensation</sub> |  |
| `49012` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49033` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49054` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49075` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49076` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49077` | **Power on** | 🟠 RW |  | 1 schreiben schaltet den Wechselrichter ein. Status in 49228<br><sub>Writing 1 powers the inverter on. State in 49228</sub> | ✅ |
| `49078` | **Shut down** | 🟠 RW |  | 1 schreiben fährt den Wechselrichter herunter. Status in 49228<br><sub>Writing 1 shuts the inverter down. State in 49228</sub> | ✅ |
| `49079` | **Grid standard code** | 🟠 RW |  | Ländernorm für den Netzbetrieb. Zulassungsrelevant, nur durch Elektrofachkraft ändern<br><sub>Grid standard code. Relevant for approval, only a qualified electrician should change it</sub> | ✅ |
| `49080` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49082` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49084` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49086` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49087` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49088` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49089` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49130` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49132` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49134` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49136` | **Grid point power limit** | 🟠 RW | W | Leistungsgrenze am Netzanschlusspunkt<br><sub>Power limit at the grid connection point</sub> |  |
| `49138` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49139` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49140` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49141` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49143` | **reserve** | 🟠 RW |  | Reserviert<br><sub>Reserved</sub> |  |
| `49203` | **Work mode** | 🟠 RW |  | Betriebsart: 1 Eigenverbrauch, 2 Einspeisung zuerst, 3 Notreserve, 4 Spitzenkappung<br><sub>Work mode: 1 self-use, 2 feed-in first, 3 backup, 4 peak shaving</sub> | ✅ |
| `49206` | **DRM** | 🟠 RW | N / A | DRM (Fernabschaltung), nur nach australischer Norm<br><sub>DRM, only valid under Australian regulations</sub> |  |
| `49207` | **Meter1 /CT1** | 🟠 RW | N / A | Art von Zähler 1: 0 aus, 1 einphasiger Zähler, 2 Stromwandler, 3 dreiphasiger Zähler<br><sub>Type of meter 1: 0 off, 1 single-phase meter, 2 CT, 3 three-phase meter</sub> |  |
| `49208` | **Meter2 /CT2 \*** | 🟠 RW | N / A | Art von Zähler 2: 0 aus, 1 einphasiger Zähler, 2 Stromwandler, 3 dreiphasiger Zähler<br><sub>Type of meter 2: 0 off, 1 single-phase meter, 2 CT, 3 three-phase meter</sub> |  |
| `49209` | **BUZZER** | 🟠 RW | N / A | Summer ein (1) oder aus (0)<br><sub>Buzzer on (1) or off (0)</sub> | ✅ |
| `49210` | **MPPT Switch** | 🟠 RW | N / A | MPPT-Schalter ein/aus<br><sub>MPPT switch on/off</sub> |  |
| `49211` | **Relay1 Switch** | 🟠 RW |  | Relais 1 ein/aus<br><sub>Relay 1 on/off</sub> |  |
| `49212` | **Relay2 Switch** | 🟠 RW |  | Relais 2 ein/aus<br><sub>Relay 2 on/off</sub> |  |
| `49221` | **Brightness Level** | 🟠 RW | % | Helligkeit des Displays (0–100 %)<br><sub>Display brightness (0–100 %)</sub> | ✅ |
| `49222` | **Date-Year** | 🟠 RW |  | Uhr des Geräts: Jahr<br><sub>Device clock: year</sub> | ✅ |
| `49223` | **Date-Month** | 🟠 RW |  | Uhr des Geräts: Monat<br><sub>Device clock: month</sub> | ✅ |
| `49224` | **Date-Day** | 🟠 RW |  | Uhr des Geräts: Tag<br><sub>Device clock: day</sub> | ✅ |
| `49225` | **Time-Hour** | 🟠 RW |  | Uhr des Geräts: Stunde<br><sub>Device clock: hour</sub> | ✅ |
| `49226` | **Time-Minute** | 🟠 RW |  | Uhr des Geräts: Minute<br><sub>Device clock: minute</sub> | ✅ |
| `49227` | **Time-Secon d** | 🟠 RW |  | Uhr des Geräts: Sekunde<br><sub>Device clock: second</sub> | ✅ |
| `49228` | **System Power State** | 🔵 RO |  | Gerät eingeschaltet (1) oder ausgeschaltet (0)<br><sub>Device turned on (1) or off (0)</sub> | ✅ |
| `49229` | **Idle State** | 🟠 RW |  | Ruhezustand erlauben: 0 = nein, 1 = ja<br><sub>Idle state: 0 = disabled, 1 = enabled</sub> |  |
| `49230` | **Idle Loadpower Threshold** | 🟠 RW | W | Verbrauchsschwelle für den Ruhezustand (H3Pro: 100–600 W)<br><sub>Load threshold for idle state (H3Pro: 100–600 W)</sub> |  |
| `49231` | **Clear Idle Count** | 🔴 WO |  | 0 schreiben setzt den Ruhezustand-Zähler zurück<br><sub>Writing 0 clears the idle counter</sub> |  |
| `49232` | **Key Password** | 🟠 RW |  | Passwort für Tastensperre (im Protokoll nicht näher erklärt)<br><sub>Key password (not explained further)</sub> |  |
| `49240` | **Network status** | 🔵 RO |  | Netzwerk: 0 nicht verbunden, 1 unterbrochen, 2 verbunden<br><sub>Network: 0 not connected, 1 disconnection, 2 connected</sub> | ✅ |
| `49241` | **Ripple Control Enable** | 🟠 RW |  | Rundsteuersignal auswerten: 0 = nein, 1 = ja<br><sub>Ripple control: 0 = disabled, 1 = enabled</sub> |  |
| `49242` | **Trigger Signal** | 🔵 RO |  | Zustand der Schaltkontakte K1–K4 (ein Bit je Kontakt)<br><sub>State of trigger inputs K1–K4 (one bit each)</sub> | ✅ |
| `49243` | **K1 Power Ratio** | 🟠 RW | % | Leistungsanteil, wenn Kontakt K1 aktiv ist<br><sub>Power ratio while contact K1 is active</sub> |  |
| `49244` | **K2 Power Ratio** | 🟠 RW | % | Leistungsanteil, wenn Kontakt K2 aktiv ist<br><sub>Power ratio while contact K2 is active</sub> |  |
| `49245` | **K3 Power Ratio** | 🟠 RW | % | Leistungsanteil, wenn Kontakt K3 aktiv ist<br><sub>Power ratio while contact K3 is active</sub> |  |
| `49246` | **K4 Power** | 🟠 RW | % | Leistungsanteil für K4 (laut Protokoll reserviert)<br><sub>Power ratio for K4 (marked reserved)</sub> |  |
| `49247` | **OffGridMast er** | 🟠 RW |  | Verhalten ohne Netz: 0 = freier Modus, 1 = Master-Modus<br><sub>Off-grid role: 0 = free mode, 1 = master mode</sub> |  |
| `49248` | **Meter Compensatio n** | 🟠 RW | W | Korrekturwert für den Stromzähler (−500 bis 500 W)<br><sub>Meter compensation (−500 to 500 W)</sub> |  |
| `49249` | **GFCI Current** | 🔵 RO | A | Fehlerstrom (Fehlerstromüberwachung)<br><sub>Residual (GFCI) current</sub> | ✅ |

<p align="right"><a href="#-inhalt--contents">⬆️ Inhalt / Contents</a></p>
