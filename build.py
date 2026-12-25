"""Prüft die Kapitel und erzeugt skriptum.html (alle Kapitel, Formelsammlung und Anmerkungen in einer Datei).

Aufruf:  python build.py
Braucht: pip install markdown
Formeln ($...$ und $$...$$) werden unverändert an MathJax durchgereicht.
Endet mit Fehlercode 1, wenn ein Bild oder ein verlinktes Ziel fehlt.
"""
import html
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
kapitel = sorted((ROOT / "kapitel").glob("*.md"))
erklaerungen = sorted((ROOT / "erklaerungen").glob("*.md"))
quellen = kapitel + erklaerungen + [ROOT / "formelsammlung.md", ROOT / "anmerkungen.md", ROOT / "offene-punkte.md"]
ZIEL = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")

# ---- Prüfen: jedes verlinkte Bild und jede verlinkte Datei muss es geben ----
fehler = []
for q in quellen + [ROOT / "README.md", ROOT / "offene-punkte.md"]:
    text = q.read_text(encoding="utf-8")
    for ziel, _ in ZIEL.findall(text):
        if not ziel.startswith("http") and not (q.parent / ziel).exists():
            fehler.append(f"{q.relative_to(ROOT)}: Ziel fehlt: {ziel}")
    if text.count("$$") % 2:
        fehler.append(f"{q.relative_to(ROOT)}: ungerade Anzahl von $$")
if fehler:
    print("\n".join(fehler))
    sys.exit(1)


# ---- Zusammensetzen: Verweise zwischen den Dateien werden zu Sprungmarken in der einen Seite ----
def marke(pfad):
    return Path(pfad).stem


def verweis(m, ordner):
    ziel, anker = m.group(1), m.group(2) or ""
    if ziel.startswith("http"):
        return m.group(0)
    p = (ordner / ziel).resolve()
    if p.suffix == ".md":
        return f"](#{marke(p)})" if p != ROOT / "README.md" else "](#inhalt)"
    return f"]({p.relative_to(ROOT).as_posix()}{anker})"


teile, inhalt = [], []
for q in quellen:
    text = q.read_text(encoding="utf-8")
    text = text.split("\n---\n")[0] if q in kapitel + erklaerungen else text  # Fußzeile mit vor/zurück weglassen
    text = ZIEL.sub(lambda m: verweis(m, q.parent), text)
    titel = text.split("\n", 1)[0].lstrip("# ")
    inhalt.append(f"- [{titel}](#{marke(q)})")
    teile.append(f'<a id="{marke(q)}"></a>\n\n{text}')

SEITE = "https://huberion.github.io/physik-skriptum/"  # GitHub Pages; in der HTML-Fassung relativ verlinkt
gesamt = "# Physik-Skriptum\n\n<a id=\"inhalt\"></a>\n\n**[Zum Ausprobieren: interaktive Seite](interaktiv.html)**\n\n" + "\n".join(inhalt) + "\n\n" + "\n\n".join(teile)

gesamt = gesamt.replace(SEITE, "")

# Formeln vor dem Markdown-Lauf herausnehmen, damit _ * | \ darin unangetastet bleiben.
formeln = []


def merken(m):
    block = m.group(0).startswith("$$")
    formeln.append((block, m.group(1) if block else m.group(2)))
    return f"@@F{len(formeln) - 1}@@"


gesamt = re.sub(r"\$\$(.+?)\$\$|\$([^$\n]+?)\$", merken, gesamt, flags=re.S)
# Einklappbare Lösungen: Inhalt von <details> soll als Markdown verarbeitet werden.
gesamt = gesamt.replace("<details>", '<details markdown="block">').replace("<summary>", '<summary markdown="span">')
from markdown.extensions.toc import slugify_unicode  # Sprungmarken wie auf GitHub (Umlaute bleiben)

body = markdown.markdown(gesamt, extensions=["tables", "sane_lists", "md_in_html", "toc"],
                         extension_configs={"toc": {"slugify": slugify_unicode}})


def teile_an_qquad(f):
    """Zerlegt eine abgesetzte Formel an \\qquad auf oberster Klammerebene, damit die Teile am Handy umbrechen können."""
    if "\\begin{" in f:
        return [f]
    teile, tiefe, start, i = [], 0, 0, 0
    while i < len(f):
        if f[i] == "\\" and f.startswith("\\qquad", i) and tiefe == 0:
            teile.append(f[start:i]); i += 6; start = i
            continue
        if f[i] == "\\":
            i += 2
            continue
        tiefe += (f[i] == "{") - (f[i] == "}")
        i += 1
    teile.append(f[start:])
    return [t.strip() for t in teile if t.strip()]


def einsetzen(m):
    block, f = formeln[int(m.group(1))]
    if not block:
        return "\\(" + html.escape(f, quote=False) + "\\)"
    teile = teile_an_qquad(f)
    if len(teile) == 1:
        return "\\[" + html.escape(f, quote=False) + "\\]"
    return '<span class="formelzeile">' + "".join("<span>\\[" + html.escape(t, quote=False) + "\\]</span>" for t in teile) + "</span>"


body = re.sub(r"@@F(\d+)@@", einsetzen, body)


# Diagramme: am Handy die Hochformat-Fassung (Teilbilder untereinander, größere Schrift), falls es eine gibt
def handybild(m):
    hoch = m.group(2)[:-4] + "-hoch.svg"
    if not (ROOT / hoch).exists():
        return m.group(0)
    return f'<picture><source media="(max-width: 720px)" srcset="{hoch}">{m.group(0)}</picture>'


body = re.sub(r'<img ([^>]*?)src="(diagramme/[^"]+\.svg)"([^>]*)>', handybild, body)

seite = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Physik-Skriptum</title>
<style>
  body {{ font: 17px/1.6 system-ui, "Segoe UI", sans-serif; max-width: 54rem; margin: 2rem auto; padding: 0 1.2rem; color: #1c1c1c; background: #fff; }}
  h1, h2, h3 {{ line-height: 1.25; }}
  h1 {{ margin-top: 3.5rem; padding-bottom: .3rem; border-bottom: 3px solid #1f5fbf; }}
  body > h1:first-child {{ margin-top: 0; border: 0; }}
  h2 {{ margin-top: 2.4rem; }}
  img {{ max-width: 100%; height: auto; display: block; margin: 1rem auto .3rem; border: 1px solid #ddd; border-radius: 4px; }}
  table {{ border-collapse: collapse; margin: 1rem 0; display: block; overflow-x: auto; }}
  th, td {{ border: 1px solid #c8c8c8; padding: .35rem .7rem; text-align: left; }}
  th {{ background: #f1f1f1; }}
  blockquote {{ margin: .6rem 0 1rem; padding: .4rem 1rem; border-left: 4px solid #d9a400; background: #fdf7e3; }}
  blockquote p {{ margin: .4rem 0; }}
  details {{ margin: .4rem 0 1.4rem; padding: .3rem 1rem; border: 1px solid #c8c8c8; border-radius: 4px; }}
  summary {{ cursor: pointer; font-weight: 600; color: #1f5fbf; }}
  sub a {{ font-size: .8rem; color: #777; text-decoration: none; }}
  sub a::before {{ content: "\\1F4F7\\00A0"; }}
  mjx-container[display="true"] {{ overflow-x: auto; overflow-y: hidden; padding: .2rem 0; }}
  html {{ scroll-padding-top: .6rem; }}
  body {{ overflow-wrap: break-word; }}
  mjx-container {{ max-width: 100%; }}
  .formelzeile {{ display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 0 2.2em; }}
  .formelzeile > span {{ max-width: 100%; }}
  .formelzeile mjx-container[display="true"] {{ margin: .55em 0 !important; }}
  .inhalt-knopf {{ position: fixed; right: .8rem; bottom: .8rem; z-index: 5; padding: .6rem 1rem; border-radius: 2rem; background: #1f5fbf;
                  color: #fff; font-weight: 600; text-decoration: none; box-shadow: 0 2px 8px rgba(0, 0, 0, .3); }}
  /* Handy: schmale Ränder, kleinere Überschriften, breite Tabellen und Formeln lassen sich seitlich wischen */
  @media (max-width: 720px) {{
    body {{ font-size: 16px; line-height: 1.55; margin: 1rem auto 4.5rem; padding: 0 .85rem; hyphens: auto; }}
    h1 {{ font-size: 1.45rem; margin-top: 2.6rem; }} h2 {{ font-size: 1.2rem; margin-top: 2rem; }} h3 {{ font-size: 1.05rem; }}
    table {{ font-size: .93rem; -webkit-overflow-scrolling: touch; }}
    th, td {{ padding: .3rem .5rem; }}
    blockquote {{ padding: .35rem .7rem; }}
    details {{ padding: .2rem .7rem; }}
    summary {{ padding: .55rem 0; }}
    ul, ol {{ padding-left: 1.3rem; }}
    body > ul:first-of-type a {{ display: block; padding: .3rem 0; }}
    mjx-container[display="true"] {{ font-size: 95%; margin: .7em 0 !important; }}
  }}
  @media print {{
    .inhalt-knopf {{ display: none; }}
    body {{ font-size: 11pt; max-width: none; margin: 0; }}
    h1 {{ break-before: page; }} body > h1:first-child {{ break-before: auto; }}
    h2, h3 {{ break-after: avoid; }} blockquote, table, img {{ break-inside: avoid; }}
  }}
</style>
<script>
  MathJax = {{ tex: {{ inlineMath: [["\\\\(", "\\\\)"]], displayMath: [["\\\\[", "\\\\]"]] }} }};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
{body}
<a class="inhalt-knopf" href="#inhalt" aria-label="Zum Inhaltsverzeichnis">☰ Inhalt</a>
</body>
</html>
"""

(ROOT / "skriptum.html").write_text(seite, encoding="utf-8", newline="\n")
print(f"skriptum.html geschrieben: {len(quellen)} Dateien, {len(formeln)} Formeln, keine fehlenden Ziele")
