# E2 Überlagerung von Bewegungen

> **Optionales Erklärkapitel.** Es erklärt [Kapitel 5.5](../kapitel/05-fall-wurf-ueberlagerung.md) Schritt für Schritt
> und rechnet die beiden Boot-Beispiele aus dem Heft ausführlich nach. Der Text steht nicht im Heft.
> Voraussetzung: [E1 Vektoren und Skalare](e1-vektoren-und-skalare.md).

## E2.1 Die Idee: mehrere Bewegungen gleichzeitig

Ein Körper kann mehrere Bewegungen **gleichzeitig** ausführen:

- Ein Boot fährt auf einem strömenden Fluss.
- Ein Flugzeug fliegt bei Seitenwind.
- Eine Person geht in einem fahrenden Zug nach vorne.
- Eine Person geht auf einem Laufband.

Die tatsächliche Bewegung (vom Ufer oder vom Boden aus gesehen) entsteht, indem man die einzelnen Geschwindigkeiten als
**Vektoren** addiert. Man nennt das Überlagerung oder Superposition.

> **Wichtig:** Die Teilbewegungen darf man getrennt berechnen, aber sie laufen gleichzeitig ab. Es gibt deshalb nur
> **eine** Zeit, die für alle Teilbewegungen gilt.

## E2.2 Bewegungen auf derselben Linie

Liegen die Geschwindigkeiten auf einer Linie, rechnet man mit Plus und Minus.

![Boot flussabwärts und flussaufwärts mit Geschwindigkeitspfeilen](../diagramme/boot-laengs.svg)

**Beispiel E2.1 (aus dem Heft, Beispiel 5.6):** Ein Motorboot fährt relativ zum Wasser mit 10 km/h. Die Strömung
beträgt 5 km/h. Es fährt 20 km flussabwärts und dieselbe Strecke zurück. Wie lange dauert die Fahrt?

Gegeben: $v_B = 10\ \text{km/h}$, $v_F = 5\ \text{km/h}$, $s = 20\ \text{km}$ je Richtung. Gesucht: $t_{ges}$.

Flussabwärts hilft die Strömung, flussaufwärts bremst sie:

$$v_{Hin} = v_B + v_F = 10 + 5 = 15\ \text{km/h}$$

$$v_{Rück} = v_B - v_F = 10 - 5 = 5\ \text{km/h}$$

Aus $v = \dfrac{s}{t}$ wird durch Umstellen $t = \dfrac{s}{v}$:

$$t_{Hin} = \frac{20\ \text{km}}{15\ \text{km/h}} = 1{,}333\ \text{h} = 1\ \text{h}\ 20\ \text{min}$$

$$t_{Rück} = \frac{20\ \text{km}}{5\ \text{km/h}} = 4\ \text{h}$$

$$t_{ges} = 1\ \text{h}\ 20\ \text{min} + 4\ \text{h} = 5\ \text{h}\ 20\ \text{min}$$

Das Heft rechnet dasselbe mit Vorzeichen (Rückweg: $v_B = -10$ km/h, $s = -20$ km) und kommt ebenfalls auf
$5{,}\dot{3}$ h.

## E2.3 Bewegungen im rechten Winkel

Stehen zwei Geschwindigkeiten im rechten Winkel zueinander, darf man die Beträge **nicht** einfach addieren. Die
Pfeile bilden ein rechtwinkliges Dreieck.

![Rechtwinkliges Dreieck aus zwei Geschwindigkeiten und der resultierenden Geschwindigkeit](../diagramme/pythagoras-geschwindigkeit.svg)

Dafür gilt der Satz des Pythagoras. Die beiden kurzen Seiten am rechten Winkel heißen Katheten, die lange Seite
gegenüber heißt Hypotenuse:

$$a^2 + b^2 = c^2 \qquad\Rightarrow\qquad v_1^2 + v_2^2 = v_R^2$$

- $v_1$, $v_2$ … die beiden Geschwindigkeiten im rechten Winkel (Katheten), in m/s
- $v_R$ … resultierende Geschwindigkeit (Hypotenuse), in m/s

### Warum braucht man die Quadratwurzel?

Ein Zahlenbeispiel mit den Seiten 4 und 3:

$$4^2 + 3^2 = c^2$$

$$16 + 9 = c^2$$

$$25 = c^2$$

Gesucht ist aber $c$ und nicht $c^2$. Das Quadrieren macht man rückgängig, indem man auf **beiden Seiten** die
Quadratwurzel zieht:

$$\sqrt{25} = \sqrt{c^2}$$

$$5 = c$$

Die Quadratwurzel ist die Umkehrung des Quadrierens. Weil hier Längen und Geschwindigkeitsbeträge gesucht sind, nimmt
man die positive Lösung.

### Die Formel umstellen

**Resultierende gesucht** (Hypotenuse): Wurzel aus der Summe der Quadrate.

$$v_R^2 = v_1^2 + v_2^2 \qquad\Rightarrow\qquad \boxed{v_R = \sqrt{v_1^2 + v_2^2}}$$

**Eine Teilgeschwindigkeit gesucht** (Kathete): zuerst $v_2^2$ auf die andere Seite bringen, dann die Wurzel ziehen.

$$v_R^2 = v_1^2 + v_2^2 \qquad |\ - v_2^2$$

$$v_R^2 - v_2^2 = v_1^2$$

$$\boxed{v_1 = \sqrt{v_R^2 - v_2^2}}$$

> **Merksatz:** Hypotenuse gesucht: Quadrate addieren. Kathete gesucht: Quadrate subtrahieren. Danach immer die
> Quadratwurzel ziehen.

## E2.4 Flussüberquerung: die drei Strecken

Ein Boot steuert senkrecht zur Strömung auf das andere Ufer zu. Gleichzeitig treibt die Strömung es seitlich ab.

![Flussüberquerung mit Flussbreite, Abdrift und Fahrstrecke](../diagramme/flussquerung.svg)

Drei Strecken muss man auseinanderhalten:

| Strecke | Bedeutung | gehört zur Geschwindigkeit |
|---|---|---|
| **Flussbreite** $b$ | kürzester Abstand zwischen den Ufern | $v_B$ (Boot quer zum Fluss) |
| **Abdrift** $s_F$ | seitliche Verschiebung durch die Strömung | $v_F$ (Fluss) |
| **Fahrstrecke** $s_R$ | tatsächlich gefahrene, schräge Strecke | $v_R$ (resultierend) |

Die drei Strecken bilden ein rechtwinkliges Dreieck, die drei Geschwindigkeiten ebenfalls. Jede Strecke gehört zu
„ihrer“ Geschwindigkeit, und für alle drei gilt dieselbe Zeit $t$:

$$b = v_B \cdot t \qquad s_F = v_F \cdot t \qquad s_R = v_R \cdot t$$

## E2.5 Das Beispiel aus dem Heft, ausführlich

**Beispiel E2.2 (aus dem Heft, Beispiel 5.7):** Ein Boot steuert senkrecht zur Strömung über einen Fluss und wird dabei
50 m abgetrieben. Die Strömung hat 5 m/s, die resultierende Geschwindigkeit beträgt 10 m/s.

Gegeben: $s_F = 50\ \text{m}$, $v_F = 5\ \text{m/s}$, $v_R = 10\ \text{m/s}$.
Gesucht: Eigengeschwindigkeit $v_B$, Fahrzeit $t$, Flussbreite $b$, Fahrstrecke $s_R$.

**Schritt 1 – Eigengeschwindigkeit des Boots.** $v_R$ ist die Hypotenuse, gesucht ist eine Kathete:

$$v_R^2 = v_B^2 + v_F^2 \qquad |\ - v_F^2$$

$$v_B^2 = v_R^2 - v_F^2$$

$$v_B = \sqrt{v_R^2 - v_F^2} = \sqrt{10^2 - 5^2} = \sqrt{100 - 25} = \sqrt{75} = 8{,}66\ \text{m/s}$$

**Schritt 2 – Fahrzeit.** Die Strömung verschiebt das Boot jede Sekunde um 5 m zur Seite. Insgesamt sind es 50 m:

$$v = \frac{s}{t} \qquad\Rightarrow\qquad t = \frac{s_F}{v_F} = \frac{50\ \text{m}}{5\ \text{m/s}} = 10\ \text{s}$$

**Schritt 3 – Flussbreite.** In jeder Sekunde bewegt sich das Boot 8,66 m quer zum Fluss **und gleichzeitig** 5 m zur
Seite:

| Zeit | quer zum Fluss | seitliche Abdrift |
|---|---|---|
| 1 s | 8,66 m | 5 m |
| 2 s | 17,32 m | 10 m |
| 5 s | 43,3 m | 25 m |
| 10 s | 86,6 m | 50 m |

Nach 10 s sind die 50 m Abdrift erreicht, also ist das Boot genau dann am anderen Ufer. Quer zum Fluss hat es in dieser
Zeit zurückgelegt:

$$b = v_B \cdot t = 8{,}66\ \text{m/s} \cdot 10\ \text{s} = 86{,}6\ \text{m}$$

Für die Flussbreite zählt nur die Geschwindigkeit **quer** zum Fluss, nicht die resultierende Geschwindigkeit.

**Schritt 4 – tatsächliche Fahrstrecke.**

$$s_R = v_R \cdot t = 10\ \text{m/s} \cdot 10\ \text{s} = 100\ \text{m}$$

**Kontrolle** mit dem Pythagoras der Strecken:

$$\sqrt{b^2 + s_F^2} = \sqrt{86{,}6^2 + 50^2} = \sqrt{7499{,}56 + 2500} \approx 100\ \text{m}$$

| Ergebnis | Wert |
|---|---|
| Eigengeschwindigkeit | 8,66 m/s |
| Fahrzeit | 10 s |
| Flussbreite | 86,6 m |
| Abdrift | 50 m |
| Fahrstrecke | 100 m |

Zum Ausprobieren mit Schieberegler: [interaktive Seite](https://huberion.github.io/physik-skriptum/interaktiv.html).

## E2.6 Überquerung ohne Abdrift

Will das Boot genau gegenüber ankommen, muss es schräg **gegen** die Strömung steuern. Ein Teil seiner Geschwindigkeit
gleicht dann die Strömung aus, nur der Rest bringt es über den Fluss.

![Vergleich: gerade steuern mit Abdrift und schräg gegensteuern ohne Abdrift](../diagramme/flussquerung-vergleich.svg)

**Beispiel E2.3:** Eigengeschwindigkeit des Boots 5 m/s, Strömung 3 m/s, die Überquerung dauert 30 s. Wie breit ist der
Fluss?

Jetzt ist die Eigengeschwindigkeit des Boots die Hypotenuse (der schräge Pfeil). Gegen die Strömung braucht es genau
3 m/s. Für die Geschwindigkeit quer zum Fluss bleibt:

$$v_{quer} = \sqrt{v_B^2 - v_F^2} = \sqrt{5^2 - 3^2} = \sqrt{25 - 9} = \sqrt{16} = 4\ \text{m/s}$$

$$b = v_{quer} \cdot t = 4\ \text{m/s} \cdot 30\ \text{s} = 120\ \text{m}$$

## Typische Fehler

- Geschwindigkeiten im rechten Winkel einfach addieren (5 + 10 = 15 ist hier falsch).
- Den Pythagoras anwenden, obwohl die Richtungen keinen rechten Winkel bilden.
- Nach dem Umstellen die Quadratwurzel vergessen.
- Hypotenuse und Kathete verwechseln: Die Hypotenuse ist immer der längste Pfeil und liegt dem rechten Winkel gegenüber.
- Flussbreite und Abdrift verwechseln.
- Die Flussbreite mit der resultierenden Geschwindigkeit ausrechnen statt mit der Geschwindigkeit quer zum Fluss.
- Für jede Teilbewegung eine eigene Zeit ausrechnen. Es gibt nur eine Fahrzeit.
- Zwischenergebnisse zu früh runden.

## Übungen

**Aufgabe E2.1 (leicht):** Ein Laufband bewegt sich mit 1 m/s. Eine Person geht darauf mit 1,5 m/s. Wie schnell ist
sie vom Boden aus gesehen, wenn sie a) in Laufrichtung, b) gegen die Laufrichtung geht? Wie lange braucht sie jeweils
für 60 m?

<details>
<summary>Lösung</summary>

a) $v = 1{,}5 + 1 = 2{,}5\ \text{m/s}$, $\quad t = \dfrac{60}{2{,}5} = 24\ \text{s}$

b) $v = 1{,}5 - 1 = 0{,}5\ \text{m/s}$, $\quad t = \dfrac{60}{0{,}5} = 120\ \text{s}$

</details>

**Aufgabe E2.2 (leicht):** Ein Flugzeug fliegt mit 80 m/s nach Norden. Ein Seitenwind bläst mit 60 m/s nach Osten. Wie
groß ist die resultierende Geschwindigkeit?

<details>
<summary>Lösung</summary>

$$v_R = \sqrt{80^2 + 60^2} = \sqrt{6400 + 3600} = \sqrt{10\,000} = 100\ \text{m/s}$$

</details>

**Aufgabe E2.3 (mittel):** Ein Boot steuert senkrecht über einen Fluss. Die resultierende Geschwindigkeit beträgt
13 m/s, die Strömung 5 m/s. Wie groß ist die Eigengeschwindigkeit des Boots?

<details>
<summary>Lösung</summary>

$$v_B = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12\ \text{m/s}$$

</details>

**Aufgabe E2.4 (mittel):** Ein Boot überquert einen Fluss und wird dabei 60 m abgetrieben. Flussgeschwindigkeit 3 m/s,
resultierende Geschwindigkeit 5 m/s. Gesucht: Eigengeschwindigkeit, Fahrzeit, Flussbreite, tatsächliche Fahrstrecke.

<details>
<summary>Lösung</summary>

$$v_B = \sqrt{5^2 - 3^2} = \sqrt{25 - 9} = \sqrt{16} = 4\ \text{m/s}$$

$$t = \frac{60\ \text{m}}{3\ \text{m/s}} = 20\ \text{s}$$

$$b = 4\ \text{m/s} \cdot 20\ \text{s} = 80\ \text{m}$$

$$s_R = 5\ \text{m/s} \cdot 20\ \text{s} = 100\ \text{m}$$

Kontrolle: $\sqrt{80^2 + 60^2} = 100\ \text{m}$.

</details>

**Aufgabe E2.5 (schwer):** Ein Boot mit 10 m/s Eigengeschwindigkeit soll einen 160 m breiten Fluss mit 6 m/s Strömung
ohne Abdrift überqueren. Wie lange dauert das?

<details>
<summary>Lösung</summary>

Das Boot steuert schräg gegen die Strömung, seine Eigengeschwindigkeit ist die Hypotenuse:

$$v_{quer} = \sqrt{10^2 - 6^2} = \sqrt{100 - 36} = \sqrt{64} = 8\ \text{m/s}$$

$$t = \frac{b}{v_{quer}} = \frac{160\ \text{m}}{8\ \text{m/s}} = 20\ \text{s}$$

</details>

---

[← E1 Vektoren und Skalare](e1-vektoren-und-skalare.md) · [Inhalt](../README.md) · [E3 Drehbewegung →](e3-drehbewegung.md)
