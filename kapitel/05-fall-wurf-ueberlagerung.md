# 5 Freier Fall, Würfe und Überlagerung

## 5.1 Freier Fall

Im luftleeren Raum werden alle Körper mit der Erdbeschleunigung $g = 9{,}81\ \text{m/s}^2$ in Richtung Erdmittelpunkt
beschleunigt. Der freie Fall kann demnach als eine beschleunigte Bewegung in Richtung Erdmittelpunkt angesehen werden,
wobei der zurückgelegte Weg der Fallhöhe entspricht.

$$s \mathrel{\widehat{=}} h$$

> **Lücke im Heft:** Die folgende Heftseite mit den Formeln und Beispielen zum freien Fall ist nicht fotografiert. Die
> Formeln und fünf Beispiele stehen aus den Unterlagen zum 2. Test in [Abschnitt 5.6](#56-ergänzungen-aus-den-unterlagen).

<sub>Heft Seite 30</sub>

Schluss eines Beispiels: Ein Stein fällt aus 100 m. Wie lange braucht er für die letzten 30 m? Gerechnet wird die
Fallzeit für $s_2 = 100$ m minus die Fallzeit für die ersten $s_1 = 70$ m:

$$t_{s_2,s_1} = \sqrt{\frac{2 \cdot s_2}{g}} - \sqrt{\frac{2 \cdot s_1}{g}} = \sqrt{\frac{2 \cdot 100}{9{,}81}} - \sqrt{\frac{2 \cdot 70}{9{,}81}} = 0{,}737\ \text{s}$$

## 5.2 Lotrechter Wurf nach oben

Ein Körper wird mit einer Anfangsgeschwindigkeit $v_0$ nach oben geworfen. Ohne Erdbeschleunigung würde er eine
geradlinige gleichförmige Bewegung nach oben durchführen. Durch die Erdbeschleunigung wird er aber auch gleichzeitig
nach unten beschleunigt. Die Überlagerung dieser beiden Bewegungen beschreibt die wirkliche Bewegung des Körpers.

$$a(t) = -g \qquad \text{(Minus, weil nach unten; } s \text{ zeigt nach oben)}$$

$$v(t) = v_0 - g \cdot t$$

$$h(t) = v_0 \cdot t - \frac{1}{2} \cdot g \cdot t^2$$

**Beispiel 5.1:** Ein Ball wird mit $v_0 = 20\ \text{m/s}$ nach oben geworfen (gerechnet mit $g \approx 10\ \text{m/s}^2$).
Gesucht: v-t- und h-t-Diagramm, Umkehrzeitpunkt und maximale Höhe.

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

**Beispiel 5.2:** Ein Ball wird senkrecht hochgeworfen und kommt nach 3 s zurück. Gesucht: Abwurfgeschwindigkeit und
Steighöhe. Die Flugzeit ist $t_F = 3\ \text{s}$, also $t_u = 1{,}5\ \text{s}$.

$$t_u = \frac{v_0}{g} \;\rightarrow\; v_0 = g \cdot t_u = 9{,}81 \cdot 1{,}5 = 14{,}715\ \text{m/s}$$

$$h_{max} = \frac{v_0^2}{2 \cdot g} = \frac{14{,}715^2}{2 \cdot 9{,}81} = 11{,}036\ \text{m}$$

**Beispiel 5.3:** Ein Stein erreicht beim lotrechten Wurf die Scheitelhöhe $h_{max} = 100\ \text{m}$. Gesucht:
a) Anfangsgeschwindigkeit und Steigzeit, b) Flugzeit, c) die Höhe 1 s vor dem Erreichen des Scheitelpunkts.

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

> **Lücke im Heft:** Die gegenüberliegende Heftseite (ein Beispiel mit 100 m Höhe) ist nicht fotografiert. Das Beispiel
> steht aus den Unterlagen zum 2. Test als Beispiel 5.13 in [Abschnitt 5.6](#56-ergänzungen-aus-den-unterlagen).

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

**Beispiel 5.6 – Boot fährt flussabwärts hin und flussaufwärts zurück:** Ein Boot fährt mit 10 km/h auf einem Fluss,
der mit 5 km/h fließt. a) Wie groß ist die resultierende Geschwindigkeit mit und gegen die Strömung? b) Wie lange
braucht es für 20 km mit der Strömung und wieder zurück?

| | Fluss | Boot | resultierend |
|---|---|---|---|
| ① Hinweg | $v_F = 5$ km/h | $v_B = 10$ km/h | $v_{Hin} = v_F + v_B = 15$ km/h |
| ② Rückweg | $v_F = 5$ km/h | $v_B = -10$ km/h | $v_{Rück} = v_F + v_B = -5$ km/h |

$$s_{Hin} = 20\ \text{km} \qquad s_{Rück} = -20\ \text{km}$$

$$t_{ges} = t_{Hin} + t_{Rück} = \frac{s_{Hin}}{v_{Hin}} + \frac{s_{Rück}}{v_{Rück}} = \frac{20}{15} + \frac{-20}{-5} = 5{,}\dot{3}\ \text{h}$$

**Beispiel 5.7 – Boot quert den Fluss:** Ein Boot überquert einen Fluss und wird 50 m abgetrieben. Die
Flussgeschwindigkeit beträgt 5 m/s, die resultierende Geschwindigkeit 10 m/s. Gesucht: Eigengeschwindigkeit des
Boots, Fahrzeit und Flussbreite.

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

## 5.6 Ergänzungen aus den Unterlagen

> **Quelle:** Dieser Abschnitt steht nicht im Heft, sondern stammt aus den Unterlagen zum 2. Test. Die Angaben sind in
> eigenen Worten wiedergegeben, die Rechnungen nachgerechnet.

### Freier Fall: Formeln und Beispiele

Der freie Fall ist eine gleichmäßig beschleunigte Bewegung aus der Ruhe ($v_1 = 0$) mit $a = g$. Aus den Formeln von
[Kapitel 4](04-beschleunigte-bewegung.md) wird damit:

$$s = h = \frac{1}{2} \cdot g \cdot t_{Fall}^2 \qquad t_{Fall} = \sqrt{\frac{2 \cdot h}{g}} \qquad v_{Fall} = g \cdot t_{Fall}$$

Weg zwischen zwei Zeitpunkten $t_1$ und $t_2$:

$$s_{[t_2,t_1]} = \frac{1}{2} \cdot g \cdot (t_2^2 - t_1^2)$$

**Beispiel 5.8:** Ein Körper fällt 5 s lang. Gesucht: Geschwindigkeit beim Aufprall und Fallhöhe.

$$v_2 = g \cdot t = 9{,}81 \cdot 5 = 49{,}05\ \text{m/s} = 176{,}58\ \text{km/h}$$

$$s = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 5^2 = 122{,}625\ \text{m}$$

**Beispiel 5.9:** Aus welcher Höhe muss ein Körper fallen, um 50 km/h zu erreichen, und wie lange fällt er?

$$s = \frac{v_2^2 - v_1^2}{2 \cdot g} = \frac{\left(\frac{50}{3{,}6}\right)^2 - 0^2}{2 \cdot 9{,}81} \approx 9{,}83\ \text{m}$$

$$t = \frac{v_2 - v_1}{g} = \frac{\frac{50}{3{,}6} - 0}{9{,}81} \approx 1{,}42\ \text{s}$$

**Beispiel 5.10:** Wie lange dauert ein Fall aus 100 m, und welche Geschwindigkeit wird erreicht?

$$t = \sqrt{\frac{2 \cdot s}{g}} = \sqrt{\frac{2 \cdot 100}{9{,}81}} \approx 4{,}515\ \text{s}$$

$$v_2 = g \cdot t = 9{,}81 \cdot 4{,}515 \approx 44{,}29\ \text{m/s}$$

**Beispiel 5.11:** Welche Strecke durchfällt ein Körper in der ersten, zweiten und dritten Sekunde?

$$s_{[t_2,t_1]} = s(t_2) - s(t_1) = \frac{1}{2} \cdot g \cdot (t_2^2 - t_1^2)$$

| Zeitabschnitt | Rechnung | Strecke |
|---|---|---|
| 1. Sekunde (0 s bis 1 s) | $\frac{1}{2} \cdot g \cdot (1^2 - 0^2)$ | 4,905 m |
| 2. Sekunde (1 s bis 2 s) | $\frac{1}{2} \cdot g \cdot (2^2 - 1^2)$ | 14,715 m |
| 3. Sekunde (2 s bis 3 s) | $\frac{1}{2} \cdot g \cdot (3^2 - 2^2)$ | 24,525 m |

**Beispiel 5.12:** Ein Stein fällt aus 100 m. Wie lange braucht er für die letzten 30 m? Die Rechnung dazu steht im
Heft (oben in [Abschnitt 5.1](#51-freier-fall)): Fallzeit für 100 m minus Fallzeit für die ersten 70 m,
$4{,}515\ \text{s} - 3{,}778\ \text{s} \approx 0{,}737\ \text{s}$.

### Horizontaler Wurf: Formeln und Beispiel

Mit dem Auftreffpunkt A und der Auftreffzeit $t_A$:

$$s_{x,A} = v_x \cdot t_A \qquad t_A = \frac{s_{x,A}}{v_x} \qquad s_{y,A} = \frac{1}{2} \cdot g \cdot t_A^2 \qquad t_{Fall} = \sqrt{\frac{2 \cdot s_{y,A}}{g}}$$

$$v_{y,A} = g \cdot t_A \qquad v_A = \sqrt{v_x^2 + v_{y,A}^2}$$

**Beispiel 5.13:** Ein Gegenstand wird aus 100 m Höhe bei einer Geschwindigkeit von 100 km/h fallen gelassen. Wie weit
vom Abwurfpunkt entfernt trifft er auf, und wie groß ist der Betrag der Geschwindigkeit beim Auftreffen?

$$t_{Fall} = \sqrt{\frac{2 \cdot s_y}{g}} = \sqrt{\frac{2 \cdot 100}{9{,}81}} \approx 4{,}515\ \text{s}$$

$$s_x = v_x \cdot t_{Fall} = \frac{100}{3{,}6} \cdot 4{,}515 \approx 125{,}42\ \text{m}$$

$$v_A = \sqrt{v_x^2 + (g \cdot t_{Fall})^2} = \sqrt{\left(\frac{100}{3{,}6}\right)^2 + (9{,}81 \cdot 4{,}515)^2} \approx 52{,}28\ \text{m/s}$$

**Zu Beispiel 5.5:** Die Angabe lautet sinngemäß: Mit welcher Geschwindigkeit muss eine Federpistole einen Ball in 2 m
Höhe waagrecht abschießen, damit er 10 m weit fliegt, und wie groß ist die Geschwindigkeit beim Auftreffen? Der zweite
Teil fehlt im Heft:

$$v_A = \sqrt{v_x^2 + (g \cdot t_{Fall})^2} = \sqrt{15{,}66^2 + (9{,}81 \cdot 0{,}6386)^2} \approx 16{,}87\ \text{m/s}$$

### Überlagerung: zwei weitere Beispiele

**Beispiel 5.14 (Gegenwind und Rückenwind):** Für eine 200 km lange Strecke braucht ein Flugzeug bei Gegenwind
1 h 30 min, bei Rückenwind 50 min. Gesucht: Eigengeschwindigkeit des Flugzeugs und Windgeschwindigkeit.

Bei Gegenwind ist das Flugzeug um die Windgeschwindigkeit langsamer, bei Rückenwind um sie schneller:

$$v_F - v_W = \frac{200\ \text{km}}{1{,}5\ \text{h}} = 133{,}3\ \text{km/h} \qquad\qquad v_F + v_W = \frac{200\ \text{km}}{\frac{5}{6}\ \text{h}} = 240\ \text{km/h}$$

Beide Gleichungen addieren (der Wind fällt weg), dann durch 2 dividieren:

$$2 \cdot v_F = 133{,}3 + 240 \;\Rightarrow\; v_F \approx 186{,}7\ \text{km/h} \qquad v_W = 240 - 186{,}7 \approx 53{,}3\ \text{km/h}$$

**Beispiel 5.15 (Boot landet genau gegenüber):** Ein Boot überquert einen Fluss in 30 s und landet genau gegenüber.
Strömung 3 m/s, Eigengeschwindigkeit des Boots 5 m/s. Gesucht: resultierende Geschwindigkeit und Flussbreite.

Das Boot muss schräg gegen die Strömung steuern; seine Eigengeschwindigkeit ist die Hypotenuse:

$$v_{res} = \sqrt{v_{Boot}^2 - v_{Fluss}^2} = \sqrt{5^2 - 3^2} = 4\ \text{m/s} \qquad s_{Breite} = v_{res} \cdot t = 4 \cdot 30 = 120\ \text{m}$$

Ausführlich erklärt in [E2.6](../erklaerungen/e2-ueberlagerung-von-bewegungen.md).

---

[← Gleichmäßig beschleunigte Bewegung](04-beschleunigte-bewegung.md) · [Inhalt](../README.md) · [Kinematik der Rotation →](06-rotation.md)
