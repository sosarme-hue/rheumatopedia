#!/usr/bin/env python3
"""Comprueba fichas de Gastroenteropedia. Uso: python3 tools/check.py [archivos.md ...]  (sin argumentos: todas)."""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = {}
SEC_EN = {}
for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
    if line.startswith("#") or "|" not in line:
        continue
    p = line.rstrip("\n").split("|")
    ses, sen, n, sles, slen = p[:5]
    CAT[(ses, str(int(n)).zfill(2))] = dict(ses=ses, sen=sen, n=n, sles=sles, slen=slen, title=p[5], grupo_es=p[7], grupo_en=p[8], img=p[9])
    SEC_EN[sen] = ses
VALID = {f"{c['ses']}/{c['sles']}" for c in CAT.values()}
SECS = {c["ses"] for c in CAT.values()}
EXTRA = {"historia", "glosario", "quiz", "fuentes", "blog", "temas"}
NEEDS_RES = {"enfermedades", "sintomas", "guias-de-actuacion", "novedades"}


def check(fp):
    errs, warn = [], []
    rel = os.path.relpath(fp, os.path.join(ROOT, "src"))
    parts = rel.split(os.sep)
    if len(parts) != 3:
        return [f"ruta inesperada {rel}"], [], 0
    lang, sec, fn = parts
    ses = sec if lang == "es" else SEC_EN.get(sec)
    if not ses:
        return [f"sección desconocida {sec}"], [], 0
    m = re.match(r"(\d+)-(.+)\.md$", fn)
    if not m:
        return [f"nombre de archivo inválido {fn}"], [], 0
    n, slug = m.groups()
    c = CAT.get((ses, str(int(n)).zfill(2)))
    if not c:
        return [f"nº {n} no está en el catálogo de {ses}"], [], 0
    exp = c["sles"] if lang == "es" else c["slen"]
    if slug != exp:
        errs.append(f"slug {slug} != catálogo {exp}")
    other = os.path.join(ROOT, "src", "en" if lang == "es" else "es", c["sen"] if lang == "es" else c["ses"], f"{n}-{c['slen'] if lang == 'es' else c['sles']}.md")
    if not os.path.exists(other):
        warn.append("falta la pareja " + os.path.relpath(other, ROOT))
    raw = open(fp, encoding="utf-8").read()
    if not raw.startswith("---\n"):
        errs.append("la cabecera no empieza por ---")
        return errs, warn, 0
    try:
        head, body = raw[4:].split("\n---", 1)
    except ValueError:
        errs.append("cabecera sin cierre ---")
        return errs, warn, 0
    meta = {}
    for line in head.splitlines():
        if not line.strip():
            errs.append("línea en blanco en la cabecera")
            continue
        if ":" not in line:
            errs.append(f"línea de cabecera sin «:» -> {line[:60]}")
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    for k in ("title", "desc", "img"):
        if not meta.get(k):
            errs.append(f"falta {k}")
    if meta.get("img") and meta["img"] != c["img"]:
        warn.append(f"img {meta['img']} != catálogo {c['img']}")
    g = c["grupo_es"] if lang == "es" else c["grupo_en"]
    if ses != "personajes" and meta.get("grupo") != g:
        warn.append(f"grupo «{meta.get('grupo')}» != catálogo «{g}»")
    if ses == "personajes":
        for k in ("vida", "pais", "campo", "aporte"):
            if not meta.get(k):
                errs.append(f"falta {k}")
    elif ses not in ("personajes",) and meta.get("health") != "si":
        errs.append("falta health: si")
    for r in [x.strip() for x in meta.get("rel", "").split(",") if x.strip()]:
        if r not in VALID:
            errs.append(f"rel inválido {r}")
    for href in re.findall(r"\]\((\.\.[^)\s]*)\)", body):
        h = href.split("#")[0]
        mm = re.fullmatch(r"\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", h)
        if mm:
            a, b = mm.groups()
            if b:
                ok = f"{a}/{b}" in VALID
            else:
                ok = a in SECS or a in EXTRA
        else:
            mm = re.fullmatch(r"\.\./([a-z0-9-]+)/", h)
            ok = bool(mm) and f"{ses}/{mm.group(1)}" in VALID
        if not ok:
            errs.append(f"enlace roto {href}")
    if re.search(r"medicapedia|microbiolopedia|farmacos\.ai", body, re.I):
        warn.append("no pongas enlaces a Medicapedia/Farmacos.ai en el cuerpo")
    src_h = "## Fuentes" if lang == "es" else "## Sources"
    hs = re.findall(r"^## .+$", body, re.M)
    if not hs or hs[-1].strip() != src_h:
        errs.append(f"la última sección no es «{src_h}»")
    if ses in NEEDS_RES:
        res = "**En resumen**" if lang == "es" else "**In brief**"
        if res not in body.split("\n## ", 1)[0]:
            errs.append(f"falta el recuadro {res} antes del primer ##")
    fu = body.rsplit(src_h, 1)[-1] if src_h in body else ""
    recent = len(re.findall(r"\b202[4-6]\b", fu))
    if ses not in ("personajes",) and recent < 2:
        warn.append(f"solo {recent} fuentes de 2024-2026 en {src_h}")
    words = len(re.findall(r"\w+", body))
    nlinks = len(re.findall(r"\]\(\.\.", body))
    if nlinks < 6:
        warn.append(f"solo {nlinks} enlaces internos")
    return errs, warn, words


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "src", "*", "*", "[0-9]*-*.md")))
    bad = 0
    for fp in files:
        fp = os.path.abspath(fp)
        e, w, n = check(fp)
        tag = "ERROR" if e else ("aviso" if w else "ok")
        print(f"{tag:5} {n:5d} palabras  {os.path.relpath(fp, ROOT)}")
        for x in e:
            print("      ✗", x)
        for x in w:
            print("      ·", x)
        bad += bool(e)
    print(f"\n{len(files)} archivos, {bad} con errores")


if __name__ == "__main__":
    main()
