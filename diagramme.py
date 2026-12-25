"""Erzeugt alle Diagramme in diagramme/ als SVG (ohne Zusatzpakete).

Aufruf:  python diagramme.py
Ein neues Diagramm: in alle() mit P(...) anlegen und mit save("name", ...) speichern. Zu jedem breiten oder
mehrteiligen Diagramm entsteht automatisch eine Handy-Fassung name-hoch.svg.
"""
import math
import re
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "diagramme"
OUT.mkdir(exist_ok=True)

BLAU, ORANGE, GRUEN, GRAU, TINTE = "#1f5fbf", "#d9730d", "#2a8f4a", "#777777", "#222222"
FONT = 'font-family="Segoe UI, system-ui, sans-serif"'


def fmt(v):
    s = f"{v:g}".replace(".", ",")
    return s.replace("-", "−")


class P:
    """Ein Achsenkreuz mit Datenkoordinaten. ticks: Zahlen oder (Wert, Beschriftung)."""

    def __init__(self, xr, yr, xl="", yl="", xt=(), yt=(), w=340, h=250, title=None, flip=False, axes=True, grid=True):
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr
        self.w, self.h, self.flip = w, h, flip
        # Handy-Fassung: breite Teilbilder werden stark verkleinert, daher dort größere Schrift
        self.fs = fs = min(1.25, max(1.0, w / 350)) if MOBIL else 1.0
        rand = 1 + (fs - 1) * 0.7
        self.L, self.R, self.T, self.B = round(54 * rand), round(46 * rand), round((40 if title else 24) * rand), round(40 * rand)
        if flip:
            self.T, self.B = self.T + 22, 22
        self.pw, self.ph = w - self.L - self.R, h - self.T - self.B
        self.el = []
        if title:
            self.el.append(f'<text x="{w / 2}" y="{round(18 * rand)}" text-anchor="middle" font-size="{14 * fs:.1f}" font-weight="600" fill="{TINTE}">{title}</text>')
        if axes:
            self._axes(xl, yl, xt, yt, grid)

    def X(self, x):
        return round(self.L + (x - self.x0) / (self.x1 - self.x0) * self.pw, 1)

    def Y(self, y):
        f = (y - self.y0) / (self.y1 - self.y0)
        return round(self.T + (f if self.flip else 1 - f) * self.ph, 1)

    def _axes(self, xl, yl, xt, yt, grid):
        ax_y = 0 if self.y0 <= 0 <= self.y1 else self.y0
        ax_x = 0 if self.x0 <= 0 <= self.x1 else self.x0
        ya, xa = self.Y(ax_y), self.X(ax_x)
        tk = lambda t: t if isinstance(t, tuple) else (t, fmt(t))
        below = not self.flip
        for v, lab in map(tk, xt):
            x = self.X(v)
            if grid and v != ax_x:
                self.el.append(f'<line x1="{x}" y1="{self.T}" x2="{x}" y2="{self.T + self.ph}" stroke="#e4e4e4"/>')
            self.el.append(f'<line x1="{x}" y1="{ya - 4}" x2="{x}" y2="{ya + 4}" stroke="{TINTE}"/>')
            if v != ax_x or ax_y == self.y0 or self.flip:
                self.el.append(f'<text x="{x}" y="{ya + 18 * self.fs if below else ya - 9 * self.fs}" text-anchor="middle" font-size="{12 * self.fs:.1f}" fill="{TINTE}">{lab}</text>')
        for v, lab in map(tk, yt):
            y = self.Y(v)
            if grid and v != ax_y:
                self.el.append(f'<line x1="{self.L}" y1="{y}" x2="{self.L + self.pw}" y2="{y}" stroke="#e4e4e4"/>')
            self.el.append(f'<line x1="{xa - 4}" y1="{y}" x2="{xa + 4}" y2="{y}" stroke="{TINTE}"/>')
            if v != ax_y or ax_x == self.x0:
                self.el.append(f'<text x="{xa - 8}" y="{y + 4}" text-anchor="end" font-size="{12 * self.fs:.1f}" fill="{TINTE}">{lab}</text>')
        # Achsen mit Pfeilspitzen
        xe = self.L + self.pw + 14
        self.el.append(f'<line x1="{self.L}" y1="{ya}" x2="{xe}" y2="{ya}" stroke="{TINTE}" stroke-width="1.4"/>')
        self.el.append(f'<path d="M{xe + 7},{ya} l-9,-4 v8 z" fill="{TINTE}"/>')
        self.el.append(f'<text x="{xe + 8}" y="{ya + 34 * self.fs if below else ya - 26 * self.fs}" text-anchor="end" font-size="{12 * self.fs:.1f}" font-style="italic" fill="{TINTE}">{xl}</text>')
        if self.flip:
            ye = self.T + self.ph + 12
            self.el.append(f'<line x1="{xa}" y1="{self.T}" x2="{xa}" y2="{ye}" stroke="{TINTE}" stroke-width="1.4"/>')
            self.el.append(f'<path d="M{xa},{ye + 7} l-4,-9 h8 z" fill="{TINTE}"/>')
            self.el.append(f'<text x="{xa + 10}" y="{ye + 6}" font-size="{12 * self.fs:.1f}" font-style="italic" fill="{TINTE}">{yl}</text>')
        else:
            ye = self.T - 10
            self.el.append(f'<line x1="{xa}" y1="{self.T + self.ph}" x2="{xa}" y2="{ye}" stroke="{TINTE}" stroke-width="1.4"/>')
            self.el.append(f'<path d="M{xa},{ye - 7} l-4,9 h8 z" fill="{TINTE}"/>')
            self.el.append(f'<text x="{xa + 9}" y="{ye}" font-size="{12 * self.fs:.1f}" font-style="italic" fill="{TINTE}">{yl}</text>')

    def _pts(self, pts):
        return " ".join(f"{self.X(x)},{self.Y(y)}" for x, y in pts)

    def line(self, pts, color=BLAU, width=2.4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(f'<polyline points="{self._pts(pts)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{d}/>')
        return self

    def curve(self, f, a, b, color=BLAU, n=60, **kw):
        return self.line([(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], color, **kw)

    def fill(self, pts, color=BLAU, op=0.16, stroke=None):
        s = f' stroke="{stroke}" stroke-width="1.6"' if stroke else ""
        self.el.append(f'<polygon points="{self._pts(pts)}" fill="{color}" fill-opacity="{op}"{s}/>')
        return self

    def dot(self, x, y, color=BLAU, r=4):
        self.el.append(f'<circle cx="{self.X(x)}" cy="{self.Y(y)}" r="{r}" fill="{color}" stroke="white" stroke-width="1.2"/>')
        return self

    def text(self, x, y, s, color=TINTE, anchor="start", dx=0, dy=0, size=12.5, bold=False):
        b = ' font-weight="600"' if bold else ""
        s = re.sub(r"_(\w)", r'<tspan dy="3" font-size="70%">\1</tspan><tspan dy="-3">&#8203;</tspan>', s)
        k = self.fs
        self.el.append(f'<text x="{self.X(x) + dx * k:.1f}" y="{self.Y(y) + dy * k:.1f}" text-anchor="{anchor}" font-size="{size * k:.1f}" fill="{color}"{b} stroke="white" stroke-width="3" paint-order="stroke">{s}</text>')
        return self

    def arrow(self, p, q, color=BLAU, width=2.4):
        x1, y1, x2, y2 = self.X(p[0]), self.Y(p[1]), self.X(q[0]), self.Y(q[1])
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - 9 * math.cos(a), y2 - 9 * math.sin(a)
        self.el.append(f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"/>')
        pts = [(x2, y2)] + [(x2 - 11 * math.cos(a + s), y2 - 11 * math.sin(a + s)) for s in (0.4, -0.4)]
        self.el.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{color}"/>')
        return self


def save(name, *panels):
    """Schreibt name.svg (Teilbilder nebeneinander) bzw. in der Handy-Fassung name-hoch.svg (untereinander, größere Schrift)."""
    if MOBIL:
        if len(panels) == 1 and panels[0].fs == 1.0:
            return  # schmal genug, die normale Fassung passt auch am Handy
        w, h = max(p.w for p in panels), sum(p.h for p in panels)
    else:
        w, h = sum(p.w for p in panels), max(p.h for p in panels)
    out, pos = [], 0
    for p in panels:
        if MOBIL:
            out.append(f'<g transform="translate({(w - p.w) / 2:.0f},{pos})">' + "".join(p.el) + "</g>")
            pos += p.h
        else:
            out.append(f'<g transform="translate({pos},0)">' + "".join(p.el) + "</g>")
            pos += p.w
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>'
           f'<rect width="{w}" height="{h}" fill="white"/>' + "".join(out) + "</svg>\n")
    (OUT / f"{name}{'-hoch' if MOBIL else ''}.svg").write_text(svg, encoding="utf-8", newline="\n")


MOBIL = False


def alle():
    """Alle Diagramme. Läuft zweimal: normal und als Handy-Fassung."""
    T3 = [0, 1, 2, 3]

    # ---------- Kapitel 1 ----------
    p = P((0, 16), (0, 10), w=360, h=230, axes=False)
    p.fill([(1.6, 1.4), (14.4, 1.4), (14.4, 8.6), (1.6, 8.6)], BLAU, 0.12, BLAU)
    p.text(8, 0.3, "l = 12,8 m", anchor="middle").text(1.3, 5, "b = 7,2 m", anchor="end", dx=52, dy=-70)
    p.text(8, 5.4, "eine Dachfläche", anchor="middle", bold=True)
    p.text(8, 4.2, "Schneehöhe h = 0,25 m · 2 Dachflächen", anchor="middle", size=11.5)
    save("dach", p)

    # ---------- Kapitel 2 ----------
    p = P((-70, 175), (0, 4), w=480, h=200, axes=False)
    p.line([(0, 0.3), (0, 3.8)], GRAU, 1.2, "4 3")
    p.arrow((0, 3), (70, 3), BLAU).text(72, 3, "LKW  +70 km/h", BLAU, dx=4, dy=4)
    p.arrow((0, 2), (100, 2), GRUEN).text(102, 2, "PKW  +100 km/h", GRUEN, dx=4, dy=4)
    p.arrow((0, 1), (-50, 1), ORANGE).text(-50, 1, "Motorrad  −50 km/h", ORANGE, dy=-8)
    p.text(0, 0.05, "positive Richtung →", GRAU, dx=6, size=11.5)
    save("relativgeschwindigkeit", p)

    p = P((-4, 7), (-5, 7), "x in dm", "y in dm", range(-4, 7, 2), range(-4, 7, 2), w=330, h=350)
    p.line([(-2, -3), (5, 6)], GRAU, 1.4)
    p.dot(5, 6).text(5, 6, "m₁ (5 | 6)", BLAU, "end", dx=-8, dy=4).dot(-2, -3).text(-2, -3, "m₂ (−2 | −3)", BLAU, dx=9, dy=5)
    p.dot(1.5, 1.5, ORANGE, 5).text(1.5, 1.5, "Mm (1,5 | 1,5)", ORANGE, dx=9, dy=5, bold=True)
    save("massenmittelpunkt-1", p)

    A, B, C = (6, 4), (3, -4), (-4, 3)
    p = P((-6, 8), (-6, 6), "x in m", "y in m", range(-6, 9, 2), range(-4, 6, 2), w=400, h=350)
    p.fill([A, B, C], BLAU, 0.08, BLAU)
    for a, b, c in ((A, B, C), (B, C, A), (C, A, B)):
        p.line([a, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)], GRAU, 1.2, "4 3")
    p.dot(*A).text(*A, "m₁ (6 | 4)", BLAU, dx=8, dy=-6).dot(*B).text(*B, "m₂ (3 | −4)", BLAU, dx=9, dy=12)
    p.dot(*C).text(*C, "m₃ (−4 | 3)", BLAU, dx=-4, dy=-10)
    p.dot(5 / 3, 1, ORANGE, 5).text(5 / 3, 1, "Mm (1,67 | 1)", ORANGE, dx=10, dy=-8, bold=True)
    save("massenmittelpunkt-2", p)

    p = P((0, 120), (0, 100), "x in mm", "y in mm", range(0, 121, 20), range(0, 101, 20), w=460, h=364)
    for (x0, y0, x1, y1), lab, s in (((10, 10, 50, 30), "A₁", (30, 20)), ((50, 10, 70, 90), "A₂", (60, 50)), ((70, 50, 110, 90), "A₃", (90, 70))):
        p.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], BLAU, 0.16, BLAU).dot(*s, BLAU, 3).text(*s, lab, BLAU, "end", dx=-7, dy=-6, bold=True)
    p.dot(66, 52, ORANGE, 5).text(66, 52, "S (66 | 52)", ORANGE, dx=10, dy=5, bold=True)
    save("flaechenschwerpunkt-1", p)

    p = P((0, 110), (0, 30), "x in mm", "y in mm", range(0, 101, 20), (0, 10, 20), w=560, h=210)
    p.fill([(0, 0), (100, 0), (100, 20), (0, 20)], BLAU, 0.16, BLAU)
    p.fill([(12.5, 2.5), (27.5, 2.5), (27.5, 17.5), (12.5, 17.5)], "white", 1, BLAU)
    p.text(20, 10, "A₂", BLAU, "middle", dy=4, bold=True).text(80, 10, "A₁", BLAU, "middle", dy=4, bold=True)
    p.dot(53.8, 10, ORANGE, 5).text(53.8, 10, "S (53,8 | 10)", ORANGE, "middle", dy=-10, bold=True)
    save("flaechenschwerpunkt-2", p)

    # ---------- Kapitel 3 ----------
    a = P((0, 3.5), (-2, 2), "t in s", "a in m/s²", T3, (-1, 1), title="a-t-Diagramm").line([(0, 0), (3, 0)], width=4)
    a.text(1.5, 0, "a = 0", BLAU, "middle", dy=-10)
    v = P((0, 3.5), (0, 6), "t in s", "v in m/s", T3, range(0, 6), title="v-t-Diagramm")
    v.fill([(0, 0), (3, 0), (3, 5), (0, 5)]).line([(0, 5), (3, 5)]).text(1.5, 2.5, "Δs = v · Δt = 15 m", BLAU, "middle", bold=True)
    save("radfahrer-a-v", a, v)

    p = P((0, 3.5), (0, 17.5), "t in s", "s in m", T3, (0, 5, 10, 15), w=380, h=300, title="s-t-Diagramm")
    p.line([(1, 5), (2.5, 5), (2.5, 12.5)], ORANGE, 1.6, "5 3").line([(0, 0), (3, 15)])
    for t in (0.5, 1, 1.5, 2, 2.5, 3):
        p.dot(t, 5 * t, BLAU, 3)
    p.text(1.75, 5, "Δt = 1,5 s", ORANGE, "middle", dy=16).text(2.5, 8.75, "Δs = 7,5 m", ORANGE, dx=7, dy=4)
    p.text(0.3, 14.5, "Steigung = v = 5 m/s", BLAU, bold=True)
    save("radfahrer-s", p)

    v = P((0, 3), (0, 100), "t in h", "v in km/h", (0, 0.5, 1, 1.5, 2, 2.5), range(0, 101, 20), title="v-t-Diagramm")
    v.fill([(0, 0), (2, 0), (2, 30), (0, 30)]).fill([(2, 0), (2.5, 0), (2.5, 80), (2, 80)], ORANGE)
    v.line([(0, 30), (2, 30)]).line([(2, 80), (2.5, 80)], ORANGE)
    v.text(1, 15, "s₁ = 60 km", BLAU, "middle", dy=4, bold=True).text(2.25, 86, "s₂ = 40 km", ORANGE, "middle", bold=True)
    s = P((0, 3), (0, 110), "t in h", "s in km", (0, 0.5, 1, 1.5, 2, 2.5), range(0, 101, 20), title="s-t-Diagramm")
    s.line([(0, 0), (2.5, 100)], GRUEN, 1.8, "5 3").line([(0, 0), (2, 60)]).line([(2, 60), (2.5, 100)], ORANGE)
    s.text(0.15, 96, "Durchschnitt: 40 km/h", GRUEN, size=11.5).text(1.2, 22, "30 km/h", BLAU).text(2.3, 66, "80 km/h", ORANGE, dx=8)
    save("lkw-durchschnitt", v, s)

    uhr = [(0, "8:00"), (0.25, "8:15"), (0.5, "8:30"), (0.75, "8:45"), (1, "9:00")]
    p = P((0, 1.05), (0, 16), "Uhrzeit", "s in km", uhr, range(0, 16, 5), w=420, h=300)
    p.line([(0, 0), (1, 15)]).line([(0.5, 0), (0.8, 15)], ORANGE)
    p.line([(5 / 7, 0), (5 / 7, 75 / 7), (0, 75 / 7)], GRAU, 1.2, "4 3").dot(5 / 7, 75 / 7, GRUEN, 5)
    p.text(0.2, 4.6, "Radfahrer 15 km/h", BLAU, dy=-8).text(0.62, 3, "Auto 50 km/h", ORANGE, dx=6)
    p.text(5 / 7, 75 / 7, "eingeholt: 10,71 km, ca. 8:43", GRUEN, "end", dx=-8, dy=-8, bold=True)
    save("verfolgung", p)

    uhr = [(0, "14:00"), (0.5, "14:30"), (1, "15:00"), (1.5, "15:30"), (2, "16:00"), (2.5, "16:30")]
    p = P((0, 2.6), (0, 260), "Uhrzeit", "Entfernung von a in km", uhr, range(0, 241, 60), w=440, h=310)
    p.line([(0, 0), (2.5, 125)]).line([(0, 240), (2.5, 65)], ORANGE)
    p.line([(2, 0), (2, 100), (0, 100)], GRAU, 1.2, "4 3").dot(2, 100, GRUEN, 5)
    p.text(0.5, 25, "Käfer 50 km/h", BLAU, dx=8, dy=14).text(0.12, 150, "Ente 70 km/h", ORANGE)
    p.text(2.55, 248, "Treffpunkt: 16:00 Uhr, 100 km von a", GRUEN, "end", bold=True)
    save("begegnung", p)

    # ---------- Kapitel 4 ----------
    kw = dict(w=250, h=220)
    a = P((0, 1.1), (-0.2, 1), "t", "a", (), [(0.5, "a")], title="a-t-Diagramm", **kw).line([(0, 0.5), (1, 0.5)])
    v = P((0, 1.1), (0, 1), "t", "v", (), [(0.3, "v₁"), (0.85, "v₂")], title="v-t-Diagramm", **kw)
    v.fill([(0, 0), (1, 0), (1, 0.85), (0, 0.3)]).line([(0, 0.3), (1, 0.85)]).text(0.55, 0.22, "Δs", BLAU, "middle", bold=True)
    s = P((0, 1.1), (0, 1), "t", "s", (), (), title="s-t-Diagramm", **kw).curve(lambda t: 0.25 * t + 0.65 * t * t, 0, 1)
    save("beschleunigt-allgemein", a, v, s)

    a = P((0, 1.1), (-1, 0.4), "t", "a", (), [(-0.5, "a")], title="a-t-Diagramm", **kw).line([(0, -0.5), (1, -0.5)])
    v = P((0, 1.1), (0, 1), "t", "v", (), [(0.85, "v₁"), (0.3, "v₂")], title="v-t-Diagramm", **kw)
    v.fill([(0, 0), (1, 0), (1, 0.3), (0, 0.85)]).line([(0, 0.85), (1, 0.3)]).text(0.45, 0.22, "Δs", BLAU, "middle", bold=True)
    s = P((0, 1.1), (0, 1), "t", "s", (), (), title="s-t-Diagramm", **kw).curve(lambda t: 1.5 * t - 0.65 * t * t, 0, 1)
    save("verzoegert-allgemein", a, v, s)

    kw = dict(w=290, h=250)
    a = P((0, 3.5), (0, 4), "t in s", "a in m/s²", T3, range(0, 4), title="a-t-Diagramm", **kw).line([(0, 3), (3, 3)])
    v = P((0, 3.5), (0, 10), "t in s", "v in m/s", T3, range(0, 10, 3), title="v-t-Diagramm", **kw).line([(0, 0), (3, 9)])
    s = P((0, 3.5), (0, 15), "t in s", "s in m", T3, range(0, 16, 5), title="s-t-Diagramm", **kw).curve(lambda t: 1.5 * t * t, 0, 3)
    for t in (0.5, 1, 1.5, 2, 2.5, 3):
        v.dot(t, 3 * t, BLAU, 3)
        s.dot(t, 1.5 * t * t, BLAU, 3)
    v.text(0.3, 8.6, "v = 3 · t", BLAU, bold=True)
    s.text(0.3, 13.5, "s = ½ · 3 · t²", BLAU, bold=True)
    save("auto-beschleunigung", a, v, s)

    a = P((0, 3.5), (-4, 1), "t in s", "a in m/s²", T3, range(-3, 1), title="a-t-Diagramm", **kw).line([(0, -3), (3, -3)])
    v = P((0, 3.5), (0, 10), "t in s", "v in m/s", T3, range(0, 10, 3), title="v-t-Diagramm", **kw)
    v.fill([(0, 0), (3, 0), (0, 9)]).line([(0, 9), (3, 0)]).text(0.9, 2.6, "Δs = 13,5 m", BLAU, "middle", bold=True)
    v.text(1.6, 6.6, "v = 9 − 3 · t", BLAU)
    save("verzoegerung-a-v", a, v)

    p = P((0, 3.5), (0, 16), "t in s", "s in m", T3, range(0, 16, 5), w=420, h=320, title="s-t-Diagramm")
    p.line([(0, 0), (3, 13.5)], ORANGE, 1.8, "5 3").line([(0.2, 2.7), (1.8, 12.3)], GRUEN, 1.8).curve(lambda t: 9 * t - 1.5 * t * t, 0, 3)
    for t in (0.5, 1, 1.5, 2, 2.5, 3):
        p.dot(t, 9 * t - 1.5 * t * t, BLAU, 3)
    p.text(0.12, 13.4, "Tangente bei t = 1 s", GRUEN).text(3.3, 4.6, "Sekante: 4,5 m/s", ORANGE, "end")
    p.text(2.0, 14.9, "s = 9 · t − 1,5 · t²", BLAU, bold=True)
    save("verzoegerung-s", p)

    te = 1 + 75 / 3.6 / 2.5
    p = P((0, 10.5), (0, 90), "t in s", "v in km/h", (0, 1, 3, 5, 7, 9), (0, 25, 50, 75), w=440, h=290)
    p.fill([(0, 0), (1, 0), (1, 75), (0, 75)]).fill([(1, 0), (te, 0), (1, 75)], ORANGE).line([(0, 75), (1, 75)]).line([(1, 75), (te, 0)], ORANGE)
    p.text(0.5, 35, "I", BLAU, "middle", bold=True).text(3.3, 22, "II", ORANGE, "middle", bold=True)
    p.text(1.4, 82, "I: 20,8 m in 1 s", BLAU).text(4.6, 50, "II: 86,81 m in 8,33 s", ORANGE)
    save("bremsvorgang", p)

    p = P((0, 22), (0, 120), "t in s", "v in km/h", (0, 5, 13, 20), (0, 50, 100), w=460, h=300)
    p.fill([(0, 0), (5, 0), (5, 50)]).fill([(5, 0), (13, 0), (13, 100), (5, 50)], ORANGE).fill([(13, 0), (20, 0), (20, 100), (13, 100)], GRUEN)
    p.line([(0, 0), (5, 50)]).line([(5, 50), (13, 100)], ORANGE).line([(13, 100), (20, 100)], GRUEN)
    p.text(3.6, 10, "I", BLAU, "middle", bold=True).text(9, 30, "II", ORANGE, "middle", bold=True).text(16.5, 45, "III", GRUEN, "middle", bold=True)
    save("drei-abschnitte", p)

    # ---------- Kapitel 5 ----------
    v = P((0, 4.5), (-25, 25), "t in s", "v in m/s", range(0, 5), range(-20, 21, 10), w=350, h=280, title="v-t-Diagramm")
    v.line([(0, 20), (4, -20)]).dot(2, 0, ORANGE, 5).text(2, 0, "Umkehrpunkt", ORANGE, dx=8, dy=-10, bold=True)
    h = P((0, 4.5), (0, 23), "t in s", "h in m", range(0, 5), range(0, 21, 5), w=350, h=280, title="h-t-Diagramm").curve(lambda t: 20 * t - 5 * t * t, 0, 4)
    for t in (1, 1.5, 2, 2.5, 3, 3.5):
        h.dot(t, 20 * t - 5 * t * t, BLAU, 3)
    h.dot(2, 20, ORANGE, 5).text(2, 20, "höchster Punkt: 20 m", ORANGE, "middle", dy=-10, bold=True)
    save("lotrechter-wurf", v, h)

    bahn = lambda x: 7 - 6 * ((x - 1) / 8) ** 2
    p = P((0, 13), (-2.2, 8.4), w=500, h=360, axes=False)
    p.line([(0.4, 1), (9, 1)], GRAU, 1.4).line([(1, 1), (1, 7)], GRAU, 1.2, "4 3").curve(bahn, 1, 9, BLAU)
    p.arrow((1, 7), (3.2, 7), GRUEN).text(2.1, 7, "v\u2080", GRUEN, "middle", dy=-9, bold=True)
    p.arrow((9, 1), (11.2, 1), GRUEN).text(11.3, 1, "v\u2093", GRUEN, dy=4, bold=True)
    p.arrow((9, 1), (9, -1.4), ORANGE).text(9, -1.4, "v\u1d67 = g \u00b7 t", ORANGE, "middle", dy=17, bold=True)
    p.arrow((9, 1), (11.2, -1.4), TINTE).text(10.4, -0.4, "v_A", TINTE, dx=8, dy=2, bold=True)
    p.dot(9, 1, BLAU, 4).text(9, 1, "A", BLAU, dx=-4, dy=-10, bold=True)
    p.text(4.6, 1, "s\u2093 = v\u2093 \u00b7 t  (gleichf\u00f6rmig)", GRUEN, "middle", dy=18)
    p.text(1, 4, "s\u1d67 = \u00bd \u00b7 g \u00b7 t\u00b2", ORANGE, dx=8, dy=4)
    save("horizontaler-wurf", p)

    p = P((0, 45), (0, 90), "x in m", "y in m", range(0, 41, 10), range(0, 81, 20), w=380, h=330, flip=True)
    p.curve(lambda x: x * x / 20, 0, 40)
    for t in range(5):
        p.dot(10 * t, 5 * t * t, BLAU, 3.5).text(10 * t, 5 * t * t, f"t = {t} s", BLAU, dx=8, dy=-4, size=11.5)
    save("horizontaler-wurf-bahn", p)

    p = P((0, 11.5), (0, 4), "x", "y", (), (), w=440, h=230, grid=False)
    p.curve(lambda x: x - x * x / 10, 0, 10, BLAU, dash="2 6").arrow((0, 0), (2.2, 2.0), GRUEN).text(2.2, 2.0, "v₀", GRUEN, dx=6, dy=-4, bold=True)
    p.text(0.75, 0.12, "α", TINTE, dy=-2, bold=True).text(5, 2.5, "höchster Punkt", BLAU, "middle", dy=-10, size=11.5)
    p.text(10, 0, "Wurfweite", BLAU, "middle", dy=18, size=11.5)
    save("schiefer-wurf", p)

    p = P((0, 9), (-0.9, 5), w=420, h=280, axes=False)
    p.fill([(0, 0), (9, 0), (9, 3.9), (0, 3.9)], BLAU, 0.08).line([(0, 0), (9, 0)], GRAU, 2).line([(0, 3.9), (9, 3.9)], GRAU, 2)
    p.arrow((3, 0), (3, 3.46), BLAU).text(3, 1.8, "v_B = 8,66 m/s", BLAU, "end", dx=-8, bold=True)
    p.arrow((3, 3.46), (5, 3.46), GRUEN).text(4, 3.46, "v_F = 5 m/s", GRUEN, "middle", dy=-28, bold=True)
    p.arrow((3, 0), (5, 3.46), ORANGE).text(4.2, 1.6, "v_R = 10 m/s", ORANGE, dx=10, bold=True)
    p.text(7.6, 0.5, "Fluss →", GRAU).text(4.5, -0.6, "Ufer", GRAU, "middle")
    save("boot-quer", p)

    # ---------- Translation und Rotation (Kapitel 3 und 6) ----------
    def kreis(p, cx, cy, r, color=TINTE, width=1.6, a0=0, a1=360, dash=None):
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 72)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / 72))) for i in range(73)]
        return p.line(pts, color, width, dash)


    t = P((0, 10), (0, 8), w=330, h=264, axes=False, title="Translation")
    t.fill([(2, 2.4), (7, 2.4), (7, 4.4), (2, 4.4)], BLAU, 0.14, BLAU)
    for x, n in ((3, "v_1"), (6, "v_2")):
        t.dot(x, 3.4, TINTE, 3.5).arrow((x, 3.4), (x, 6.6), GRUEN).text(x, 6.6, n, GRUEN, dx=8, dy=6, bold=True)
    t.text(5, 1.2, "alle Punkte: gleiche Geschwindigkeit", TINTE, "middle", size=12)
    r = P((0, 10), (0, 8), w=330, h=264, axes=False, title="Rotation")
    kreis(r, 5, 4.4, 2.9, BLAU).dot(5, 4.4, TINTE, 4).line([(5, 4.4), (7.9, 4.4)], GRAU, 1.2, "4 3")
    r.dot(6.3, 4.4, TINTE, 3.5).arrow((6.3, 4.4), (6.3, 5.7), GRUEN).text(6.3, 5.7, "v_1", GRUEN, "end", dx=-6, bold=True)
    r.dot(7.9, 4.4, TINTE, 3.5).arrow((7.9, 4.4), (7.9, 7.3), GRUEN).text(7.9, 7.3, "v_2", GRUEN, dx=8, dy=8, bold=True)
    r.text(5, 0.6, "außen schneller als innen", TINTE, "middle", size=12).text(5, 4.4, "Drehachse", GRAU, "end", dx=-8, dy=4, size=11.5)
    save("translation-rotation", t, r)

    g = P((0, 10), (0, 8), w=330, h=264, axes=False, title="geradlinig gleichförmig")
    g.fill([(2, 2.4), (4, 2.4), (4, 5.4), (2, 5.4)], BLAU, 0.14, BLAU)
    for y, n in ((4.6, "1"), (3.2, "2")):
        g.dot(3, y, TINTE, 3.5).text(3, y, n, TINTE, "end", dx=-8, dy=4).arrow((3, y), (6.6, y), GRUEN)
    g.text(6.8, 4.6, "v_1", GRUEN, dx=4, dy=4, bold=True).text(6.8, 3.2, "v_2", GRUEN, dx=4, dy=4, bold=True)
    g.text(5, 1.2, "v_1 = v_2 = konstant", TINTE, "middle", bold=True)
    d = P((0, 10), (0, 8), w=330, h=264, axes=False, title="gleichförmige Drehbewegung")
    kreis(d, 5, 4.6, 2.9, BLAU).dot(5, 4.6, TINTE, 4)
    w0, w1 = math.radians(15), math.radians(70)
    for w in (w0, w1):
        d.line([(5, 4.6), (5 + 2.9 * math.cos(w), 4.6 + 2.9 * math.sin(w))], GRAU, 1.3)
    kreis(d, 5, 4.6, 1.3, GRUEN, 3, 15, 70)
    kreis(d, 5, 4.6, 2.9, ORANGE, 3.4, 15, 70)
    kreis(d, 5, 4.6, 0.6, TINTE, 1.2, 15, 70)
    d.dot(5 + 1.3 * math.cos(w0), 4.6 + 1.3 * math.sin(w0), GRUEN, 3.5).dot(5 + 2.9 * math.cos(w0), 4.6 + 2.9 * math.sin(w0), ORANGE, 3.5)
    d.text(5.75, 5.05, "\u03c6", TINTE, bold=True).text(6.1, 5.7, "1", GRUEN, dx=4, bold=True).text(7.3, 7.0, "2", ORANGE, dx=6, bold=True)
    d.text(5, 0.6, "gleicher Winkel \u03c6, verschieden lange Wege", TINTE, "middle", size=12)
    save("drehbewegung", g, d)

    # ---------- Erklärkapitel ----------
    def pol(cx, cy, r, grad):
        return (cx + r * math.cos(math.radians(grad)), cy + r * math.sin(math.radians(grad)))


    p = P((0, 10), (0, 8.4), w=380, h=320, axes=False)
    kreis(p, 5, 4.2, 3, BLAU)
    p.line([(5, 4.2), pol(5, 4.2, 3, 0)], GRUEN, 2.4).line([(5, 4.2), pol(5, 4.2, 3, 57.3)], GRUEN, 2.4)
    kreis(p, 5, 4.2, 3, ORANGE, 4, 0, 57.3)
    kreis(p, 5, 4.2, 0.9, TINTE, 1.3, 0, 57.3)
    p.dot(5, 4.2, TINTE, 4).text(6.5, 4.2, "r", GRUEN, "middle", dy=16, bold=True).text(5.6, 5.6, "r", GRUEN, "end", dx=-6, bold=True)
    p.text(8.0, 5.9, "b = r", ORANGE, dx=6, bold=True).text(6.05, 4.55, "\u03c6 = 1 rad", TINTE, dx=4, size=12)
    p.text(5, 0.5, "Bogen so lang wie der Radius: Winkel = 1 rad \u2248 57,3\u00b0", TINTE, "middle", size=12)
    save("radiant", p)

    p = P((0, 12), (0, 7), w=460, h=260, axes=False)
    p.arrow((1, 5.6), (4, 5.6), BLAU).text(4.2, 5.6, "50 km/h nach Osten", BLAU, dy=4)
    p.arrow((1, 4.2), (7, 4.2), BLAU).text(7.2, 4.2, "100 km/h nach Osten", BLAU, dy=4)
    p.arrow((2, 0.6), (2, 3.4), ORANGE).text(2.2, 2, "50 km/h nach Norden", ORANGE, dx=4, dy=4)
    p.arrow((7, 0.9), (10.6, 3.0), GRUEN).text(10.8, 0.9, "70 km/h nach Nordosten", GRUEN, "end", dy=16)
    p.text(6, 6.6, "Pfeill\u00e4nge = Betrag, Pfeilspitze = Richtung", TINTE, "middle", bold=True)
    save("vektoren", p)


    def drehsinn(titel, a0, a1, heraus, text):
        q = P((0, 10), (0, 8.4), w=330, h=290, axes=False, title=titel)
        kreis(q, 5, 4.6, 2.7, BLAU, 2.6, a0, a1)
        q.arrow(pol(5, 4.6, 2.7, a1 - (6 if a1 > a0 else -6)), pol(5, 4.6, 2.7, a1), BLAU)
        kreis(q, 5, 4.6, 0.55, ORANGE, 2.4)
        if heraus:
            q.dot(5, 4.6, ORANGE, 4)
        else:
            q.line([pol(5, 4.6, 0.55, 45), pol(5, 4.6, 0.55, 225)], ORANGE, 2.4).line([pol(5, 4.6, 0.55, 135), pol(5, 4.6, 0.55, 315)], ORANGE, 2.4)
        q.text(5, 0.7, text, ORANGE, "middle", bold=True)
        return q


    save("rechtsschraube", drehsinn("Drehung gegen den Uhrzeigersinn", 30, 320, True, "\u03c9 zeigt heraus (zu dir)"),
         drehsinn("Drehung im Uhrzeigersinn", 150, -140, False, "\u03c9 zeigt hinein (von dir weg)"))

    p = P((0, 20), (0, 9), w=460, h=300, axes=False)
    p.text(0.3, 8.3, "flussabw\u00e4rts", TINTE, bold=True).arrow((1, 6.9), (11, 6.9), BLAU).arrow((11, 6.9), (16, 6.9), GRUEN)
    p.text(6, 6.9, "Boot 10 km/h", BLAU, "middle", dy=-8).text(13.5, 6.9, "Fluss 5", GRUEN, "middle", dy=-8)
    p.arrow((1, 5.7), (16, 5.7), ORANGE).text(8.5, 5.7, "zusammen 15 km/h", ORANGE, "middle", dy=18, bold=True)
    p.text(0.3, 3.9, "flussaufw\u00e4rts", TINTE, bold=True).arrow((16, 2.9), (6, 2.9), BLAU).text(11, 2.9, "Boot 10 km/h", BLAU, "middle", dy=-8)
    p.arrow((6, 2.1), (11, 2.1), GRUEN).text(11.4, 2.1, "Fluss 5", GRUEN, dy=4)
    p.arrow((16, 1.0), (11, 1.0), ORANGE).text(10.6, 1.0, "bleiben 5 km/h", ORANGE, "end", dy=4, bold=True)
    save("boot-laengs", p)

    p = P((0, 10), (0, 7), w=400, h=280, axes=False)
    p.arrow((1.5, 1.5), (7.5, 1.5), GRUEN).arrow((7.5, 1.5), (7.5, 6), BLAU).arrow((1.5, 1.5), (7.5, 6), ORANGE)
    p.line([(7.0, 1.5), (7.0, 2.0), (7.5, 2.0)], TINTE, 1.2)
    p.text(4.5, 1.5, "v_1  (Kathete)", GRUEN, "middle", dy=18, bold=True).text(7.5, 3.7, "v_2  (Kathete)", BLAU, dx=8, bold=True)
    p.text(4.2, 4.0, "v_R  (Hypotenuse)", ORANGE, "end", dx=-4, bold=True)
    save("pythagoras-geschwindigkeit", p)


    def fluss(q, y0, y1):
        q.fill([(0, y0), (10, y0), (10, y1), (0, y1)], BLAU, 0.07).line([(0, y0), (10, y0)], GRAU, 2).line([(0, y1), (10, y1)], GRAU, 2)
        q.arrow((7.6, (y0 + y1) / 2 - 1.3), (9.4, (y0 + y1) / 2 - 1.3), GRAU, 1.6).text(8.5, (y0 + y1) / 2 - 1.3, "Str\u00f6mung", GRAU, "middle", dy=-7, size=11)


    p = P((0, 10), (-1, 10.2), w=470, h=420, axes=False)
    fluss(p, 0, 8.66)
    p.line([(2, 0), (2, 8.66)], BLAU, 2.4).line([(2, 8.66), (7, 8.66)], GRUEN, 2.4).arrow((2, 0), (7, 8.66), ORANGE, 2.8)
    p.line([(2, 8.16), (2.5, 8.16), (2.5, 8.66)], TINTE, 1.2)
    p.dot(2, 0, TINTE, 5).text(2, 0, "Start", TINTE, "middle", dy=18).text(7, 8.66, "Ziel", TINTE, "middle", dy=-9)
    p.text(2, 4.3, "Flussbreite 86,6 m", BLAU, "end", dx=118, dy=-40, bold=True)
    p.text(4.5, 8.66, "Abdrift 50 m", GRUEN, "middle", dy=-9, bold=True).text(5.0, 4.0, "Fahrstrecke 100 m", ORANGE, dx=8, bold=True)
    save("flussquerung", p)

    a = P((0, 10), (-1, 7.4), w=330, h=300, axes=False, title="gerade steuern: Abdrift")
    fluss(a, 0, 6)
    a.arrow((3, 0), (3, 4), BLAU).arrow((3, 4), (6, 4), GRUEN).arrow((3, 0), (6, 4), ORANGE)
    a.text(3, 2, "Boot 4", BLAU, "end", dx=-7).text(4.5, 4, "Fluss 3", GRUEN, "middle", dy=-8).text(4.9, 1.9, "ergibt 5", ORANGE, dx=6)
    b = P((0, 10), (-1, 7.4), w=330, h=300, axes=False, title="schr\u00e4g gegensteuern: kein Abdrift")
    fluss(b, 0, 6)
    b.arrow((5, 0), (2, 4), BLAU).arrow((2, 4), (5, 4), GRUEN).arrow((5, 0), (5, 4), ORANGE)
    b.text(3.2, 1.9, "Boot 5", BLAU, "end", dx=-6).text(3.5, 4, "Fluss 3", GRUEN, "middle", dy=-8).text(5, 2, "ergibt 4", ORANGE, dx=7)
    save("flussquerung-vergleich", a, b)

for MOBIL in (False, True):
    alle()

print(len(list(OUT.glob("*.svg"))), "SVG in diagramme/, davon", len(list(OUT.glob("*-hoch.svg"))), "Handy-Fassungen")
