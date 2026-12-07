"""Rheumatopedia: rodilla en la portada (plantilla propia, CSS/JS en línea) + Lectura accesible.
Uso: python3 rheuma.py <repo> <config.json>  (idempotente). Ejecuta antes accesible.py sobre el repo."""
import sys, os, re, shutil
repo, cfgp = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "portada.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "portada.py"), "HERE": HERE}
sys.argv = [sys.argv[0], repo, cfgp]
exec(src[:src.index("for lang, page, r in")].replace('C = json.load(open(cfgp))', 'C = json.loads(open(cfgp).read().replace("@@HERE@@", HERE))'), ns)
C, figure, CSS, JS = ns["C"], ns["figure"], ns["CSS"], ns["JS"]
acss = open(os.path.join(repo, "assets/site.css"), encoding="utf-8").read()
ajs = open(os.path.join(repo, "assets/app.js"), encoding="utf-8").read()
ACSS = acss[acss.index("/* lectura-accesible v1 */"):]
ajk = ajs.index("lectura-accesible v1"); AJS = ajs[ajs.rfind("\n", 0, ajk) + 1:]
VARS = (":root{--bg:#f7f8f4;--card:#fff;--soft:#e6f1eb;--mute:#5c6e69;--accent:#17665f;--accent2:#164b48;"
        "--dark:#153b38;--darkink:#e0eee5;--darkmute:#bed1c9;--sans:system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;--serif:Georgia,'Times New Roman',serif}")
HERO = """
@media (min-width:761px){
  .hero-grid:has(>.organ){row-gap:24px}
  .hero-grid>.organ,.hero-grid>.organ>.organ-fig{display:contents}
  .hero-grid>div:first-child{grid-column:1;grid-row:1}
  .hero-grid .organ-card{grid-column:2;grid-row:1;align-self:stretch;display:flex;flex-direction:column}
  .hero-grid .organ-img{flex:1 1 auto;min-height:300px}
  .hero-grid .organ-img img{position:absolute;top:10px;left:8px;width:calc(100% - 16px);height:calc(100% - 12px);max-height:none}
  .hero-grid .organ-fig figcaption{grid-column:1/-1;grid-row:2;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:4px 65px;align-items:start;padding:18px 22px 14px}
  .hero-grid .organ-fig figcaption>*{grid-column:1}
  .hero-grid .organ-fig figcaption>.organ-links{grid-column:2;grid-row:1/span 3;align-self:center}
}
.lacc-b{font-family:var(--sans)}
/* Portada: sin botón de búsqueda en la cabecera; ya hay buscador en la portada */
header.top .srch-btn{display:none!important}
"""
STYLE = '<style id="organ-acc">' + VARS + CSS + HERO + ACSS + open(os.path.join(HERE, "rheuma-extra.css"), encoding="utf-8").read() + "</style>"
SCRIPT = '<script id="organ-acc-js">' + JS + "\n" + AJS + "</script>"
for lang, page, r in (("es", "index.html", "./"), ("en", "en/index.html", "../")):
    p = os.path.join(repo, page); h = open(p, encoding="utf-8").read()
    new = figure(lang, r)
    if '<div class="organ">' in h:
        h = re.sub(r'<div class="organ">.*?</dialog></div>', lambda m: new, h, count=1, flags=re.S)
    else:
        i = h.find('<div class="hero-art">'); j = h.find('</div><div class="stats"', i)
        assert i > 0 and j > i, p
        h = h[:i] + new + h[j:]
    h = re.sub(r'<style id="organ-acc">.*?</style>', "", h, flags=re.S)
    h = re.sub(r'<script id="organ-acc-js">.*?</script>', "", h, flags=re.S)
    h = h.replace("</head>", STYLE + "</head>", 1)
    h = h.replace("</body>", SCRIPT + "</body>", 1)
    open(p, "w", encoding="utf-8").write(h); print("ok", p)
os.makedirs(os.path.join(repo, "assets/img"), exist_ok=True)
for lang in ("es", "en"):
    for suf in ("", "-fijo"):
        shutil.copy(os.path.join(C["svgdir"], f'{C["file"]}-{lang}{suf}.svg'), os.path.join(repo, "assets/img"))
print("listo")
p = os.path.join(repo, "assets/site.css"); s = open(p, encoding="utf-8").read()
k = s.find("/* rheuma-cabecera v1")
if k >= 0: s = s[:k]
open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + open(os.path.join(HERE, "rheuma-extra.css"), encoding="utf-8").read())
