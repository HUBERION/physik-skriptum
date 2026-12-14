# Physik-Skriptum

Abschrift einer handschriftlichen Physik-Mitschrift (36 Heftseiten, Stand 14.12.2026): Größen und Messen, Kinematik
der Translation, Fall und Wurf, Beginn der Rotation.

## Inhalt

| | Kapitel | Themen |
|---|---|---|
| 1 | [Physikalische Größen und Messen](kapitel/01-groessen-und-messen.md) | SI-System, abgeleitete Größen, Messfehler, Zehnerpotenzen, Kraft, Arbeit, Druck, Dichte |
| 2 | [Kinematik: Bezugssysteme und Schwerpunkt](kapitel/02-bezugssysteme-und-schwerpunkt.md) | Bezugs- und Inertialsysteme, Relativgeschwindigkeit, Massenmittelpunkt, Flächenschwerpunkt |
| 3 | [Kinematik der Translation: gleichförmige Bewegung](kapitel/03-gleichfoermige-bewegung.md) | Diagramme, Durchschnittsgeschwindigkeit, Verfolgungs- und Begegnungsaufgabe |
| 4 | [Gleichmäßig beschleunigte Bewegung](kapitel/04-beschleunigte-bewegung.md) | Formeln und Herleitung, Diagramme, zusammengesetzte Bewegungen |
| 5 | [Freier Fall, Würfe und Überlagerung](kapitel/05-fall-wurf-ueberlagerung.md) | freier Fall, lotrechter, horizontaler und schiefer Wurf, Boot im Fluss |
| 6 | [Kinematik der Rotation](kapitel/06-rotation.md) | gleichförmige Drehbewegung |

Dazu:

- **[Formelsammlung](formelsammlung.md)** – alle Formeln auf einer Seite
- **[Anmerkungen zur Abschrift](anmerkungen.md)** – was im Heft anders steht, welche Heftseiten in den Fotos fehlen
- **[skriptum.html](skriptum.html)** – alles in einer Datei zum Öffnen im Browser und Drucken (Formeln über MathJax,
  braucht Internet)

Die Fotos der Heftseiten sind nicht Teil dieses Repositorys. Die Marken „Heft Seite n“ in den Kapiteln geben an, von
welcher Heftseite der folgende Text stammt.

Alle Rechnungen wurden nachgerechnet. Die Diagramme sind aus den Zahlen des Hefts neu gezeichnet.

## Mitmachen

Jedes Kapitel ist eine eigene Markdown-Datei und klein genug, um sie als Ganzes zu bearbeiten.

- **Direkt auf GitHub:** Kapitel öffnen, auf den Stift klicken, ändern, speichern.
- **Mit ChatGPT, Claude oder einem anderen Chat:** den Text des Kapitels und die „Kurzfassung zum Mitkopieren“ aus
  [AGENTS.md](AGENTS.md) in den Chat kopieren, die Änderung beschreiben, das Ergebnis auf GitHub einfügen.
- **Mit einem Agenten, der im Repository arbeitet** (z. B. Claude Code): Er liest [AGENTS.md](AGENTS.md) selbst.

Die Regeln für Schreibweise und Aufbau stehen in [AGENTS.md](AGENTS.md).

## Erzeugte Dateien neu bauen

```
pip install markdown
python diagramme.py
python build.py
```

`diagramme.py` zeichnet die SVG-Diagramme, `build.py` prüft Bilder und Verweise und schreibt `skriptum.html`.
