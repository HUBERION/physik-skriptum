# Formelsammlung

Alle Formeln des Skriptums auf einen Blick. Die Kapitelnummer verweist auf die Herleitung und die Beispiele.

## Größen und Messen ([Kapitel 1](kapitel/01-groessen-und-messen.md))

| Was | Formel | Einheit |
|---|---|---|
| Physikalische Größe | $G = \lbrace G \rbrace \cdot [G]$ (Maßzahl mal Maßeinheit) | |
| Absoluter Fehler | $\Delta x = \lvert x - x_0 \rvert$ | wie $x$ |
| Relativer Fehler | $\dfrac{\Delta x}{x_0}$ | – |
| Prozentueller Fehler | $\dfrac{\Delta x}{x_0} \cdot 100$ | % |
| Umrechnung | $x\ \text{km/h} = \dfrac{x}{3{,}6}\ \text{m/s}$, $\quad x\ \text{m/s} = x \cdot 3{,}6\ \text{km/h}$ | |
| Mittlere Geschwindigkeit | $\bar v = \dfrac{\Delta s}{\Delta t}$ | m/s |
| Mittlere Beschleunigung | $\bar a = \dfrac{\Delta v}{\Delta t}$ | m/s² |
| Kraft | $F = m \cdot a$ | N = kg·m/s² |
| Impuls | $p = m \cdot v$ | N·s |
| Arbeit | $W = F \cdot s$ | J = N·m |
| Kinetische Energie | $E_{kin} = \dfrac{m \cdot v^2}{2}$ | J |
| Druck | $p = \dfrac{F}{A}$ | Pa = N/m², $10^5$ Pa = 1 bar |
| Gewichtskraft | $F_g = m \cdot g$ | N |
| Dichte | $\rho = \dfrac{m}{V}$ | kg/m³ |

## Bezugssysteme und Schwerpunkt ([Kapitel 2](kapitel/02-bezugssysteme-und-schwerpunkt.md))

| Was | Formel |
|---|---|
| Relativgeschwindigkeit von A aus Sicht von B | $v_{A,B} = v_A - v_B$ |
| Massenmittelpunkt | $x_{Mm} = \dfrac{m_1 \cdot x_1 + m_2 \cdot x_2 + \dots}{m_1 + m_2 + \dots}$ (ebenso für $y$ und $z$) |
| Flächenschwerpunkt | $x_{Mm} = \dfrac{A_1 \cdot x_{1s} + A_2 \cdot x_{2s} + \dots}{A_1 + A_2 + \dots}$ (ebenso für $y$) |
| Fläche mit Ausschnitt | $x_{Mm} = \dfrac{A_1 \cdot x_{1s} - A_2 \cdot x_{2s}}{A_1 - A_2}$ (ebenso für $y$) |

## Gleichförmige Bewegung ([Kapitel 3](kapitel/03-gleichfoermige-bewegung.md))

| Was | Formel |
|---|---|
| Weg | $s(t) = v \cdot t$ |
| Durchschnittsgeschwindigkeit | $\bar v = \dfrac{s_{ges}}{t_{ges}}$ |
| Verfolgungsaufgabe | gleiche Wege: $s_1 = s_2$ |
| Begegnungsaufgabe | $s_{ges} = s_1 + s_2$ |

Im v-t-Diagramm ist die Fläche unter der Kurve der Weg, im s-t-Diagramm ist die Steigung die Geschwindigkeit.

## Gleichmäßig beschleunigte Bewegung ([Kapitel 4](kapitel/04-beschleunigte-bewegung.md))

| Was | Formel |
|---|---|
| Beschleunigung | $a = \dfrac{v_2 - v_1}{t}$ |
| Endgeschwindigkeit | $v_2 = v_1 + a \cdot t$ |
| Zeit | $t = \dfrac{v_2 - v_1}{a}$ |
| Weg aus den Geschwindigkeiten | $s = v_1 \cdot t + \dfrac{1}{2} \cdot (v_2 - v_1) \cdot t$ |
| Weg aus der Beschleunigung | $s = v_1 \cdot t + \dfrac{1}{2} \cdot a \cdot t^2$ |
| Weg ohne Zeit | $s = \dfrac{v_2^2 - v_1^2}{2 \cdot a}$ |

Bei einer Verzögerung ist $a$ negativ; die Formeln bleiben gleich.

## Freier Fall, Würfe und Überlagerung ([Kapitel 5](kapitel/05-fall-wurf-ueberlagerung.md))

| Was | Formel |
|---|---|
| Erdbeschleunigung | $g = 9{,}81\ \text{m/s}^2$ |
| Freier Fall | $s = \dfrac{1}{2} \cdot g \cdot t^2$, $\quad v = g \cdot t$, $\quad t = \sqrt{\dfrac{2 \cdot s}{g}}$ |
| Lotrechter Wurf nach oben | $v(t) = v_0 - g \cdot t$, $\quad h(t) = v_0 \cdot t - \dfrac{1}{2} \cdot g \cdot t^2$ |
| Umkehrzeitpunkt | $t_u = \dfrac{v_0}{g}$ |
| Flugzeit | $t_F = 2 \cdot \dfrac{v_0}{g}$ |
| Maximale Höhe | $h_{max} = \dfrac{v_0^2}{2 \cdot g}$ |
| Horizontaler Wurf | $s_x = v_x \cdot t$, $\quad s_y = \dfrac{1}{2} \cdot g \cdot t^2$, $\quad v_y = g \cdot t$ |
| Auftreffgeschwindigkeit | $v_A = \sqrt{v_{x,A}^2 + v_{y,A}^2}$ |
| Schiefer Wurf | $s_x(t) = v_0 \cdot \cos(\alpha) \cdot t$, $\quad s_y(t) = v_0 \cdot \sin(\alpha) \cdot t - \dfrac{1}{2} \cdot g \cdot t^2$ |
| Größte Wurfweite | bei $\alpha = 45^\circ$ |
| Geschwindigkeiten in einer Linie | $v = v_1 + v_2$ (mit Vorzeichen) |
| Geschwindigkeiten im rechten Winkel | $v_R = \sqrt{v_1^2 + v_2^2}$ |

Die Formeln zum freien Fall stehen auf einer Heftseite, die nicht fotografiert ist; sie sind hier aus dem Beispiel auf
Seite 30 und aus Kapitel 4 (mit $v_1 = 0$, $a = g$) übernommen.

## Rotation ([Kapitel 6](kapitel/06-rotation.md), [E3](erklaerungen/e3-drehbewegung.md))

Aus dem Heft stammt nur die erste Zeile; die übrigen Formeln sind im Erklärkapitel E3 ergänzt.

| Was | Formel | Einheit |
|---|---|---|
| Winkelgeschwindigkeit | $\omega = \dfrac{\varphi}{t}$, allgemein $\omega = \dfrac{\Delta \varphi}{\Delta t}$ | rad/s |
| Drehwinkel | $\varphi = \dfrac{b}{r}$ ($b$ Bogenlänge, $r$ Radius) | rad |
| Bogenlänge | $b = \varphi \cdot r$ | m |
| Grad in Radiant | $\varphi_{rad} = \varphi_{Grad} \cdot \dfrac{\pi}{180}$ | $360^\circ = 2\pi$ rad |
| Radiant in Grad | $\varphi_{Grad} = \varphi_{rad} \cdot \dfrac{180}{\pi}$ | |
| Bahngeschwindigkeit | $v = \omega \cdot r$ | m/s |
| Drehzahl, Frequenz | $n = \dfrac{N}{t}$, $\quad f = \dfrac{N}{t}$ ($N$ Anzahl der Umdrehungen) | U/min, Hz = 1/s |
| Periodendauer | $T = \dfrac{1}{f}$ | s |
| Winkelgeschwindigkeit aus der Frequenz | $\omega = 2\pi \cdot f$, $\quad \omega = \dfrac{2\pi \cdot n}{60}$ ($n$ in U/min) | rad/s |

## Flussüberquerung ([E2](erklaerungen/e2-ueberlagerung-von-bewegungen.md))

| Was | Formel |
|---|---|
| Resultierende Geschwindigkeit (Hypotenuse) | $v_R = \sqrt{v_B^2 + v_F^2}$ |
| Teilgeschwindigkeit (Kathete) | $v_B = \sqrt{v_R^2 - v_F^2}$ |
| Flussbreite, Abdrift, Fahrstrecke | $b = v_B \cdot t$, $\quad s_F = v_F \cdot t$, $\quad s_R = v_R \cdot t$ (dieselbe Zeit $t$) |
