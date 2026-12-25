# E5 Vorbereitung auf den 2. Test

> **Optionales Erklärkapitel.** Es fasst zusammen, was laut den Unterlagen zum 2. Test (Formelzettel, Beispielsammlung,
> fünf Übungsblätter) verlangt wird. Die Übungsblätter selbst sind nicht Teil dieses Repositorys. In
> [E5.5](#e55-ergebnisse-der-übungsblätter-zum-vergleichen) stehen zu jeder Aufgabennummer der Lösungsweg in
> Stichworten und das Ergebnis zum Vergleichen.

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

## E5.5 Ergebnisse der Übungsblätter zum Vergleichen

Die Aufgabentexte stehen auf den Übungsblättern. Hier stehen nur Lösungsweg und Ergebnis, alle nachgerechnet. Wo das
Lösungsblatt wegen Rundung leicht abweicht, ist beides angegeben.

<details>
<summary>Übungsblatt „Gleichmäßig beschleunigte Bewegung und zusammengesetzte Bewegungen“ (15 Aufgaben)</summary>

| Nr. | Lösungsweg | Ergebnis |
|---|---|---|
| 1 | $a = \frac{v_2 - v_1}{t}$, dann $s = \frac{v_2^2 - v_1^2}{2a}$ | 2,31 m/s²; 166,7 m (Lösungsblatt 167,01 m mit gerundetem $a$) |
| 2 | Beschleunigen: $s = \frac{1}{2} (v_2 - v_1) t$; dann $s = v \cdot t$; addieren | 10 m + 100 m = 110 m |
| 3 | a) $v_2 = a \cdot t$; b) $s = \frac{v_2^2}{2a}$ | a) 10 m/s; b) 100 m |
| 4 | a) $t = \frac{v_2}{a}$; b) $s = \frac{v_2^2}{2a}$; c) $a = \frac{-v_1^2}{2s}$, $t = \frac{-v_1}{a}$ | a) 81,02 s; b) 3938,4 m; c) −1,35 m/s², 72,0 s |
| 5 | Reaktionsweg $v \cdot t_R$ plus Bremsweg $\frac{-v^2}{2a}$ | 17,78 m + 41,15 m = 58,93 m, weniger als 65 m: reicht |
| 6 | vier Abschnitte, Wege addieren | 40 + 19,5 + 60 + 10 = 129,5 m |
| 7 | $v_2 = a \cdot t$ | 30 m/s |
| 8 | $a = \frac{v_2}{t}$ | 2,78 m/s² |
| 9 | $t = \frac{v_2 - v_1}{a}$ mit $a = -3{,}5$ | 6,35 s |
| 10 | $t = \frac{v_2 - v_1}{a}$ | 4,17 s |
| 11 | Abschnitte: 200 m, 130 m, 480 m, 160 m; $a = \frac{0 - 8}{40}$ | a) 130 m; b) −0,2 m/s²; c) 970 m |
| 12 | wie Beispiel 4.5 im Skriptum | 2,78 m/s² und 1,74 m/s²; 34,72 + 166,67 + 194,44 = 395,83 m |
| 13 | a) $t = \frac{v_2 - v_1}{a}$; b) $s = \frac{v_2^2 - v_1^2}{2a}$ | a) 1,33 s; b) 15,56 m |
| 14 | für beide $s = \frac{1}{2} a t^2$, dann Differenz | 4,90 m − 3,68 m = 1,22 m |
| 15 | $a = \frac{v_2^2}{2s}$, dann $t = \frac{v_2}{a}$ | 1,39 m/s²; 36,0 s (Lösungsblatt 35,97 s) |

</details>

<details>
<summary>Übungsblatt „Freier Fall“ (6 Aufgaben)</summary>

| Nr. | Lösungsweg | Ergebnis |
|---|---|---|
| 1 | $v = \sqrt{2 g h}$, mal 3,6 | 14,01 m/s = 50,4 km/h |
| 2 | a) $h = \frac{1}{2} g t^2$; b) $v = g t$; c) $t = \sqrt{\frac{2 \cdot h/2}{g}}$; d) $4\ \text{s} - \sqrt{\frac{2 (h - 20)}{g}}$; e) $4\ \text{s} + \frac{h}{320}$ | a) 78,48 m; b) 39,24 m/s; c) 2,83 s; d) 0,55 s; e) 4,25 s |
| 3 | $h = \frac{v^2}{2g}$ mit $v$ in m/s | 47,59 m |
| 4 | $\frac{1}{2} g (9^2 - 8^2)$ | 83,39 m |
| 5 | $h = \frac{1}{2} g t^2$ | 56,70 m |
| 6 | Unterschied der Fallzeiten | 4,86 s − 3,42 s = 1,44 s; der höhere Körper muss um 1,44 s früher losgelassen werden |

</details>

<details>
<summary>Übungsblatt „Überlagerung von Bewegungen“ (3 Aufgaben)</summary>

| Nr. | Lösungsweg | Ergebnis |
|---|---|---|
| 1 | a) $t = \frac{\text{Abdrift}}{v_{Fluss}}$; b) und c) $v_{Boot} = \frac{\text{Flussbreite}}{t}$; d) Pythagoras | a) 100 s; b) und c) 2 m/s; d) 2,33 m/s |
| 2 | zwei Gleichungen addieren: $v_F = \frac{s}{2 t_G} + \frac{s}{2 t_R}$, dann $v_W = \frac{s}{t_R} - v_F$ | 116,7 m/s und 16,7 m/s |
| 3 | Boot hält gegen die Strömung: $v_{res} = \sqrt{v_{Boot}^2 - v_{Fluss}^2}$ | 4,58 m/s |

</details>

<details>
<summary>Übungsblatt „Drehbewegung“ (10 Aufgaben)</summary>

| Nr. | Lösungsweg | Ergebnis |
|---|---|---|
| 1 | $\omega = \frac{v}{r}$, $f = \frac{\omega}{2\pi}$, $n = f \cdot 60$ | 250 rad/s; 39,79 Hz; 2387 U/min |
| 2 | $f = \frac{n}{60}$, $\omega = 2\pi f$, $v = \omega r$, mal 3,6 | 33,93 m/s = 122,1 km/h (Lösungsblatt 122,08 km/h) |
| 3 | $\omega = 2\pi f$, $\varphi = \omega \cdot t$ mit $t = 0{,}001$ s, $s = \varphi \cdot r$ | 2,51 rad; 0,25 m |
| 4 | a) $\omega_2 = \omega_1 + \alpha t$; b) $\varphi = \frac{\omega_2^2 - \omega_1^2}{2\alpha}$, $N = \frac{\varphi}{2\pi}$ | a) 14 rad/s; b) 45 rad = 7,16 Umdrehungen |
| 5 | $\omega_1 = 2\pi \cdot 10$; a) $\varphi = \frac{1}{2} \omega_1 t$, $N = \frac{\varphi}{2\pi}$; b) $s = \varphi \cdot r$; c) $v = \omega_1 \cdot r$ | a) 150 Umdrehungen; b) 282,7 m; c) 18,85 m/s |
| 6 | $\omega = 2\pi \cdot 2$, $v = \omega r$ | 10,05 m/s |
| 7 | $f = \frac{5}{2}$ Hz, $\omega = 5\pi$, $v = \omega r$ | 11,0 m/s |
| 8 | $\omega = \frac{v}{r}$ mit $r = 0{,}3$ m, $f$, $n$ | 18,52 rad/s; 2,95 Hz; 176,8 U/min |
| 9 | $T = 3600$ s, $r = \frac{v \cdot T}{2\pi}$ | 0,86 m |
| 10 | wie Nr. 8 mit $r = 0{,}3555$ m | 19,53 rad/s; 3,11 Hz; 186,5 U/min |

</details>

<details>
<summary>Übungsblatt „Würfe“ (10 Aufgaben)</summary>

| Nr. | Lösungsweg | Ergebnis |
|---|---|---|
| 1 | $t_u = \frac{v_0}{g}$, $h_{max} = \frac{v_0^2}{2g}$, $t_F = 2 t_u$ | 1,83 s; 16,51 m; 3,67 s; Auftreffen mit 18 m/s nach unten |
| 2 | a) $t = \frac{h}{v_0}$, Höhe $v_0 t - \frac{1}{2} g t^2$; b) Flugzeit $\frac{2 v_0}{g}$ minus Fallzeit $\sqrt{\frac{2h}{g}}$ | a) 0,62 s; 6,14 m (Lösungsblatt 6,17 m); b) 2,65 s − 1,28 s = 1,37 s |
| 3 | $t = \sqrt{\frac{2h}{g}}$, $v_x = \frac{s_x}{t}$, $v_y = g t$, Pythagoras | 10,1 s; 99,0 m/s; Auftreffen mit 140,1 m/s |
| 4 | $t = \frac{s_x}{v_x}$, $s_y = \frac{1}{2} g t^2$ | 0,167 s; 13,6 cm (Lösungsblatt 14 cm mit gerundeter Zeit) |
| 5 | a) und b) $v_0 = \sqrt{2 g h_{max}}$ mit 4,5 m bzw. 6,5 m; c) Flugzeit minus Fallzeit | a) 9,40 m/s; b) 11,29 m/s; c) 2,61 s − 1,15 s = 1,46 s |
| 6 | $v_0 = \sqrt{2 g h_{max}}$ | 49,52 m/s |
| 7 | $t = \sqrt{\frac{2h}{g}}$, $s_x = v_x \cdot t$ mit $v_x = 50$ m/s | 3,19 s; 159,6 m vor dem Ziel (Lösungsblatt 159,5 m) |
| 8 | $t = \frac{s_x}{v_x}$, $h = \frac{1}{2} g t^2$, $v_y = g t$, Pythagoras | 2 s; 19,62 m; 28,02 m/s |
| 9 | a) $t = \sqrt{\frac{2 \cdot 1{,}7}{g}}$, $s_x = 100 \cdot t$; b) $t = \frac{s_x}{100}$, $s_y = \frac{1}{2} g t^2$ | a) 0,59 s; 58,9 m; b) 2,40 m und 3,97 m: Man muss schräg nach oben zielen |
| 10 | $t = \frac{5}{120/3{,}6}$, $s_y = \frac{1}{2} g t^2$ | 0,15 s; 11 cm Fall bei nur 5 cm Höhenunterschied: Er schafft es nicht |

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
