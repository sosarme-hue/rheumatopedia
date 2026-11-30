"""Genera src/imagenes.json (remoto), tools/_img/lista.json para traer.php y la hoja de revisión."""
import json, hashlib, urllib.parse, html, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "..")
LIC = {}
for l in open(f"{D}/lic.txt", encoding="utf-8"):
    f, lic, art, w, h = l.rstrip("\n").split("|"); LIC[f] = (lic, art, int(w), int(h))
LURL = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0",
        "CC BY-SA 2.5": "https://creativecommons.org/licenses/by-sa/2.5", "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0",
        "CC BY-SA 1.0": "https://creativecommons.org/licenses/by-sa/1.0", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0",
        "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0", "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5",
        "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0", "CC0": "https://creativecommons.org/publicdomain/zero/1.0",
        "CC BY-SA 2.1 jp": "https://creativecommons.org/licenses/by-sa/2.1/jp", "GFDL 1.2": "https://www.gnu.org/licenses/old-licenses/fdl-1.2.html",
        "Licence Ouverte": "https://www.etalab.gouv.fr/licence-ouverte-open-licence"}
def url(f, w):
    n = f.replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest(); q = urllib.parse.quote(n)
    base = f"https://upload.wikimedia.org/wikipedia/commons"
    if n.lower().endswith(".svg"): return f"{base}/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}.png"
    return f"{base}/{h[0]}/{h[:2]}/{q}"
def thumb(f, ow, w=330):
    n = f.replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest(); q = urllib.parse.quote(n)
    if ow <= w and not n.lower().endswith(".svg"): return url(f, w)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}" + (".png" if n.lower().endswith(".svg") else "")
items = {k: (s, t) for s, _, t, k in json.load(open(f"{D}/items.json"))}
SEC = {"e": "Enfermedades", "s": "Síntomas", "d": "Pruebas", "t": "Tratamientos", "f": "Fármacos", "g": "Guías", "v": "Escalas", "c": "Vivir", "n": "Novedades", "p": "Personajes", "q": "Preguntas"}
IMG, LISTA, rows, sin = {}, {}, [], []
for l in open(f"{D}/sel.txt", encoding="utf-8"):
    k, f = l.strip().split("|"); f = f.replace("_", " ")
    if f not in LIC: sin.append(k); continue
    lic, art, w, h = LIC[f]
    if w < 300 and not f.lower().endswith(".svg") and not (k.startswith("p-") and w >= 250): sin.append(k); continue
    if w > 1280 or f.lower().endswith(".svg"):
        nw = 1280 if not f.lower().endswith(".svg") else 1280; h = round(h * nw / w); w = nw
        LISTA[k] = thumb(f, 99999, nw)
    else:
        LISTA[k] = url(f, w)
    page = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(f.replace(" ", "_"))
    IMG[k] = {"file": f, "artist": art, "license": lic, "license_url": LURL.get(lic, ""), "page": page, "w": w, "h": min(h, 2000), "remoto": True}
    t = items.get(k, (None, SEC.get(k, k)))[1]
    rows.append((k, t, f, lic, art, thumb(f, LIC[f][2])))
# Hench (foto local, misma que la portada)
IMG["p-philip-hench-y-edward-ke"] = {"file": "Nobelpreisträgertagung 1960 Mediziner; Maikäferrede Philip S. Hench filmend - W134Nr.062367 - Willy Pragher.jpg",
    "artist": "Willy Pragher, Landesarchiv Baden-Württemberg", "license": "CC BY 3.0 DE", "license_url": "https://creativecommons.org/licenses/by/3.0/de",
    "page": "https://commons.wikimedia.org/wiki/File:Nobelpreistr%C3%A4gertagung_1960_Mediziner%3B_Maik%C3%A4ferrede_Philip_S._Hench_filmend_-_W134Nr.062367_-_Willy_Pragher.jpg", "w": 500, "h": 326}
json.dump(IMG, open(os.path.join(R, "src", "imagenes.json"), "w"), ensure_ascii=False, indent=1, sort_keys=True)
json.dump(LISTA, open(os.path.join(R, "tools", "_img", "lista.json"), "w"), indent=0, sort_keys=True)
json.dump(rows, open(f"{D}/rows.json", "w"), ensure_ascii=False)
print(len(IMG), "imágenes;", len(sin), "sin foto:", sin)
