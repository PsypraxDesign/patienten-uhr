# Patienten-Uhr für die Praxis

Eine minimalistische Sitzungs-Uhr für den Therapieraum.

## Features

- **Große Uhrzeitanzeige** - gut lesbar aus der Entfernung
- **Countdown-Timer** - zeigt verbleibende Sitzungszeit
- **Sanduhr-Animation** - visualisiert den Sitzungsverlauf
- **Farbwechsel** - Grün -> Gelb (10 Min) -> Rot (5 Min)
- **Dezenter Ton** - sanfter Hinweis bei 10 und 5 Minuten
- **Autostart** - startet automatisch zur vollen Stunde (9-17 Uhr)
- **Vollbildmodus** - für ablenkungsfreie Anzeige
- **PWA** - als App auf dem Homescreen installierbar

---

## Option 1: Online nutzen (GitHub Pages)

Die einfachste Variante - keine Installation nötig!

### Einrichtung

1. Repository auf GitHub erstellen oder pushen
2. Unter **Settings > Pages** aktivieren:
   - Source: "Deploy from a branch"
   - Branch: `main` / `(root)`
3. Nach ca. 1 Minute ist die App unter `https://[username].github.io/patienten-uhr/` erreichbar

### Als App installieren (PWA)

**Auf dem Tablet/Handy:**
1. Seite im Browser öffnen
2. Teilen-Symbol antippen > "Zum Home-Bildschirm"
3. Die App erscheint als eigenständiges Icon

**Auf dem PC (Chrome/Edge):**
1. Seite öffnen
2. Adressleiste: Installations-Symbol klicken
3. "Installieren" bestätigen

### Icons generieren (einmalig)

Vor dem ersten Push:
1. `generate-icons.html` im Browser öffnen
2. Beide Icons herunterladen (icon-192.png, icon-512.png)
3. Die PNG-Dateien in den Ordner legen

---

## Option 2: Lokal mit Server

Für Netzwerkzugriff (Tablet im WLAN).

### Installation

1. **Python installieren** (falls noch nicht vorhanden):
   - Download: https://www.python.org/downloads/
   - Bei der Installation: "Add Python to PATH" aktivieren!

2. **Ordner entpacken** an einen beliebigen Ort

### Am PC starten

**Variante A: Doppelklick**
- Doppelklick auf `Uhr_starten.bat`

**Variante B: Kommandozeile**
```
cd pfad/zum/ordner
python server.py
```

### Auf Tablet anzeigen

1. Tablet mit demselben WLAN verbinden wie der PC
2. Browser öffnen
3. Adresse eingeben: `http://[IP-ADRESSE]:8080`
   - Die IP-Adresse wird beim Start des Servers angezeigt
4. Vollbildmodus aktivieren

---

## Tastenkürzel

| Taste | Funktion |
|-------|----------|
| Leertaste | Manuell starten |
| R | Zurücksetzen |
| F / F11 | Vollbildmodus |

## Einstellungen

- **Sitzungsdauer**: Unten in der Leiste anpassbar (Standard: 50 Min)
- **Autostart-Zeiten**: Im Code unter `AUTO_START_HOURS` (Standard: 9-17 Uhr)

## Tipps

- **Tablet immer am Ladekabel** - sonst geht es aus
- **PWA installieren** - lädt schneller, funktioniert offline
- **Tablet-Bildschirmschoner deaktivieren** für Dauerbetrieb
- **Helligkeit anpassen** - nicht zu grell, nicht zu dunkel

## Dateien

```
patienten-uhr/
├── index.html          # Die Uhr-Anwendung
├── manifest.json       # PWA-Manifest
├── sw.js               # Service Worker (Offline-Modus)
├── icon-192.png        # App-Icon (klein)
├── icon-512.png        # App-Icon (groß)
├── generate-icons.html # Icon-Generator
├── server.py           # Python-Server (optional)
├── Uhr_starten.bat     # Windows-Starter (optional)
└── README.md           # Diese Anleitung
```

---

Erstellt für die Praxis
