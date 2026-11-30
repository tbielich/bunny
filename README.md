# Bunny Hop

Ein einfaches, kinderfreundliches 2D-Browser-Spiel über das Verstecken und Suchen von Ostereiern.

## Spielidee

Zu Beginn wählst du einen von zwei Charakteren. Beide erleben dieselbe Gartenwelt aus unterschiedlichen Perspektiven:

- **Osterhase:** Friss Karotten, tanke Energie und verstecke Ostereier.
- **Strichmännchen:** Erkunde den Garten und finde alle versteckten Ostereier.

**Es gibt kein Zeitlimit.** Du kannst die Welt in deinem eigenen Tempo erkunden.

## Spielanleitung

### Als Osterhase spielen

1. Wähle auf dem Startbildschirm den Osterhasen.
2. Suche Karotten und friss sie, damit deine Energie steigt.
3. Bewege dich zu möglichen Verstecken, beispielsweise Büschen, Bäumen oder Steinen.
4. Verstecke die Ostereier an unterschiedlichen Orten.
5. Sind alle Eier versteckt, hast du deine Aufgabe geschafft.

### Als Strichmännchen spielen

1. Wähle auf dem Startbildschirm das Strichmännchen.
2. Erkunde die Gartenwelt und untersuche mögliche Verstecke.
3. Sammle die gefundenen Ostereier.
4. Sind alle Eier gefunden, hast du gewonnen.

**Direkter Suchmodus (MVP-Vorschlag):** Wenn du sofort als Strichmännchen beginnst, werden Eier automatisch an möglichen Verstecken platziert. Nach einer Hasenrunde kann das Strichmännchen alternativ genau diese Verstecke durchsuchen.

## Steuerung (Vorschlag)

| Taste | Aktion |
| --- | --- |
| Pfeiltasten oder WASD | Bewegen |
| Leertaste | Hüpfen |
| E | Interagieren: Karotte fressen, Ei verstecken oder Ei einsammeln |
| Esc | Spielmenü |

## Spielwelt

Eine kleine, farbenfrohe Gartenlandschaft mit Wiese, Bäumen, Büschen, Steinen, Blumen, Karotten und Verstecken. Eine übersichtliche Fortschrittsanzeige zeigt die Zahl der versteckten oder gefundenen Eier; beim Hasen wird außerdem die Energie angezeigt.

## Erste Version (MVP)

- Startbildschirm mit Charakterauswahl
- Zwei steuerbare Spielfiguren: Osterhase und Strichmännchen
- Eine gemeinsame 2D-Gartenwelt
- Karotten und ein einfaches Energiesystem für den Hasen
- Versteck- und Suchmechanik
- Anzeige des Spielfortschritts
- Erfolgsbildschirm und Neustart
- Kein Zeitlimit

**Vorgeschlagene Balancing-Werte:** 10 Ostereier pro Runde und Energieverbrauch beim Verstecken. Diese Werte sind keine feststehenden Spielregeln und können beim Testen angepasst werden.

## Technische Umsetzung (Vorschlag)

Für den Anfang reicht HTML, CSS und JavaScript ohne Framework. Grafiken können als SVG oder mit Canvas umgesetzt werden. Das Spiel soll direkt im Browser laufen und keine Installation oder Anmeldung benötigen.

Mögliche spätere Projektstruktur:

```text
bunny/
├── README.md
├── index.html
├── styles.css
├── game.js
└── assets/
```

## Gestaltungsprinzipien

- Kindgerechte, gut erkennbare Figuren und Verstecke
- Wenige, verständliche Aktionen
- Spielerisches Entdecken ohne Zeitdruck
- Tastaturbedienbarkeit und sichtbare Interaktionshinweise
- Keine Gewalt und keine komplizierten Regeln

## Projektstatus

**Konzeptphase.** Dieses Repository enthält zunächst das Spielkonzept und die Spielanleitung. Die Implementierung des Browser-Spiels steht noch aus.
