# 1 Physikalische Größen und Messen

<sub>Heft Seite 1</sub>

Jede Messung ist ein **Vergleich** mit einer **Maßeinheit**. Die Maßzahl bei einer physikalisch gemessenen Größe gibt
an, wie **oft** die Maßeinheit in ihr enthalten ist.

$$G = \lbrace G \rbrace \cdot [G]$$

- $G$ … physikalische Größe
- $\lbrace G \rbrace$ … Maßzahl
- $[G]$ … Maßeinheit

## 1.1 SI-System und Basisgrößen

Um weltweit vergleichbare Messungen durchführen zu können, hat man sich auf das internationale Einheitensystem
(**SI-System**) geeinigt. Es zeigte sich, dass alle messbaren Größen durch nur **7 Grund-** bzw. **Basisgrößen**
ausgedrückt werden können.

| Größe | Größensymbol | Einheit | Einheitensymbol |
|---|---|---|---|
| Länge | $l$ | Meter | m |
| Zeit | $t$ | Sekunde | s |
| Masse | $m$ | Kilogramm | kg |
| Temperatur | $T$ | Kelvin | K |
| Stromstärke | $I$ | Ampere | A |
| Lichtstärke | $I_v$ | Candela | cd |
| Stoffmenge | $n$ | Mol | mol |

> **Bemerkung:** Eine **Basisgröße** benötigt eine genaue **Realisierungsvorschrift**, um festgelegt werden zu können.

<sub>Heft Seite 2</sub>

Realisierungsvorschrift, z. B.: 1 Meter ist die Strecke, die Licht in einer Zeit von (gerundet)
$\approx 3{,}3 \cdot 10^{-9}\ \text{s}$ zurücklegt. (Alte Definition: Urmeter.)

$$1\ \text{s} = \frac{1\ \text{d}}{24 \cdot 60 \cdot 60} = \frac{1\ \text{d}}{86\,400}$$

## 1.2 Abgeleitete Größen

Die aus den Basiseinheiten abgeleiteten Größen (**abgeleitete Größen**) werden mit Hilfe ihrer **Definitionsgleichung**
aus den Basisgrößen erhalten.

Beispiel: $v = \dfrac{s}{t}$, $\quad [v] = \dfrac{\text{m}}{\text{s}}$

## 1.3 Skalare und vektorielle Größen

Eine **skalare Größe** (Skalar) ist durch Angabe einer Einheit und einer Maßzahl vollständig bestimmt. Sie ist eine
nicht gerichtete Größe.

Eine **vektorielle Größe** (gerichtete Größe) wird durch die Angabe ihres Betrags, ihrer Richtung und Einheit
vollständig beschrieben, z. B. $\vec v$, $\vec p$ (Impuls). Vektorielle Größen werden mit einem Pfeil markiert.

> **Mehr dazu:** [E1 Vektoren und Skalare](../erklaerungen/e1-vektoren-und-skalare.md) (optionales Erklärkapitel)

## 1.4 Messfehler

Bei jeder Messung sind Messfehler unvermeidbar; auch digitale Messgeräte verhindern keine Fehler.

<sub>Heft Seite 3</sub>

**Statistischer Fehler / zufälliger Fehler**

- Ungenauigkeiten beim Ablesen
- Schwankung einer physikalischen Größe bei der Messung, die Einfluss auf das Messergebnis nehmen
- Abweichungen in beide Richtungen
- Solche durch Zufälligkeiten hervorgerufene Fehler heißen statistische Fehler und sind mathematisch erfassbar.

**Systematische Fehler**

- Systematische Fehler sind schwer erkennbar, und ihre Auswirkungen sind daher oft nicht bekannt.
- Sie sind mathematisch schwer bzw. nicht erfassbar.
- Beispiel: falsch geeichte Messgeräte

**Absoluter bzw. relativer Fehler**

$$\Delta x = x - x_0$$

- $x_0$ … Sollwert
- $x$ … Messwert

Der absolute Fehler ist die Differenz zwischen Ist- und Sollwert einer Messung. Sehr oft ist nur der Betrag von
Interesse:

$$\boxed{\Delta x = |x - x_0|} \qquad \Delta x\ \text{… absoluter Fehler}$$

- relativer Fehler: $\dfrac{\Delta x}{x_0}$
- prozentueller Fehler: $\dfrac{\Delta x}{x_0} \cdot 100$

**Beispiel 1.1:** $x_0 = 5\ \text{m}^2$, $x = 4\ \text{m}^2$

$$\Delta x = |x - x_0| = |4 - 5| = |-1| = 1\ \text{m}^2$$

$$\frac{\Delta x}{x_0} = \frac{1\ \text{m}^2}{5\ \text{m}^2} = \frac{1}{5} = \frac{2}{10} = 0{,}2$$

<sub>Heft Seite 4</sub>

$$\frac{\Delta x}{x_0} \cdot 100 = 20\ \%$$

## 1.5 Messen großer und kleiner Größen

$$3\,000\,000\,000\ \text{m} = 3 \cdot 10^{9}\ \text{m} = 3\ \text{Gm}$$

$$0{,}000\,003\ \text{m} = 3 \cdot 10^{-6}\ \text{m} = 3\ \text{µm}$$

Beim Messen treten oft sehr **kleine** (Nanotechnologie) oder auch sehr **große** (Informationstechnologie)
**Maßzahlen** auf. Es hat sich bewährt, in diesem Fall auf Grund der Übersichtlichkeit Bruchteile oder **Vielfache**
einer Maßeinheit zu verwenden. Man benützt dazu im Allgemeinen **Zehnerpotenzen** (normierte Gleitkommadarstellung) mit
positiven bzw. negativen Vorzeichen und setzt vor die Einheit Vorsätze (Abkürzungen der Zehnerpotenzen).

Beispiele:

$$30\,000\ \text{N} = 3 \cdot 10^{4}\ \text{N} = 30 \cdot 10^{3}\ \text{N} = 30\ \text{kN}$$

$$0{,}000\,04\ \text{A} = 4 \cdot 10^{-5}\ \text{A} = 4 \cdot 10^{1} \cdot 10^{-1} \cdot 10^{-5}\ \text{A} = 40 \cdot 10^{-6}\ \text{A} = 40\ \text{µA}$$

**Umrechnung km/h ↔ m/s**

$$1\ \frac{\text{km}}{\text{h}} = \frac{10^{3}\ \text{m}}{3600\ \text{s}} = \frac{10^{3}\ \text{m}}{3{,}6 \cdot 10^{3}\ \text{s}} = \frac{1}{3{,}6}\ \frac{\text{m}}{\text{s}}$$

$$x\ \frac{\text{km}}{\text{h}} = \frac{x}{3{,}6}\ \frac{\text{m}}{\text{s}} \qquad\qquad x\ \frac{\text{m}}{\text{s}} = x \cdot 3{,}6\ \frac{\text{km}}{\text{h}}$$

> **Merkregel:** $v\thinspace [\text{km/h}] \xrightarrow{\ :3{,}6\ } v\thinspace [\text{m/s}]$ und $v\thinspace [\text{m/s}] \xrightarrow{\ \cdot 3{,}6\ } v\thinspace [\text{km/h}]$

<sub>Heft Seite 5</sub>

$$36\ \text{km/h} \xrightarrow{\ :3{,}6\ } 10\ \text{m/s} \qquad\qquad 15\ \text{m/s} \xrightarrow{\ \cdot 3{,}6\ } 54\ \text{km/h}$$

## 1.6 Abgeleitete Größen – Beispiele

**Definition der mittleren Geschwindigkeit**

$$\text{mittlere Geschwindigkeit} = \frac{\text{zurückgelegter Weg}}{\text{benötigte Zeit}}$$

$$\bar v = \frac{\Delta s}{\Delta t} = \frac{s_2 - s_1}{t_2 - t_1}$$

- $\Delta s$ … Wegstrecke
- $\Delta t$ … Zeitdauer
- $\Delta$ (Delta) steht mathematisch für eine Differenz

Kommentar: Mit $s_1 = 0$ und $t_1 = 0$ (also $t_2 = t$, $s_2 = s$):

$$\bar v = \frac{s_2 - 0}{t_2 - 0} = \frac{s_2}{t_2} = \frac{s}{t} \qquad\Rightarrow\qquad \bar v \mathrel{\widehat{=}} \frac{s}{t}$$

$$[\bar v] = \frac{[\Delta s]}{[\Delta t]} = \frac{\text{m}}{\text{s}}$$

**Definition der mittleren Beschleunigung**

$$\text{mittlere Beschleunigung} = \frac{\text{Geschwindigkeitsveränderung}}{\text{benötigte Zeit}}$$

$$\bar a = \frac{\Delta v}{\Delta t} = \frac{v_2 - v_1}{t_2 - t_1} \qquad\qquad \bar a \mathrel{\widehat{=}} \frac{\Delta v}{t}$$

- $\Delta v$ … Geschwindigkeitsänderung
- $\Delta t$ … Zeitdauer

$$[\bar a] = \frac{[\Delta v]}{[\Delta t]} = \frac{\text{m/s}}{\text{s}} = \frac{\text{m}}{\text{s}^2}$$

Nebenrechnung: $\dfrac{\frac{\text{m}}{\text{s}}}{\frac{\text{s}}{1}} = \dfrac{\text{m}}{\text{s}} \cdot \dfrac{1}{\text{s}} = \dfrac{\text{m}}{\text{s}^2}$

> **Kommentar:** Die momentane Geschwindigkeit / Beschleunigung kann nach obigen Formeln nicht bestimmt werden.

<sub>Heft Seite 6</sub>

## 1.7 Beispiele für weitere abgeleitete Größen

**Kraft $F$**

$$F = m \cdot a \qquad [F] = [m \cdot a] = [m] \cdot [a] = \text{kg} \cdot \frac{\text{m}}{\text{s}^2} = \text{Newton (N)}$$

Für Größen, die häufig verwendet werden, hat man eigene Einheitennamen festgelegt.

**Impuls $p$**

$$p = m \cdot v \qquad [p] = [m \cdot v] = [m] \cdot [v] = \text{kg} \cdot \frac{\text{m}}{\text{s}} = \text{kg} \cdot \frac{\text{m}}{\text{s}^2} \cdot \text{s} = \text{N}\,\text{s}$$

**Arbeit $W$**

$$W = F \cdot s \qquad [W] = [F] \cdot [s] = \text{N}\,\text{m} = \text{Joule (J)}$$

**Kinetische Energie $E_{kin}$**

$$E_{kin} = \frac{m \cdot v^2}{2} \qquad [E_{kin}] = \frac{[m] \cdot [v^2]}{[2]} = \frac{\text{kg} \cdot (\text{m/s})^2}{1} = \frac{\text{kg} \cdot \text{m}}{\text{s}^2} \cdot \text{m} = \text{N}\,\text{m} = \text{Joule (J)}$$

> **Bemerkung:** Energie und Arbeit besitzen dieselbe Einheit.

**Druck $p$**

$$p = \frac{F}{A} \qquad [p] = \frac{[F]}{[A]} = \frac{\text{N}}{\text{m}^2} = \text{Pascal (Pa)} \qquad\qquad 10^{5}\ \text{Pa} = 1\ \text{bar}$$

**Beispiel 1.2:** Ein Elefant wiegt 2000 kg, ein Fuß hat ca. eine Standfläche von 20 × 20 Zentimeter. Eine Frau wiegt 50 kg.
Ein Stöckelschuh hat eine Standfläche von (vorne 4 × 4 Zentimeter, hinten 1 cm²)

<sub>Heft Seite 7</sub>

$= 17\ \text{cm}^2$.

$$p = \frac{F}{A} \mathrel{\widehat{=}} \frac{F_g}{A} \qquad F_g = m \cdot g \qquad g \approx 10\ \text{m/s}^2$$

$F_g$ … Gewichtskraft

① Elefant ($20 \cdot 20 = 400\ \text{cm}^2 = 400 \cdot 10^{-4}\ \text{m}^2$ je Fuß, 4 Füße):

$$p = \frac{m \cdot g}{A} = \frac{2000 \cdot 10}{400 \cdot 10^{-4} \cdot 4} = 125\,000\ \text{Pa} = 1{,}25\ \text{bar}$$

② Frau:

$$p = \frac{m \cdot g}{A} = \frac{50 \cdot 10}{17 \cdot 10^{-4} \cdot 2} = 147\,058{,}8235\ \text{Pa} \approx 1{,}47\ \text{bar}$$

**Dichte $\rho$**

$$\rho = \frac{m}{V} \qquad [\rho] = \frac{[m]}{[V]} = \frac{\text{kg}}{\text{m}^3}$$

Um den Zusammenhang zwischen der Masse und dem Raum, den ein Körper einnimmt, zu erhalten, wird die Größe der Dichte
definiert.

**Beispiel 1.3 (Schnee auf einem Dach):**

![Dachfläche 12,8 m mal 7,2 m](../diagramme/dach.svg)

> **Skizze:** Dachfläche mit den Maßen 12,8 m × 7,2 m.

- $h_s$ … Schneehöhe, $h_s = 25\ \text{cm} = 0{,}25\ \text{m}$
- $\rho = 0{,}2\ \dfrac{\text{kg}}{\text{dm}^3} = 200\ \dfrac{\text{kg}}{\text{m}^3}$
- $m_s$ … Schneemasse, $m_s = ?$

$$\rho = \frac{m}{V} \qquad V = \frac{m}{\rho} \qquad m = \rho \cdot V \quad \text{mit } V = l \cdot b \cdot h \cdot 2$$

$$m = \rho \cdot l \cdot b \cdot h \cdot 2 = 200 \cdot 12{,}8 \cdot 7{,}2 \cdot 0{,}25 \cdot 2 \;\nearrow$$

> **Lücke:** Die Rechnung wird im Heft auf einer Seite fortgesetzt, die nicht fotografiert ist (siehe
> [Anmerkungen](../anmerkungen.md)).

<sub>Heft Seite 8</sub>

**Beispiel 1.4 (Pyknometer):**

| | |
|---|---|
| $m_{leer}$ | 17,3 g |
| $m_{Wasser}$ (gefüllt) | 42,6 g |
| $m_{pet}$ (gefüllt) | 37,8 g |
| $\rho_{pet}$ | ? |

$$m_{Wasser\ alleine} = 42{,}6\ \text{g} - 17{,}3\ \text{g} = 25{,}3\ \text{g}$$

$$m_{pet\ alleine} = 37{,}8\ \text{g} - 17{,}3\ \text{g} = 20{,}5\ \text{g}$$

$$\rho_{Wasser} = \frac{1\ \text{kg}}{\text{dm}^3} = \frac{1000\ \text{kg}}{\text{m}^3}$$

① Berechnung von $V$:

$$\rho_w = \frac{m_w}{V} \;\Rightarrow\; V = \frac{m_w}{\rho_w} = \frac{25{,}3 \cdot 10^{-3}\ \text{kg}}{1000\ \frac{\text{kg}}{\text{m}^3}} = 2{,}53 \cdot 10^{-5}\ \text{m}^3 = 0{,}000\,025\,3\ \text{m}^3 \mathrel{\widehat{=}} 25{,}3\ \text{cm}^3$$

② Dichte:

$$\rho = \frac{m}{V} = \frac{20{,}5 \cdot 10^{-3}\ \text{kg}}{2{,}53 \cdot 10^{-5}\ \text{m}^3} = 810{,}28\ \frac{\text{kg}}{\text{m}^3}$$

---

[Inhalt](../README.md) · [Kinematik: Bezugssysteme und Schwerpunkt →](02-bezugssysteme-und-schwerpunkt.md)
