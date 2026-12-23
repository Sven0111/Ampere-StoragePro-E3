"""Beschreibungen der Register (Attribut an jeder Entitaet)."""
from __future__ import annotations

from typing import Any

# Registeradresse -> (Deutsch, English). Grundlage: Modbus-Protokoll V1.05.03.00
DESCRIPTIONS: dict[int, tuple[str, str]] = {
    30000: (
        "Modellbezeichnung des Wechselrichters",
        "Inverter model name",
    ),
    30016: (
        "Seriennummer des Wechselrichters",
        "Inverter serial number",
    ),
    30032: (
        "Herstellerkennung",
        "Manufacturer ID",
    ),
    36001: (
        "Firmware-Version des Master-Prozessors",
        "Firmware version of the master processor",
    ),
    36002: (
        "Firmware-Version des Slave-Prozessors",
        "Firmware version of the slave processor",
    ),
    36003: (
        "Firmware-Version des Kommunikations-/Management-Moduls",
        "Firmware version of the manager module",
    ),
    36100: (
        "Seriennummer von Stromzähler 1",
        "Serial number of meter 1",
    ),
    36116: (
        "Herstellerkennung von Stromzähler 1",
        "Manufacturer ID of meter 1",
    ),
    36132: (
        "Typ von Stromzähler 1",
        "Type of meter 1",
    ),
    36148: (
        "Firmware-Version von Stromzähler 1",
        "Firmware version of meter 1",
    ),
    36200: (
        "Seriennummer von Stromzähler 2",
        "Serial number of meter 2",
    ),
    36216: (
        "Herstellerkennung von Stromzähler 2",
        "Manufacturer ID of meter 2",
    ),
    36232: (
        "Typ von Stromzähler 2",
        "Type of meter 2",
    ),
    36248: (
        "Firmware-Version von Stromzähler 2",
        "Firmware version of meter 2",
    ),
    37002: (
        "Batterie 1: Verbindungsstatus: 0 = nicht verbunden, 1 = verbunden",
        "Battery 1: Connection status: 0 = offline, 1 = online",
    ),
    37003: (
        "Batterie 1: Firmware-Version der Batteriesteuerung (Master)",
        "Battery 1: Firmware version of the battery master controller",
    ),
    37004: (
        "Batterie 1: Typ der Batteriesteuerung (Master)",
        "Battery 1: Type of the battery master controller",
    ),
    37005: (
        "Batterie 1: Seriennummer der Batteriesteuerung (Master)",
        "Battery 1: Serial number of the battery master controller",
    ),
    37032: (
        "Batterie 1: Anzahl der Batteriemodule (Slaves), 1 bis 32",
        "Battery 1: Number of battery modules (slaves), 1 to 32",
    ),
    37033: (
        "Batterie 1: Firmware-Version von Batteriemodul 1",
        "Battery 1: Firmware version of battery module 1",
    ),
    37034: (
        "Batterie 1: Firmware-Version von Batteriemodul 2 (Module 3–32 folgen fortlaufend)",
        "Battery 1: Firmware version of battery module 2 (modules 3–32 follow on)",
    ),
    37097: (
        "Batterie 1: Seriennummer von Batteriemodul 1; Modul n: Startadresse + 16×(n−1)",
        "Battery 1: Serial number of battery module 1; module n: start address + 16×(n−1)",
    ),
    37113: (
        "Batterie 1: Seriennummer von Batteriemodul 2",
        "Battery 1: Serial number of battery module 2",
    ),
    37609: (
        "Batterie 1: Spannung der Batterie",
        "Battery 1: Battery voltage",
    ),
    37610: (
        "Batterie 1: Strom der Batterie",
        "Battery 1: Battery current",
    ),
    37611: (
        "Batterie 1: Umgebungstemperatur der Batterie",
        "Battery 1: Battery ambient temperature",
    ),
    37612: (
        "Batterie 1: Ladestand in Prozent",
        "Battery 1: State of charge in percent",
    ),
    37617: (
        "Batterie 1: Höchste Temperatur in der Batterie",
        "Battery 1: Highest temperature inside the battery",
    ),
    37618: (
        "Batterie 1: Niedrigste Temperatur in der Batterie",
        "Battery 1: Lowest temperature inside the battery",
    ),
    37619: (
        "Batterie 1: Höchste Zellspannung",
        "Battery 1: Highest cell voltage",
    ),
    37620: (
        "Batterie 1: Niedrigste Zellspannung",
        "Battery 1: Lowest cell voltage",
    ),
    37624: (
        "Batterie 1: Gesundheitszustand (Restkapazität gegenüber neu)",
        "Battery 1: State of health (remaining capacity compared with new)",
    ),
    37626: (
        "Batterie 1: Fehlerbits, Gruppe 1",
        "Battery 1: fault bits, group 1",
    ),
    37627: (
        "Batterie 1: Fehlerbits, Gruppe 2",
        "Battery 1: fault bits, group 2",
    ),
    37628: (
        "Batterie 1: Fehlerbits, Gruppe 3",
        "Battery 1: fault bits, group 3",
    ),
    37629: (
        "Batterie 1: Fehlerbits, Gruppe 4",
        "Battery 1: fault bits, group 4",
    ),
    37630: (
        "Batterie 1: Fehlerbits, Gruppe 5",
        "Battery 1: fault bits, group 5",
    ),
    37631: (
        "Batterie 1: Fehlerbits, Gruppe 6",
        "Battery 1: fault bits, group 6",
    ),
    37632: (
        "Batterie 1: Laut Protokoll verbleibende Energie. Am Gerät beobachtet: passt eher zur nutzbaren Gesamtkapazität als zur Restladung",
        "Battery 1: Remaining energy according to the protocol. Observed on the device: looks more like usable total capacity than remaining charge",
    ),
    37633: (
        "Batterie 1: Kapazität bei Vollladung",
        "Battery 1: Full charge capacity",
    ),
    37634: (
        "Batterie 1: Reserviert",
        "Battery 1: Reserved",
    ),
    37635: (
        "Batterie 1: Nennenergie laut Auslegung",
        "Battery 1: Design energy",
    ),
    37636: (
        "Batterie 1: 1 = Batterie soll zwangsgeladen werden, bis der Status zurückgesetzt wird",
        "Battery 1: 1 = battery requests forced charging until the status is reset",
    ),
    37700: (
        "Batterie 2: Verbindungsstatus: 0 = nicht verbunden, 1 = verbunden",
        "Battery 2: Connection status: 0 = offline, 1 = online",
    ),
    37701: (
        "Batterie 2: Firmware-Version der Batteriesteuerung (Master)",
        "Battery 2: Firmware version of the battery master controller",
    ),
    37702: (
        "Batterie 2: Typ der Batteriesteuerung (Master)",
        "Battery 2: Type of the battery master controller",
    ),
    37703: (
        "Batterie 2: Seriennummer der Batteriesteuerung (Master)",
        "Battery 2: Serial number of the battery master controller",
    ),
    37730: (
        "Batterie 2: Anzahl der Batteriemodule (Slaves), 1 bis 32",
        "Battery 2: Number of battery modules (slaves), 1 to 32",
    ),
    37731: (
        "Batterie 2: Firmware-Version von Batteriemodul 1",
        "Battery 2: Firmware version of battery module 1",
    ),
    37732: (
        "Batterie 2: Firmware-Version von Batteriemodul 2 (Module 3–32 folgen fortlaufend)",
        "Battery 2: Firmware version of battery module 2 (modules 3–32 follow on)",
    ),
    37795: (
        "Batterie 2: Seriennummer von Batteriemodul 1; Modul n: Startadresse + 16×(n−1)",
        "Battery 2: Serial number of battery module 1; module n: start address + 16×(n−1)",
    ),
    37811: (
        "Batterie 2: Seriennummer von Batteriemodul 2",
        "Battery 2: Serial number of battery module 2",
    ),
    38307: (
        "Batterie 2: Spannung der Batterie",
        "Battery 2: Battery voltage",
    ),
    38308: (
        "Batterie 2: Strom der Batterie",
        "Battery 2: Battery current",
    ),
    38309: (
        "Batterie 2: Umgebungstemperatur der Batterie",
        "Battery 2: Battery ambient temperature",
    ),
    38310: (
        "Batterie 2: Ladestand in Prozent",
        "Battery 2: State of charge in percent",
    ),
    38315: (
        "Batterie 2: Höchste Temperatur in der Batterie",
        "Battery 2: Highest temperature inside the battery",
    ),
    38316: (
        "Batterie 2: Niedrigste Temperatur in der Batterie",
        "Battery 2: Lowest temperature inside the battery",
    ),
    38317: (
        "Batterie 2: Höchste Zellspannung",
        "Battery 2: Highest cell voltage",
    ),
    38318: (
        "Batterie 2: Niedrigste Zellspannung",
        "Battery 2: Lowest cell voltage",
    ),
    38322: (
        "Batterie 2: Gesundheitszustand (Restkapazität gegenüber neu)",
        "Battery 2: State of health (remaining capacity compared with new)",
    ),
    38324: (
        "Batterie 2: Fehlerbits, Gruppe 1",
        "Battery 2: fault bits, group 1",
    ),
    38325: (
        "Batterie 2: Fehlerbits, Gruppe 2",
        "Battery 2: fault bits, group 2",
    ),
    38326: (
        "Batterie 2: Fehlerbits, Gruppe 3",
        "Battery 2: fault bits, group 3",
    ),
    38327: (
        "Batterie 2: Fehlerbits, Gruppe 4",
        "Battery 2: fault bits, group 4",
    ),
    38328: (
        "Batterie 2: Fehlerbits, Gruppe 5",
        "Battery 2: fault bits, group 5",
    ),
    38329: (
        "Batterie 2: Fehlerbits, Gruppe 6",
        "Battery 2: fault bits, group 6",
    ),
    38330: (
        "Batterie 2: Laut Protokoll verbleibende Energie. Am Gerät beobachtet: passt eher zur nutzbaren Gesamtkapazität als zur Restladung",
        "Battery 2: Remaining energy according to the protocol. Observed on the device: looks more like usable total capacity than remaining charge",
    ),
    38331: (
        "Batterie 2: Kapazität bei Vollladung",
        "Battery 2: Full charge capacity",
    ),
    38332: (
        "Batterie 2: Reserviert",
        "Battery 2: Reserved",
    ),
    38333: (
        "Batterie 2: Nennenergie laut Auslegung",
        "Battery 2: Design energy",
    ),
    38334: (
        "Batterie 2: 1 = Batterie soll zwangsgeladen werden, bis der Status zurückgesetzt wird",
        "Battery 2: 1 = battery requests forced charging until the status is reset",
    ),
    38801: (
        "Zähler/Stromwandler 1: 0 = getrennt, 1 = verbunden",
        "Meter/CT 1: 0 = disconnected, 1 = connected",
    ),
    38802: (
        "Zähler/Stromwandler 1: Spannung auf Phase R",
        "Meter/CT 1: voltage on phase R",
    ),
    38804: (
        "Zähler/Stromwandler 1: Spannung auf Phase S",
        "Meter/CT 1: voltage on phase S",
    ),
    38806: (
        "Zähler/Stromwandler 1: Spannung auf Phase T",
        "Meter/CT 1: voltage on phase T",
    ),
    38808: (
        "Zähler/Stromwandler 1: Strom auf Phase R",
        "Meter/CT 1: current on phase R",
    ),
    38810: (
        "Zähler/Stromwandler 1: Strom auf Phase S",
        "Meter/CT 1: current on phase S",
    ),
    38812: (
        "Zähler/Stromwandler 1: Strom auf Phase T",
        "Meter/CT 1: current on phase T",
    ),
    38814: (
        "Zähler/Stromwandler 1: Wirkleistung, Summe aller Phasen",
        "Meter/CT 1: active power, total of all phases",
    ),
    38816: (
        "Zähler/Stromwandler 1: Wirkleistung auf Phase R",
        "Meter/CT 1: active power on phase R",
    ),
    38818: (
        "Zähler/Stromwandler 1: Wirkleistung auf Phase S",
        "Meter/CT 1: active power on phase S",
    ),
    38820: (
        "Zähler/Stromwandler 1: Wirkleistung auf Phase T",
        "Meter/CT 1: active power on phase T",
    ),
    38822: (
        "Zähler/Stromwandler 1: Blindleistung, Summe aller Phasen",
        "Meter/CT 1: reactive power, total of all phases",
    ),
    38824: (
        "Zähler/Stromwandler 1: Blindleistung auf Phase R",
        "Meter/CT 1: reactive power on phase R",
    ),
    38826: (
        "Zähler/Stromwandler 1: Blindleistung auf Phase S",
        "Meter/CT 1: reactive power on phase S",
    ),
    38828: (
        "Zähler/Stromwandler 1: Blindleistung auf Phase T",
        "Meter/CT 1: reactive power on phase T",
    ),
    38830: (
        "Zähler/Stromwandler 1: Scheinleistung, Summe aller Phasen",
        "Meter/CT 1: apparent power, total of all phases",
    ),
    38832: (
        "Zähler/Stromwandler 1: Scheinleistung auf Phase R",
        "Meter/CT 1: apparent power on phase R",
    ),
    38834: (
        "Zähler/Stromwandler 1: Scheinleistung auf Phase S",
        "Meter/CT 1: apparent power on phase S",
    ),
    38836: (
        "Zähler/Stromwandler 1: Scheinleistung auf Phase T",
        "Meter/CT 1: apparent power on phase T",
    ),
    38838: (
        "Zähler/Stromwandler 1: Leistungsfaktor, Summe aller Phasen",
        "Meter/CT 1: power factor, total of all phases",
    ),
    38840: (
        "Zähler/Stromwandler 1: Leistungsfaktor auf Phase R",
        "Meter/CT 1: power factor on phase R",
    ),
    38842: (
        "Zähler/Stromwandler 1: Leistungsfaktor auf Phase S",
        "Meter/CT 1: power factor on phase S",
    ),
    38844: (
        "Zähler/Stromwandler 1: Leistungsfaktor auf Phase T",
        "Meter/CT 1: power factor on phase T",
    ),
    38846: (
        "Zähler/Stromwandler 1: Netzfrequenz",
        "Meter/CT 1: grid frequency",
    ),
    38901: (
        "Zähler/Stromwandler 2: 0 = getrennt, 1 = verbunden",
        "Meter/CT 2: 0 = disconnected, 1 = connected",
    ),
    38902: (
        "Zähler/Stromwandler 2: Spannung auf Phase R",
        "Meter/CT 2: voltage on phase R",
    ),
    38904: (
        "Zähler/Stromwandler 2: Spannung auf Phase S",
        "Meter/CT 2: voltage on phase S",
    ),
    38906: (
        "Zähler/Stromwandler 2: Spannung auf Phase T",
        "Meter/CT 2: voltage on phase T",
    ),
    38908: (
        "Zähler/Stromwandler 2: Strom auf Phase R",
        "Meter/CT 2: current on phase R",
    ),
    38910: (
        "Zähler/Stromwandler 2: Strom auf Phase S",
        "Meter/CT 2: current on phase S",
    ),
    38912: (
        "Zähler/Stromwandler 2: Strom auf Phase T",
        "Meter/CT 2: current on phase T",
    ),
    38914: (
        "Zähler/Stromwandler 2: Wirkleistung, Summe aller Phasen",
        "Meter/CT 2: active power, total of all phases",
    ),
    38916: (
        "Zähler/Stromwandler 2: Wirkleistung auf Phase R",
        "Meter/CT 2: active power on phase R",
    ),
    38918: (
        "Zähler/Stromwandler 2: Wirkleistung auf Phase S",
        "Meter/CT 2: active power on phase S",
    ),
    38920: (
        "Zähler/Stromwandler 2: Wirkleistung auf Phase T",
        "Meter/CT 2: active power on phase T",
    ),
    38922: (
        "Zähler/Stromwandler 2: Blindleistung, Summe aller Phasen",
        "Meter/CT 2: reactive power, total of all phases",
    ),
    38924: (
        "Zähler/Stromwandler 2: Blindleistung auf Phase R",
        "Meter/CT 2: reactive power on phase R",
    ),
    38926: (
        "Zähler/Stromwandler 2: Blindleistung auf Phase S",
        "Meter/CT 2: reactive power on phase S",
    ),
    38928: (
        "Zähler/Stromwandler 2: Blindleistung auf Phase T",
        "Meter/CT 2: reactive power on phase T",
    ),
    38930: (
        "Zähler/Stromwandler 2: Scheinleistung, Summe aller Phasen",
        "Meter/CT 2: apparent power, total of all phases",
    ),
    38932: (
        "Zähler/Stromwandler 2: Scheinleistung auf Phase R",
        "Meter/CT 2: apparent power on phase R",
    ),
    38934: (
        "Zähler/Stromwandler 2: Scheinleistung auf Phase S",
        "Meter/CT 2: apparent power on phase S",
    ),
    38936: (
        "Zähler/Stromwandler 2: Scheinleistung auf Phase T",
        "Meter/CT 2: apparent power on phase T",
    ),
    38938: (
        "Zähler/Stromwandler 2: Leistungsfaktor, Summe aller Phasen",
        "Meter/CT 2: power factor, total of all phases",
    ),
    38940: (
        "Zähler/Stromwandler 2: Leistungsfaktor auf Phase R",
        "Meter/CT 2: power factor on phase R",
    ),
    38942: (
        "Zähler/Stromwandler 2: Leistungsfaktor auf Phase S",
        "Meter/CT 2: power factor on phase S",
    ),
    38944: (
        "Zähler/Stromwandler 2: Leistungsfaktor auf Phase T",
        "Meter/CT 2: power factor on phase T",
    ),
    38946: (
        "Zähler/Stromwandler 2: Netzfrequenz",
        "Meter/CT 2: grid frequency",
    ),
    39000: (
        "Version des Modbus-Protokolls, das das Gerät spricht (0x01020304 = V1.02.03.04)",
        "Modbus protocol version spoken by the device (0x01020304 = V1.02.03.04)",
    ),
    39002: (
        "Modellbezeichnung",
        "Model name",
    ),
    39018: (
        "Seriennummer",
        "Serial number",
    ),
    39034: (
        "Teilenummer",
        "Part number",
    ),
    39050: (
        "Modellkennung",
        "Model ID",
    ),
    39051: (
        "Anzahl der PV-Stränge",
        "Number of PV strings",
    ),
    39052: (
        "Anzahl der MPP-Tracker",
        "Number of MPP trackers",
    ),
    39053: (
        "Nennleistung",
        "Rated power",
    ),
    39055: (
        "Maximale Wirkleistung",
        "Maximum active power",
    ),
    39057: (
        "Maximale Scheinleistung",
        "Maximum apparent power",
    ),
    39059: (
        "Maximale Blindleistung bei Einspeisung ins Netz",
        "Maximum reactive power fed into the grid",
    ),
    39061: (
        "Maximale Blindleistung bei Bezug aus dem Netz",
        "Maximum reactive power drawn from the grid",
    ),
    39063: (
        "Betriebsstatus als Bits: Bit 0 = Standby, Bit 2 = Betrieb, Bit 6 = Fehler",
        "Operating status bits: bit 0 = standby, bit 2 = operating, bit 6 = fault",
    ),
    39064: (
        "Reserviert",
        "Reserved",
    ),
    39065: (
        "Netzstatus: Bit 0 = Inselbetrieb (ohne Netz)",
        "Grid status: bit 0 = off-grid",
    ),
    39067: (
        "Alarme des Wechselrichters, Gruppe 1; „OK“ = kein Alarm",
        "Inverter alarms, group 1; \"OK\" = no alarm",
    ),
    39068: (
        "Alarme des Wechselrichters, Gruppe 2; „OK“ = kein Alarm",
        "Inverter alarms, group 2; \"OK\" = no alarm",
    ),
    39069: (
        "Alarme des Wechselrichters, Gruppe 3; „OK“ = kein Alarm",
        "Inverter alarms, group 3; \"OK\" = no alarm",
    ),
    39070: (
        "Spannung von PV-Strang 1",
        "Voltage of PV string 1",
    ),
    39071: (
        "Strom von PV-Strang 1",
        "Current of PV string 1",
    ),
    39072: (
        "Spannung von PV-Strang 2",
        "Voltage of PV string 2",
    ),
    39073: (
        "Strom von PV-Strang 2",
        "Current of PV string 2",
    ),
    39074: (
        "Spannung von PV-Strang 3",
        "Voltage of PV string 3",
    ),
    39075: (
        "Strom von PV-Strang 3",
        "Current of PV string 3",
    ),
    39076: (
        "Spannung von PV-Strang 4",
        "Voltage of PV string 4",
    ),
    39077: (
        "Strom von PV-Strang 4",
        "Current of PV string 4",
    ),
    39118: (
        "Gesamte PV-Eingangsleistung",
        "Total PV input power",
    ),
    39120: (
        "Reserviert",
        "Reserved",
    ),
    39121: (
        "Reserviert",
        "Reserved",
    ),
    39122: (
        "Reserviert",
        "Reserved",
    ),
    39123: (
        "Netzspannung Phase R",
        "Grid voltage phase R",
    ),
    39124: (
        "Netzspannung Phase S",
        "Grid voltage phase S",
    ),
    39125: (
        "Netzspannung Phase T",
        "Grid voltage phase T",
    ),
    39126: (
        "Strom des Wechselrichters auf Phase R",
        "Inverter current on phase R",
    ),
    39128: (
        "Strom des Wechselrichters auf Phase S",
        "Inverter current on phase S",
    ),
    39130: (
        "Strom des Wechselrichters auf Phase T",
        "Inverter current on phase T",
    ),
    39132: (
        "Reserviert",
        "Reserved",
    ),
    39134: (
        "Wirkleistung des Wechselrichters",
        "Inverter active power",
    ),
    39136: (
        "Blindleistung des Wechselrichters",
        "Inverter reactive power",
    ),
    39138: (
        "Leistungsfaktor",
        "Power factor",
    ),
    39139: (
        "Netzfrequenz",
        "Grid frequency",
    ),
    39140: (
        "Reserviert",
        "Reserved",
    ),
    39141: (
        "Innentemperatur des Wechselrichters",
        "Internal temperature of the inverter",
    ),
    39142: (
        "Reserviert",
        "Reserved",
    ),
    39143: (
        "Reserviert",
        "Reserved",
    ),
    39144: (
        "Reserviert",
        "Reserved",
    ),
    39145: (
        "Reserviert",
        "Reserved",
    ),
    39147: (
        "Reserviert",
        "Reserved",
    ),
    39149: (
        "Erzeugte Energie seit Inbetriebnahme",
        "Cumulative energy generated",
    ),
    39151: (
        "Erzeugte Energie heute",
        "Energy generated today",
    ),
    39153: (
        "Reserviert",
        "Reserved",
    ),
    39154: (
        "Reserviert",
        "Reserved",
    ),
    39156: (
        "Reserviert",
        "Reserved",
    ),
    39157: (
        "Reserviert",
        "Reserved",
    ),
    39158: (
        "Reserviert",
        "Reserved",
    ),
    39160: (
        "Reserviert",
        "Reserved",
    ),
    39161: (
        "Reserviert",
        "Reserved",
    ),
    39162: (
        "Lade-/Entladeleistung des Speichers: positiv = laden, negativ = entladen",
        "Storage charge/discharge power: positive = charging, negative = discharging",
    ),
    39164: (
        "Reserviert",
        "Reserved",
    ),
    39166: (
        "Reserviert",
        "Reserved",
    ),
    39168: (
        "Leistung am Netzanschluss: positiv = Einspeisung, negativ = Netzbezug",
        "Power at the grid connection: positive = feed-in, negative = import",
    ),
    39170: (
        "Reserviert",
        "Reserved",
    ),
    39171: (
        "Reserviert",
        "Reserved",
    ),
    39172: (
        "Reserviert",
        "Reserved",
    ),
    39200: (
        "Reserviert",
        "Reserved",
    ),
    39201: (
        "Notstrom-Ausgang (EPS): Spannung Phase R",
        "Backup output (EPS): voltage phase R",
    ),
    39202: (
        "Notstrom-Ausgang (EPS): Spannung Phase S",
        "Backup output (EPS): voltage phase S",
    ),
    39203: (
        "Notstrom-Ausgang (EPS): Spannung Phase T",
        "Backup output (EPS): voltage phase T",
    ),
    39204: (
        "Notstrom-Ausgang (EPS): Strom Phase R",
        "Backup output (EPS): current phase R",
    ),
    39206: (
        "Notstrom-Ausgang (EPS): Strom Phase S",
        "Backup output (EPS): current phase S",
    ),
    39208: (
        "Notstrom-Ausgang (EPS): Strom Phase T",
        "Backup output (EPS): current phase T",
    ),
    39210: (
        "Notstrom-Ausgang (EPS): Leistung Phase R",
        "Backup output (EPS): power phase R",
    ),
    39212: (
        "Notstrom-Ausgang (EPS): Leistung Phase S",
        "Backup output (EPS): power phase S",
    ),
    39214: (
        "Notstrom-Ausgang (EPS): Leistung Phase T",
        "Backup output (EPS): power phase T",
    ),
    39216: (
        "Notstrom-Ausgang (EPS): Gesamtleistung",
        "Backup output (EPS): total power",
    ),
    39218: (
        "Notstrom-Ausgang (EPS): Frequenz",
        "Backup output (EPS): frequency",
    ),
    39219: (
        "Verbrauch im Haus: Leistung Phase R",
        "Load: power on phase R",
    ),
    39221: (
        "Verbrauch im Haus: Leistung Phase S",
        "Load: power on phase S",
    ),
    39223: (
        "Verbrauch im Haus: Leistung Phase T",
        "Load: power on phase T",
    ),
    39225: (
        "Gesamter Verbrauch im Haus (aktuelle Leistung)",
        "Total load (current power)",
    ),
    39227: (
        "Batterieanschluss 1: Spannung",
        "Battery port 1: voltage",
    ),
    39228: (
        "Batterieanschluss 1: Strom",
        "Battery port 1: current",
    ),
    39230: (
        "Batterieanschluss 1: Leistung",
        "Battery port 1: power",
    ),
    39232: (
        "Batterieanschluss 2: Spannung",
        "Battery port 2: voltage",
    ),
    39233: (
        "Batterieanschluss 2: Strom",
        "Battery port 2: current",
    ),
    39235: (
        "Batterieanschluss 2: Leistung",
        "Battery port 2: power",
    ),
    39237: (
        "Gesamtleistung beider Batterieanschlüsse",
        "Combined power of both battery ports",
    ),
    39239: (
        "Reserviert",
        "Reserved",
    ),
    39240: (
        "Reserviert",
        "Reserved",
    ),
    39241: (
        "Reserviert",
        "Reserved",
    ),
    39242: (
        "Reserviert",
        "Reserved",
    ),
    39244: (
        "Reserviert",
        "Reserved",
    ),
    39246: (
        "Reserviert",
        "Reserved",
    ),
    39248: (
        "Wechselrichter: Wirkleistung Phase R",
        "Inverter: active power phase R",
    ),
    39250: (
        "Wechselrichter: Wirkleistung Phase S",
        "Inverter: active power phase S",
    ),
    39252: (
        "Wechselrichter: Wirkleistung Phase T",
        "Inverter: active power phase T",
    ),
    39254: (
        "Reserviert",
        "Reserved",
    ),
    39256: (
        "Wechselrichter: Blindleistung Phase R",
        "Inverter: reactive power phase R",
    ),
    39258: (
        "Wechselrichter: Blindleistung Phase S",
        "Inverter: reactive power phase S",
    ),
    39260: (
        "Wechselrichter: Blindleistung Phase T",
        "Inverter: reactive power phase T",
    ),
    39262: (
        "Reserviert",
        "Reserved",
    ),
    39264: (
        "Wechselrichter: Scheinleistung Phase R",
        "Inverter: apparent power phase R",
    ),
    39266: (
        "Wechselrichter: Scheinleistung Phase S",
        "Inverter: apparent power phase S",
    ),
    39268: (
        "Wechselrichter: Scheinleistung Phase T",
        "Inverter: apparent power phase T",
    ),
    39270: (
        "Wechselrichter: gesamte Scheinleistung",
        "Inverter: total apparent power",
    ),
    39272: (
        "Wechselrichter: Ausgangsfrequenz Phase R",
        "Inverter: output frequency phase R",
    ),
    39273: (
        "Wechselrichter: Ausgangsfrequenz Phase S",
        "Inverter: output frequency phase S",
    ),
    39274: (
        "Wechselrichter: Ausgangsfrequenz Phase T",
        "Inverter: output frequency phase T",
    ),
    39275: (
        "Derzeit möglicher Netzbezug",
        "Currently available import power",
    ),
    39277: (
        "Derzeit mögliche Einspeisung",
        "Currently available export power",
    ),
    39279: (
        "Leistung von PV-Strang 1",
        "Power of PV string 1",
    ),
    39281: (
        "Leistung von PV-Strang 2",
        "Power of PV string 2",
    ),
    39283: (
        "Leistung von PV-Strang 3",
        "Power of PV string 3",
    ),
    39285: (
        "Leistung von PV-Strang 4",
        "Power of PV string 4",
    ),
    39327: (
        "Spannung von MPP-Tracker 1",
        "Voltage of MPP tracker 1",
    ),
    39328: (
        "Strom von MPP-Tracker 1",
        "Current of MPP tracker 1",
    ),
    39329: (
        "Leistung von MPP-Tracker 1",
        "Power of MPP tracker 1",
    ),
    39331: (
        "Spannung von MPP-Tracker 2",
        "Voltage of MPP tracker 2",
    ),
    39332: (
        "Strom von MPP-Tracker 2",
        "Current of MPP tracker 2",
    ),
    39333: (
        "Leistung von MPP-Tracker 2",
        "Power of MPP tracker 2",
    ),
    39335: (
        "Spannung von MPP-Tracker 3",
        "Voltage of MPP tracker 3",
    ),
    39336: (
        "Strom von MPP-Tracker 3",
        "Current of MPP tracker 3",
    ),
    39337: (
        "Leistung von MPP-Tracker 3",
        "Power of MPP tracker 3",
    ),
    39600: (
        "Reserviert",
        "Reserved",
    ),
    39601: (
        "PV-Erzeugung, gesamt",
        "PV generation, total",
    ),
    39603: (
        "PV-Erzeugung, heute",
        "PV generation, today",
    ),
    39605: (
        "In die Batterie geladene Energie, gesamt",
        "Energy charged into the battery, total",
    ),
    39607: (
        "In die Batterie geladene Energie, heute",
        "Energy charged into the battery, today",
    ),
    39609: (
        "Aus der Batterie entladene Energie, gesamt",
        "Energy discharged from the battery, total",
    ),
    39611: (
        "Aus der Batterie entladene Energie, heute",
        "Energy discharged from the battery, today",
    ),
    39613: (
        "Ins Netz eingespeiste Energie, gesamt",
        "Energy fed into the grid, total",
    ),
    39615: (
        "Ins Netz eingespeiste Energie, heute",
        "Energy fed into the grid, today",
    ),
    39617: (
        "Aus dem Netz bezogene Energie, gesamt",
        "Energy drawn from the grid, total",
    ),
    39619: (
        "Aus dem Netz bezogene Energie, heute",
        "Energy drawn from the grid, today",
    ),
    39621: (
        "Vom Wechselrichter ausgegebene Energie, gesamt",
        "Energy output by the inverter, total",
    ),
    39623: (
        "Vom Wechselrichter ausgegebene Energie, heute",
        "Energy output by the inverter, today",
    ),
    39625: (
        "In den Wechselrichter aufgenommene Energie, gesamt",
        "Energy taken in by the inverter, total",
    ),
    39627: (
        "In den Wechselrichter aufgenommene Energie, heute",
        "Energy taken in by the inverter, today",
    ),
    39629: (
        "Verbrauch im Haus, gesamt",
        "Load consumption, total",
    ),
    39631: (
        "Verbrauch im Haus, heute",
        "Load consumption, today",
    ),
    46607: (
        "Maximaler Ladestrom der Batterie (0–50 A)",
        "Maximum battery charging current (0–50 A)",
    ),
    46608: (
        "Maximaler Entladestrom der Batterie (0–50 A)",
        "Maximum battery discharge current (0–50 A)",
    ),
    46609: (
        "Minimaler Ladestand (10–100 %)",
        "Minimum state of charge (10–100 %)",
    ),
    46610: (
        "Maximaler Ladestand (10–100 %)",
        "Maximum state of charge (10–100 %)",
    ),
    46611: (
        "Minimaler Ladestand bei Netzbetrieb (10–100 %)",
        "Minimum state of charge while on grid (10–100 %)",
    ),
    49079: (
        "Ländernorm für den Netzbetrieb. Zulassungsrelevant, nur durch Elektrofachkraft ändern",
        "Grid standard code. Relevant for approval, only a qualified electrician should change it",
    ),
    49203: (
        "Betriebsart: 1 Eigenverbrauch, 2 Einspeisung zuerst, 3 Notreserve, 4 Spitzenkappung",
        "Work mode: 1 self-use, 2 feed-in first, 3 backup, 4 peak shaving",
    ),
    49209: (
        "Summer ein (1) oder aus (0)",
        "Buzzer on (1) or off (0)",
    ),
    49221: (
        "Helligkeit des Displays (0–100 %)",
        "Display brightness (0–100 %)",
    ),
    49222: (
        "Stellt die Uhr des Geräts auf die Zeit von Home Assistant",
        "Sets the device clock to the Home Assistant time",
    ),
    49228: (
        "Wechselrichter ein- oder ausschalten. Vorsicht: Ausschalten fährt das Gerät herunter",
        "Turns the inverter on or off. Caution: off shuts the device down",
    ),
    49240: (
        "Netzwerk: 0 nicht verbunden, 1 unterbrochen, 2 verbunden",
        "Network: 0 not connected, 1 disconnection, 2 connected",
    ),
    49242: (
        "Zustand der Schaltkontakte K1–K4 (ein Bit je Kontakt)",
        "State of trigger inputs K1–K4 (one bit each)",
    ),
    49249: (
        "Fehlerstrom (Fehlerstromüberwachung)",
        "Residual (GFCI) current",
    ),
}


class DescribedEntity:
    """Haengt die Beschreibung des Registers als Attribut an die Entitaet."""

    _description_address: int = 0
    # Fuer Entitaeten ohne eigenes Register: (Deutsch, English)
    _description: tuple[str, str] | None = None
    # Unveraenderlicher Text: nicht in der Datenbank mitschreiben
    _unrecorded_attributes = frozenset({"Beschreibung", "Description"})

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        texts = self._description or DESCRIPTIONS.get(self._description_address)
        if texts is None:
            return None
        if getattr(self.coordinator, "language", "en") == "de":
            return {"Beschreibung": texts[0]}
        return {"Description": texts[1]}
