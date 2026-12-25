# 6 Kinematik der Rotation

<sub>Heft Seite 36</sub>

## 6.1 Gleichförmige Drehbewegung

> **Mehr dazu:** [E3 Drehbewegung](../erklaerungen/e3-drehbewegung.md) erklärt Radiant, Winkelgeschwindigkeit,
> Bahngeschwindigkeit, Drehzahl und Frequenz (optionales Erklärkapitel).

Bei der geradlinigen gleichförmigen Bewegung legen die Punkte eines Körpers pro Zeiteinheit gleich große Wegstücke
zurück. Das heißt:

$$\frac{s}{t} = v \;\rightarrow\; \text{konstant} \qquad v_1 = v_2 = \text{konst.}$$

![Geradlinige Bewegung und Drehbewegung im Vergleich](../diagramme/drehbewegung.svg)

> **Erste Skizze:** Körper mit zwei Punkten 1 und 2, beide mit gleich langen, parallelen Geschwindigkeitspfeilen
> $v_1$, $v_2$.
>
> **Zweite Skizze:** Scheibe mit Drehachse im Mittelpunkt; zwei Punkte 1 und 2 in verschiedenem Abstand von der Achse
> überstreichen denselben Winkel $\varphi$.

$$v_1 \neq v_2 \qquad \omega = \frac{\varphi}{t} = \text{konst.}$$

Bei der gleichförmigen Drehbewegung legen die Punkte eines Körpers mit unterschiedlichem Abstand von der Drehachse pro
Zeiteinheit verschieden große Wegstücke zurück. Sie überstreichen jedoch in gleichen Zeiten den gleichen Drehwinkel.

## 6.2 Beispiele zur gleichförmigen Drehbewegung

> **Quelle:** Dieser Abschnitt steht nicht im Heft, sondern stammt aus den Unterlagen zum 2. Test. Die Angaben sind in
> eigenen Worten wiedergegeben, die Rechnungen nachgerechnet.

Formeln (erklärt in [E3](../erklaerungen/e3-drehbewegung.md)):

$$\omega = \frac{\varphi}{t} \qquad \omega = \frac{2 \cdot \pi}{T} = 2 \cdot \pi \cdot f \qquad f = \frac{1}{T} = \frac{N}{t} \qquad n = f \cdot 60 \qquad v_{Bahn} = \omega \cdot r$$

$n$ ist die Drehzahl in U/min, $f$ die Frequenz in Hz (Umdrehungen pro Sekunde), $T$ die Zeit für eine Umdrehung.

**Beispiel 6.1 (Uhrzeiger):** Gesucht sind Frequenz, Winkelgeschwindigkeit und Bahngeschwindigkeit der Zeigerspitze
für den Minutenzeiger (10 cm lang) und den Sekundenzeiger (20 cm lang) einer Uhr.

| | Umlaufzeit $T$ | $\omega = \frac{2\pi}{T}$ | $f = \frac{1}{T}$ | $v = \omega \cdot r$ |
|---|---|---|---|---|
| Minutenzeiger | 60 · 60 s = 3600 s | 0,00175 rad/s | 0,000278 Hz | 0,00175 · 100 mm = 0,175 mm/s |
| Sekundenzeiger | 60 s | 0,105 rad/s | 0,0167 Hz | 0,105 · 200 mm = 21 mm/s |

**Beispiel 6.2 (Autorad):** Ein Auto fährt 50 km/h, die Reifen haben 35 cm Radius. Gesucht: Winkelgeschwindigkeit,
Frequenz und Drehzahl des Rads.

Das Rad rollt, ohne durchzudrehen: Die Bahngeschwindigkeit am Reifenrand ist die Fahrgeschwindigkeit.

$$v = \omega \cdot r \;\Rightarrow\; \omega = \frac{v}{r} = \frac{\frac{50}{3{,}6}}{0{,}35} \approx 39{,}68\ \text{rad/s}$$

$$\omega = 2\pi \cdot f \;\Rightarrow\; f = \frac{\omega}{2\pi} = \frac{39{,}68}{2\pi} \approx 6{,}316\ \text{Hz} \qquad n = f \cdot 60 \approx 378{,}9\ \text{U/min}$$

**Beispiel 6.3:** Welche Geschwindigkeit hat ein Auto, wenn sich die Räder (Durchmesser 700 mm) mit 600 U/min drehen?

$$f = \frac{n}{60} = \frac{600}{60} = 10\ \text{Hz} \qquad \omega = 2\pi \cdot f = 2\pi \cdot 10 \approx 62{,}83\ \text{rad/s}$$

$$v = \omega \cdot r = 62{,}83 \cdot 0{,}35 \approx 21{,}99\ \text{m/s} = 79{,}17\ \text{km/h}$$

## 6.3 Gleichmäßig beschleunigte Drehbewegung

> **Quelle:** Dieser Abschnitt steht nicht im Heft, sondern stammt aus den Unterlagen zum 2. Test. Die Angaben sind in
> eigenen Worten wiedergegeben, die Rechnungen nachgerechnet.

Ändert sich die Winkelgeschwindigkeit gleichmäßig, gibt es eine Winkelbeschleunigung $\alpha$ (in rad/s²). Die Formeln
sind dieselben wie bei der geradlinigen beschleunigten Bewegung, nur mit den Größen der Drehbewegung:

| Geradlinig (Kapitel 4) | Drehbewegung |
|---|---|
| $v_2 = v_1 + a \cdot t$ | $\omega_2 = \omega_1 + \alpha \cdot t$ |
| $s = v_1 \cdot t + \frac{1}{2} \cdot (v_2 - v_1) \cdot t$ | $\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot (\omega_2 - \omega_1) \cdot t$ |
| $s = v_1 \cdot t + \frac{1}{2} \cdot a \cdot t^2$ | $\varphi = \omega_1 \cdot t + \frac{1}{2} \cdot \alpha \cdot t^2$ |
| $s = \dfrac{v_2^2 - v_1^2}{2 \cdot a}$ | $\varphi = \dfrac{\omega_2^2 - \omega_1^2}{2 \cdot \alpha}$ |

Zusammenhang zwischen geradliniger Bewegung und Drehbewegung ($r$ … Radius):

$$s_{Bahn} = \varphi \cdot r \qquad v_{Bahn} = \omega \cdot r \qquad a_{Bahn} = \alpha \cdot r$$

Anzahl der Umdrehungen aus dem Drehwinkel (eine Umdrehung sind $2\pi$ rad):

$$N = \frac{\varphi}{2 \cdot \pi}$$

**Beispiel 6.4 (Sportwagen):** Ein Sportwagen beschleunigt in 4,2 s von 0 auf 100 km/h. Die Räder (Durchmesser 55 cm)
drehen nicht durch. Gesucht: a) die Winkelbeschleunigung eines Rads, b) die Zahl der Umdrehungen bis 100 km/h,
c) die Zahl der Umdrehungen, wenn er gleich stark bis 280 km/h weiterbeschleunigt.

a) Zuerst die Beschleunigung des Autos, dann über den Radius $r = \frac{0{,}55}{2} = 0{,}275\ \text{m}$ die des Rads:

$$a = \frac{v}{t} = \frac{\frac{100}{3{,}6}}{4{,}2} \approx 6{,}614\ \text{m/s}^2 \qquad \alpha = \frac{a}{r} = \frac{6{,}614}{0{,}275} \approx 24{,}05\ \text{rad/s}^2$$

b) Winkelgeschwindigkeit bei 100 km/h, dann der Drehwinkel (mit $\omega_1 = 0$):

$$\omega_2 = \frac{v}{r} = \frac{\frac{100}{3{,}6}}{0{,}275} \approx 101{,}01\ \text{rad/s}$$

$$\varphi = \frac{1}{2} \cdot \omega_2 \cdot t = \frac{101{,}01 \cdot 4{,}2}{2} \approx 212{,}12\ \text{rad} \qquad N = \frac{\varphi}{2\pi} \approx 33{,}76\ \text{Umdrehungen}$$

c) Bei 280 km/h:

$$\omega_2 = \frac{\frac{280}{3{,}6}}{0{,}275} \approx 282{,}83\ \text{rad/s} \qquad \varphi = \frac{\omega_2^2 - \omega_1^2}{2 \cdot \alpha} = \frac{282{,}83^2 - 0^2}{2 \cdot 24{,}05} \approx 1663\ \text{rad}$$

$$N = \frac{\varphi}{2\pi} \approx 264{,}7\ \text{Umdrehungen}$$

**Beispiel 6.5 (Turbine):** Eine Turbine wird in 30 s aus dem Stillstand auf 3600 U/min beschleunigt, läuft 10 s mit
konstanter Drehzahl und wird dann in 20 s bis zum Stillstand abgebremst. Gesucht: a) Winkelgeschwindigkeit und die
beiden Winkelbeschleunigungen, b) die Zahl der Umdrehungen insgesamt.

a)

$$f = \frac{n}{60} = \frac{3600}{60} = 60\ \text{Hz} \qquad \omega = 2\pi \cdot f = 120\pi\ \text{rad/s} \approx 377\ \text{rad/s}$$

$$\alpha_1 = \frac{\omega_2 - \omega_1}{t} = \frac{120\pi - 0}{30} = 4\pi\ \text{rad/s}^2 \qquad \alpha_3 = \frac{0 - 120\pi}{20} = -6\pi\ \text{rad/s}^2$$

b) Für jeden Abschnitt den Drehwinkel ausrechnen und durch $2\pi$ dividieren:

| Abschnitt | Drehwinkel | Umdrehungen $N = \frac{\varphi}{2\pi}$ |
|---|---|---|
| 1 Hochlaufen | $\varphi_1 = \dfrac{(120\pi)^2 - 0^2}{2 \cdot 4\pi} = 1800\pi$ rad | 900 |
| 2 konstant | $\varphi_2 = \omega \cdot t = 120\pi \cdot 10 = 1200\pi$ rad | 600 |
| 3 Abbremsen | $\varphi_3 = \dfrac{0^2 - (120\pi)^2}{2 \cdot (-6\pi)} = 1200\pi$ rad | 600 |

$$N_{ges} = 900 + 600 + 600 = 2100\ \text{Umdrehungen}$$

**Beispiel 6.6 (Motor):** Ein Motor wird mit $\alpha = 2\ \text{rad/s}^2$ aus dem Stillstand beschleunigt. Wann erreicht
er 6000 U/min?

$$f = \frac{6000}{60} = 100\ \text{Hz} \qquad \omega_2 = 2\pi \cdot 100 = 200\pi\ \text{rad/s}$$

$$\alpha = \frac{\omega_2 - \omega_1}{t} \;\Rightarrow\; t = \frac{\omega_2}{\alpha} = \frac{200\pi}{2} = 100\pi\ \text{s} \approx 314{,}16\ \text{s}$$

---

[← Freier Fall, Würfe und Überlagerung](05-fall-wurf-ueberlagerung.md) · [Inhalt](../README.md)
