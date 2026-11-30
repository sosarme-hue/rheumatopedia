"""Rheumatopedia · páginas especiales: portada (a partir de la home diseñada por Alex), páginas del proyecto y 404."""
import html, json, os, re, unicodedata
EN_HENCH = "philip-hench-and-edward-kendall-cortisone"

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))
HOME_SRC = os.path.join(ROOT, "tools", "home-alex.html")


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


# Guías de la portada (por orden) -> número de ficha en guias-de-actuacion
GUIDE_MAP = [1, 2, 3, 9, 8, 10, 12, 1]
# Preguntas de la portada (por orden) -> número de ficha en preguntas-frecuentes
FAQ_MAP = [1, 2, 3, 4, 10]

L = {
    "es": dict(read="Leer la ficha →", disease_note="Cada tarjeta abre la ficha completa, con diagnóstico, tratamiento, seguimiento y fuentes.",
               summary="Leer nuestro resumen →", faq_more="Respuesta completa →", explore_e="La enciclopedia completa", explore_h="Todas las secciones",
               explore_p="Fichas en español e inglés, con fuentes y fecha de actualización.", n="fichas", alltopics="Ver todos los temas →",
               hist="Los pioneros de la reumatología: quién describió cada enfermedad y cómo cambió su tratamiento.", hist_a="Ver los personajes →",
               nov_a="Leer las novedades →", title="Rheumatopedia · Reumatología, autoinmunidad y salud musculoesquelética",
               desc="Una puerta de entrada a la reumatología: enfermedades, síntomas, autoanticuerpos, pruebas, tratamientos y guías. Para pacientes, estudiantes y profesionales. Español e inglés.",
               privacy="Privacidad", legal="Aviso legal", cookies="Cookies", about="Quién está detrás", editorial="Enfoque editorial", sources="Fuentes",
               topics="Todos los temas"),
    "en": dict(read="Read the article →", disease_note="Each card opens the full article, with diagnosis, treatment, follow-up and sources.",
               summary="Read our summary →", faq_more="Full answer →", explore_e="The full encyclopedia", explore_h="All sections",
               explore_p="Articles in Spanish and English, with sources and an update date.", n="articles", alltopics="See all topics →",
               hist="The pioneers of rheumatology: who described each condition and how its treatment changed.", hist_a="Meet the people →",
               nov_a="Read the advances →", title="Rheumatopedia · Rheumatology, autoimmunity and musculoskeletal health",
               desc="A gateway to rheumatology: conditions, symptoms, autoantibodies, tests, treatments and guidelines. For patients, students and professionals. Spanish and English.",
               privacy="Privacy", legal="Legal notice", cookies="Cookies", about="About", editorial="Editorial approach", sources="Sources",
               topics="All topics"),
}


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    congresos(lang, g, search)
    home(lang, g, allsec)
    if lang == "es":
        t = g["T"]["es"]
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


def _urls(lang, g, ses, sles_by_num):
    """Devuelve {num: url relativa desde la portada de ese idioma} para las fichas que existen."""
    es_items = {i["num"]: i["slug"] for i in g["ALLSEC_ES"].get(ses, [])}
    sen = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))[ses]
    out = {}
    for num, slug in es_items.items():
        if lang == "es":
            out[num] = f"{ses}/{slug}/"
        else:
            en = g["PAIR"].get(f"{ses}/{slug}/")
            out[num] = en if en else f"../{ses}/{slug}/"
    return out


def bloque_examenes(s, lang):
    """Bloque Medpedia de la portada: texto de los 5 exámenes y botón al examen gratuito."""
    a_es = "Modelo de suscripción de la red: 45 €/año. Consulta en Medpedia el catálogo disponible y las condiciones antes de contratar; esta home no incorpora pago ni acceso a exámenes completos."
    a_en = "Network subscription model: €45/year. Check the available catalogue and terms on Medpedia before subscribing; this home does not include payment or access to full exams."
    b_es = "Prueba gratis 5 preguntas de reumatología. Los 5 exámenes completos (200 preguntas cada uno, con explicaciones y resultado en PDF) están en Medpedia, con la suscripción anual de 45 € para todas las especialidades."
    b_en = "Try 5 free rheumatology questions. The 5 full exams (200 questions each, with explanations and a PDF result) are on Medpedia, with the €45 annual subscription covering every specialty."
    old = f'data-es="{a_es}" data-en="{a_en}">{a_es}'
    if old in s:
        s = s.replace(old, f'data-es="{b_es}" data-en="{b_en}">{b_es}', 1)
    btn = 'data-es="Explorar Medpedia ↗" data-en="Explore Medpedia ↗">Explorar Medpedia ↗</a>'
    if btn in s:
        href = "examenes/" if lang == "es" else "exams/"
        i = s.find(btn); j = s.rfind('href="https://medpedia.net/"', 0, i)
        if j > 0:
            s = s[:j] + 'href="https://medpedia.net/cuenta/?banco=reumatologia"' + s[j + len('href="https://medpedia.net/"'):]
        s = s.replace(btn, 'data-es="Suscribirse en Medpedia ↗" data-en="Subscribe on Medpedia ↗">Suscribirse en Medpedia ↗</a>'
                      f' <a class="btn" style="background:transparent;border-color:#e1b36c;color:#e1b36c;margin-left:8px" href="{href}" data-es="Examen gratuito" data-en="Free sample exam">Examen gratuito</a>', 1)
    return s


def hero_historico(s, lang):
    """Sustituye el esquema de la articulación por la foto de Philip S. Hench (Lindau, 1960; Willy Pragher, CC BY 3.0 DE)."""
    pre = "" if lang == "es" else "../"
    ficha = "personajes/philip-hench-y-edward-kendall-la-cortisona/" if lang == "es" else "people/" + EN_HENCH + "/"
    s, n = re.subn(r'<svg viewBox="0 0 500 420".*?</svg>',
        f'<img src="{pre}assets/hero-philip-hench-1960.jpg" width="500" height="326" style="display:block;width:100%;height:auto;border-radius:14px;margin:12px 0 14px" '
        + ('alt="Fotografía en blanco y negro de Philip S. Hench en 1960, con traje y corbata, mirando por el visor de una cámara de cine">' if lang == "es"
           else 'alt="Black-and-white photograph of Philip S. Hench in 1960, in suit and tie, looking through the viewfinder of a cine camera">'), s, count=1, flags=re.S)
    assert n == 1, "no encuentro el SVG de la portada"
    reps = [
        ('data-es="ANATOMÍA PARA ENTENDER" data-en="ANATOMY FOR UNDERSTANDING">ANATOMÍA PARA ENTENDER', 'data-es="HISTORIA DE LA REUMATOLOGÍA" data-en="HISTORY OF RHEUMATOLOGY">HISTORIA DE LA REUMATOLOGÍA'),
        ('<span>01 / RHEUMA</span>', '<span>NOBEL 1950</span>'),
        ('data-es="Una articulación. Todo un sistema." data-en="One joint. A whole system.">Una articulación. Todo un sistema.',
         'data-es="Philip S. Hench (1896-1965)" data-en="Philip S. Hench (1896-1965)">Philip S. Hench (1896-1965)'),
        ('data-es="Esquema simplificado original. No es una imagen diagnóstica." data-en="Original simplified schematic. Not a diagnostic image.">Esquema simplificado original. No es una imagen diagnóstica.',
         'data-es="Reumatólogo de la Clínica Mayo. En 1948 trató con cortisona a una paciente con artritis reumatoide y compartió el Nobel de 1950 con Kendall y Reichstein. Foto: Willy Pragher, 1960, Landesarchiv Baden-Württemberg, CC BY 3.0 DE." '
         'data-en="Mayo Clinic rheumatologist. In 1948 he treated a patient with rheumatoid arthritis with cortisone and shared the 1950 Nobel Prize with Kendall and Reichstein. Photo: Willy Pragher, 1960, Landesarchiv Baden-Württemberg, CC BY 3.0 DE.">'
         + ('Reumatólogo de la Clínica Mayo. En 1948 trató con cortisona a una paciente con artritis reumatoide y compartió el Nobel de 1950 con Kendall y Reichstein. Foto: Willy Pragher, 1960, Landesarchiv Baden-Württemberg, CC BY 3.0 DE.' if lang == "es" else
            'Mayo Clinic rheumatologist. In 1948 he treated a patient with rheumatoid arthritis with cortisone and shared the 1950 Nobel Prize with Kendall and Reichstein. Photo: Willy Pragher, 1960, Landesarchiv Baden-Württemberg, CC BY 3.0 DE.')),
    ]
    for a, b in reps:
        assert a in s, a[:40]
        s = s.replace(a, b, 1)
    s = s.replace('<div class="art-caption">', f'<a href="{ficha}" class="art-caption" style="text-decoration:none;color:inherit">', 1)
    i = s.find('class="art-caption"'); j = s.find('</div>', s.find('</span>', i))
    s = s[:j] + '</a>' + s[j + 6:]
    return s


def home(lang, g, allsec):
    s = open(HOME_SRC, encoding="utf-8").read()
    l = L[lang]
    s = hero_historico(s, lang)
    s = bloque_examenes(s, lang)
    rows = catalogo()
    SITE = g["SITE"]
    # --- URL de cada ficha existente
    U = {}
    for ses in ("enfermedades", "diagnostico", "tratamientos", "guias-de-actuacion", "preguntas-frecuentes"):
        U[ses] = _urls(lang, g, ses, None)
    by_title = {r[5]: r[2] for r in rows if r[0] == "enfermedades"}
    m = re.search(r'(<script type="application/json" id="catalogue-data">)(.*?)(</script>)', s, re.S)
    D = json.loads(m.group(2))
    for d in D["diseases"]:
        u = U["enfermedades"].get(by_title.get(d["es"]))
        if u:
            d["u"] = u
    for key, ses in (("labs", "diagnostico"), ("treats", "tratamientos")):
        for i, x in enumerate(D[key], 1):
            u = U[ses].get(f"{i:02d}")
            if u:
                x.append(u)
    for i, x in enumerate(D["guides"]):
        u = U["guias-de-actuacion"].get(f"{GUIDE_MAP[i]:02d}") if i < len(GUIDE_MAP) else None
        if u:
            x.append(u)
    faqu = [U["preguntas-frecuentes"].get(f"{n:02d}") for n in FAQ_MAP]
    s = s[:m.start(2)] + json.dumps(D, ensure_ascii=False) + s[m.end(2):]

    # --- JavaScript: enlaces a las fichas, idioma inicial y botón de idioma
    other_home = "en/" if lang == "es" else "../"
    rep = [
        ("let lang='es'", "let lang=document.documentElement.lang==='en'?'en':'es'"),
        ("const faqs=", f"const FAQU={json.dumps(faqu)};const OTHER_HOME={json.dumps(other_home)};const faqs="),
        ("$('#lang').addEventListener('click',()=>{", "$('#lang').addEventListener('click',()=>{location.href=OTHER_HOME;return;"),
        ("$('#privacy').addEventListener(", "$('#privacy')&&$('#privacy').addEventListener("),
        ("show.length?show.map(d=>`<button type=\"button\" class=\"disease\" data-disease=\"${d.id}\"><small>${esc(grp(d.g)[lang])}</small><strong>${esc(d[lang])}</strong><span class=\"arrow\">${tr('Orientación introductoria ↗','Introductory overview ↗')}</span></button>`)",
         "show.length?show.map(d=>d.u?`<a class=\"disease\" href=\"${d.u}\" style=\"text-decoration:none;color:inherit\"><small>${esc(grp(d.g)[lang])}</small><strong>${esc(d[lang])}</strong><span class=\"arrow\">${tr('Leer la ficha →','Read the article →')}</span></a>`:`<button type=\"button\" class=\"disease\" data-disease=\"${d.id}\"><small>${esc(grp(d.g)[lang])}</small><strong>${esc(d[lang])}</strong><span class=\"arrow\">${tr('Orientación introductoria ↗','Introductory overview ↗')}</span></button>`)"),
        ("<p>${esc(x[2+ix()])}</p></article>`).join('')",
         "<p>${esc(x[2+ix()])}</p>${x[4]?`<a href=\"${x[4]}\" style=\"font-weight:700;font-size:14px\">${tr('Leer la ficha →','Read the article →')}</a>`:''}</article>`).join('')"),
        ("${tr('Leer documento original ↗','Read original document ↗')}</a></article>`)",
         "${tr('Leer documento original ↗','Read original document ↗')}</a>${g[5]?`<br><a href=\"${g[5]}\">${tr('Leer nuestro resumen →','Read our summary →')}</a>`:''}</article>`)"),
        ("$('#faq-list').innerHTML=faqs.map(f=>`<details class=\"disclosure\"><summary>${esc(f[ix()])}</summary><p>${esc(f[2+ix()])}</p></details>`)",
         "$('#faq-list').innerHTML=faqs.map((f,i)=>`<details class=\"disclosure\"><summary>${esc(f[ix()])}</summary><p>${esc(f[2+ix()])}${FAQU[i]?` <a href=\"${FAQU[i]}\">${tr('Respuesta completa →','Full answer →')}</a>`:''}</p></details>`)"),
    ]
    for a, b in rep:
        if a not in s:
            raise SystemExit(f"home: no encuentro «{a[:70]}»")
        s = s.replace(a, b, 1)

    # --- textos que ya no son ciertos cuando hay fichas
    if any(d.get("u") for d in D["diseases"]):
        s = s.replace('data-es="Esta portada incluye el catálogo y orientaciones breves. Las monografías completas, con diagnóstico, tratamiento, seguimiento y bibliografía específica, se desarrollarán por separado." data-en="This home includes the catalogue and brief overviews. Full articles with diagnosis, treatment, follow-up and topic-specific references will be developed separately.">Esta portada incluye el catálogo y orientaciones breves. Las monografías completas, con diagnóstico, tratamiento, seguimiento y bibliografía específica, se desarrollarán por separado.',
                      f'data-es="{L["es"]["disease_note"]}" data-en="{L["en"]["disease_note"]}">{L["es"]["disease_note"]}')
        s = s.replace('Cada entrada abre una orientación introductoria." data-en="From common conditions to systemic autoimmunity. Search in either language and filter by area. Each entry opens a brief introductory overview.">',
                      'Cada entrada abre su ficha." data-en="From common conditions to systemic autoimmunity. Search in either language and filter by area. Each entry opens its article.">')
        s = s.replace('Cada entrada abre una orientación introductoria.</p>', 'Cada entrada abre su ficha.</p>')
    base_es = "" if lang == "es" else "../"
    lp = "" if lang == "es" else ""

    def sec_url(i):
        es, en = g["SECTIONS"]["es"][i], g["SECTIONS"]["en"][i]
        if lang == "es":
            return f"{es[0]}/"
        return f"{en[0]}/" if allsec.get(en[0]) else f"../{es[0]}/"
    secs = g["SECTIONS"][lang]
    counts = [len(g["ALLSEC_ES"].get(g["SECTIONS"]["es"][i][0], [])) for i in range(len(secs))]
    idx = {s_[0]: i for i, s_ in enumerate(g["SECTIONS"]["es"])}
    if allsec and any(counts):
        cards = "".join(f'<a class="card" href="{sec_url(i)}" style="text-decoration:none;color:inherit"><span class="tag">{esc(x[1])} · {counts[i]} {l["n"]}</span><h3 style="margin-top:12px">{esc(x[2])}</h3><p>{esc(x[3][:170].rsplit(" ", 1)[0])}…</p></a>'
                        for i, x in enumerate(secs) if counts[i])
        topics = "temas/" if lang == "es" else "topics/"
        evf = os.path.join(g["SRC"], "eventos.json")
        if os.path.exists(evf):
            ev = [e for e in json.load(open(evf, encoding="utf-8")) if e.get("inicio") and (e.get("fin") or e["inicio"]) >= g["TODAY"]]
            ev.sort(key=lambda e: e["inicio"])
            prox = "".join(f'<li style="margin:4px 0"><b>{esc(_fechas(lang, e["inicio"], e.get("fin")))}</b> · {esc(e["nombre"])}</li>' for e in ev[:3])
            es_ = lang == "es"
            cards += (f'<a class="card" href="{"congresos/" if es_ else "congresses/"}" style="text-decoration:none;color:inherit"><span class="tag">{"Agenda · se actualiza cada semana" if es_ else "Calendar · updated weekly"}</span>'
                      f'<h3 style="margin-top:12px">{"Congresos de reumatología" if es_ else "Rheumatology congresses"}</h3><ul style="padding-left:18px;margin:8px 0 0;font-size:14px">{prox}</ul></a>')
        block = (f'<section class="section" id="explorar"><div class="wrap"><div class="section-head"><div><div class="eyebrow">{l["explore_e"]}</div><h2>{l["explore_h"]}</h2></div>'
                 f'<p>{l["explore_p"]} <a href="{topics}">{l["alltopics"]}</a></p></div><div class="grid three">{cards}</div></div></section>\n')
        s = s.replace('<section class="section alt" id="historia">', block + '<section class="section alt" id="historia">', 1)
        # historia y novedades
        if counts[idx["personajes"]]:
            a = 'Una futura sección para recorrer los hitos, los personajes y la experiencia de vivir con una enfermedad reumática." data-en="A future section exploring milestones, people and the experience of living with rheumatic disease.">Una futura sección para recorrer los hitos, los personajes y la experiencia de vivir con una enfermedad reumática.'
            b = f'{L["es"]["hist"]}" data-en="{L["en"]["hist"]}">{L["es"]["hist"]}'
            if a in s:
                i = s.find(a) + len(a)
                j = s.find("</", i)
                s = s.replace(a, b, 1)
                k = s.find("</p>", s.find(b)) + 4 if s.find("</p>", s.find(b)) >= 0 else -1
                if k > 3:
                    s = s[:k] + f'<p><a class="btn secondary" href="{sec_url(idx["personajes"])}">{l["hist_a"]}</a></p>' + s[k:]
        if counts[idx["novedades"]]:
            i = s.find('data-es="Nuevas dianas, terapias celulares')
            k = s.find("</p>", i) + 4
            if i > 0:
                s = s[:k] + f'<p><a href="{sec_url(idx["novedades"])}">{l["nov_a"]}</a></p>' + s[k:]

    # --- pie: enlaces reales del proyecto
    proj = g["PROJECT"][lang]
    plinks = "".join(f'<li><a href="{u}/">{esc(n)}</a></li>' for u, n in proj if os.path.exists(os.path.join(g["SRC"], lang, "pages", u + ".md")))
    a = s.find('<div><h3 data-es="Proyecto" data-en="Project">Proyecto</h3><ul>')
    if a >= 0:
        b = s.find("</ul>", a)
        s = s[:a] + f'<div><h3 data-es="Proyecto" data-en="Project">Proyecto</h3><ul>{plinks}<li><a href="https://medpedia.net/" data-es="Formación en Medpedia ↗" data-en="Learning on Medpedia ↗">Formación en Medpedia ↗</a></li>' + s[b:]
    s = s.replace('<a href="#guias" data-es="Guías originales" data-en="Original guidelines">Guías originales</a></li></ul>',
                  f'<a href="#guias" data-es="Guías originales" data-en="Original guidelines">Guías originales</a></li><li><a href="{"temas/" if lang == "es" else "topics/"}">{l["topics"]}</a></li></ul>')
    s = s.replace('data-es="Portada inicial · 30 noviembre 2026 · ES / EN" data-en="Initial home · 30 November 2026 · ES / EN">Portada inicial · 30 noviembre 2026 · ES / EN',
                  'data-es="Actualizado el 30 de noviembre de 2026 · ES / EN" data-en="Updated 30 November 2026 · ES / EN">Actualizado el 30 de noviembre de 2026 · ES / EN')

    # --- cabecera: idioma, canonical, hreflang, favicon
    url = SITE + ("en/" if lang == "en" else "")
    head_extra = (f'<link rel="alternate" hreflang="es" href="{SITE}"><link rel="alternate" hreflang="en" href="{SITE}en/"><link rel="alternate" hreflang="x-default" href="{SITE}">'
                  f'<link rel="icon" href="{"" if lang == "es" else "../"}assets/favicon.svg" type="image/svg+xml">'
                  f'<meta property="og:image" content="{SITE}assets/og-rheumatopedia.jpg"><meta name="twitter:card" content="summary_large_image">')
    s = s.replace('<link rel="canonical" href="https://rheumatopedia.com/">', f'<link rel="canonical" href="{url}">{head_extra}', 1)
    s = s.replace('<meta property="og:url" content="https://rheumatopedia.com/">', f'<meta property="og:url" content="{url}">', 1)
    if lang == "en":
        s = s.replace('<html lang="es">', '<html lang="en">', 1)
        s = re.sub(r"<title>.*?</title>", f"<title>{esc(l['title'])}</title>", s, count=1)
        s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(l["desc"])}">', s, count=1)
        s = s.replace('<meta property="og:title" content="Rheumatopedia · Reumatología y autoinmunidad">', '<meta property="og:title" content="Rheumatopedia · Rheumatology and autoimmunity">')
        s = s.replace('<meta property="og:description" content="Enfermedades reumáticas, pruebas, tratamientos, guías y aprendizaje. Español e inglés.">', '<meta property="og:description" content="Rheumatic conditions, tests, treatments, guidelines and learning. Spanish and English.">')
        # texto estático ya traducido (para buscadores y sin JavaScript)
        s = re.sub(r'(<(\w+)\b[^>]*?data-es="[^"]*" data-en="([^"]*)"[^>]*>)([^<]*)(</\2>)', lambda m_: m_.group(1) + m_.group(3) + m_.group(5), s)
        s = s.replace('<button id="lang" class="lang" lang="en" aria-label="Read in English">EN</button>', '<button id="lang" class="lang" lang="es" aria-label="Leer en español">ES</button>')
        # rutas de assets y fichas desde /en/
    s = s.replace("</body>", "</body>", 1)
    g["write"]("en/" if lang == "en" else "", s)
    g.get("search_home", None)


# ---------- Congresos / Congresses ----------
MES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
TIPO = {"es": {"internacional": "Internacional", "europeo": "Europa", "americano": "América", "nacional": "Nacional", "asia-pacifico": "Asia-Pacífico", "especializado": "Especializado"},
        "en": {"internacional": "International", "europeo": "Europe", "americano": "Americas", "nacional": "National", "asia-pacifico": "Asia-Pacific", "especializado": "Specialist"}}


def _fechas(lang, a, b):
    import datetime as dt
    if not a:
        return "Fecha por anunciar" if lang == "es" else "Dates to be announced"
    A = dt.date.fromisoformat(a); B = dt.date.fromisoformat(b or a)
    m = MES[lang]
    if lang == "es":
        if A == B: return f"{A.day} de {m[A.month-1]} de {A.year}"
        if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} de {m[A.month-1]} de {A.year}"
        if A.year == B.year: return f"{A.day} de {m[A.month-1]} - {B.day} de {m[B.month-1]} de {A.year}"
        return f"{A.day} de {m[A.month-1]} de {A.year} - {B.day} de {m[B.month-1]} de {B.year}"
    if A == B: return f"{A.day} {m[A.month-1]} {A.year}"
    if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} {m[A.month-1]} {A.year}"
    if A.year == B.year: return f"{A.day} {m[A.month-1]} - {B.day} {m[B.month-1]} {A.year}"
    return f"{A.day} {m[A.month-1]} {A.year} - {B.day} {m[B.month-1]} {B.year}"


def congresos(lang, g, search):
    import datetime as dt
    f = os.path.join(g["SRC"], "eventos.json")
    if not os.path.exists(f):
        return
    esc = g["esc"]
    ev = json.load(open(f, encoding="utf-8"))
    hoy = g["TODAY"]
    ev = [e for e in ev if not e.get("fin") or e["fin"] >= hoy]
    ev.sort(key=lambda e: (e.get("inicio") or "9999", e["nombre"]))
    lp = "en/" if lang == "en" else ""
    path = lp + ("congresos/" if lang == "es" else "congresses/")
    es = lang == "es"
    title = "Congresos de reumatología" if es else "Rheumatology congresses"
    desc = ("Calendario de congresos y reuniones internacionales de reumatología: EULAR, ACR Convergence, SER, BSR, APLAR, PANLAR y congresos de lupus, vasculitis, esclerosis sistémica, artrosis, osteoporosis y reumatología pediátrica. Se actualiza cada semana."
            if es else "Calendar of international rheumatology congresses and meetings: EULAR, ACR Convergence, SER, BSR, APLAR, PANLAR and meetings on lupus, vasculitis, systemic sclerosis, osteoarthritis, osteoporosis and paediatric rheumatology. Updated every week.")
    tipos = []
    cards, ld, cur = [], [], None
    for i, e in enumerate(ev):
        t = e.get("tipo", "internacional")
        if t not in tipos: tipos.append(t)
        ym = (e.get("inicio") or "")[:7]
        if ym != cur:
            cur = ym
            if ym:
                y, mth = int(ym[:4]), int(ym[5:7])
                h = (f"{MES[lang][mth-1].capitalize()} {y}" if es else f"{MES[lang][mth-1]} {y}")
            else:
                h = "Fecha por anunciar" if es else "Dates to be announced"
            cards.append(f'<h2 class="ev-mes" data-ym="{ym}">{esc(h)}</h2>')
        lugar = ", ".join(x for x in [e.get("ciudad", ""), e.get("pais_" + lang, "")] if x)
        tema = e.get("tema_" + lang, "")
        mod = e.get("modalidad", "")
        modl = {"presencial": ("Presencial", "In person"), "híbrido": ("Híbrido", "Hybrid"), "hibrido": ("Híbrido", "Hybrid"), "online": ("En línea", "Online")}.get(mod, ("", ""))[0 if es else 1]
        aviso = "" if e.get("verificado", True) else (' <span class="ev-tag">' + ("pendiente de confirmar" if es else "to be confirmed") + "</span>")
        cards.append(f'''<article class="card ev" data-fin="{e.get('fin') or ''}" data-ym="{ym}" data-tipo="{t}">
<p class="ev-fecha">{esc(_fechas(lang, e.get('inicio'), e.get('fin')))}{aviso}</p>
<h3>{f'<a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["nombre"])}</a>' if e.get("url") else esc(e["nombre"])}</h3>
<p class="ev-meta">{esc(e.get('org', ''))}{' · ' if e.get('org') and lugar else ''}{esc(lugar)}{' · ' + modl if modl else ''} · <span class="ev-tipo">{esc(TIPO[lang].get(t, t))}</span></p>
{f'<p class="ev-tema">{esc(tema)}</p>' if tema else ''}</article>''')
        if e.get("inicio"):
            ld.append({"@type": "Event", "name": e["nombre"], "startDate": e["inicio"], "endDate": e.get("fin") or e["inicio"],
                       "eventAttendanceMode": "https://schema.org/" + ("MixedEventAttendanceMode" if mod.startswith("h") else "OnlineEventAttendanceMode" if mod == "online" else "OfflineEventAttendanceMode"),
                       "eventStatus": "https://schema.org/EventScheduled", "url": e.get("url") or "",
                       "location": {"@type": "Place", "name": lugar or e["nombre"], "address": lugar or ""},
                       "organizer": {"@type": "Organization", "name": e.get("org", ""), "url": e.get("url") or ""}})
    orden = ["internacional", "europeo", "americano", "asia-pacifico", "nacional", "especializado"]
    tipos.sort(key=lambda t: orden.index(t) if t in orden else 99)
    chips = '<button class="chip ev-f on" data-t="">' + ("Todos" if es else "All") + "</button>" + "".join(
        f'<button class="chip ev-f" data-t="{t}">{esc(TIPO[lang].get(t, t))}</button>' for t in tipos)
    upd = g["TODAY"]
    nota = (f"Fechas tomadas de las webs oficiales de cada congreso; las marcadas «pendiente de confirmar» proceden de otras fuentes. La lista se revisa cada semana (última revisión: {_fechas('es', upd, upd)}). Confirma siempre fechas, sede e inscripción en la web del congreso. Rheumatopedia no organiza ni patrocina estos eventos."
            if es else f"Dates taken from each congress's official website; those marked «to be confirmed» come from other sources. The list is reviewed every week (last review: {_fechas('en', upd, upd)}). Always confirm dates, venue and registration on the congress website. Rheumatopedia does not organise or sponsor these events.")
    body = f'''<header class="phead wrap"><span class="eyebrow">{"Agenda" if es else "Calendar"}</span><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p></header>
<style>.ev-filtros{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}.ev-f{{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card,#fff);color:var(--ink);cursor:pointer}}.ev-f.on{{background:var(--accent);color:#fff;border-color:var(--accent)}}.ev-mes{{font-size:22px;margin:28px 0 12px}}.ev{{margin:0 0 12px;padding:18px 20px}}.ev h3{{margin:4px 0 6px;font-size:20px}}.ev-fecha{{margin:0;font-weight:700;color:var(--gold);font-size:14px;letter-spacing:.3px}}.ev-meta,.ev-tema{{margin:0;color:var(--muted,#55706b);font-size:15px}}.ev-tema{{margin-top:6px}}.ev-tag{{font-weight:600;color:#8a5a14;background:#f6ecd9;border-radius:8px;padding:1px 8px;font-size:12px;margin-left:6px}}</style>
<section class="wrap narrow section" style="padding-top:0">
<div class="ev-filtros" role="group" aria-label="{"Filtrar por ámbito" if es else "Filter by scope"}">{chips}</div>
<div id="ev-lista">{"".join(cards)}</div>
<p class="mini" id="ev-vacio" hidden>{"No hay congresos próximos en este filtro." if es else "No upcoming congresses for this filter."}</p>
<p class="mini" style="margin-top:24px">{esc(nota)}</p>
</section>
<script>(function(){{var hoy=new Date().toISOString().slice(0,10),t='';function f(){{var vis={{}},n=0;document.querySelectorAll('.ev').forEach(function(a){{var ok=(!a.dataset.fin||a.dataset.fin>=hoy)&&(!t||a.dataset.tipo===t);a.hidden=!ok;if(ok){{vis[a.dataset.ym]=1;n++;}}}});document.querySelectorAll('.ev-mes').forEach(function(h){{h.hidden=!vis[h.dataset.ym];}});document.getElementById('ev-vacio').hidden=n>0;}}document.querySelectorAll('.ev-f').forEach(function(b){{b.addEventListener('click',function(){{t=b.dataset.t;document.querySelectorAll('.ev-f').forEach(function(x){{x.classList.toggle('on',x===b);}});f();}});}});f();}})();</script>'''
    extra = {"mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": x} for i, x in enumerate(ld)]}}
    html_ = g["page"](lang, path, title, desc, body, ldtype="CollectionPage", extra_ld=extra)
    g["write"](path, html_)
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": "congresos eventos EULAR ACR" if es else "congresses events EULAR ACR", "n": " ".join(e["nombre"] for e in ev)[:400]})
