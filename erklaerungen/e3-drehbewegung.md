# E3 Drehbewegung: Winkel, Winkelgeschwindigkeit, Drehzahl

> **Optionales Erklärkapitel.** Es erklärt und erweitert [Kapitel 6](../kapitel/06-rotation.md). Im Heft steht bisher
> nur der Anfang (gleichförmige Drehbewegung, $\omega = \varphi / t$); alles Weitere ist hier ergänzt.

## E3.1 Geradlinige Bewegung und Drehbewegung

Stell dir ein Karussell vor, auf dem ein Kind innen und ein Kind außen sitzt.

- Beide Kinder drehen sich in derselben Zeit um **denselben Winkel**. Nach einer Runde sind beide wieder vorne.
- Das äußere Kind legt dabei eine **längere Strecke** zurück, weil sein Kreis größer ist.
- Je größer der Abstand zur Drehachse, desto größer ist deshalb die Geschwindigkeit auf der Bahn (Bahngeschwindigkeit).
- Die Winkelgeschwindigkeit ist für alle Punkte des Karussells gleich.

![Geradlinige Bewegung und Drehbewegung im Vergleich](../diagramme/drehbewegung.svg)

Jede Größe der geradlinigen Bewegung hat ein Gegenstück bei der Drehbewegung:

| Geradlinige Bewegung | Einheit | Drehbewegung | Einheit |
|---|---|---|---|
| Weg $s$ | m | Drehwinkel $\varphi$ | rad |
| Geschwindigkeit $v$ | m/s | Winkelgeschwindigkeit $\omega$ | rad/s |
| Beschleunigung $a$ | m/s² | Winkelbeschleunigung $\alpha$ | rad/s² |

## E3.2 Drehwinkel und Radiant

Der Drehwinkel $\varphi$ (sprich: „Phi“) gibt an, um welchen Winkel sich ein Körper gedreht hat. In der Physik misst
man ihn meist nicht in Grad, sondern in **Radiant** (rad), dem Bogenmaß:

$$\boxed{\varphi = \frac{b}{r}}$$

- $\varphi$ … Drehwinkel in Radiant (rad)
- $b$ … Bogenlänge, das Stück Kreislinie, das der Punkt zurücklegt, in m
- $r$ … Radius, der Abstand von der Drehachse, in m

> **Achtung:** „rad“ bedeutet Radiant, nicht Radius. Radiant ist eine Einheit für Winkel.

Ein Winkel von genau 1 rad entsteht, wenn der Bogen so lang ist wie der Radius.

![Kreis mit Radius, Bogenlänge und dem Winkel 1 rad](../diagramme/radiant.svg)

**Beispiel E3.1:** $r = 10\ \text{cm}$, $b = 20\ \text{cm}$

$$\varphi = \frac{b}{r} = \frac{20\ \text{cm}}{10\ \text{cm}} = 2\ \text{rad}$$

Die Zentimeter kürzen sich weg. Radiant ist also eigentlich eine reine Zahl; „rad“ schreibt man dazu, damit klar ist,
dass ein Winkel gemeint ist.

Umgestellt nach der Bogenlänge (beide Seiten mal $r$):

$$b = \varphi \cdot r$$

### Wie viel Radiant hat eine volle Umdrehung?

Bei einer vollen Umdrehung ist der Bogen der ganze Kreisumfang $U = 2 \cdot \pi \cdot r$:

$$\varphi = \frac{U}{r} = \frac{2 \cdot \pi \cdot r}{r} = 2\pi\ \text{rad}$$

Daraus folgt:

$$360^\circ = 2\pi\ \text{rad} \qquad 180^\circ = \pi\ \text{rad} \qquad 90^\circ = \frac{\pi}{2}\ \text{rad}$$

### Umrechnung zwischen Grad und Radiant

$$\varphi_{rad} = \varphi_{Grad} \cdot \frac{\pi}{180} \qquad\qquad \varphi_{Grad} = \varphi_{rad} \cdot \frac{180}{\pi}$$

| Grad | 30° | 45° | 57,3° | 60° | 90° | 180° | 270° | 360° |
|---|---|---|---|---|---|---|---|---|
| Radiant | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | ≈ 1 | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |

**Beispiel E3.2:** Drei Umrechnungen

$$\frac{\pi}{4}\ \text{rad} = \frac{180^\circ}{4} = 45^\circ$$

$$90^\circ \cdot \frac{\pi}{180} = \frac{\pi}{2}\ \text{rad} \approx 1{,}571\ \text{rad}$$

$$3{,}5\ \text{rad} \cdot \frac{180}{\pi} = 200{,}54^\circ$$

> **Merksatz:** $\pi$ rad sind immer 180°.

## E3.3 Winkelgeschwindigkeit

Die Winkelgeschwindigkeit $\omega$ (sprich: „Omega“) gibt an, wie schnell sich der Drehwinkel ändert:

$$\boxed{\omega = \frac{\Delta \varphi}{\Delta t}}$$

- $\omega$ … Winkelgeschwindigkeit in rad/s (auch als 1/s oder s⁻¹ geschrieben)
- $\Delta \varphi$ … Änderung des Drehwinkels in rad
- $\Delta t$ … dafür benötigte Zeit in s
- $\Delta$ (Delta) steht für eine Änderung, also „Endwert minus Anfangswert“

Beginnt man bei $\varphi = 0$ und $t = 0$ zu zählen, wird daraus die Formel aus dem Heft: $\omega = \dfrac{\varphi}{t}$.

**Beispiel E3.3 (Rad):** Ein Rad dreht sich in 2 s um 90°. Wie groß ist die Winkelgeschwindigkeit?

Zuerst den Winkel in Radiant umrechnen: $90^\circ = \dfrac{\pi}{2}\ \text{rad}$

$$\omega = \frac{\Delta \varphi}{\Delta t} = \frac{\frac{\pi}{2}\ \text{rad}}{2\ \text{s}} = \frac{\pi}{4}\ \text{rad/s} = 0{,}7854\ \text{rad/s}$$

Das Rad dreht sich pro Sekunde um 45°.

**Beispiel E3.4 (Elektromotor):** Ein Elektromotor macht 120 Umdrehungen in 60 s.

Eine Umdrehung entspricht $2\pi$ rad:

$$\varphi = 120 \cdot 2\pi = 240\pi\ \text{rad}$$

$$\omega = \frac{240\pi\ \text{rad}}{60\ \text{s}} = 4\pi\ \text{rad/s} = 12{,}57\ \text{rad/s}$$

### Zusammenhang mit der Bahngeschwindigkeit

Wie schnell ein Punkt auf seiner Kreisbahn unterwegs ist, hängt vom Radius ab. Aus $b = \varphi \cdot r$ wird, wenn man
beide Seiten durch die Zeit dividiert:

$$\frac{b}{t} = \frac{\varphi}{t} \cdot r \qquad\Rightarrow\qquad \boxed{v = \omega \cdot r}$$

- $v$ … Bahngeschwindigkeit in m/s
- $\omega$ … Winkelgeschwindigkeit in rad/s
- $r$ … Abstand von der Drehachse in m

**Beispiel E3.5:** $\omega = 2\ \text{rad/s}$

| Punkt | Radius | Bahngeschwindigkeit |
|---|---|---|
| A | $r = 1\ \text{m}$ | $v = 2 \cdot 1 = 2\ \text{m/s}$ |
| B | $r = 2\ \text{m}$ | $v = 2 \cdot 2 = 4\ \text{m/s}$ |

Beide Punkte haben dieselbe Winkelgeschwindigkeit, aber verschiedene Bahngeschwindigkeiten.

## E3.4 Die Richtung der Winkelgeschwindigkeit: Rechtsschraubenregel

Auch die Winkelgeschwindigkeit ist ein Vektor (siehe [E1](e1-vektoren-und-skalare.md)). Ihr Pfeil zeigt aber nicht
entlang der Kreisbahn, sondern **entlang der Drehachse**. Die Richtung findet man mit der rechten Hand:

- Die gekrümmten Finger zeigen in die Drehrichtung.
- Der ausgestreckte Daumen zeigt die Richtung von $\vec \omega$.

Dasselbe sagt die Schraube: Dreht man eine gewöhnliche Schraube rechtsherum (im Uhrzeigersinn), bewegt sie sich hinein.
Dreht man sie linksherum, kommt sie heraus.

![Drehung gegen den Uhrzeigersinn und im Uhrzeigersinn mit der Richtung der Winkelgeschwindigkeit](../diagramme/rechtsschraube.svg)

Für Pfeile, die senkrecht zur Zeichenebene stehen, gibt es zwei Symbole:

| Symbol | Bedeutung | Eselsbrücke |
|---|---|---|
| ⊙ | Pfeil zeigt aus der Zeichenebene heraus, auf dich zu | Man sieht die Pfeilspitze von vorne. |
| ⊗ | Pfeil zeigt in die Zeichenebene hinein, von dir weg | Man sieht das Pfeilende mit den Federn von hinten. |

## E3.5 Drehzahl, Frequenz und Periodendauer

Die **Drehzahl** $n$ gibt an, wie viele Umdrehungen in einer bestimmten Zeit stattfinden:

$$n = \frac{N}{t}$$

- $n$ … Drehzahl in Umdrehungen pro Minute (U/min) oder pro Sekunde (U/s)
- $N$ … Anzahl der Umdrehungen
- $t$ … Zeit

Umrechnung: von U/min auf U/s durch 60 dividieren, von U/s auf U/min mit 60 multiplizieren.

Die **Frequenz** $f$ gibt an, wie oft sich ein Vorgang pro Sekunde wiederholt:

$$f = \frac{N}{t} \qquad \text{Einheit: Hertz (Hz)}, \quad 1\ \text{Hz} = \frac{1}{\text{s}}$$

Beispiele: Ein Pendel mit zwei vollen Schwingungen pro Sekunde hat 2 Hz. Der Wechselstrom im Haushalt hat 50 Hz. Ein
Motor mit 50 Umdrehungen pro Sekunde hat die Drehfrequenz 50 Hz.

Die **Periodendauer** $T$ ist die Zeit für eine volle Umdrehung oder Wiederholung:

$$T = \frac{1}{f}$$

**Zusammenhang mit der Winkelgeschwindigkeit:** Pro Umdrehung wird der Winkel $2\pi$ überstrichen, pro Sekunde gibt es
$f$ Umdrehungen:

$$\boxed{\omega = 2\pi \cdot f} \qquad\qquad \omega = \frac{2\pi \cdot n}{60} \quad (n \text{ in U/min})$$

**Beispiel E3.6 (Automotor):** Ein Motor dreht mit 3000 U/min.

$$f = \frac{3000}{60} = 50\ \text{U/s} = 50\ \text{Hz}$$

$$T = \frac{1}{f} = \frac{1}{50\ \text{Hz}} = 0{,}02\ \text{s}$$

$$\omega = 2\pi \cdot f = 2\pi \cdot 50 = 314{,}16\ \text{rad/s}$$

Zum Ausprobieren: Drehzahlrechner, Winkelrechner und ein drehendes Rad auf der [interaktiven Seite](https://huberion.github.io/physik-skriptum/interaktiv.html)
(im Browser öffnen).

## E3.6 Gleichmäßig beschleunigte Drehbewegung

Wird ein Rad schneller oder langsamer, ändert sich seine Winkelgeschwindigkeit. Wie schnell sie sich ändert, gibt die
**Winkelbeschleunigung** $\alpha$ (sprich: „Alpha“) an:

$$\boxed{\alpha = \frac{\omega_2 - \omega_1}{t}}$$

- $\alpha$ … Winkelbeschleunigung in rad/s²
- $\omega_1$, $\omega_2$ … Winkelgeschwindigkeit am Anfang und am Ende in rad/s
- $t$ … Zeit in s

Alle Formeln der geradlinigen beschleunigten Bewegung gelten weiter, wenn man $s$ durch $\varphi$, $v$ durch $\omega$
und $a$ durch $\alpha$ ersetzt. Die Tabelle dazu und drei durchgerechnete Beispiele stehen in
[Kapitel 6.3](../kapitel/06-rotation.md). Aus dem Drehwinkel bekommt man die Zahl der Umdrehungen mit
$N = \dfrac{\varphi}{2\pi}$.

**Beispiel E3.7:** Ein Rad dreht sich mit 3 rad/s und wird 4 s lang mit 1,5 rad/s² beschleunigt. Wie schnell dreht es
danach, und wie viele Umdrehungen macht es in dieser Zeit?

$$\omega_2 = \omega_1 + \alpha \cdot t = 3 + 1{,}5 \cdot 4 = 9\ \text{rad/s}$$

$$\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot \alpha \cdot t^2 = 3 \cdot 4 + \frac{1}{2} \cdot 1{,}5 \cdot 4^2 = 24\ \text{rad} \qquad N = \frac{24}{2\pi} \approx 3{,}82\ \text{Umdrehungen}$$

## Typische Fehler

- Radius und Radiant verwechseln.
- Grad statt Radiant in eine Formel einsetzen. Für $\varphi = b / r$, $\omega = \Delta\varphi / \Delta t$ und
  $v = \omega \cdot r$ muss der Winkel in Radiant sein.
- Den Taschenrechner auf DEG lassen, obwohl in Radiant gerechnet wird (oder umgekehrt).
- U/min nicht in U/s umrechnen, bevor man die Frequenz oder $\omega$ ausrechnet.
- Drehzahl und Winkelgeschwindigkeit verwechseln: 50 U/s sind nicht 50 rad/s, sondern $2\pi \cdot 50 \approx 314$ rad/s.

## Übungen

**Aufgabe E3.1 (leicht):** Rechne 120° in Radiant und 2,5 rad in Grad um.

<details>
<summary>Lösung</summary>

$$120^\circ \cdot \frac{\pi}{180} = \frac{2\pi}{3}\ \text{rad} \approx 2{,}094\ \text{rad}$$

$$2{,}5\ \text{rad} \cdot \frac{180}{\pi} \approx 143{,}24^\circ$$

</details>

**Aufgabe E3.2 (leicht):** Ein Rad mit dem Radius 0,3 m dreht sich um 4 rad. Welche Strecke legt ein Punkt am Rand
zurück?

<details>
<summary>Lösung</summary>

$$b = \varphi \cdot r = 4 \cdot 0{,}3\ \text{m} = 1{,}2\ \text{m}$$

</details>

**Aufgabe E3.3 (mittel):** Ein Karussell braucht für eine Umdrehung 8 s. Wie groß ist die Winkelgeschwindigkeit? Wie
schnell ist ein Kind, das 2 m von der Achse entfernt sitzt, und wie schnell eines in 4 m Entfernung?

<details>
<summary>Lösung</summary>

$$\omega = \frac{2\pi\ \text{rad}}{8\ \text{s}} = 0{,}785\ \text{rad/s}$$

$$v_1 = \omega \cdot r_1 = 0{,}785 \cdot 2 = 1{,}57\ \text{m/s} \qquad v_2 = \omega \cdot r_2 = 0{,}785 \cdot 4 = 3{,}14\ \text{m/s}$$

</details>

**Aufgabe E3.4 (schwer):** Eine Trennscheibe dreht mit 1500 U/min. Berechne Frequenz, Periodendauer und
Winkelgeschwindigkeit. Wie schnell ist ein Punkt 10 cm von der Achse entfernt?

<details>
<summary>Lösung</summary>

$$f = \frac{1500}{60} = 25\ \text{Hz} \qquad T = \frac{1}{25} = 0{,}04\ \text{s}$$

$$\omega = 2\pi \cdot 25 = 157{,}08\ \text{rad/s}$$

$$v = \omega \cdot r = 157{,}08 \cdot 0{,}1\ \text{m} = 15{,}71\ \text{m/s}$$

</details>

---

[← E2 Überlagerung von Bewegungen](e2-ueberlagerung-von-bewegungen.md) · [Inhalt](../README.md) · [E4 Aufgaben lösen →](e4-aufgaben-loesen.md)
