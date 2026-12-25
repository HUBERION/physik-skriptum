# Regeln für Änderungen am Skriptum

Diese Datei gilt für alle, die hier etwas ändern, Menschen wie KI-Assistenten (Claude, ChatGPT und andere).

## Was wo liegt

| Pfad | Inhalt | Ändern? |
|---|---|---|
| `kapitel/*.md` | der Text des Skriptums, eine Datei pro Kapitel, in der Reihenfolge des Hefts | ja, aber Reihenfolge nicht umstellen |
| `erklaerungen/*.md` | optionale Erklärkapitel E1, E2, …, die nicht im Heft stehen | ja, hier kommen Erklärungen und Übungen hin |
| `interaktiv.html` | Rechner und Animationen, eine Datei ohne Zusatzpakete | ja |
| `index.html`, `.nojekyll` | Startseite für GitHub Pages (leitet auf `skriptum.html` weiter) | nein |
| `formelsammlung.md` | alle Formeln auf einer Seite | ja, wenn sich im Kapitel eine Formel ändert |
| `offene-punkte.md` | Liste der ungeklärten Stellen, zum Abhaken | ja, erledigte Punkte abhaken, neue ergänzen |
| `anmerkungen.md` | Abweichungen vom Heft, fehlende Seiten, unsichere Lesungen | ja, ergänzen |
| `diagramme.py` | erzeugt die SVG-Diagramme in `diagramme/` | ja, für neue oder geänderte Diagramme |
| `diagramme/*.svg` | erzeugte Diagramme; `name-hoch.svg` ist die Handy-Fassung (Teilbilder untereinander), die `skriptum.html` auf schmalen Bildschirmen zeigt | nie von Hand, nur über `python diagramme.py` |
| `skriptum.html` | erzeugte HTML-Fassung | nie von Hand, nur über `python build.py` |

Die Fotos der Heftseiten sind die Quelle der Abschrift, liegen aber nicht im Repository und werden auch nicht
hochgeladen (weder ganze Seiten noch Ausschnitte).

Dasselbe gilt für die Unterlagen der Lehrkraft (Formelzettel, Beispielsammlung, Übungs- und Lösungsblätter als PDF):
Sie werden nicht hochgeladen und nicht wörtlich abgeschrieben. Erlaubt ist, Aufgaben daraus in eigenen Worten
wiederzugeben, selbst zu lösen und Ergebnisse zum Vergleichen anzugeben. Solche Abschnitte beginnen mit dem Hinweis
`> **Quelle:** ... aus den Unterlagen zum 2. Test`.

## Schreibweise

- Sprache: Deutsch, Dezimalkomma. In Formeln `3{,}6`, im Fließtext `3,6`.
- Formeln in LaTeX: im Satz `$...$`, abgesetzt `$$...$$` in einer eigenen Zeile mit Leerzeile davor und danach.
- Einheiten in Formeln aufrecht mit Abstand: `5\ \text{m/s}`. Malpunkt `\cdot`, Brüche `\frac{}{}`.
- Überschriften: `# 3 Titel` für das Kapitel, `## 3.2 Titel` für Abschnitte. Nummern nicht verschieben, neue Abschnitte
  hinten anhängen.
- Beispiele heißen `**Beispiel 3.4:**` (Kapitel.Nummer) und bestehen aus Angabe, Rechnung, Ergebnis.
- Merksätze und Diagrammbeschreibungen stehen als Zitatblock (`> ...`).
- Diagramme: `![Beschreibung](../diagramme/name.svg)`, darunter die Beschreibung in Worten.
- Zeilen höchstens etwa 120 Zeichen.

## Heftkapitel und Erklärkapitel

- Die Kapitel in `kapitel/` geben das Heft wieder. Ihre Reihenfolge und die Reihenfolge der Abschnitte bleiben, wie
  sie sind.
- Zusätzliche Erklärungen, Herleitungen und Übungen kommen in ein Erklärkapitel in `erklaerungen/`. Im Heftkapitel
  steht dann nur ein Verweis: `> **Mehr dazu:** [E2 ...](../erklaerungen/...)`.
- Aufbau eines Erklärkapitels, soweit es passt: Erklärung in Alltagssprache, Beispiel, Bild, Formel, Bedeutung und
  Einheit jeder Variablen, Umstellen der Formel Schritt für Schritt, durchgerechnetes Beispiel, typische Fehler,
  Merksatz, Übungen.
- Lösungen von Übungen stehen einklappbar in `<details><summary>Lösung</summary>`, mit je einer Leerzeile nach
  `</summary>` und vor `</details>`.
- Keine Namen von Personen, Schulen oder Lehrkräften und keine Kontaktdaten in den Dateien.

## Was nicht verändert wird

- Die Seitenmarken `<sub>Heft Seite n</sub>`: Sie zeigen, von welcher Heftseite der folgende
  Text stammt. Beim Umstellen von Text wandern sie mit.
- Der Inhalt des Hefts. Wer etwas im Heft für falsch hält, schreibt die richtige Fassung ins Kapitel und trägt in
  `anmerkungen.md` ein, was im Heft steht.
- Eigene Ergänzungen, die nicht im Heft stehen, werden als solche gekennzeichnet: `*(ergänzt)*`.

## Vor dem Abgeben

1. Jede geänderte oder neue Rechnung nachrechnen.
2. `python diagramme.py` ausführen, falls `diagramme.py` geändert wurde.
3. `python build.py` ausführen. Es meldet fehlende Bilder und tote Verweise und muss ohne Fehler durchlaufen.
4. Kapitel und `skriptum.html` gemeinsam einchecken.

## Kurzfassung zum Mitkopieren in einen Chat

> Du bearbeitest ein Kapitel eines Physik-Skriptums in Markdown. Regeln: Deutsch mit Dezimalkomma (in Formeln
> `3{,}6`). Formeln in LaTeX mit `$...$` und `$$...$$`. Überschriften, Beispielnummern, Bildverweise und die Zeilen
> `<sub>Heft Seite n</sub>` bleiben unverändert. Ändere nur, worum ich dich bitte, und gib das ganze Kapitel als
> einen Markdown-Codeblock zurück. Rechne jede geänderte Rechnung nach und sag mir, was du geändert hast.

## Formeln, die GitHub sonst falsch darstellt

- Geschweifte Klammern in Formeln als `\lbrace` und `\rbrace` schreiben, nicht als `\{` und `\}`.
- In Formeln im Satz (`$...$`) kein `\,` und kein `\;` verwenden; für einen kleinen Abstand `\thinspace`.
- Formeln nicht in Kursiv- oder Fettschrift einschließen (`*...$x$...*`), sonst bleibt der Rohtext stehen.
