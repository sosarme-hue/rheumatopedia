"""Pone el órgano animado en la portada (ES y EN) de una pedia de la familia «site.css/app.js».
Uso: python3 portada.py <repo> <config.json>   (idempotente)"""
import json, re, sys, shutil, os, html
repo, cfgp = sys.argv[1], sys.argv[2]
C = json.load(open(cfgp)); E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = "/* organo-portada v1 */"

CSS = MARK + """
.organ{min-width:0;display:flex;flex-direction:column;gap:10px}
.organ-fig{margin:0;display:flex;flex-direction:column;gap:14px}
.organ-card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 10px 28px rgba(18,54,66,.10)}
.organ-img{position:relative;background:radial-gradient(120% 90% at 50% 35%,#ffffff 55%,#eef5f8);padding:10px 8px 2px}
.organ-img img{display:block;width:100%;height:auto;max-height:var(--omh,620px);object-fit:contain;margin:0 auto}
.organ-ctl{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;padding:6px 10px 10px;background:#fff}
.organ-ctl button,.organ-zoom-bar button{font:600 13.5px var(--sans,system-ui);min-height:36px;padding:4px 12px;border-radius:8px;border:1.5px solid #076e87;background:#fff;color:#076e87;cursor:pointer}
.organ-ctl button[aria-pressed="true"]{background:#076e87;color:#fff}
.organ-fig figcaption{border-radius:16px;box-shadow:0 10px 28px rgba(18,54,66,.10);background:var(--dark);color:var(--darkink);padding:14px 16px 12px;font-size:14.5px;line-height:1.5}
.organ-fig figcaption .eyebrow{color:var(--gold);display:block;margin-bottom:2px}
:root .organ-fig figcaption .eyebrow{color:#f0a9be}
.organ-fig figcaption strong{display:block;font-size:16.5px;color:#fff;margin-bottom:4px}
.organ-fig figcaption p{margin:0 0 8px;color:var(--darkink)}
.organ-links{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px;padding:0;list-style:none}
.organ-links a{display:inline-block;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.22);color:#fff;text-decoration:none;font-size:13px;font-weight:600}
.organ-links a:hover,.organ-links a:focus-visible{background:rgba(255,255,255,.22)}
.organ-cred{font-size:11.5px;color:var(--darkmute);margin:0}
.organ-cred a{color:var(--darkmute)}
.organ-zoom{width:min(96vw,1100px);max-height:96vh;padding:0;border:0;border-radius:12px;background:#fff;overflow:auto}
.organ-zoom::backdrop{background:rgba(10,20,32,.78)}
.organ-zoom-bar{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;padding:10px 14px;background:var(--dark);color:#fff;position:sticky;top:0}
.organ-zoom-bar span{font-weight:700;margin-right:auto}
.organ-zoom-bar a{color:#f0a9be;font-weight:600}
.organ-zoom img{display:block;width:100%;min-width:880px;height:auto;padding:10px}
@media (min-width:901px){.hero:has(.organ){grid-template-columns:1fr 1.05fr;gap:30px}}
@media (min-width:901px){
  /* Portada: la imagen ocupa la misma altura que el bloque del título; la explicación va debajo, a lo ancho */
  .hero>.organ,.hero>.organ>.organ-fig{display:contents}
  .hero>div:first-child{grid-column:1;grid-row:1}
  .hero .organ-card{grid-column:2;grid-row:1;align-self:stretch;display:flex;flex-direction:column}
  .hero:has(>.organ){row-gap:22px}
  .hero .organ-img{flex:1 1 auto;min-height:300px}
  .hero .organ-img img{position:absolute;top:10px;left:8px;width:calc(100% - 16px);height:calc(100% - 12px);max-height:none}
  .hero .organ-fig figcaption{grid-column:1/-1;grid-row:2;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:4px 36px;align-items:start;padding:18px 22px 14px}
  .hero .organ-fig figcaption>*{grid-column:1}
  .hero .organ-fig figcaption>.organ-links{grid-column:2;grid-row:1/span 3;align-self:center}
}
@media (max-width:900px){.organ-fig figcaption{font-size:14px}}
"""

JS = """
/* organo-portada v1: detener animación y ampliar el órgano de la portada */
(function () {
  "use strict";
  var K = "organ-rm", mq = window.matchMedia ? matchMedia("(prefers-reduced-motion: reduce)") : null;
  function still() { try { if (localStorage.getItem(K) === "1") return true; } catch (e) {} return !!(mq && mq.matches); }
  function apply() {
    var s = still();
    [].slice.call(document.querySelectorAll("img[data-still]")).forEach(function (im) {
      if (!im.dataset.anim) im.dataset.anim = im.getAttribute("src");
      var w = s ? im.dataset.still : im.dataset.anim; if (im.getAttribute("src") !== w) im.setAttribute("src", w);
    });
    [].slice.call(document.querySelectorAll("[data-organ-rm]")).forEach(function (b) {
      b.setAttribute("aria-pressed", String(s)); b.textContent = s ? b.dataset.on : b.dataset.off;
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-organ-rm]") : null;
    if (b) { try { localStorage.setItem(K, still() ? "0" : "1"); } catch (x) {} apply(); document.dispatchEvent(new Event("organ-rm")); return; }
    var z = e.target.closest ? e.target.closest("[data-organ-zoom]") : null, dz = document.getElementById("organ-zoom");
    if (z) {
      var src = still() ? z.dataset.zoomStill : z.dataset.zoom;
      if (!dz || !dz.showModal) { window.open(src, "_blank", "noopener"); return; }
      dz.querySelector("img").src = src; dz.showModal(); return;
    }
    if (dz && (e.target === dz || (e.target.closest && e.target.closest("[data-organ-close]")))) dz.close();
  });
  window.organApply = apply;
  if (mq && mq.addEventListener) mq.addEventListener("change", apply);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", apply); else apply();
})();
"""

def figure(lang, r):
    T = C[lang]; f = C["file"]
    a, st = f"{r}assets/img/{f}-{lang}.svg", f"{r}assets/img/{f}-{lang}-fijo.svg"
    on, off = ("Reanudar animación", "Detener animación") if lang == "es" else ("Resume animation", "Stop animation")
    MH = f' style="--omh:{C["maxh"]}px"' if C.get("maxh") else ""
    links = "".join(f'<li><a href="./{u}">{E(t)}</a></li>' for t, u in T["links"])
    return (f'<div class="organ"><figure class="organ-fig" aria-labelledby="organ-t"><div class="organ-card"><div class="organ-img"{MH}>'
            f'<img src="{a}" data-still="{st}" width="{C["w"]}" height="{C["h"]}" alt="{E(T["alt"])}" fetchpriority="high" decoding="async"></div>'
            f'<div class="organ-ctl"><button type="button" data-organ-rm data-on="{on}" data-off="{off}" aria-pressed="false">{off}</button>'
            f'<button type="button" data-organ-zoom data-zoom="{a}" data-zoom-still="{st}">{"Ampliar" if lang == "es" else "Enlarge"}</button></div></div>'
            f'<figcaption><span class="eyebrow" id="organ-t">{E(T["eyebrow"])}</span><strong>{E(T["title"])}</strong><p>{T["text"]}</p>'
            f'<ul class="organ-links">{links}</ul><p class="organ-cred">{T["cred"]}</p></figcaption></figure>'
            f'<dialog class="organ-zoom" id="organ-zoom" aria-label="{E(T["eyebrow"])}"><div class="organ-zoom-bar"><span>{E(T["eyebrow"])}</span>'
            f'<a href="{st}" target="_blank" rel="noopener">{"Abrir en pestaña nueva" if lang == "es" else "Open in a new tab"}</a>'
            f'<button type="button" data-organ-close>{"Cerrar ✕" if lang == "es" else "Close ✕"}</button></div><img src="" width="{C["w"]}" height="{C["h"]}" alt="{E(T["alt"])}"></dialog></div>')

for lang, page, r in (("es", "index.html", "./"), ("en", "en/index.html", "../")):
    p = os.path.join(repo, page); h = open(p, encoding="utf-8").read()
    new = figure(lang, r)
    if '<div class="organ">' in h:
        h = re.sub(r'<div class="organ">.*?</dialog></div>', lambda m: new, h, count=1, flags=re.S)
    else:
        i = h.find('<div class="mosaic">'); j = h.find("</section>", i)
        assert i > 0 and j > i, p
        h = h[:i] + new + " " + h[j:]
    h = re.sub(r'(assets/(?:site\.css|app\.js))\?v=[\w.]+', r'\1?v=org2', h)
    open(p, "w", encoding="utf-8").write(h); print("ok", p)

for lang in ("es", "en"):
    for suf in ("", "-fijo"):
        shutil.copy(os.path.join(C["svgdir"], f'{C["file"]}-{lang}{suf}.svg'), os.path.join(repo, "assets/img"))
for fn, block, mark in (("assets/site.css", CSS, MARK), ("assets/app.js", JS, "organo-portada v1")):
    p = os.path.join(repo, fn); s = open(p, encoding="utf-8").read()
    k = s.find(mark)
    if k >= 0:
        k = s.rfind("\n", 0, k)
        s = s[:k]
    open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n\n" + block.lstrip("\n"))
print("listo")
