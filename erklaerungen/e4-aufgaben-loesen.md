# E4 Aufgaben lösen: Schema und typische Fehler

> **Optionales Erklärkapitel.** Es gilt für alle Kapitel und steht nicht im Heft.

## E4.1 Das Lösungsschema

Bei jeder Textaufgabe hilft dieselbe Reihenfolge:

1. Aufgabe aufmerksam lesen.
2. **Gegeben:** alle bekannten Größen mit Formelzeichen und Einheit notieren.
3. **Gesucht:** die gefragten Größen notieren.
4. Einheiten kontrollieren und wenn nötig umrechnen (km/h in m/s, min in s, cm in m, Grad in Radiant).
5. Skizze machen und die Größen eintragen.
6. Passende Formel auswählen.
7. Formel nach der gesuchten Größe umstellen.
8. Zahlen **mit Einheiten** einsetzen.
9. Ergebnis ausrechnen, erst am Schluss runden.
10. Plausibilität prüfen: Stimmt die Einheit? Kann die Größenordnung stimmen?

**Beispiel E4.1:** Ein Radfahrer fährt 12 km in 40 min. Wie groß ist seine Geschwindigkeit in m/s?

| Schritt | |
|---|---|
| Gegeben | $s = 12\ \text{km}$, $t = 40\ \text{min}$ |
| Gesucht | $v$ in m/s |
| Einheiten | $s = 12000\ \text{m}$, $t = 40 \cdot 60 = 2400\ \text{s}$ |
| Formel | $v = \dfrac{s}{t}$ (schon nach $v$ aufgelöst) |
| Einsetzen | $v = \dfrac{12000\ \text{m}}{2400\ \text{s}} = 5\ \text{m/s}$ |
| Plausibilität | 5 m/s sind 18 km/h, das passt zu einem Radfahrer. |

## E4.2 Formeln umstellen

Eine Formel umstellen heißt: auf beiden Seiten dasselbe tun, bis die gesuchte Größe allein steht.

| Steht bei der gesuchten Größe … | … dann auf beiden Seiten |
|---|---|
| ein Plus | subtrahieren |
| ein Minus | addieren |
| ein Mal | dividieren |
| ein Bruchstrich (gesuchte Größe im Nenner) | zuerst mit dem Nenner multiplizieren |
| ein Quadrat | die Quadratwurzel ziehen |

**Beispiel E4.2:** $v = \dfrac{s}{t}$ nach $t$ umstellen.

$$v = \frac{s}{t} \qquad |\ \cdot t$$

$$v \cdot t = s \qquad |\ : v$$

$$t = \frac{s}{v}$$

## E4.3 Typische Fehler

| Fehler | Richtig |
|---|---|
| km/h und m/s mischen | vor dem Rechnen umrechnen: durch 3,6 oder mal 3,6 |
| Zwischenergebnisse zu früh runden | mit allen Stellen weiterrechnen, am Schluss runden |
| Einheit im Ergebnis vergessen | jede Zahl bekommt ihre Einheit |
| Radius und Radiant verwechseln | rad ist eine Winkeleinheit, siehe [E3](e3-drehbewegung.md) |
| Grad in eine Formel mit rad einsetzen | zuerst in Radiant umrechnen |
| U/min nicht in U/s umrechnen | durch 60 dividieren |
| Drehzahl und Winkelgeschwindigkeit verwechseln | $\omega = 2\pi \cdot f$ |
| Vektoren wie einfache Zahlen addieren | Richtung beachten, siehe [E1](e1-vektoren-und-skalare.md) |
| Pythagoras ohne rechten Winkel anwenden | gilt nur im rechtwinkligen Dreieck |
| Quadratwurzel nach dem Umstellen vergessen | $c^2 = 25$ ist noch nicht $c$ |
| Hypotenuse und Kathete verwechseln | die Hypotenuse ist die längste Seite |
| Flussbreite und Abdrift verwechseln | siehe [E2.4](e2-ueberlagerung-von-bewegungen.md) |
| Flussbreite mit der resultierenden Geschwindigkeit rechnen | nur die Geschwindigkeit quer zum Fluss zählt |
| für gleichzeitige Teilbewegungen verschiedene Zeiten ausrechnen | es gibt nur eine gemeinsame Zeit |

---

[← E3 Drehbewegung](e3-drehbewegung.md) · [Inhalt](../README.md) · [E5 Vorbereitung auf den 2. Test →](e5-vorbereitung-2-test.md)
