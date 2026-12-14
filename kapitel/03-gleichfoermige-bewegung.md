# 3 Kinematik der Translation: gleichförmige Bewegung

![Translation und Rotation im Vergleich](../diagramme/translation-rotation.svg)

> **Skizze:** Gegenüberstellung von **Translation** (alle Punkte eines Körpers bewegen sich parallel, gleiche
> Geschwindigkeitspfeile) und **Rotation** (Scheibe dreht sich um eine Achse, Pfeile $v_1$, $v_2$ in verschiedenem
> Abstand); darunter eine schiefe Ebene mit rollendem Körper.

Auf der Nachbarseite ist ein Arbeitsblatt eingeklebt, das auf den Fotos nur teilweise sichtbar ist. Erkennbar ist die
Zuordnung:

| Bewegung | Art |
|---|---|
| Ball, der eine schiefe Ebene hinab rollt | Translation + Rotation |
| Frisbee | Translation + Rotation |
| Kabinen eines Riesenrades | Translation |
| Seilbahngondel | Translation |
| Zeiger einer Uhr | Rotation |
| Räder | Rotation |

## 3.1 Geradlinige gleichförmige Bewegung

<sub>Heft Seite 15</sub>

**Beispiel 3.1:** Ein Radfahrer bewegt sich mit einer konstanten Geschwindigkeit von 5 m/s. Zeichne das a-t-, v-t- und
s-t-Diagramm im Intervall [0 s; 3 s].

$$v = \frac{\Delta s}{\Delta t} \mathrel{\widehat{=}} \frac{s}{t} = 5\ \text{m/s} = \text{konstant}$$

$$a = \frac{v_2 - v_1}{t} = \frac{5\ \text{m/s} - 5\ \text{m/s}}{t} = 0\ \text{m/s}^2$$

![a-t- und v-t-Diagramm des Radfahrers](../diagramme/radfahrer-a-v.svg)

> **a-t-Diagramm:** waagrechte Gerade bei $a = 0$ (liegt auf der t-Achse).
>
> **v-t-Diagramm:** waagrechte Gerade bei $v = 5$ m/s von $t = 0$ bis $t = 3$ s. Die Rechteckfläche darunter ist der
> zurückgelegte Weg: $\Delta s \mathrel{\widehat{=}} A$, $\Delta s = v \cdot \Delta t$.

Der zurückgelegte Weg entspricht immer der Fläche unter der Kurve im v-t-Diagramm. Achte dabei auf den Maßstab.

<sub>Heft Seite 16</sub>

**s-t-Diagramm**

$$v = \frac{s}{t} \;\rightarrow\; s = v \cdot t \qquad s = 5 \cdot t$$

| $t$ [s] | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|
| $s$ [m] | 0 | 2,5 | 5 | 7,5 | 10 | 12,5 | 15 |

![s-t-Diagramm des Radfahrers](../diagramme/radfahrer-s.svg)

> **s-t-Diagramm:** Gerade $s(t)$ durch den Ursprung bis (3 s | 15 m), mit Steigungsdreieck zwischen $t_1 = 1$ s und
> $t_2 = 2{,}5$ s.

$$\Delta s = s_2 - s_1 = 12{,}5 - 5 = 7{,}5\ \text{m} \qquad \Delta t = t_2 - t_1 = 2{,}5 - 1 = 1{,}5\ \text{s}$$

$$v = \frac{7{,}5\ \text{m}}{1{,}5\ \text{s}} = 5\ \text{m/s}$$

$k$ … Steigung:

$$k = \frac{\Delta y}{\Delta x} \mathrel{\widehat{=}} \frac{\Delta s}{\Delta t} \mathrel{\widehat{=}} v \qquad \text{(Definition von } v\text{)}$$

> ⇒ **Die Steigung** der Kurve im **s-t-Diagramm** bei der **gleichförmigen** Bewegung **entspricht der
> Geschwindigkeit.**

**Zusammenfassung**

- Zwischen dem Weg $s$ und der Zeit $t$ besteht ein linearer Zusammenhang. Es gilt: $s(t) = v \cdot t$
- Die Darstellung des zurückgelegten Weges im s(t)-Diagramm ist eine Gerade.
- Die Steigung der Gerade ist eine Maßzahl für die Geschwindigkeit. Je größer die Geschwindigkeit, desto steiler die
  Gerade.

<sub>Heft Seite 17</sub>

**Beispiel 3.2 – Fußgänger:** Strecke 2 km in 25 min zurückgelegt.

$$v = \frac{s}{t} = \frac{2 \cdot 1000\ \text{m}}{25 \cdot 60\ \text{s}} = 1{,}\dot{3}\ \text{m/s} \xrightarrow{\ \cdot 3{,}6\ } 4{,}8\ \text{km/h}$$

**Beispiel 3.3 – Lichtjahr:** Ein Lichtjahr ist jene Entfernung, die **Licht** in **einem Jahr** zurücklegt.

$$c = 300\,000\ \text{km/s} \qquad v = \frac{s}{t} \;\rightarrow\; s = v \cdot t$$

$$v = 300\,000\ \text{km/s} \qquad t = 1 \cdot 365 \cdot 24 \cdot 60 \cdot 60\ \text{s} \quad \text{(1 Jahr in Sekunden)}$$

$$s = 3 \cdot 10^{5} \cdot 365 \cdot 24 \cdot 60 \cdot 60 = 9{,}4608 \cdot 10^{12}\ \text{km} = 9{,}4608 \cdot 10^{15}\ \text{m}$$

Einheitenkontrolle: $s = v \cdot t = \dfrac{\text{km}}{\text{s}} \cdot \text{s} = \text{km}$

## 3.2 Durchschnittsgeschwindigkeit

**Beispiel 3.4:** Die erste Teilstrecke beträgt **60 km**, die zweite **40 km**. Ein LKW legt die erste Strecke mit
**30 km/h**, die zweite mit **80 km/h** zurück. Wie lange dauert die ganze Fahrt in Minuten, und wie groß ist die
Durchschnittsgeschwindigkeit der gesamten Fahrt?

<sub>Heft Seite 18</sub>

a) Fahrzeit, mit $v = \dfrac{s}{t}$:

$$v_1 = \frac{s_1}{t_1} \qquad v_2 = \frac{s_2}{t_2}$$

$$t_{ges} = t_1 + t_2 = \frac{s_1}{v_1} + \frac{s_2}{v_2} = \frac{60}{30} + \frac{40}{80} = 2\ \text{h} + \frac{1}{2}\ \text{h} = 2\tfrac{1}{2}\ \text{h} = 150\ \text{min}$$

b) Durchschnittsgeschwindigkeit:

$$\boxed{\bar v = \frac{s_{ges}}{t_{ges}}}$$

$$s_{ges} = s_1 + s_2 = 60 + 40 = 100\ \text{km} \qquad \bar v = \frac{100\ \text{km}}{2{,}5\ \text{h}} = 40\ \text{km/h}$$

![v-t- und s-t-Diagramm der LKW-Fahrt](../diagramme/lkw-durchschnitt.svg)

> **v-t-Diagramm:** Stufen – 30 km/h von 0 bis 2 h (Fläche $s_1$), dann 80 km/h von 2 bis 2,5 h (Fläche $s_2$).
>
> **s-t-Diagramm:** Knick bei (2 h | 60 km), Ende bei (2,5 h | 100 km); im zweiten Abschnitt
> $v_2 = \frac{\Delta s}{\Delta t} = \frac{40}{0{,}5} = 80$ km/h. Die Verbindungsgerade vom Ursprung zum Endpunkt hat die
> Steigung $\bar v = \frac{100}{2{,}5} = 40$ km/h.

**Beispiel 3.5:** Ein Autofahrer fährt 10 min mit 80 km/h und dann 15 min mit 65 km/h. Wie groß ist der insgesamt
zurückgelegte Weg, und wie groß ist die Durchschnittsgeschwindigkeit?

$$t_1 = 10\ \text{min} = \frac{10}{60}\ \text{h} = \frac{1}{6}\ \text{h} \qquad v_1 = 80\ \text{km/h}$$

$$t_2 = 15\ \text{min} = \frac{15}{60}\ \text{h} = \frac{1}{4}\ \text{h} \qquad v_2 = 65\ \text{km/h}$$

$$t_{ges} = t_1 + t_2 = \frac{1}{6}\ \text{h} + \frac{1}{4}\ \text{h} = \frac{2}{12} + \frac{3}{12} = \frac{5}{12}\ \text{h}$$

$$v_1 = \frac{s_1}{t_1} \;\rightarrow\; s_1 = v_1 \cdot t_1 = 80 \cdot \frac{2}{12} = \frac{160}{12}\ \text{km} \approx 13{,}33\ \text{km}$$

*(Im Heft endet die Rechnung hier. Ergänzt:)*

$$s_2 = v_2 \cdot t_2 = 65 \cdot \frac{1}{4} = 16{,}25\ \text{km} \qquad s_{ges} = s_1 + s_2 \approx 29{,}58\ \text{km}$$

$$\bar v = \frac{s_{ges}}{t_{ges}} = \frac{29{,}58\ \text{km}}{\frac{5}{12}\ \text{h}} = 71\ \text{km/h}$$

<sub>Heft Seite 19</sub>

## 3.3 Verfolgungsaufgabe

Ein Radfahrer fährt um **8 Uhr** mit einer Geschwindigkeit von **15 km/h** los. Nach **30 min** folgt ein Auto mit
**50 km/h**. In welcher Entfernung vom Start und um wie viel Uhr erreicht das Auto den Radfahrer?

| | $v$ [km/h] | $t$ [h] | $s$ [km] |
|---|---|---|---|
| Radfahrer (R) | 15 | $x$ | $15x$ |
| Auto (A) | 50 | $x - 0{,}5$ | $50 \cdot (x - 0{,}5)$ |

![s-t-Diagramm der Verfolgungsaufgabe](../diagramme/verfolgung.svg)

> **s-t-Diagramm:** Die Gerade des Radfahrers startet um 8:00, die steilere Gerade des Autos um 8:30; im Schnittpunkt
> holt das Auto den Radfahrer ein.

**Bedingung bei der Verfolgungsaufgabe:** gleiche Wege, d. h. $s_R = s_A$

$$\begin{aligned}
15x &= 50 \cdot (x - 0{,}5) \\
15x &= 50x - 25 && |\ -50x \\
-35x &= -25 && |\ :(-35) \\
x &= \frac{25}{35} = \frac{5}{7} = 0{,}71428\ \text{h}
\end{aligned}$$

$$0{,}71428 \cdot 60 = 42{,}86\ \text{min} \qquad t_R = 42{,}86\ \text{min} \qquad t_A = 12{,}86\ \text{min}$$

$$s_R = v_R \cdot t_R = 15 \cdot 0{,}71428 \approx 10{,}71\ \text{km}$$

$$s_A = v_A \cdot t_A = 50 \cdot (0{,}71428 - 0{,}5) \approx 10{,}71\ \text{km}$$

Das Auto erreicht den Radfahrer also rund 10,71 km vom Start, um ca. 8:43 Uhr. *(Uhrzeit ergänzt.)*

<sub>Heft Seite 20</sub>

## 3.4 Begegnungsaufgabe

Ein Auto (VW-Käfer) fährt um **14:00 Uhr** mit **50 km/h** von a in Richtung b. In b startet gleichzeitig ein zweites
Auto (Ente) und fährt mit **70 km/h** in Richtung a. Um wie viel Uhr treffen sich die Fahrzeuge, und wie weit sind sie
dann von a entfernt, wenn die Strecke **240 km** beträgt?

| | $v$ [km/h] | $t$ [h] | $s$ [km] |
|---|---|---|---|
| Käfer (K) | 50 | $x$ | $50 \cdot x$ |
| Ente (E) | 70 | $x$ | $70 \cdot x$ |

![s-t-Diagramm der Begegnungsaufgabe](../diagramme/begegnung.svg)

> **s-t-Diagramm:** Der Käfer startet bei $s = 0$ und steigt, die Ente startet bei $s = 240$ km und fällt; im
> Schnittpunkt treffen sie einander.

**Bedingung bei der Begegnungsaufgabe:** $s_{ges} = s_K + s_E$

$$\begin{aligned}
240 &= 50x + 70x \\
240 &= 120x \\
x &= 2\ \text{h}
\end{aligned}$$

$$s_K = 50 \cdot 2 = 100\ \text{km} \qquad s_E = 70 \cdot 2 = 140\ \text{km} \qquad s_K + s_E = 240\ \text{km}$$

Die Fahrzeuge treffen einander also um 16:00 Uhr, 100 km von a entfernt. *(Antwortsatz ergänzt.)*

Am Seitenende stehen drei angefangene Achsenkreuze (v-t mit Markierung 5 m/s, a-t, v-t mit 5 m/s bis 3 s) ohne
weiteren Inhalt.

---

[← Kinematik: Bezugssysteme und Schwerpunkt](02-bezugssysteme-und-schwerpunkt.md) · [Inhalt](../README.md) · [Gleichmäßig beschleunigte Bewegung →](04-beschleunigte-bewegung.md)
