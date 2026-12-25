# 4 Gleichmäßig beschleunigte Bewegung

<sub>Heft Seite 21</sub>

## 4.1 Gleichmäßig beschleunigte und gleichmäßig verzögerte Bewegung (geradlinig)

**Gleichmäßig beschleunigte Bewegung**

$$a > 0 \qquad \Delta v > 0 \qquad \Delta v = v_2 - v_1 \qquad v_2 > v_1$$

![Diagramme der gleichmäßig beschleunigten Bewegung](../diagramme/beschleunigt-allgemein.svg)

> **a-t-Diagramm:** waagrechte Gerade bei $a > 0$.
>
> **v-t-Diagramm:** steigende Gerade von $v_1$ auf $v_2$; die Fläche darunter ist $\Delta s$. Sonderfall $v_1 = 0$:
> Gerade durch den Ursprung, die Fläche $\Delta s$ ist ein Dreieck.
>
> **s-t-Diagramm:** nach oben gekrümmte Kurve $s(t)$ (Parabel), wird immer steiler.

**Gleichmäßig verzögerte Bewegung**

$$a < 0 \qquad \Delta v < 0 \qquad \Delta v = v_2 - v_1 \qquad v_2 < v_1$$

![Diagramme der gleichmäßig verzögerten Bewegung](../diagramme/verzoegert-allgemein.svg)

> **a-t-Diagramm:** waagrechte Gerade bei $a < 0$ (im Heft ist nur das Achsenkreuz gezeichnet).
>
> **v-t-Diagramm:** fallende Gerade von $v_1$ auf $v_2$. Sonderfall $v_2 = 0$: Gerade fällt bis auf die t-Achse.
>
> **s-t-Diagramm:** Kurve $s(t)$ steigt zuerst steil und wird immer flacher.

> **Bemerkung:** Man erhält in beiden Fällen für den zurückgelegten Weg die gleiche Formel:

<sub>Heft Seite 22</sub>

① beschleunigt (Rechteck plus Dreieck unter der Geraden):

$$\Delta s = v_1 \cdot t + \frac{1}{2} \cdot \Delta v \cdot t$$

② verzögert (Rechteck minus Dreieck, mit dem Betrag von $\Delta v$):

$$\Delta s = v_1 \cdot t - \frac{1}{2} \cdot |\Delta v| \cdot t$$

Da $\Delta v$ bei der Verzögerung negativ ist, gilt in beiden Fällen:

$$\Delta s = v_1 \cdot t + \frac{1}{2} \cdot \Delta v \cdot t$$

**Weitere Formeln**

$$a = \frac{\Delta v}{t} = \frac{v_2 - v_1}{t} \qquad |\ \cdot t$$

$$a \cdot t = v_2 - v_1 \qquad |\ + v_1$$

$$v_2 = a \cdot t + v_1 \qquad\qquad v_1 = v_2 - a \cdot t \qquad\qquad t = \frac{v_2 - v_1}{a}$$

> **Wichtig:**
>
> $$\Delta s = v_1 \cdot t + \frac{1}{2} \cdot \Delta v \cdot t$$
>
> $$\Delta s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t$$
>
> $$a = \frac{\Delta v}{t} \;\rightarrow\; \Delta v = a \cdot t$$
>
> $$s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2$$

**Zeitunabhängige Formel für die Berechnung des Weges**

$$s = v_1 \cdot t + \frac{1}{2} \cdot \Delta v \cdot t \qquad \text{mit } a = \frac{\Delta v}{t} \;\rightarrow\; t = \frac{\Delta v}{a}$$

$$s = v_1 \cdot \frac{\Delta v}{a} + \frac{1}{2} \cdot \Delta v \cdot \frac{\Delta v}{a}$$

$$s = \frac{v_1 \cdot (v_2 - v_1)}{a} + \frac{1}{2} \cdot \frac{(v_2 - v_1) \cdot (v_2 - v_1)}{a}$$

$$s = \frac{v_1 \cdot v_2 - v_1^2}{a} + \frac{1}{2} \cdot \frac{v_2^2 - 2 v_1 v_2 + v_1^2}{a} \qquad \text{(binomische Formel!)}$$

Ersten Bruch mit 2 erweitern und auf einen Bruchstrich schreiben:

$$s = \frac{2 v_1 v_2 - 2 v_1^2 + v_2^2 - 2 v_1 v_2 + v_1^2}{2a} \qquad \text{(kürzen!)}$$

<sub>Heft Seite 23</sub>

$$\boxed{s = \frac{v_2^2 - v_1^2}{2 \cdot a}}$$

**Zusammenfassung**

Eine Bewegung heißt **gleichmäßig** beschleunigt bzw. **verzögert**, wenn die Beschleunigung nach Betrag und Richtung
**gleich bleibt**. Somit sind diese Bewegungen immer **geradlinige** Bewegungen. In **gleichen Zeitabständen** ändert
sich dabei die Geschwindigkeit um den gleichen Betrag ⇒ Die Geschwindigkeitsänderung pro Zeiteinheit ist **konstant**.

<sub>Heft Seite 24</sub>

**Beispiel 4.1:** Ein Auto beschleunigt aus dem Stillstand mit 3 m/s².

a) Zeichne das a-t-, v-t- und s-t-Diagramm im Intervall $t \in [0\ \text{s}; 3\ \text{s}]$.

![a-t-, v-t- und s-t-Diagramm für a = 3 m/s²](../diagramme/auto-beschleunigung.svg)

> **a-t-Diagramm:** waagrechte Gerade bei $a = 3$ m/s².

$$a = \frac{v_2 - v_1}{t} \;\rightarrow\; v_2 = a \cdot t \qquad v = 3 \cdot t$$

| $t$ [s] | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|
| $v$ [m/s] | 0 | 1,5 | 3 | 4,5 | 6 | 7,5 | 9 |

> **v-t-Diagramm:** Gerade durch den Ursprung mit der Steigung 3 m/s², $v = 3 \cdot t$.

$$s = \underbrace{v_1 \cdot t}_{v_1 = 0\ \Rightarrow\ 0} + \frac{1}{2} \cdot a \cdot t^2 \;\Rightarrow\; s = \frac{1}{2} \cdot a \cdot t^2 \qquad s = \frac{1}{2} \cdot 3 \cdot t^2$$

| $t$ [s] | 0 | 0,25 | 0,5 | 0,75 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|---|---|
| $s$ [m] | 0 | 0,09375 | 0,375 | 0,84375 | 1,5 | 3,375 | 6 | 9,375 | 13,5 |

Rechenweg für einen Tabellenwert, z. B. $t = 0{,}25$: $\dfrac{0{,}25^2 \cdot 3}{2}$

<sub>Heft Seite 25</sub>

> **s-t-Diagramm:** Parabel $s = \frac{1}{2} \cdot a \cdot t^2 = \frac{1}{2} \cdot 3 \cdot t^2$ durch (1 | 1,5), (2 | 6) und
> (3 | 13,5).

**Beispiel 4.2:** Verzögerung mit $v_1 = 9\ \text{m/s}$ und $a = -3\ \text{m/s}^2$

![a-t- und v-t-Diagramm der Verzögerung](../diagramme/verzoegerung-a-v.svg)

> **a-t-Diagramm:** waagrechte Gerade bei $a = -3$ m/s² von 0 bis 3 s.

$$a = \frac{v_2 - v_1}{t} \;\Rightarrow\; v_2 = v_1 + a \cdot t \qquad v_2 = 9 - 3 \cdot t$$

Für $t$ die Werte 0 / 0,5 / 1 / 1,5 / 2 / 2,5 / 3 einsetzen.

<sub>Heft Seite 26</sub>

> **v-t-Diagramm:** fallende Gerade von (0 | 9) bis (3 | 0); die Dreiecksfläche darunter ist $\Delta s$. Die Steigung
> der Geraden ist die Beschleunigung: $a = \frac{\Delta v}{\Delta t} = k$.

$$s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2 \qquad \boxed{s = 9 \cdot t - \frac{3}{2} \cdot t^2}$$

| $t$ [s] | 0 | 0,25 | 0,5 | 1 | 1,5 | 1,75 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|---|---|
| $s$ [m] | 0 | 2,156 | 4,125 | 7,5 | 10,125 | 11,1563 | 12 | 13,125 | 13,5 |

Rechenweg für einen Tabellenwert, z. B. $t = 0{,}5$: $0{,}5 \cdot 9 - \frac{3}{2} \cdot 0{,}5^2$

![s-t-Diagramm der Verzögerung mit Tangente und Sekante](../diagramme/verzoegerung-s.svg)

> **s-t-Diagramm:** Kurve steigt zuerst steil und wird bis (3 | 13,5) immer flacher; eingezeichnet sind eine Tangente
> und eine Sekante.

- **Tangente:** berührt die Kurve in einem Punkt.
- **Passante:** geht an der Kurve vorbei.
- **Sekante:** schneidet die Kurve in zwei Punkten. Die Steigung der Sekante ist die mittlere Geschwindigkeit:

$$\bar v = \frac{\Delta s}{\Delta t} = \frac{s_2 - s_1}{t_2 - t_1} = \frac{13{,}5 - 0}{3 - 0} = 4{,}5\ \text{m/s}$$

<sub>Heft Seite 27</sub>

**Beispiel 4.3:** Ein Autofahrer fährt 40 km/h und beschleunigt 10 s lang mit 1,5 m/s². Gesucht: Endgeschwindigkeit
$v_2$ und der dabei zurückgelegte Weg $s$. Gegeben also $v_1 = 40\ \text{km/h}$, $a = 1{,}5\ \text{m/s}^2$, $t = 10\ \text{s}$.

Formeln:

$$a = \frac{v_2 - v_1}{t} \;\Rightarrow\; v_2 = v_1 + a \cdot t$$

$$s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t \qquad s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2 \qquad s = \frac{v_2^2 - v_1^2}{2 \cdot a}$$

Endgeschwindigkeit:

$$v_2 = v_1 + a \cdot t = \frac{40}{3{,}6} + 1{,}5 \cdot 10 = 26{,}\dot{1}\ \text{m/s}$$

Weg, auf drei Arten gerechnet:

$$s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = \frac{40}{3{,}6} \cdot 10 + \frac{1}{2} \cdot \left(26{,}\dot{1} - \frac{40}{3{,}6}\right) \cdot 10 = 186{,}11\ \text{m}$$

$$s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2 = \frac{40}{3{,}6} \cdot 10 + \frac{1}{2} \cdot 1{,}5 \cdot 10^2 = 186{,}\dot{1}\ \text{m}$$

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{26{,}11^2 - \left(\frac{40}{3{,}6}\right)^2}{2 \cdot 1{,}5} \approx 186{,}09\ \text{m}$$

Die kleinen Unterschiede (im Heft 186,05 / 186,11 / 185,9 bzw. 186,09 m) entstehen nur durch das Runden von $v_2$.

Am Seitenende beginnt eine weitere Aufstellung ($v_2 = 26{,}\dot{1}$ m/s, $v_1 = 40$ km/h; $v_1$, $v_2$, $a$, $t$, $s$ ohne
Werte), die im Heft nicht weitergeführt ist.

<sub>Heft Seite 28</sub>

## 4.2 Zusammengesetzte Bewegungen

Bisher haben wir die gleichförmige und die gleichmäßig beschleunigte Bewegung nur getrennt voneinander betrachtet. Im
Alltag treten jedoch sehr oft Kombinationen dieser Bewegungsformen (zeitlich hintereinander oder zugleich) auf.

**Beispiel 4.4 (Bremsvorgang):** Ein Autofahrer sieht bei 75 km/h eine Gefahr und leitet nach einer Schrecksekunde
(1 s) eine Vollbremsung mit $-2{,}5\ \text{m/s}^2$ bis zum Stillstand ein. Gesucht: Anhalteweg und Zeit bis zum Stillstand.

![v-t-Diagramm des Bremsvorgangs](../diagramme/bremsvorgang.svg)

> **v-t-Diagramm:** Abschnitt I – 1 s lang konstant 75 km/h; Abschnitt II – gleichmäßige Verzögerung bis zum
> Stillstand.

Abschnitt I (gleichförmig):

$$v = \frac{s}{t} \;\rightarrow\; s_I = v \cdot t = \frac{75}{3{,}6} \cdot 1 = 20{,}8\ \text{m}$$

Abschnitt II (gleichmäßig verzögert): $v_1 = \dfrac{75}{3{,}6}\ \text{m/s}$, $v_2 = 0\ \text{m/s}$, $a = -2{,}5\ \text{m/s}^2$

$$a = \frac{v_2 - v_1}{t} \;\rightarrow\; t_{II} = \frac{v_2 - v_1}{a} = \frac{0 - \frac{75}{3{,}6}}{-2{,}5} = 8{,}\dot{3}\ \text{s}$$

$$s_{II} = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{0^2 - \left(\frac{75}{3{,}6}\right)^2}{2 \cdot (-2{,}5)} = 86{,}81\ \text{m}$$

Gesamt:

$$t_B = t_I + t_{II} = 9{,}\dot{3}\ \text{s} \qquad s_B = s_I + s_{II} = 107{,}6\ \text{m}$$

**Beispiel 4.5:** Ein Auto fährt aus dem Stillstand gleichmäßig an und erreicht nach 5 s 50 km/h. Nach weiteren 8 s
hat es 100 km/h, danach bleibt die Geschwindigkeit 7 s lang gleich. Gesucht: die Beschleunigung in beiden
Beschleunigungsphasen und der gesamte Weg.

![v-t-Diagramm mit drei Abschnitten](../diagramme/drei-abschnitte.svg)

> **v-t-Diagramm:** Abschnitt I – von 0 auf 50 km/h in 5 s; Abschnitt II – von 50 auf 100 km/h zwischen 5 s und 13 s
> (8 s); Abschnitt III – konstant 100 km/h zwischen 13 s und 20 s (7 s).

Abschnitt I: $v_1 = 0\ \text{m/s}$, $v_2 = \dfrac{50}{3{,}6}\ \text{m/s}$, $t = 5\ \text{s}$

$$a = \frac{v_2 - v_1}{t} = \frac{\frac{50}{3{,}6} - 0}{5} = 2{,}78\ \text{m/s}^2$$

$$s_I = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{\left(\frac{50}{3{,}6}\right)^2 - 0^2}{2 \cdot 2{,}78} = 34{,}72\ \text{m}$$

<sub>Heft Seite 29</sub>

Abschnitt II: $v_1 = \dfrac{50}{3{,}6}\ \text{m/s}$, $v_2 = \dfrac{100}{3{,}6}\ \text{m/s}$, $t = 8\ \text{s}$

$$a = \frac{v_2 - v_1}{t} = \frac{\frac{100}{3{,}6} - \frac{50}{3{,}6}}{8} = 1{,}74\ \text{m/s}^2$$

$$s_{II} = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{\left(\frac{100}{3{,}6}\right)^2 - \left(\frac{50}{3{,}6}\right)^2}{2 \cdot 1{,}74} = 166{,}29\ \text{m}$$

Abschnitt III: Hier **nicht** mit den Formeln der beschleunigten Bewegung rechnen („Nein!“) – die Bewegung ist
gleichförmig:

$$v = \frac{s}{t} \;\rightarrow\; s_{III} = v \cdot t = \frac{100}{3{,}6} \cdot 7 = 194{,}4\ \text{m}$$

Gesamt:

$$s_{ges} = s_I + s_{II} + s_{III} = 395{,}46\ \text{m} \qquad t_{ges} = t_I + t_{II} + t_{III} = 20\ \text{s}$$

Mit ungerundetem $a = 1{,}736\ \text{m/s}^2$ ergibt sich $s_{II} = 166{,}67$ m und $s_{ges} = 395{,}83$ m. Diese Werte stehen
auch in den Unterlagen zum 2. Test; die Heftwerte 166,29 m und 395,46 m entstehen durch das gerundete $a = 1{,}74$.

## 4.3 Weitere Beispiele aus den Unterlagen

> **Quelle:** Dieser Abschnitt steht nicht im Heft, sondern stammt aus den Unterlagen zum 2. Test. Die Angaben sind in
> eigenen Worten wiedergegeben, die Rechnungen nachgerechnet.

Bei jeder Aufgabe zuerst die fünf Größen $v_1$, $v_2$, $a$, $t$, $s$ aufschreiben: Drei sind bekannt, gesucht ist der
Rest. Geschwindigkeiten vor dem Rechnen in m/s umrechnen (durch 3,6).

**Beispiel 4.6:** Ein Fahrzeug beschleunigt aus dem Stillstand auf 80 m Strecke auf 60 km/h. Gesucht: Beschleunigung
und Beschleunigungszeit.

Gegeben: $v_1 = 0$, $v_2 = \dfrac{60}{3{,}6}\ \text{m/s}$, $s = 80\ \text{m}$. Gesucht: $a$, $t$.

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{v_2^2}{2 \cdot a} \;\Rightarrow\; a = \frac{v_2^2}{2 \cdot s} = \frac{\left(\frac{60}{3{,}6}\right)^2}{2 \cdot 80} \approx 1{,}736\ \text{m/s}^2$$

$$a = \frac{v_2 - v_1}{t} = \frac{v_2}{t} \;\Rightarrow\; t = \frac{v_2}{a} = \frac{\frac{60}{3{,}6}}{1{,}736} \approx 9{,}6\ \text{s}$$

**Beispiel 4.7:** Ein Auto beschleunigt in 11 s von 0 auf 100 km/h. Gesucht: Beschleunigung und Beschleunigungsweg.

Gegeben: $v_1 = 0$, $v_2 = \dfrac{100}{3{,}6}\ \text{m/s}$, $t = 11\ \text{s}$. Gesucht: $a$, $s$.

$$a = \frac{v_2 - v_1}{t} = \frac{\frac{100}{3{,}6}}{11} \approx 2{,}525\ \text{m/s}^2$$

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{\left(\frac{100}{3{,}6}\right)^2}{2 \cdot 2{,}525} \approx 152{,}78\ \text{m}$$

**Beispiel 4.8:** Ein Formel-1-Auto macht bei 300 km/h eine Vollbremsung mit $-50\ \text{m/s}^2$. Gesucht: Bremszeit
und Bremsweg.

Gegeben: $v_1 = \dfrac{300}{3{,}6}\ \text{m/s}$, $v_2 = 0$, $a = -50\ \text{m/s}^2$. Gesucht: $t$, $s$.

$$a = \frac{v_2 - v_1}{t} = \frac{-v_1}{t} \;\Rightarrow\; t = \frac{-v_1}{a} = \frac{-\frac{300}{3{,}6}}{-50} \approx 1{,}67\ \text{s}$$

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{-\left(\frac{300}{3{,}6}\right)^2}{2 \cdot (-50)} \approx 69{,}44\ \text{m}$$

Kontrolle mit der zweiten Weg-Formel:

$$s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2 = \frac{300}{3{,}6} \cdot 1{,}667 - \frac{1}{2} \cdot 50 \cdot 1{,}667^2 \approx 69{,}44\ \text{m}$$

**Beispiel 4.9:** Eine Straßenbahn fährt mit 40 km/h und braucht bis zum Stillstand 30 m. Gesucht: Bremsbeschleunigung
und Bremszeit.

Gegeben: $v_1 = \dfrac{40}{3{,}6}\ \text{m/s}$, $v_2 = 0$, $s = 30\ \text{m}$. Gesucht: $a$, $t$.

$$s = \frac{v_2^2 - v_1^2}{2 \cdot a} = \frac{-v_1^2}{2 \cdot a} \;\Rightarrow\; a = \frac{-v_1^2}{2 \cdot s} = \frac{-\left(\frac{40}{3{,}6}\right)^2}{2 \cdot 30} \approx -2{,}06\ \text{m/s}^2$$

$$t = \frac{v_2 - v_1}{a} = \frac{-\frac{40}{3{,}6}}{-2{,}06} \approx 5{,}4\ \text{s}$$

**Beispiel 4.10:** Ein Autofahrer verringert seine Geschwindigkeit in 5 s von 100 km/h auf 60 km/h. Gesucht:
Verzögerung und Bremsweg.

Gegeben: $v_1 = \dfrac{100}{3{,}6}\ \text{m/s}$, $v_2 = \dfrac{60}{3{,}6}\ \text{m/s}$, $t = 5\ \text{s}$. Gesucht: $a$, $s$.

$$a = \frac{v_2 - v_1}{t} = \frac{\frac{60}{3{,}6} - \frac{100}{3{,}6}}{5} \approx -2{,}222\ \text{m/s}^2$$

$$s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t = \frac{100}{3{,}6} \cdot 5 + \frac{1}{2} \cdot \left(\frac{60}{3{,}6} - \frac{100}{3{,}6}\right) \cdot 5 \approx 111{,}11\ \text{m}$$

Dasselbe Ergebnis liefert $s = \dfrac{v_2^2 - v_1^2}{2 \cdot a}$.

---

[← Kinematik der Translation: gleichförmige Bewegung](03-gleichfoermige-bewegung.md) · [Inhalt](../README.md) · [Freier Fall, Würfe und Überlagerung →](05-fall-wurf-ueberlagerung.md)
