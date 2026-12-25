# E5 Vorbereitung auf den 2. Test

> **Optionales Erklärkapitel.** Es fasst zusammen, was laut den Unterlagen zum 2. Test (Formelzettel, Beispielsammlung,
> fünf Übungsblätter) verlangt wird. Die Unterlagen selbst sind nicht Teil dieses Repositorys. In
> [E5.5](#e55-die-aufgaben-der-übungsblätter-mit-lösungen) stehen alle Aufgaben in eigenen Worten, jeweils mit durchgerechnetem
> Lösungsweg zum Aufklappen.

## E5.1 Der Stoff

| Thema | Wo im Skriptum |
|---|---|
| Gleichmäßig beschleunigte und verzögerte Bewegung | [Kapitel 4.1](../kapitel/04-beschleunigte-bewegung.md), Beispiele 4.1 bis 4.3 und 4.6 bis 4.10 |
| Zusammengesetzte Bewegungen | [Kapitel 4.2](../kapitel/04-beschleunigte-bewegung.md), Beispiele 4.4 und 4.5 |
| Freier Fall | [Kapitel 5.1 und 5.6](../kapitel/05-fall-wurf-ueberlagerung.md), Beispiele 5.8 bis 5.12 |
| Überlagerung von Bewegungen | [Kapitel 5.5](../kapitel/05-fall-wurf-ueberlagerung.md), Beispiele 5.6, 5.7, 5.14, 5.15; [E2](e2-ueberlagerung-von-bewegungen.md) |
| Lotrechter Wurf nach oben | [Kapitel 5.2](../kapitel/05-fall-wurf-ueberlagerung.md), Beispiele 5.1 bis 5.3 |
| Horizontaler Wurf | [Kapitel 5.3 und 5.6](../kapitel/05-fall-wurf-ueberlagerung.md), Beispiele 5.4, 5.5, 5.13 |
| Gleichförmige Drehbewegung | [Kapitel 6.1 und 6.2](../kapitel/06-rotation.md), Beispiele 6.1 bis 6.3; [E3](e3-drehbewegung.md) |
| Gleichmäßig beschleunigte Drehbewegung | [Kapitel 6.3](../kapitel/06-rotation.md), Beispiele 6.4 bis 6.6 |

Der schiefe Wurf (Kapitel 5.4) kommt in den Unterlagen zum Test nicht vor.

## E5.2 Der Formelzettel

Auf dem Formelzettel stehen diese Formeln (alle auch in der [Formelsammlung](../formelsammlung.md)):

| Bereich | Formeln auf dem Formelzettel |
|---|---|
| Gleichförmige Bewegung | $a = 0$, $v = \frac{s}{t}$ |
| Gleichförmige Rotation | $\alpha = 0$, $\omega = \frac{\varphi}{t}$, $\omega = \frac{2\pi}{T} = 2\pi \cdot f$, $n = f \cdot 60$, $f = \frac{1}{T}$, $f = \frac{N}{t}$ |
| Gleichmäßig beschleunigte Bewegung | $a = \frac{v_2 - v_1}{t}$ mit allen Umstellungen, die drei Weg-Formeln, dazu $a = \frac{v_2^2 - v_1^2}{2s}$, $v_2 = \sqrt{2sa + v_1^2}$, $v_1 = \sqrt{v_2^2 - 2sa}$ |
| Gleichmäßig beschleunigte Rotation | $\omega_2 = \omega_1 + \alpha \cdot t$ und die drei Formeln für $\varphi$ |
| Translation und Rotation | $s_{Bahn} = \varphi \cdot r$, $v_{Bahn} = \omega \cdot r$, $a_{Bahn} = \alpha \cdot r$ |
| Freier Fall | $h = \frac{1}{2} g \cdot t_{Fall}^2$, $t_{Fall} = \sqrt{\frac{2h}{g}}$, $v_{Fall} = g \cdot t_{Fall}$, $s_{[t_2,t_1]} = \frac{1}{2} g \cdot (t_2^2 - t_1^2)$ |
| Wurf nach oben | $t_u = \frac{v_0}{g}$, $h_{max} = \frac{1}{2} \cdot \frac{v_0^2}{g} = \frac{1}{2} \cdot t_u^2 \cdot g$, $t_{Flug} = 2 \cdot t_u$ |
| Horizontaler Wurf | $s_x = v_x \cdot t$, $t_A = \frac{s_{x,A}}{v_x}$, $v_y = g \cdot t$, $s_y = \frac{1}{2} g \cdot t^2$, $t_{Fall} = \sqrt{\frac{2 s_{y,A}}{g}}$, $v_A = \sqrt{v_x^2 + v_{y,A}^2}$ |

**Nicht auf dem Formelzettel**, also im Kopf zu behalten:

- Umrechnung km/h in m/s: durch 3,6. Zurück: mal 3,6.
- Überlagerung: auf derselben Linie addieren oder subtrahieren, im rechten Winkel Pythagoras
  ($v_{res} = \sqrt{v_1^2 + v_2^2}$ für die Hypotenuse, $v_1 = \sqrt{v_{res}^2 - v_2^2}$ für eine Kathete).
- Umdrehungen aus dem Drehwinkel: $N = \dfrac{\varphi}{2\pi}$.
- Radius ist der halbe Durchmesser.
- Zeit vor dem Rechnen in Sekunden, Längen in Meter umrechnen (1 ms = 0,001 s, 1 cm = 0,01 m).
- Wurf nach oben: Die Auftreffgeschwindigkeit ist so groß wie die Abwurfgeschwindigkeit, nur nach unten.
- Zusammengesetzte Bewegung: Wege und Zeiten der Abschnitte addieren.

## E5.3 Welche Formel? Die Fünf-Größen-Methode

Bei der gleichmäßig beschleunigten Bewegung gibt es fünf Größen: $v_1$, $v_2$, $a$, $t$, $s$. In jeder Aufgabe sind
drei bekannt. Schreib alle fünf auf, mit Wert oder Fragezeichen, und bei Größen, die weder gegeben noch gefragt sind,
„nicht gefragt“. Dann nimm die Formel, in der die nicht gefragte Größe **nicht vorkommt**:

| Diese Größe kommt nicht vor | Formel | Drehbewegung |
|---|---|---|
| $s$ | $v_2 = v_1 + a \cdot t$ | $\omega_2 = \omega_1 + \alpha \cdot t$ |
| $a$ | $s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t$ | $\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot (\omega_2 - \omega_1) \cdot t$ |
| $v_2$ | $s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2$ | $\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot \alpha \cdot t^2$ |
| $t$ | $s = \dfrac{v_2^2 - v_1^2}{2 \cdot a}$ | $\varphi = \dfrac{\omega_2^2 - \omega_1^2}{2 \cdot \alpha}$ |

Hinweise:

- „Aus dem Stillstand“ heißt $v_1 = 0$. „Bis zum Stillstand“ heißt $v_2 = 0$.
- Beim Bremsen ist $a$ negativ. Ein negatives Ergebnis für $a$ ist dann richtig.
- Der freie Fall ist derselbe Fall mit $v_1 = 0$ und $a = g = 9{,}81\ \text{m/s}^2$.

**Beispiel E5.1:** Ein Zug bremst von 72 km/h auf 80 m Strecke bis zum Stillstand. Gesucht ist die Bremsbeschleunigung.

Aufschreiben: $v_1 = \frac{72}{3{,}6} = 20\ \text{m/s}$, $v_2 = 0$, $a = ?$, $t$ = nicht gefragt, $s = 80\ \text{m}$.
Die Zeit ist nicht gefragt, also die Formel ohne $t$:

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} \qquad |\ \cdot a \quad |\ : s$$

$$a = \frac{v_2^2 - v_1^2}{2 \cdot s} = \frac{0^2 - 20^2}{2 \cdot 80} = -2{,}5\ \text{m/s}^2$$

## E5.4 Rezepte für die Aufgabentypen

**Zusammengesetzte Bewegung** (mehrere Abschnitte hintereinander)

1. v-t-Diagramm skizzieren und die Abschnitte nummerieren.
2. Jeden Abschnitt für sich rechnen: gleichförmig mit $s = v \cdot t$, beschleunigt mit der Fünf-Größen-Methode.
3. Die Endgeschwindigkeit eines Abschnitts ist die Anfangsgeschwindigkeit des nächsten.
4. Wege und Zeiten addieren.

**Anhalteweg** (Reaktionszeit, dann Bremsen): Reaktionsweg $s_1 = v \cdot t_R$ plus Bremsweg
$s_2 = \dfrac{0^2 - v^2}{2 \cdot a}$. Mit dem Abstand zum Hindernis vergleichen.

**Freier Fall**

| Gefragt | Rechnung |
|---|---|
| Fallhöhe aus der Fallzeit | $h = \frac{1}{2} \cdot g \cdot t^2$ |
| Fallzeit aus der Höhe | $t = \sqrt{\frac{2h}{g}}$ |
| Aufprallgeschwindigkeit aus der Höhe | $v = \sqrt{2 \cdot g \cdot h}$ |
| Höhe für eine bestimmte Geschwindigkeit | $h = \frac{v^2}{2 \cdot g}$ |
| Strecke in der n-ten Sekunde | $\frac{1}{2} \cdot g \cdot (n^2 - (n-1)^2)$ |
| Zeit für die letzten x Meter | Fallzeit für $h$ minus Fallzeit für $h - x$ |
| Zeit bis man den Aufschlag hört | Fallzeit plus $\frac{h}{v_{Schall}}$ |
| zwei Körper aus verschiedenen Höhen, gleichzeitig unten | Unterschied der beiden Fallzeiten |

**Wurf nach oben:** $t_u = \frac{v_0}{g}$, $h_{max} = \frac{v_0^2}{2g}$, $t_{Flug} = 2 \cdot t_u$. Ist die Höhe gegeben:
$v_0 = \sqrt{2 \cdot g \cdot h_{max}}$. Fällt gleichzeitig ein zweiter Körper aus der Höhe $h$ herunter, treffen sie
einander nach $t = \frac{h}{v_0}$, weil sich die beiden Anteile mit $g$ aufheben.

**Horizontaler Wurf:** Waagrecht und senkrecht getrennt rechnen, verbunden nur durch die gemeinsame Zeit.

| Gegeben | Reihenfolge |
|---|---|
| Höhe und Geschwindigkeit | Fallzeit aus der Höhe, dann Weite $s_x = v_x \cdot t$ |
| Weite und Geschwindigkeit | Flugzeit $t = \frac{s_x}{v_x}$, dann Fallstrecke $s_y = \frac{1}{2} g t^2$ |
| Höhe und Weite | Fallzeit aus der Höhe, dann $v_x = \frac{s_x}{t}$ |
| Auftreffgeschwindigkeit | $v_y = g \cdot t$, dann $v_A = \sqrt{v_x^2 + v_y^2}$ |

**Überlagerung:** siehe [E2](e2-ueberlagerung-von-bewegungen.md). Bei „Gegenwind und Rückenwind“ zwei Gleichungen
aufstellen ($v_F - v_W = \frac{s}{t_{Gegen}}$ und $v_F + v_W = \frac{s}{t_{Rücken}}$) und addieren.

**Drehbewegung**

| Gegeben | Reihenfolge |
|---|---|
| Drehzahl in U/min, gesucht Bahngeschwindigkeit | $f = \frac{n}{60}$, dann $\omega = 2\pi \cdot f$, dann $v = \omega \cdot r$ |
| Bahngeschwindigkeit, gesucht Drehzahl | $\omega = \frac{v}{r}$, dann $f = \frac{\omega}{2\pi}$, dann $n = f \cdot 60$ |
| Weg eines Punkts in der Zeit $t$ | $\varphi = \omega \cdot t$, dann $s = \varphi \cdot r$ |
| Umdrehungen beim Beschleunigen oder Bremsen | $\varphi$ mit der Fünf-Größen-Methode, dann $N = \frac{\varphi}{2\pi}$ |
| rollendes Rad | Fahrgeschwindigkeit = Bahngeschwindigkeit am Reifenrand |

## E5.5 Die Aufgaben der Übungsblätter mit Lösungen

Alle 44 Aufgaben der fünf Übungsblätter. Die Angaben sind in eigenen Worten wiedergegeben (Zahlen und Fragen wie auf
den Blättern), die Lösungen nachgerechnet. Wo das Lösungsblatt wegen Rundung leicht abweicht, ist beides angegeben.
Zuerst selbst rechnen, dann die Lösung aufklappen.

### Übungsblatt „Beschleunigte und zusammengesetzte Bewegung“ (15 Aufgaben)

**Aufgabe B1:** Ein Auto beschleunigt gleichmäßig in 12 s aus dem Stand auf 100 km/h. Gesucht: Beschleunigung und zurückgelegter Weg.

<details>
<summary>Lösung</summary>

Gegeben: $v_1 = 0$, $v_2 = \frac{100}{3{,}6} = 27{,}78\ \text{m/s}$, $t = 12\ \text{s}$. Gesucht: $a$, $s$.

$$a = \frac{v_2 - v_1}{t} = \frac{27{,}78 - 0}{12} = 2{,}31\ \text{m/s²}$$

$$s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 0 \cdot 12 + \frac{1}{2} \cdot 27{,}78 \cdot 12 = 166{,}7\ \text{m}$$

Das Lösungsblatt rechnet mit $s = \frac{v_2^2 - v_1^2}{2a}$ und dem gerundeten $a = 2{,}31$ und kommt auf 167,01 m.

**Ergebnis:** 2,31 m/s²; 166,7 m (Lösungsblatt 167,01 m mit gerundetem $a$)

</details>

**Aufgabe B2:** Ein Radfahrer wird in 4 s aus dem Stand 5 m/s schnell und fährt dann 20 s lang mit dieser Geschwindigkeit weiter. Gesucht: der gesamte Weg.

<details>
<summary>Lösung</summary>

Abschnitt I (beschleunigt, $v_1 = 0$, $v_2 = 5\ \text{m/s}$, $t = 4\ \text{s}$):

$$s_I = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 0 + \frac{1}{2} \cdot 5 \cdot 4 = 10\ \text{m}$$

Abschnitt II (gleichförmig, 20 s):

$$s_{II} = v \cdot t = 5 \cdot 20 = 100\ \text{m}$$

$$s_{ges} = 10 + 100 = 110\ \text{m}$$

**Ergebnis:** 10 m + 100 m = 110 m

</details>

**Aufgabe B3:** Ein Rennschlitten beschleunigt vom Start weg gleichmäßig mit 2 m/s². a) Wie schnell ist er nach 5 s? b) Wie weit ist er gefahren, wenn er 20 m/s erreicht hat?

<details>
<summary>Lösung</summary>

a) $v_1 = 0$, $a = 2\ \text{m/s²}$, $t = 5\ \text{s}$:

$$v_2 = v_1 + a \cdot t = 0 + 2 \cdot 5 = 10\ \text{m/s}$$

b) $v_1 = 0$, $v_2 = 20\ \text{m/s}$, Zeit nicht gefragt:

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{20^2 - 0^2}{2 \cdot 2} = 100\ \text{m}$$

**Ergebnis:** a) 10 m/s; b) 100 m

</details>

**Aufgabe B4:** Ein Hochgeschwindigkeitszug kann mit bis zu 1,2 m/s² beschleunigen. a) Nach welcher Zeit hätte er 350 km/h erreicht? b) Welche Strecke braucht er dafür? c) Aus 350 km/h kommt er auf 3500 m zum Stillstand: Wie groß sind Bremsbeschleunigung und Bremszeit?

<details>
<summary>Lösung</summary>

$v = \frac{350}{3{,}6} = 97{,}22\ \text{m/s}$

a) $v_1 = 0$, $v_2 = 97{,}22\ \text{m/s}$, $a = 1{,}2\ \text{m/s²}$:

$$t = \frac{v_2 - v_1}{a} = \frac{97{,}22 - 0}{1{,}2} = 81{,}02\ \text{s}$$

b)

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{97{,}22^2 - 0^2}{2 \cdot 1{,}2} = 3938{,}4\ \text{m}$$

c) Bremsen: $v_1 = 97{,}22\ \text{m/s}$, $v_2 = 0$, $s = 3500\ \text{m}$:

$$a = \frac{v_2^2 - v_1^2}{2 \cdot s} = \frac{0^2 - 97{,}22^2}{2 \cdot 3500} = -1{,}35\ \text{m/s²}$$

$$t = \frac{v_2 - v_1}{a} = \frac{0 - 97{,}22}{-1{,}35} = 72{,}0\ \text{s}$$

**Ergebnis:** a) 81,02 s; b) 3938,4 m; c) −1,35 m/s², 72,0 s

</details>

**Aufgabe B5:** Ein PKW fährt 80 km/h. 65 m voraus taucht ein Hindernis auf. Nach 0,8 s Reaktionszeit bremst der Fahrer mit −6 m/s². Kommt er rechtzeitig zum Stehen?

<details>
<summary>Lösung</summary>

$v = \frac{80}{3{,}6} = 22{,}22\ \text{m/s}$

Reaktionsweg (0,8 s gleichförmig):

$$s_I = v \cdot t = 22{,}22 \cdot 0{,}8 = 17{,}78\ \text{m}$$

Bremsweg ($v_1 = 22{,}22\ \text{m/s}$, $v_2 = 0$, $a = -6\ \text{m/s²}$):

$$s_{II} = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{0^2 - 22{,}22^2}{2 \cdot (-6)} = 41{,}15\ \text{m}$$

$$s_{ges} = 17{,}78 + 41{,}15 = 58{,}93\ \text{m} < 65\ \text{m}$$

Das Auto steht rund 6 m vor dem Hindernis.

**Ergebnis:** 17,78 m + 41,15 m = 58,93 m, weniger als 65 m: reicht

</details>

**Aufgabe B6:** Ein Körper bewegt sich 5 s lang mit 8 m/s, wird dann in 3 s auf 5 m/s langsamer, behält das 12 s lang bei und bremst schließlich in 4 s bis zum Stillstand. Gesucht: die gesamte Strecke.

<details>
<summary>Lösung</summary>

$$s_I = v \cdot t = 8 \cdot 5 = 40\ \text{m}$$

$$s_{II} = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 8 \cdot 3 + \frac{1}{2} \cdot (5 - 8) \cdot 3 = 24 - 4{,}5 = 19{,}5\ \text{m}$$

$$s_{III} = v \cdot t = 5 \cdot 12 = 60\ \text{m}$$

$$s_{IV} = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 5 \cdot 4 + \frac{1}{2} \cdot (0 - 5) \cdot 4 = 20 - 10 = 10\ \text{m}$$

$$s_{ges} = 40 + 19{,}5 + 60 + 10 = 129{,}5\ \text{m}$$

**Ergebnis:** 40 + 19,5 + 60 + 10 = 129,5 m

</details>

**Aufgabe B7:** Welche Geschwindigkeit erreicht ein Körper, der aus dem Stand 12 s lang mit 2,5 m/s² beschleunigt wird?

<details>
<summary>Lösung</summary>

$$v_2 = v_1 + a \cdot t = 0 + 2{,}5 \cdot 12 = 30\ \text{m/s} = 108\ \text{km/h}$$

**Ergebnis:** 30 m/s

</details>

**Aufgabe B8:** Welche Beschleunigung ist nötig, um aus dem Stand in 10 s auf 100 km/h zu kommen?

<details>
<summary>Lösung</summary>

$v_2 = \frac{100}{3{,}6} = 27{,}78\ \text{m/s}$

$$a = \frac{v_2 - v_1}{t} = \frac{27{,}78 - 0}{10} = 2{,}78\ \text{m/s²}$$

**Ergebnis:** 2,78 m/s²

</details>

**Aufgabe B9:** Ein Auto bremst mit 3,5 m/s² von 80 km/h bis zum Stillstand. Wie lange dauert das?

<details>
<summary>Lösung</summary>

$v_1 = \frac{80}{3{,}6} = 22{,}22\ \text{m/s}$, $v_2 = 0$, $a = -3{,}5\ \text{m/s²}$ (Bremsen: negativ)

$$t = \frac{v_2 - v_1}{a} = \frac{0 - 22{,}22}{-3{,}5} = 6{,}35\ \text{s}$$

**Ergebnis:** 6,35 s

</details>

**Aufgabe B10:** Ein Motorrad beschleunigt mit 4 m/s². Wie lange braucht es von 40 km/h auf 100 km/h?

<details>
<summary>Lösung</summary>

$v_1 = \frac{40}{3{,}6} = 11{,}11\ \text{m/s}$, $v_2 = \frac{100}{3{,}6} = 27{,}78\ \text{m/s}$

$$t = \frac{v_2 - v_1}{a} = \frac{27{,}78 - 11{,}11}{4} = 4{,}17\ \text{s}$$

**Ergebnis:** 4,17 s

</details>

**Aufgabe B11:** Ein Radfahrer fährt 40 s lang mit 18 km/h, beschleunigt dann in 20 s auf 28,8 km/h, hält das eine Minute lang und bremst in 40 s bis zum Stillstand. a) Welche Strecke legt er beim Beschleunigen zurück? b) Wie groß ist die Bremsbeschleunigung? c) Wie lang ist die gesamte Strecke?

<details>
<summary>Lösung</summary>

$\frac{18}{3{,}6} = 5\ \text{m/s}$, $\frac{28{,}8}{3{,}6} = 8\ \text{m/s}$

$$s_I = 5 \cdot 40 = 200\ \text{m}$$

a) Beschleunigen:

$$s_{II} = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 5 \cdot 20 + \frac{1}{2} \cdot (8 - 5) \cdot 20 = 130\ \text{m}$$

$$s_{III} = 8 \cdot 60 = 480\ \text{m}$$

b) Bremsen:

$$a = \frac{v_2 - v_1}{t} = \frac{0 - 8}{40} = -0{,}2\ \text{m/s²}$$

$$s_{IV} = 8 \cdot 40 + \frac{1}{2} \cdot (0 - 8) \cdot 40 = 320 - 160 = 160\ \text{m}$$

c)

$$s_{ges} = 200 + 130 + 480 + 160 = 970\ \text{m}$$

**Ergebnis:** a) 130 m; b) −0,2 m/s²; c) 970 m

</details>

**Aufgabe B12:** Ein Auto fährt aus dem Stand gleichmäßig an und hat nach 5 s 50 km/h. Nach weiteren 8 s hat es 100 km/h, dann bleibt die Geschwindigkeit 7 s lang gleich. a) Beschleunigung in beiden Phasen? b) Gesamter Weg? (Dieselbe Aufgabe wie Beispiel 4.5.)

<details>
<summary>Lösung</summary>

$\frac{50}{3{,}6} = 13{,}89\ \text{m/s}$, $\frac{100}{3{,}6} = 27{,}78\ \text{m/s}$

Phase I (5 s):

$$a_I = \frac{13{,}89 - 0}{5} = 2{,}78\ \text{m/s²} \qquad s_I = \frac{1}{2} \cdot (13{,}89 - 0) \cdot 5 = 34{,}72\ \text{m}$$

Phase II (8 s):

$$a_{II} = \frac{27{,}78 - 13{,}89}{8} = 1{,}74\ \text{m/s²}$$

$$s_{II} = 13{,}89 \cdot 8 + \frac{1}{2} \cdot (27{,}78 - 13{,}89) \cdot 8 = 166{,}67\ \text{m}$$

Phase III (7 s gleichförmig):

$$s_{III} = 27{,}78 \cdot 7 = 194{,}44\ \text{m}$$

$$s_{ges} = 34{,}72 + 166{,}67 + 194{,}44 = 395{,}83\ \text{m}$$

**Ergebnis:** 2,78 m/s² und 1,74 m/s²; 34,72 + 166,67 + 194,44 = 395,83 m

</details>

**Aufgabe B13:** Ein Auto mit 54 km/h wird mit 5 m/s² abgebremst. a) Nach welcher Zeit hat es noch 30 km/h? b) Welchen Weg legt es dabei zurück?

<details>
<summary>Lösung</summary>

$v_1 = \frac{54}{3{,}6} = 15\ \text{m/s}$, $v_2 = \frac{30}{3{,}6} = 8{,}33\ \text{m/s}$, $a = -5\ \text{m/s²}$

a)

$$t = \frac{v_2 - v_1}{a} = \frac{8{,}33 - 15}{-5} = 1{,}33\ \text{s}$$

b)

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{8{,}33^2 - 15^2}{2 \cdot (-5)} = 15{,}56\ \text{m}$$

**Ergebnis:** a) 1,33 s; b) 15,56 m

</details>

**Aufgabe B14:** Zwei Radfahrer starten gleichzeitig am selben Ort, der eine mit 0,6 m/s², der andere mit 0,8 m/s². Wie weit sind sie nach 3,5 s auseinander?

<details>
<summary>Lösung</summary>

Beide starten aus dem Stand ($v_1 = 0$), also $s = \frac{1}{2} \cdot a \cdot t^2$:

$$s_1 = \frac{1}{2} \cdot 0{,}6 \cdot 3{,}5^2 = 3{,}68\ \text{m} \qquad s_2 = \frac{1}{2} \cdot 0{,}8 \cdot 3{,}5^2 = 4{,}90\ \text{m}$$

$$\Delta s = 4{,}90 - 3{,}68 = 1{,}22\ \text{m}$$

**Ergebnis:** 4,90 m − 3,68 m = 1,22 m

</details>

**Aufgabe B15:** Ein Flugzeug hebt bei 180 km/h ab, die Startbahn ist 900 m lang. Gesucht: die mittlere Beschleunigung und die Zeit bis zum Abheben.

<details>
<summary>Lösung</summary>

$v_1 = 0$, $v_2 = \frac{180}{3{,}6} = 50\ \text{m/s}$, $s = 900\ \text{m}$

$$a = \frac{v_2^2 - v_1^2}{2 \cdot s} = \frac{50^2 - 0^2}{2 \cdot 900} = 1{,}39\ \text{m/s²}$$

$$t = \frac{v_2 - v_1}{a} = \frac{50 - 0}{1{,}39} = 36{,}0\ \text{s}$$

**Ergebnis:** 1,39 m/s²; 36,0 s (Lösungsblatt 35,97 s)

</details>

### Übungsblatt „Freier Fall“ (6 Aufgaben)

**Aufgabe F1:** Für eine Crash-Vorführung wird ein Auto 10 m hochgezogen und fallen gelassen. Mit welcher Geschwindigkeit in km/h müsste es gegen eine Wand fahren, damit der Aufprall gleich stark ist?

<details>
<summary>Lösung</summary>

Freier Fall aus $h = 10\ \text{m}$, Zeit nicht gefragt:

$$s = \frac{v_2^2}{2 \cdot g} \;\Rightarrow\; v_2 = \sqrt{2 \cdot g \cdot s} = \sqrt{2 \cdot 9{,}81 \cdot 10} = 14{,}01\ \text{m/s}$$

$$14{,}01 \cdot 3{,}6 = 50{,}4\ \text{km/h}$$

**Ergebnis:** 14,01 m/s = 50,4 km/h

</details>

**Aufgabe F2:** Ein Stein fällt von einem Turm und schlägt nach 4 s unten auf. a) Wie hoch ist der Turm? b) Wie schnell ist der Stein beim Aufprall? c) Nach welcher Zeit hat er die halbe Höhe durchfallen? d) Wie lange braucht er für die letzten 20 m? e) Nach welcher Zeit hört man oben den Aufschlag (Schallgeschwindigkeit 320 m/s)?

<details>
<summary>Lösung</summary>

a)

$$h = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 4^2 = 78{,}48\ \text{m}$$

b)

$$v = g \cdot t = 9{,}81 \cdot 4 = 39{,}24\ \text{m/s}$$

c) Halbe Höhe: $\frac{78{,}48}{2} = 39{,}24\ \text{m}$

$$t = \sqrt{\frac{2 \cdot s}{g}} = \sqrt{\frac{2 \cdot 39{,}24}{9{,}81}} = 2{,}83\ \text{s}$$

d) Für die ersten $78{,}48 - 20 = 58{,}48\ \text{m}$ braucht er:

$$t = \sqrt{\frac{2 \cdot 58{,}48}{9{,}81}} = 3{,}45\ \text{s} \qquad \Delta t = 4 - 3{,}45 = 0{,}55\ \text{s}$$

e) Fallzeit plus Laufzeit des Schalls nach oben:

$$t = 4 + \frac{78{,}48}{320} = 4 + 0{,}25 = 4{,}25\ \text{s}$$

**Ergebnis:** a) 78,48 m; b) 39,24 m/s; c) 2,83 s; d) 0,55 s; e) 4,25 s

</details>

**Aufgabe F3:** Ein PKW prallt mit 110 km/h auf ein Hindernis. Aus welcher Höhe müsste ein Körper fallen, um dieselbe Geschwindigkeit zu erreichen?

<details>
<summary>Lösung</summary>

$v_2 = \frac{110}{3{,}6} = 30{,}56\ \text{m/s}$

$$h = \frac{v_2^2}{2 \cdot g} = \frac{30{,}56^2}{2 \cdot 9{,}81} = 47{,}59\ \text{m}$$

**Ergebnis:** 47,59 m

</details>

**Aufgabe F4:** Welche Strecke legt ein frei fallender Körper in der neunten Sekunde zurück?

<details>
<summary>Lösung</summary>

Die neunte Sekunde dauert von $t_1 = 8\ \text{s}$ bis $t_2 = 9\ \text{s}$:

$$s = \frac{1}{2} \cdot g \cdot (t_2^2 - t_1^2) = \frac{1}{2} \cdot 9{,}81 \cdot (9^2 - 8^2) = \frac{1}{2} \cdot 9{,}81 \cdot 17 = 83{,}39\ \text{m}$$

**Ergebnis:** 83,39 m

</details>

**Aufgabe F5:** Ein Stein fällt in einen Brunnen und trifft nach 3,4 s auf dem Wasser auf. Wie tief ist der Brunnen?

<details>
<summary>Lösung</summary>

$$h = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 3{,}4^2 = 56{,}70\ \text{m}$$

**Ergebnis:** 56,70 m

</details>

**Aufgabe F6:** Von zwei Plattformen eines Turms in 57,33 m und 115,73 m Höhe soll je ein Körper fallen. In welchem zeitlichen Abstand muss man sie loslassen, damit beide gleichzeitig unten ankommen?

<details>
<summary>Lösung</summary>

$$t_1 = \sqrt{\frac{2 \cdot 115{,}73}{9{,}81}} = 4{,}86\ \text{s} \qquad t_2 = \sqrt{\frac{2 \cdot 57{,}33}{9{,}81}} = 3{,}42\ \text{s}$$

$$\Delta t = 4{,}86 - 3{,}42 = 1{,}44\ \text{s}$$

Der Körper auf der höheren Plattform muss um 1,44 s früher losgelassen werden.

**Ergebnis:** 4,86 s − 3,42 s = 1,44 s; der höhere Körper muss um 1,44 s früher losgelassen werden

</details>

### Übungsblatt „Überlagerung von Bewegungen“ (3 Aufgaben)

**Aufgabe Ü1:** Ein Ruderboot quert einen 200 m breiten Fluss, der mit 1,2 m/s strömt. Es steuert senkrecht zur Strömung und landet 120 m flussabwärts. a) Fahrzeit? b) Geschwindigkeit des Boots gegenüber dem Wasser? c) Geschwindigkeit in ruhendem Wasser? d) Geschwindigkeit gegenüber dem Ufer?

<details>
<summary>Lösung</summary>

a) Die Strömung treibt das Boot 120 m ab:

$$t = \frac{s_{Abdrift}}{v_{Fluss}} = \frac{120}{1{,}2} = 100\ \text{s}$$

b) In derselben Zeit schafft das Boot die 200 m Flussbreite:

$$v_{Boot} = \frac{s_{Breite}}{t} = \frac{200}{100} = 2\ \text{m/s}$$

c) Das ist auch seine Geschwindigkeit in ruhendem Wasser: 2 m/s.

d)

$$v_{Ufer} = \sqrt{v_{Boot}^2 + v_{Fluss}^2} = \sqrt{2^2 + 1{,}2^2} = 2{,}33\ \text{m/s}$$

**Ergebnis:** a) 100 s; b) und c) 2 m/s; d) 2,33 m/s

</details>

**Aufgabe Ü2:** Ein Flugzeug braucht für 2 km bei Gegenwind 20 s und bei Rückenwind 15 s. Gesucht: Eigengeschwindigkeit des Flugzeugs und Windgeschwindigkeit.

<details>
<summary>Lösung</summary>

$$v_F - v_W = \frac{2000}{20} = 100\ \text{m/s} \qquad v_F + v_W = \frac{2000}{15} = 133{,}33\ \text{m/s}$$

Beide Gleichungen addieren:

$$2 \cdot v_F = 100 + 133{,}33 = 233{,}33 \;\Rightarrow\; v_F = 116{,}67\ \text{m/s}$$

$$v_W = 133{,}33 - 116{,}67 = 16{,}67\ \text{m/s}$$

**Ergebnis:** 116,7 m/s und 16,7 m/s

</details>

**Aufgabe Ü3:** Ein Fluss strömt mit 2 m/s. Ein Boot mit 5 m/s Eigengeschwindigkeit will genau gegenüber anlegen und steuert deshalb gegen die Strömung. Wie groß ist seine resultierende Geschwindigkeit?

<details>
<summary>Lösung</summary>

Die Eigengeschwindigkeit ist die Hypotenuse, gesucht ist eine Kathete:

$$v_{res} = \sqrt{v_{Boot}^2 - v_{Fluss}^2} = \sqrt{5^2 - 2^2} = \sqrt{21} = 4{,}58\ \text{m/s}$$

**Ergebnis:** 4,58 m/s

</details>

### Übungsblatt „Drehbewegung“ (10 Aufgaben)

**Aufgabe D1:** Der Rand eines Turbinenläufers (Radius 0,9 m) darf höchstens 225 m/s schnell sein. Wie groß darf die Drehzahl höchstens sein?

<details>
<summary>Lösung</summary>

$$\omega = \frac{v}{r} = \frac{225}{0{,}9} = 250\ \text{rad/s}$$

$$f = \frac{\omega}{2\pi} = \frac{250}{2\pi} = 39{,}79\ \text{Hz} \qquad n = f \cdot 60 = 39{,}79 \cdot 60 = 2387\ \text{U/min}$$

**Ergebnis:** 250 rad/s; 39,79 Hz; 2387 U/min

</details>

**Aufgabe D2:** Eine Festplatte dreht mit 7200 U/min. Wie groß ist die Bahngeschwindigkeit in km/h in 4,5 cm Abstand von der Mitte?

<details>
<summary>Lösung</summary>

$$f = \frac{n}{60} = \frac{7200}{60} = 120\ \text{Hz} \qquad \omega = 2\pi \cdot f = 2\pi \cdot 120 = 753{,}98\ \text{rad/s}$$

$$v = \omega \cdot r = 753{,}98 \cdot 0{,}045 = 33{,}93\ \text{m/s} = 122{,}1\ \text{km/h}$$

Das Lösungsblatt rechnet mit $\omega = 753{,}6$ und kommt auf 122,08 km/h.

**Ergebnis:** 33,93 m/s = 122,1 km/h (Lösungsblatt 122,08 km/h)

</details>

**Aufgabe D3:** Eine Zentrifuge dreht mit 23 940 U/min, der Radius beträgt 10 cm. Welchen Weg legt ein Teilchen am Rand in einer Millisekunde zurück?

<details>
<summary>Lösung</summary>

$$f = \frac{23940}{60} = 399\ \text{Hz} \qquad \omega = 2\pi \cdot 399 = 2506{,}99\ \text{rad/s}$$

$$\varphi = \omega \cdot t = 2506{,}99 \cdot 0{,}001 = 2{,}51\ \text{rad}$$

$$s = \varphi \cdot r = 2{,}51 \cdot 0{,}1 = 0{,}25\ \text{m} = 25\ \text{cm}$$

**Ergebnis:** 2,51 rad; 0,25 m

</details>

**Aufgabe D4:** Ein Rad dreht sich mit 4 rad/s und wird dann 5 s lang mit 2 rad/s² beschleunigt. a) Winkelgeschwindigkeit danach? b) Wie viele Umdrehungen macht es in diesen 5 s?

<details>
<summary>Lösung</summary>

a)

$$\omega_2 = \omega_1 + \alpha \cdot t = 4 + 2 \cdot 5 = 14\ \text{rad/s}$$

b)

$$\varphi = \frac{\omega_2^2 - \omega_1^2}{2 \cdot \alpha} = \frac{14^2 - 4^2}{2 \cdot 2} = 45\ \text{rad} \qquad N = \frac{\varphi}{2\pi} = \frac{45}{2\pi} = 7{,}16$$

**Ergebnis:** a) 14 rad/s; b) 45 rad = 7,16 Umdrehungen

</details>

**Aufgabe D5:** Ein Autorad dreht sich mit 10 U/s und wird in 30 s gleichmäßig bis zum Stillstand gebremst. a) Wie viele Umdrehungen macht es noch? b) Wie lang ist der Anhalteweg bei 30 cm Radius? c) Wie schnell war das Auto am Anfang?

<details>
<summary>Lösung</summary>

$\omega_1 = 2\pi \cdot f = 2\pi \cdot 10 = 62{,}83\ \text{rad/s}$, $\omega_2 = 0$, $t = 30\ \text{s}$

a)

$$\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot (\omega_2 - \omega_1) \cdot t = 62{,}83 \cdot 30 + \frac{1}{2} \cdot (0 - 62{,}83) \cdot 30 = 942{,}5\ \text{rad}$$

$$N = \frac{\varphi}{2\pi} = \frac{942{,}5}{2\pi} = 150$$

b)

$$s = \varphi \cdot r = 942{,}5 \cdot 0{,}3 = 282{,}7\ \text{m}$$

c)

$$v = \omega_1 \cdot r = 62{,}83 \cdot 0{,}3 = 18{,}85\ \text{m/s}$$

**Ergebnis:** a) 150 Umdrehungen; b) 282,7 m; c) 18,85 m/s

</details>

**Aufgabe D6:** Eine Kugel wird an einer 80 cm langen Schnur im Kreis geschleudert und macht zwei Umdrehungen pro Sekunde. Wie groß ist ihre Bahngeschwindigkeit?

<details>
<summary>Lösung</summary>

$$\omega = 2\pi \cdot f = 2\pi \cdot 2 = 12{,}57\ \text{rad/s} \qquad v = \omega \cdot r = 12{,}57 \cdot 0{,}8 = 10{,}05\ \text{m/s}$$

**Ergebnis:** 10,05 m/s

</details>

**Aufgabe D7:** Eine Kugel an einer 70 cm langen Schnur macht 5 Umläufe in 2 s. Wie groß ist ihre Bahngeschwindigkeit?

<details>
<summary>Lösung</summary>

$$f = \frac{N}{t} = \frac{5}{2} = 2{,}5\ \text{Hz} \qquad \omega = 2\pi \cdot 2{,}5 = 15{,}71\ \text{rad/s}$$

$$v = \omega \cdot r = 15{,}71 \cdot 0{,}7 = 11{,}0\ \text{m/s}$$

**Ergebnis:** 11,0 m/s

</details>

**Aufgabe D8:** Wie viele Umdrehungen pro Minute macht ein Fahrradreifen mit 60 cm Durchmesser bei 20 km/h?

<details>
<summary>Lösung</summary>

$v = \frac{20}{3{,}6} = 5{,}56\ \text{m/s}$, $r = \frac{0{,}6}{2} = 0{,}3\ \text{m}$

$$\omega = \frac{v}{r} = \frac{5{,}56}{0{,}3} = 18{,}52\ \text{rad/s}$$

$$f = \frac{\omega}{2\pi} = \frac{18{,}52}{2\pi} = 2{,}95\ \text{Hz} \qquad n = f \cdot 60 = 176{,}8\ \text{U/min}$$

**Ergebnis:** 18,52 rad/s; 2,95 Hz; 176,8 U/min

</details>

**Aufgabe D9:** Die Spitze des Minutenzeigers einer Turmuhr bewegt sich mit 1,5 mm/s. Wie lang ist der Zeiger?

<details>
<summary>Lösung</summary>

Der Minutenzeiger braucht für eine Umdrehung $T = 60 \cdot 60 = 3600\ \text{s}$:

$$\omega = \frac{2\pi}{T} = \frac{2\pi}{3600} = 0{,}001745\ \text{rad/s}$$

$$v = \omega \cdot r \;\Rightarrow\; r = \frac{v}{\omega} = \frac{0{,}0015}{0{,}001745} = 0{,}86\ \text{m}$$

**Ergebnis:** 0,86 m

</details>

**Aufgabe D10:** Wie viele Umdrehungen pro Minute macht ein Fahrradrad mit 711 mm Durchmesser (28 Zoll) bei 25 km/h?

<details>
<summary>Lösung</summary>

$v = \frac{25}{3{,}6} = 6{,}94\ \text{m/s}$, $r = \frac{0{,}711}{2} = 0{,}3555\ \text{m}$

$$\omega = \frac{v}{r} = \frac{6{,}94}{0{,}3555} = 19{,}53\ \text{rad/s}$$

$$f = \frac{\omega}{2\pi} = \frac{19{,}53}{2\pi} = 3{,}11\ \text{Hz} \qquad n = f \cdot 60 = 186{,}5\ \text{U/min}$$

**Ergebnis:** 19,53 rad/s; 3,11 Hz; 186,5 U/min

</details>

### Übungsblatt „Würfe“ (10 Aufgaben)

**Aufgabe W1:** Ein Körper wird mit 18 m/s senkrecht nach oben geworfen (ohne Luftwiderstand). Gesucht: Steigzeit, Wurfhöhe, gesamte Wurfzeit und Auftreffgeschwindigkeit.

<details>
<summary>Lösung</summary>

$$t_u = \frac{v_0}{g} = \frac{18}{9{,}81} = 1{,}83\ \text{s} \qquad h_{max} = \frac{v_0^2}{2 \cdot g} = \frac{18^2}{2 \cdot 9{,}81} = 16{,}51\ \text{m}$$

$$t_{Flug} = 2 \cdot t_u = 2 \cdot 1{,}83 = 3{,}67\ \text{s}$$

Der Körper kommt mit derselben Geschwindigkeit zurück, mit der er abgeworfen wurde: 18 m/s, nach unten gerichtet.

**Ergebnis:** 1,83 s; 16,51 m; 3,67 s; Auftreffen mit 18 m/s nach unten

</details>

**Aufgabe W2:** Ein Stein fällt aus 8 m Höhe. Gleichzeitig wird von unten ein zweiter Stein mit 13 m/s senkrecht hochgeworfen. a) Wann und in welcher Höhe begegnen sie einander? b) In welchem zeitlichen Abstand treffen sie am Boden auf?

<details>
<summary>Lösung</summary>

a) Der fallende Stein legt $\frac{1}{2} g t^2$ zurück, der geworfene steigt um $v_0 t - \frac{1}{2} g t^2$. Zusammen ergibt das die Höhe 8 m, die Anteile mit $g$ heben sich auf:

$$h = v_0 \cdot t \;\Rightarrow\; t = \frac{h}{v_0} = \frac{8}{13} = 0{,}62\ \text{s}$$

$$s_{Steig} = v_0 \cdot t - \frac{1}{2} \cdot g \cdot t^2 = 13 \cdot 0{,}615 - \frac{1}{2} \cdot 9{,}81 \cdot 0{,}615^2 = 6{,}14\ \text{m}$$

(Das Lösungsblatt rechnet mit gerundetem $t = 0{,}62$ und kommt auf 6,17 m.)

b)

$$t_{Flug} = 2 \cdot \frac{v_0}{g} = 2 \cdot \frac{13}{9{,}81} = 2{,}65\ \text{s} \qquad t_{Fall} = \sqrt{\frac{2 \cdot 8}{9{,}81}} = 1{,}28\ \text{s}$$

$$\Delta t = 2{,}65 - 1{,}28 = 1{,}37\ \text{s}$$

**Ergebnis:** a) 0,62 s; 6,14 m (Lösungsblatt 6,17 m); b) 2,65 s − 1,28 s = 1,37 s

</details>

**Aufgabe W3:** Ein Flugzeug fliegt waagrecht in 500 m Höhe und wirft genau über dem Ziel einen Sack ab. Er schlägt 1,0 km hinter dem Ziel auf. Wie schnell war das Flugzeug, und wie schnell ist der Sack beim Auftreffen?

<details>
<summary>Lösung</summary>

$$t_{Fall} = \sqrt{\frac{2 \cdot h}{g}} = \sqrt{\frac{2 \cdot 500}{9{,}81}} = 10{,}10\ \text{s}$$

Der Sack fliegt in dieser Zeit 1000 m weit, so schnell war das Flugzeug:

$$v_x = \frac{s_x}{t_{Fall}} = \frac{1000}{10{,}10} = 99{,}0\ \text{m/s}$$

$$v_y = g \cdot t_{Fall} = 9{,}81 \cdot 10{,}10 = 99{,}0\ \text{m/s} \qquad v_A = \sqrt{v_x^2 + v_y^2} = \sqrt{99{,}0^2 + 99{,}0^2} = 140{,}1\ \text{m/s}$$

**Ergebnis:** 10,1 s; 99,0 m/s; Auftreffen mit 140,1 m/s

</details>

**Aufgabe W4:** Ein Geschoss verlässt einen waagrecht gehaltenen Lauf mit 240 m/s. Die Zielscheibe ist 40 m entfernt. Wie weit über dem Zentrum muss abgefeuert werden, damit es das Zentrum trifft?

<details>
<summary>Lösung</summary>

$$t = \frac{s_x}{v_x} = \frac{40}{240} = 0{,}167\ \text{s}$$

$$s_y = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 0{,}167^2 = 0{,}136\ \text{m} = 13{,}6\ \text{cm}$$

Das Lösungsblatt rundet die Zeit auf 0,17 s und kommt auf 14 cm.

**Ergebnis:** 0,167 s; 13,6 cm (Lösungsblatt 14 cm mit gerundeter Zeit)

</details>

**Aufgabe W5:** Ein Ball hängt 6,5 m hoch in einem Baum. Kinder werfen einen zweiten Ball senkrecht hoch. a) Wie groß war die Abwurfgeschwindigkeit, wenn der Ball 2 m unter dem ersten umkehrt? b) Welche Abwurfgeschwindigkeit braucht es, um den ersten zu treffen? c) Der Ball im Baum fällt von selbst herunter; im selben Moment wird der andere mit 12,8 m/s hochgeworfen. In welchem zeitlichen Abstand treffen die beiden am Boden auf?

<details>
<summary>Lösung</summary>

a) Der Ball kommt $6{,}5 - 2 = 4{,}5\ \text{m}$ hoch:

$$h_{max} = \frac{v_0^2}{2 \cdot g} \;\Rightarrow\; v_0 = \sqrt{2 \cdot g \cdot h_{max}} = \sqrt{2 \cdot 9{,}81 \cdot 4{,}5} = 9{,}40\ \text{m/s}$$

b)

$$v_0 = \sqrt{2 \cdot 9{,}81 \cdot 6{,}5} = 11{,}29\ \text{m/s}$$

c)

$$t_{Wurf} = 2 \cdot \frac{v_0}{g} = 2 \cdot \frac{12{,}8}{9{,}81} = 2{,}61\ \text{s} \qquad t_{Fall} = \sqrt{\frac{2 \cdot 6{,}5}{9{,}81}} = 1{,}15\ \text{s}$$

$$\Delta t = 2{,}61 - 1{,}15 = 1{,}46\ \text{s}$$

**Ergebnis:** a) 9,40 m/s; b) 11,29 m/s; c) 2,61 s − 1,15 s = 1,46 s

</details>

**Aufgabe W6:** Eine Wasserfontäne soll 125 m hoch steigen. Mit welcher Geschwindigkeit muss das Wasser aus der Düse kommen (ohne Reibung)?

<details>
<summary>Lösung</summary>

$$h_{max} = \frac{v_0^2}{2 \cdot g} \;\Rightarrow\; v_0 = \sqrt{2 \cdot g \cdot h_{max}} = \sqrt{2 \cdot 9{,}81 \cdot 125} = 49{,}52\ \text{m/s}$$

**Ergebnis:** 49,52 m/s

</details>

**Aufgabe W7:** Ein Flugzeug fliegt in 50 m Höhe mit 180 km/h und soll einen Sack punktgenau abwerfen. Wie weit vor dem Ziel muss es ihn fallen lassen?

<details>
<summary>Lösung</summary>

$v_x = \frac{180}{3{,}6} = 50\ \text{m/s}$

$$t_{Fall} = \sqrt{\frac{2 \cdot h}{g}} = \sqrt{\frac{2 \cdot 50}{9{,}81}} = 3{,}19\ \text{s}$$

$$s_x = v_x \cdot t_{Fall} = 50 \cdot 3{,}19 = 159{,}6\ \text{m}$$

Der Sack muss rund 160 m vor dem Ziel abgeworfen werden (Lösungsblatt: 159,5 m).

**Ergebnis:** 3,19 s; 159,6 m vor dem Ziel (Lösungsblatt 159,5 m)

</details>

**Aufgabe W8:** Ein Stein wird aus der Höhe h mit 20 m/s waagrecht abgeworfen und fliegt 40 m weit. a) Wie groß sind Abwurfhöhe und Flugzeit? b) Mit welcher Geschwindigkeit trifft er auf?

<details>
<summary>Lösung</summary>

a)

$$t = \frac{s_x}{v_x} = \frac{40}{20} = 2\ \text{s} \qquad h = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 2^2 = 19{,}62\ \text{m}$$

b)

$$v_y = g \cdot t = 9{,}81 \cdot 2 = 19{,}62\ \text{m/s} \qquad v_A = \sqrt{v_x^2 + v_y^2} = \sqrt{20^2 + 19{,}62^2} = 28{,}02\ \text{m/s}$$

**Ergebnis:** 2 s; 19,62 m; 28,02 m/s

</details>

**Aufgabe W9:** Ein Pfeil fliegt mit 100 m/s. a) Wie weit kommt er, wenn er aus 1,70 m Höhe waagrecht abgeschossen wird? b) Wie tief würde er auf 70 m und auf 90 m Entfernung unter die Abschusshöhe fallen, und was folgt daraus für das Zielen?

<details>
<summary>Lösung</summary>

a)

$$t = \sqrt{\frac{2 \cdot h}{g}} = \sqrt{\frac{2 \cdot 1{,}7}{9{,}81}} = 0{,}589\ \text{s} \qquad s_x = v_x \cdot t = 100 \cdot 0{,}589 = 58{,}9\ \text{m}$$

b) Flugzeit bis 70 m und bis 90 m, dann die Fallstrecke:

$$t_{70} = \frac{70}{100} = 0{,}7\ \text{s} \qquad s_y = \frac{1}{2} \cdot 9{,}81 \cdot 0{,}7^2 = 2{,}40\ \text{m}$$

$$t_{90} = \frac{90}{100} = 0{,}9\ \text{s} \qquad s_y = \frac{1}{2} \cdot 9{,}81 \cdot 0{,}9^2 = 3{,}97\ \text{m}$$

Waagrecht abgeschossen läge der Pfeil schon nach 58,9 m am Boden. Man muss also schräg nach oben zielen.

**Ergebnis:** a) 0,59 s; 58,9 m; b) 2,40 m und 3,97 m: Man muss schräg nach oben zielen

</details>

**Aufgabe W10:** Ein Motorradfahrer will mit 120 km/h über eine 5 m breite Lücke in einer Brücke springen. Die Landestelle liegt 5 cm tiefer als der waagrechte Absprung. Schafft er es?

<details>
<summary>Lösung</summary>

$v_x = \frac{120}{3{,}6} = 33{,}33\ \text{m/s}$

$$t = \frac{s_x}{v_x} = \frac{5}{33{,}33} = 0{,}15\ \text{s}$$

$$s_y = \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9{,}81 \cdot 0{,}15^2 = 0{,}11\ \text{m} = 11\ \text{cm}$$

Er fällt während des Sprungs 11 cm, die Landestelle liegt aber nur 5 cm tiefer: Er schafft es nicht.

**Ergebnis:** 0,15 s; 11 cm Fall bei nur 5 cm Höhenunterschied: Er schafft es nicht

</details>

## E5.6 Probetest zum Üben

Sieben eigene Aufgaben im Stil der Übungsblätter, eine zu jedem Thema. Rechne mit $g = 9{,}81\ \text{m/s}^2$.

**Aufgabe E5.1 (beschleunigte Bewegung):** Ein Auto beschleunigt in 8 s gleichmäßig von 30 km/h auf 90 km/h. Berechne
die Beschleunigung und den dabei zurückgelegten Weg.

<details>
<summary>Lösung</summary>

$v_1 = \frac{30}{3{,}6} = 8{,}33\ \text{m/s}$, $v_2 = \frac{90}{3{,}6} = 25\ \text{m/s}$, $t = 8\ \text{s}$

$$a = \frac{v_2 - v_1}{t} = \frac{25 - 8{,}33}{8} = 2{,}08\ \text{m/s}^2$$

$$s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = 8{,}33 \cdot 8 + \frac{1}{2} \cdot 16{,}67 \cdot 8 = 133{,}3\ \text{m}$$

</details>

**Aufgabe E5.2 (zusammengesetzte Bewegung):** Ein Auto fährt 100 km/h. 80 m vor ihm taucht ein Hindernis auf. Der Fahrer
bremst nach 1 s Reaktionszeit mit $-7\ \text{m/s}^2$. Kommt er rechtzeitig zum Stehen?

<details>
<summary>Lösung</summary>

$$s_1 = v \cdot t_R = \frac{100}{3{,}6} \cdot 1 = 27{,}78\ \text{m}$$

$$s_2 = \frac{0^2 - v^2}{2 \cdot a} = \frac{-\left(\frac{100}{3{,}6}\right)^2}{2 \cdot (-7)} = 55{,}11\ \text{m}$$

$$s_{ges} = 27{,}78 + 55{,}11 = 82{,}89\ \text{m} > 80\ \text{m}$$

Nein, es fehlen knapp 3 m.

</details>

**Aufgabe E5.3 (freier Fall):** Ein Stein fällt von einer 45 m hohen Brücke. a) Wie lange fällt er? b) Wie schnell ist
er beim Aufschlag? c) Welche Strecke legt er in der dritten Sekunde zurück? d) Wie lange braucht er für die letzten
10 m?

<details>
<summary>Lösung</summary>

a) $t = \sqrt{\dfrac{2 \cdot 45}{9{,}81}} = 3{,}03\ \text{s}$

b) $v = g \cdot t = 9{,}81 \cdot 3{,}029 = 29{,}71\ \text{m/s}$

c) $\frac{1}{2} \cdot 9{,}81 \cdot (3^2 - 2^2) = 24{,}53\ \text{m}$

d) $3{,}029\ \text{s} - \sqrt{\dfrac{2 \cdot 35}{9{,}81}} = 3{,}029 - 2{,}671 = 0{,}36\ \text{s}$

</details>

**Aufgabe E5.4 (Wurf nach oben):** Ein Ball wird mit 25 m/s senkrecht nach oben geworfen. Berechne Steigzeit, größte
Höhe und Flugzeit.

<details>
<summary>Lösung</summary>

$$t_u = \frac{v_0}{g} = \frac{25}{9{,}81} = 2{,}55\ \text{s} \qquad h_{max} = \frac{v_0^2}{2 \cdot g} = \frac{25^2}{2 \cdot 9{,}81} = 31{,}86\ \text{m} \qquad t_{Flug} = 2 \cdot t_u = 5{,}10\ \text{s}$$

</details>

**Aufgabe E5.5 (horizontaler Wurf):** Eine Kugel rollt mit 3 m/s über die Kante eines 1,2 m hohen Tisches. Wie weit von
der Tischkante entfernt trifft sie auf, und mit welcher Geschwindigkeit?

<details>
<summary>Lösung</summary>

$$t_{Fall} = \sqrt{\frac{2 \cdot 1{,}2}{9{,}81}} = 0{,}495\ \text{s} \qquad s_x = v_x \cdot t_{Fall} = 3 \cdot 0{,}495 = 1{,}48\ \text{m}$$

$$v_y = g \cdot t_{Fall} = 9{,}81 \cdot 0{,}495 = 4{,}85\ \text{m/s} \qquad v_A = \sqrt{3^2 + 4{,}85^2} = 5{,}70\ \text{m/s}$$

</details>

**Aufgabe E5.6 (Überlagerung):** Ein Boot steuert mit 2,5 m/s senkrecht über einen 150 m breiten Fluss, der mit 2 m/s
strömt. Berechne Fahrzeit, Abdrift, die Geschwindigkeit gegenüber dem Ufer und die tatsächliche Fahrstrecke.

<details>
<summary>Lösung</summary>

$$t = \frac{150\ \text{m}}{2{,}5\ \text{m/s}} = 60\ \text{s} \qquad \text{Abdrift} = 2\ \text{m/s} \cdot 60\ \text{s} = 120\ \text{m}$$

$$v_{res} = \sqrt{2{,}5^2 + 2^2} = 3{,}20\ \text{m/s} \qquad s_{res} = v_{res} \cdot t = 192{,}1\ \text{m}$$

Kontrolle: $\sqrt{150^2 + 120^2} = 192{,}1\ \text{m}$.

</details>

**Aufgabe E5.7 (Drehbewegung):** Ein Bohrer mit 10 mm Durchmesser dreht mit 1800 U/min. a) Berechne Frequenz,
Winkelgeschwindigkeit und die Bahngeschwindigkeit am Rand. b) Der Bohrer wird in 3 s gleichmäßig bis zum Stillstand
abgebremst. Wie groß ist die Winkelbeschleunigung, und wie viele Umdrehungen macht er dabei noch?

<details>
<summary>Lösung</summary>

a) $f = \dfrac{1800}{60} = 30\ \text{Hz}$, $\quad \omega = 2\pi \cdot 30 = 188{,}5\ \text{rad/s}$,
$\quad v = \omega \cdot r = 188{,}5 \cdot 0{,}005 = 0{,}94\ \text{m/s}$

b) $\alpha = \dfrac{\omega_2 - \omega_1}{t} = \dfrac{0 - 188{,}5}{3} = -62{,}8\ \text{rad/s}^2$

$$\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot (\omega_2 - \omega_1) \cdot t = 188{,}5 \cdot 3 - \frac{1}{2} \cdot 188{,}5 \cdot 3 = 282{,}7\ \text{rad} \qquad N = \frac{282{,}7}{2\pi} = 45\ \text{Umdrehungen}$$

</details>

---

[← E4 Aufgaben lösen](e4-aufgaben-loesen.md) · [Inhalt](../README.md)
