# 2 Kinematik: Bezugssysteme und Schwerpunkt

In der Kinematik werden Bewegungen, d. h. Ort, Geschwindigkeit und Beschleunigung eines Körpers als Funktion der Zeit
untersucht, wobei nicht nach den Ursachen dafür gefragt wird.

## 2.1 Bezugssysteme

Ein Sachverhalt kann je nach Wahl des Bezugssystems (Bs) unterschiedlich aussehen. Es gibt keine absolute Bewegung (da
beide aus ihrer Perspektive Recht haben), sondern immer nur eine Bewegung relativ zu einem Bezugssystem.

<sub>Heft Seite 9</sub>

## 2.2 Inertialsysteme

Inertialsysteme (Is) sind Bezugssysteme, in denen das Trägheitsgesetz gilt. Diese bewegen sich gleichförmig zueinander,
und es treten keine resultierenden äußeren Kräfte auf. In einem Is nehmen physikalische Gesetze ihre einfachste Form an.

**Beispiel 2.1:** Ein LKW fährt mit 70 km/h und wird von einem PKW, welcher mit 100 km/h fährt, überholt. Auf der
gegenüberliegenden Fahrbahn kommt diesen ein Motorrad mit einer Geschwindigkeit von 50 km/h entgegen.

![Geschwindigkeitspfeile von LKW, PKW und Motorrad](../diagramme/relativgeschwindigkeit.svg)

> **Skizze:** Geschwindigkeitspfeile – LKW +70, PKW +100 nach rechts, Motorrad $v_{MR} = -50$ km/h nach links.

a) Bestimme die Beträge der relativen Geschwindigkeiten des LKWs und des Motorrads aus der Sicht des PKWs.

$$v_{LKW,PKW} = v_{LKW} - v_{PKW} = 70\ \text{km/h} - 100\ \text{km/h} = -30\ \text{km/h}$$

$$v_{MR,PKW} = v_{MR} - v_{PKW} = -50\ \text{km/h} - 100\ \text{km/h} = -150\ \text{km/h}$$

$$v_{PKW,PKW} = v_{PKW} - v_{PKW} = 100\ \text{km/h} - 100\ \text{km/h} = 0\ \text{km/h}$$

b) System LKW

$$v_{LKW} = 70\ \text{km/h} - 70\ \text{km/h} = 0\ \text{km/h}$$

$$v_{MR,LKW} = -50 - 70 = -120\ \text{km/h}$$

$$v_{PKW,LKW} = 100 - 70 = 30\ \text{km/h}$$

<sub>Heft Seite 10</sub>

c) System Motorrad (MR)

$$v_{MR} = (-50) - (-50) = 0\ \text{km/h}$$

$$v_{LKW} = 70 - (-50) = 120\ \text{km/h}$$

$$v_{PKW} = 100 - (-50) = 150\ \text{km/h}$$

## 2.3 Massenmittelpunkt

Im Rahmen der Kinematik wird meist die Bewegung eines Körpers oder eines Systems von Körpern durch die Bewegung ihres
Massenmittelpunktes beschrieben. Die Position des Massenmittelpunkts (Mm) zweier Massen $m_1$ und $m_2$ berechnet sich
als gewichteter Mittelwert zu:

$$x_{Mm} = \frac{m_1 \cdot x_1 + m_2 \cdot x_2}{m_1 + m_2}$$

$$y_{Mm} = \frac{m_1 \cdot y_1 + m_2 \cdot y_2}{m_1 + m_2}$$

$$z_{Mm} = \frac{m_1 \cdot z_1 + m_2 \cdot z_2 + m_3 \cdot z_3 + \dots}{m_1 + m_2 + m_3 + \dots}$$

**Beispiel 2.2:** $m_1\thinspace (5\thinspace |\thinspace 6)$, $m_2\thinspace (-2\thinspace |\thinspace -3)$, $m_1 = m_2 = 5\ \text{kg}$

![Massenmittelpunkt zweier Massen](../diagramme/massenmittelpunkt-1.svg)

> **Skizze:** Koordinatensystem mit den beiden Massenpunkten und ihrer Verbindungsgeraden.

$$x_{Mm} = \frac{5 \cdot 5 + 5 \cdot (-2)}{5 + 5} = 1{,}5\ \text{dm}$$

$$y_{Mm} = \frac{5 \cdot 6 + 5 \cdot (-3)}{5 + 5} = 1{,}5\ \text{dm}$$

<sub>Heft Seite 11</sub>

**Beispiel 2.3:** $m_1\thinspace (6\thinspace |\thinspace 4)$, $m_2\thinspace (3\thinspace |\thinspace -4)$, $m_3\thinspace (-4\thinspace |\thinspace 3)$, $m_1 = m_2 = m_3 = 10\ \text{kg}$

![Massenmittelpunkt dreier Massen](../diagramme/massenmittelpunkt-2.svg)

> **Skizze:** Dreieck aus den drei Massenpunkten im Koordinatensystem, mit den Schwerlinien.

$$x_{Mm} = \frac{10 \cdot 6 + 10 \cdot 3 + 10 \cdot (-4)}{30} = \frac{50}{30} = 1{,}\dot{6}\ \text{m}$$

$$y_{Mm} = \frac{10 \cdot 4 + 10 \cdot (-4) + 10 \cdot 3}{30} = 1\ \text{m}$$

## 2.4 Flächenschwerpunkte

Herleitung aus dem Massenmittelpunkt mit $m = \rho \cdot V$ und $V = A \cdot d$ ($A$ … Fläche, $d$ … Dicke); $\rho$ und
$d$ kürzen sich:

$$x_{Mm} = \frac{m_1 \cdot x_1 + m_2 \cdot x_2}{m_1 + m_2} = \frac{\rho \cdot V_1 \cdot x_1 + \rho \cdot V_2 \cdot x_2}{\rho \cdot V_1 + \rho \cdot V_2} = \frac{\rho \cdot A_1 \cdot d \cdot x_1 + \rho \cdot A_2 \cdot d \cdot x_2}{\rho \cdot A_1 \cdot d + \rho \cdot A_2 \cdot d}$$

$$x_{Mm} = \frac{A_1 \cdot x_1 + A_2 \cdot x_2}{A_1 + A_2} \qquad y_{Mm} = \frac{A_1 \cdot y_{1s} + A_2 \cdot y_{2s}}{A_1 + A_2} \qquad z_{Mm} = \frac{d}{2}$$

<sub>Heft Seite 12</sub>

**Beispiel 2.4:** Zusammengesetzte Fläche aus drei Rechtecken (Maße in mm)

![Zusammengesetzte Fläche mit Schwerpunkt](../diagramme/flaechenschwerpunkt-1.svg)

> **Skizze:** $A_1$ von (10 | 10) bis (50 | 30), $A_2$ von (50 | 10) bis (70 | 90), $A_3$ von (70 | 50) bis (110 | 90).

| | $\Delta x$ | $\Delta y$ | Fläche | $S_x$ | $S_y$ |
|---|---|---|---|---|---|
| $A_1$ | $50 - 10 = 40$ mm | $30 - 10 = 20$ mm | $20 \cdot 40 = 800\ \text{mm}^2$ | $\frac{50 + 10}{2} = 30$ mm | $\frac{30 + 10}{2} = 20$ mm |
| $A_2$ | $70 - 50 = 20$ mm | $90 - 10 = 80$ mm | $80 \cdot 20 = 1600\ \text{mm}^2$ | $\frac{70 + 50}{2} = 60$ mm | $\frac{90 + 10}{2} = 50$ mm |
| $A_3$ | $110 - 70 = 40$ mm | $90 - 50 = 40$ mm | $40 \cdot 40 = 1600\ \text{mm}^2$ | $\frac{110 + 70}{2} = 90$ mm | $\frac{90 + 50}{2} = 70$ mm |

$$x_{Mm} = \frac{A_1 \cdot x_{1s} + A_2 \cdot x_{2s} + A_3 \cdot x_{3s}}{A_1 + A_2 + A_3} = \frac{800 \cdot 30 + 1600 \cdot 60 + 1600 \cdot 90}{800 + 1600 + 1600} = 66\ \text{mm}$$

<sub>Heft Seite 13</sub>

$$y_{Mm} = \frac{A_1 \cdot y_{1s} + A_2 \cdot y_{2s} + A_3 \cdot y_{3s}}{A_1 + A_2 + A_3} = \frac{800 \cdot 20 + 1600 \cdot 50 + 1600 \cdot 70}{800 + 1600 + 1600} = 52\ \text{mm}$$

**Beispiel 2.5:** Rechteck mit herausgeschnittenem Quadrat (Maße in mm)

![Rechteck mit Ausschnitt und Schwerpunkt](../diagramme/flaechenschwerpunkt-2.svg)

> **Skizze:** Rechteck $A_1$ von (0 | 0) bis (100 | 20); daraus ist ein Quadrat $A_2$ mit 15 mm Seitenlänge von
> (12,5 | 2,5) bis (27,5 | 17,5) herausgeschnitten (in der Skizze mit „A3“ beschriftet).

$$x_{Mm} = \frac{A_1 \cdot x_{1s} - A_2 \cdot x_{2s}}{A_1 - A_2} \qquad y_{Mm} = \frac{A_1 \cdot y_{1s} - A_2 \cdot y_{2s}}{A_1 - A_2}$$

> **Merke:** Werden Flächen / Teile aus einem Objekt herausgeschnitten, so wird dies in der Schwerpunktformel
> entsprechend berücksichtigt!

| | $\Delta x$ | $\Delta y$ | Fläche | $x_s$ | $y_s$ |
|---|---|---|---|---|---|
| $A_1$ | $100 - 0 = 100$ mm | $20 - 0 = 20$ mm | $100 \cdot 20 = 2000\ \text{mm}^2$ | $\frac{100 + 0}{2} = 50$ mm | $\frac{20 + 0}{2} = 10$ mm |
| $A_2$ | $27{,}5 - 12{,}5 = 15$ mm | $17{,}5 - 2{,}5 = 15$ mm | $15 \cdot 15 = 225\ \text{mm}^2$ | $\frac{27{,}5 + 12{,}5}{2} = 20$ mm | $\frac{17{,}5 + 2{,}5}{2} = 10$ mm |

<sub>Heft Seite 14</sub>

$$x_{Mm} = \frac{A_1 \cdot x_{s1} - A_2 \cdot x_{s2}}{A_1 - A_2} = \frac{2000 \cdot 50 - 225 \cdot 20}{2000 - 225} \approx 53{,}8\ \text{mm}$$

$$y_{Mm} = \frac{A_1 \cdot y_{s1} - A_2 \cdot y_{s2}}{A_1 - A_2} = \frac{2000 \cdot 10 - 225 \cdot 10}{2000 - 225} = 10\ \text{mm}$$

*(Die beiden Ergebnisse sind im Heft nicht ausgerechnet; hier ergänzt.)*

---

[← Physikalische Größen und Messen](01-groessen-und-messen.md) · [Inhalt](../README.md) · [Kinematik der Translation: gleichförmige Bewegung →](03-gleichfoermige-bewegung.md)
