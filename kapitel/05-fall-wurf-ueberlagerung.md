# 5 Freier Fall, Würfe und Überlagerung

## 5.1 Freier Fall

Im luftleeren Raum werden alle Körper mit der Erdbeschleunigung $g = 9{,}81\ \text{m/s}^2$ in Richtung Erdmittelpunkt
beschleunigt. Der freie Fall kann demnach als eine beschleunigte Bewegung in Richtung Erdmittelpunkt angesehen werden,
wobei der zurückgelegte Weg der Fallhöhe entspricht.

$$s \mathrel{\widehat{=}} h$$

> **Lücke:** Die folgende Heftseite mit den Formeln und Beispielen zum freien Fall ist nicht fotografiert (siehe
> [Anmerkungen](../anmerkungen.md)). Seite 30 beginnt mitten in einer Rechnung.

<sub>Heft Seite 30</sub>

Schluss eines Beispiels – Zeitunterschied zwischen den Fallhöhen $s_1 = 70$ m und $s_2 = 100$ m:

$$t_{s_2,s_1} = \sqrt{\frac{2 \cdot s_2}{g}} - \sqrt{\frac{2 \cdot s_1}{g}} = \sqrt{\frac{2 \cdot 100}{9{,}81}} - \sqrt{\frac{2 \cdot 70}{9{,}81}} = 0{,}737\ \text{s}$$

## 5.2 Lotrechter Wurf nach oben

Ein Körper wird mit einer Anfangsgeschwindigkeit $v_0$ nach oben geworfen. Ohne Erdbeschleunigung würde er eine
geradlinige gleichförmige Bewegung nach oben durchführen. Durch die Erdbeschleunigung wird er aber auch gleichzeitig
nach unten beschleunigt. Die Überlagerung dieser beiden Bewegungen beschreibt die wirkliche Bewegung des Körpers.

$$a(t) = -g \qquad \text{(Minus, weil nach unten; } s \text{ zeigt nach oben)}$$

$$v(t) = v_0 - g \cdot t$$

$$h(t) = v_0 \cdot t - \frac{1}{2} \cdot g \cdot t^2$$

**Beispiel 5.1:** $v_0 = 20\ \text{m/s}$, $g = 10\ \text{m/s}^2$

| $t$ [s] | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $v$ [m/s] | 20 | 10 | 0 | −10 | −20 |

![v-t- und h-t-Diagramm des lotrechten Wurfs](../diagramme/lotrechter-wurf.svg)

> **v-t-Diagramm:** fallende Gerade von (0 | 20) durch (2 | 0) bis (4 | −20).

<sub>Heft Seite 31</sub>

$$h(t) = 20 \cdot t - \frac{1}{2} \cdot 10 \cdot t^2$$

| $t$ [s] | 0 | 1 | 1,5 | 2 | 2,5 | 3 | 3,5 | 4 |
|---|---|---|---|---|---|---|---|---|
| $h$ [m] | 0 | 15 | 18,75 | 20 | 18,75 | 15 | 8,75 | 0 |

> **h-t-Diagramm:** Bogen von (0 | 0) über den Höchstwert (2 | 20) bis (4 | 0). Das ist **keine Wurfparabel** (keine
> Flugbahn), sondern die Höhe über der Zeit.

Solange die Geschwindigkeit positiv ist, steigt der Körper nach oben. An seinem höchsten Punkt (Scheitelpunkt /
Hochpunkt) ist seine Geschwindigkeit $v(t) = 0$ – danach beginnt er zu fallen. Die Aufstiegszeit und die Fallzeit sind
dann gleich lang.

**Gesucht:** Umkehrzeitpunkt $t_u$, Flugzeit $t_F$, maximale Höhe $h_{max}$

Umkehrzeitpunkt – im höchsten Punkt ist $v(t) = 0$:

$$\begin{aligned}
v_0 - g \cdot t &= 0 && |\ + g \cdot t \\
v_0 &= g \cdot t && |\ : g \\
\frac{v_0}{g} &= t
\end{aligned}$$

$$\boxed{t_u = \frac{v_0}{g}}$$

Flugzeit:

$$\boxed{t_F = t_u \cdot 2 = 2 \cdot \frac{v_0}{g}}$$

Das, was er nach oben (↑) braucht, braucht er auch nach unten (↓).

<sub>Heft Seite 32</sub>

Maximale Höhe – $t_u$ in $h(t)$ einsetzen:

$$h(t_u) = v_0 \cdot t_u - \frac{1}{2} \cdot g \cdot t_u^2$$

$$h_{max} = \frac{v_0 \cdot v_0}{g} - \frac{1}{2} \cdot g \cdot \frac{v_0^2}{g^2} \qquad \text{(kürzen!)}$$

$$h_{max} = \frac{v_0^2}{g} - \frac{v_0^2}{2g} = \frac{2 v_0^2 - v_0^2}{2g}$$

$$\boxed{h_{max} = \frac{v_0^2}{2 \cdot g}}$$

**Beispiel 5.2:** Flugzeit $t_F = 3\ \text{s}$, also $t_u = 1{,}5\ \text{s}$

$$t_u = \frac{v_0}{g} \;\rightarrow\; v_0 = g \cdot t_u = 9{,}81 \cdot 1{,}5 = 14{,}715\ \text{m/s}$$

$$h_{max} = \frac{v_0^2}{2 \cdot g} = \frac{14{,}715^2}{2 \cdot 9{,}81} = 11{,}036\ \text{m}$$

**Beispiel 5.3:** $h_{max} = 100\ \text{m}$

$$h_{max} = \frac{v_0^2}{2 \cdot g} \;\rightarrow\; v_0 = \sqrt{h_{max} \cdot 2 \cdot g} = \sqrt{100 \cdot 2 \cdot 9{,}81} = 44{,}29\ \text{m/s}$$

$$t_u = \frac{v_0}{g} = \frac{44{,}29\ \text{m/s}}{9{,}81\ \text{m/s}^2} = 4{,}515\ \text{s}$$

<sub>Heft Seite 33</sub>

$$t_F = 2 \cdot t_u = 9{,}029\ \text{s}$$

Höhe eine Sekunde vor dem Umkehrpunkt, $t_x = t_u - 1\ \text{s} = 3{,}515\ \text{s}$:

$$h(t_x) = v_0 \cdot t_x - \frac{1}{2} \cdot g \cdot t_x^2 = 44{,}29 \cdot 3{,}515 - \frac{1}{2} \cdot 9{,}81 \cdot 3{,}515^2 = 95{,}08\ \text{m}$$

## 5.3 Horizontaler Wurf

Ein horizontaler Wurf wird durch die Überlagerung einer gleichförmigen Bewegung in x-Richtung und einer gleichmäßig
beschleunigten Bewegung nach unten beschrieben.

![Skizze des horizontalen Wurfs](../diagramme/horizontaler-wurf.svg)

> **Skizze:** Abwurf mit $v_0$ waagrecht nach rechts, die Bahn krümmt sich nach unten bis zum Auftreffpunkt A; dort
> sind die Geschwindigkeitskomponenten $v_{x,A}$ (waagrecht) und $v_{y,A}$ (senkrecht) sowie die resultierende
> Geschwindigkeit $v_A$ eingezeichnet.

Waagrecht (gleichförmig):

$$s_x = v_x \cdot t \qquad s_x(t_{Fall}) = v_x \cdot t_{Fall}$$

Senkrecht (gleichmäßig beschleunigt):

$$s_g = \frac{1}{2} \cdot g \cdot t^2 \qquad v_g = g \cdot t \qquad s_y(t_{Fall}) = \frac{1}{2} \cdot g \cdot t_{Fall}^2$$

Auftreffgeschwindigkeit:

$$v_A = \sqrt{v_{x,A}^2 + v_{y,A}^2}$$

**Beispiel 5.4:** $v_0 = 10\ \text{m/s}$, $g \approx 10\ \text{m/s}^2$

| $t$ [s] | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $x$ [m] | 0 | 10 | 20 | 30 | 40 |
| $y$ [m] | 0 | 5 | 20 | 45 | 80 |

![Bahnkurve des horizontalen Wurfs](../diagramme/horizontaler-wurf-bahn.svg)

> **Bahnkurve:** x-Achse nach rechts, y-Achse nach unten; die Punkte der Tabelle ergeben eine nach unten geöffnete
> Parabel.

> **Lücke:** Die gegenüberliegende Heftseite (ein Beispiel mit 100 m Höhe) ist nicht fotografiert (siehe
> [Anmerkungen](../anmerkungen.md)).

<sub>Heft Seite 34</sub>

**Beispiel 5.5:** Wurfweite $s_{x,A} = 10\ \text{m}$, Fallhöhe $s_{y,A} = 2\ \text{m}$. Gesucht: $v_x$

$$s_{x,A} = v_x \cdot t_{Fall} \qquad s_{y,A} = \frac{1}{2} \cdot g \cdot t_{Fall}^2 \qquad v_{y,A} = g \cdot t_{Fall} \qquad v_A = \sqrt{v_{x,A}^2 + v_{y,A}^2}$$

Fallzeit aus der Fallhöhe:

$$t = \sqrt{\frac{2 \cdot s_{y,A}}{g}} = \sqrt{\frac{2 \cdot 2}{9{,}81}} = 0{,}639\ \text{s}$$

Geschwindigkeit aus der Wurfweite:

$$s_x = v_x \cdot t \;\rightarrow\; v_x = \frac{s_x}{t} = \frac{10}{0{,}639} = 15{,}65\ \text{m/s}$$

## 5.4 Schiefer Wurf

![Skizze des schiefen Wurfs](../diagramme/schiefer-wurf.svg)

> **Skizze:** Abwurf im Ursprung mit $v_0$ unter dem Winkel $\alpha$ zur x-Achse, punktierte Wurfparabel.

$$s_x(t) = v_0 \cdot \cos(\alpha) \cdot t$$

$$s_y(t) = v_0 \cdot \sin(\alpha) \cdot t - \frac{1}{2} \cdot g \cdot t^2$$

Bei einer gegebenen Geschwindigkeit $v_0$ erreicht man die maximale Reichweite immer für einen Winkel
$\alpha = 45^\circ$.

<sub>Heft Seite 35</sub>

## 5.5 Überlagerung von Bewegungen

> **Mehr dazu:** [E2 Überlagerung von Bewegungen](../erklaerungen/e2-ueberlagerung-von-bewegungen.md) erklärt die beiden
> Boot-Beispiele Schritt für Schritt, mit Pythagoras, Übungen und Lösungen (optionales Erklärkapitel).

Die Geschwindigkeit ist eigentlich eine vektorielle Größe, und dies muss in einigen Beispielen berücksichtigt werden.

**Beispiel 5.6 – Boot fährt flussabwärts hin und flussaufwärts zurück:**

| | Fluss | Boot | resultierend |
|---|---|---|---|
| ① Hinweg | $v_F = 5$ km/h | $v_B = 10$ km/h | $v_{Hin} = v_F + v_B = 15$ km/h |
| ② Rückweg | $v_F = 5$ km/h | $v_B = -10$ km/h | $v_{Rück} = v_F + v_B = -5$ km/h |

$$s_{Hin} = 20\ \text{km} \qquad s_{Rück} = -20\ \text{km}$$

$$t_{ges} = t_{Hin} + t_{Rück} = \frac{s_{Hin}}{v_{Hin}} + \frac{s_{Rück}}{v_{Rück}} = \frac{20}{15} + \frac{-20}{-5} = 5{,}\dot{3}\ \text{h}$$

**Beispiel 5.7 – Boot quert den Fluss:**

![Geschwindigkeitsdreieck des Boots](../diagramme/boot-quer.svg)

> **Skizze:** Das Boot steuert mit $v_B$ quer zum Fluss, die Strömung $v_F$ treibt es seitlich ab; die resultierende
> Geschwindigkeit $v_R$ ist die Diagonale.

- B … Boot
- F … Fluss
- R … resultierende Geschwindigkeit

$$v_F = 5\ \text{m/s} \qquad v_R = 10\ \text{m/s}$$

$$v_R = \sqrt{v_B^2 + v_F^2} \;\rightarrow\; v_B = \sqrt{v_R^2 - v_F^2} = \sqrt{10^2 - 5^2} = 8{,}66\ \text{m/s}$$

Fahrzeit (Abdrift 50 m mit $v_F$) und Flussbreite:

$$v = \frac{s}{t} \;\rightarrow\; t = \frac{s}{v} = \frac{50}{5} = 10\ \text{s}$$

$$v = \frac{s}{t} \;\Rightarrow\; s = v_B \cdot t = 8{,}66 \cdot 10 = 86{,}6\ \text{m}$$

---

[← Gleichmäßig beschleunigte Bewegung](04-beschleunigte-bewegung.md) · [Inhalt](../README.md) · [Kinematik der Rotation →](06-rotation.md)
