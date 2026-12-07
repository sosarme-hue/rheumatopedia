#!/usr/bin/env python3
"""Rheumatopedia · generador estático (misma base que Microbiolopedia, Cardiolopedia, Neurolopedia, Hormonapedia y Oncolopedia).

Uso: python3 build.py  ->  escribe la web en dist/
Contenido en src/es/<sección>/NN-slug.md (cabecera --- clave: valor ---).
Imágenes: assets/img/<clave>.jpg con sus créditos en src/imagenes.json.
"""
import sys, html, json, os, re, runpy, shutil
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "dist")
SITE = "https://rheumatopedia.com/"
import datetime as _dt
TODAY = os.environ.get("GX_HOY") or _dt.date.today().isoformat()
FECHA_FICHAS = "2026-11-30"  # fecha de revisión de las fichas que no tienen «updated»
MAIL = "partenopides@gmail.com"
V = "1"
NAME = "Rheumatopedia"

# ----- secciones: (slug, menú, título, descripción, imagen de la tarjeta) -----
SECTIONS = {
    "es": [
        ("enfermedades", "Enfermedades", "Enfermedades reumáticas y autoinmunes", "Artritis reumatoide, artritis psoriásica y espondiloartritis, lupus, Sjögren, esclerosis sistémica y miositis, vasculitis, gota y cristales, enfermedades autoinflamatorias, artrosis y columna, osteoporosis, tendones y partes blandas, fibromialgia, reumatología pediátrica y las conexiones con ojo, pulmón y riñón: 79 enfermedades en 10 áreas.", "e"),
        ("sintomas", "Síntomas", "Síntomas: qué pueden ser", "Dolor e hinchazón articular, rigidez matutina, dolor de espalda, hombro, rodilla y manos, dolor generalizado y fatiga, sequedad de ojos y boca, debilidad muscular, fiebre recurrente y lesiones de la piel: causas, señales de alarma y cuándo consultar.", "s"),
        ("diagnostico", "Pruebas", "Diagnóstico, laboratorio e imagen", "PCR y VSG, factor reumatoide y anti-CCP, ANA y ENA, anti-ADN y complemento, ANCA, antifosfolípidos, anticuerpos de miositis, HLA-B27, urato y líquido sinovial, ecografía, radiografía y resonancia, densitometría, capilaroscopia, biopsias y cribado antes de la inmunosupresión.", "d"),
        ("tratamientos", "Tratamientos", "Tratamientos en reumatología", "Ejercicio y fisioterapia, analgésicos y AINE, glucocorticoides, FAME convencionales, biológicos y biosimilares, inhibidores de JAK, inmunosupresores, tratamiento de la gota y de la osteoporosis, infiltraciones, dolor y sueño, cirugía y rehabilitación.", "t"),
        ("farmacos", "Fármacos", "Fármacos reumatológicos", "Metotrexato, hidroxicloroquina, leflunomida y sulfasalazina, anti-TNF, anti-IL-6, anti-IL-17 y anti-IL-23, rituximab y abatacept, belimumab y anifrolumab, anti-IL-1, inmunosupresores, colchicina, alopurinol y febuxostat, bisfosfonatos, denosumab y anabólicos óseos.", "f"),
        ("guias-de-actuacion", "Guías", "Guías de actuación en reumatología", "Las guías clínicas más importantes de la especialidad, explicadas a fondo con sus ediciones vigentes (EULAR, ACR, SER, BSR, NICE, ASAS, GRAPPA, KDIGO, SEIOMM): algoritmos, escalones de tratamiento, cuándo derivar y errores frecuentes.", "g"),
        ("escalas-y-valores", "Escalas", "Escalas, índices y valores de referencia", "DAS28, CDAI y SDAI, ASDAS y BASDAI, DAPSA, SLEDAI y BILAG, HAQ, FRAX y T-score, criterios de clasificación y valores de referencia: qué miden, cómo se calculan y sus límites.", "v"),
        ("vivir-con-una-enfermedad-reumatica", "Vivir", "Vivir, moverse y cuidarse", "Ejercicio con un plan, embarazo y lactancia, vacunas e infecciones, trabajo y autonomía, corazón y metabolismo, infancia y transición, alimentación, sueño y ánimo, brotes y viajes.", "c"),
        ("novedades", "Novedades", "Novedades y avances", "Terapia CAR-T en lupus, nuevas dianas, nefritis lúpica, síndrome VEXAS, prevención de la artritis reumatoide, inteligencia artificial, seguridad de los inhibidores de JAK y nuevos tratamientos para la artrosis, con sus ensayos y su estado de aprobación.", "n"),
        ("personajes", "Personajes", "Las personas detrás de la reumatología", "De Landré-Beauvais y Garrod a Kaposi, Hench y Kendall, Hargraves, Sjögren, Behçet, Kawasaki, Still y Hughes.", "p"),
        ("preguntas-frecuentes", "Preguntas", "Preguntas frecuentes", "Respuestas cortas y claras: ANA positivo, artrosis o artritis, fibromialgia, dejar los corticoides, el tiempo y el reuma, olvidos de metotrexato, alcohol, urgencias por dolor articular y herencia.", "q"),
    ],
    "en": [
        ("conditions", "Conditions", "Rheumatic and autoimmune conditions", "Rheumatoid arthritis, psoriatic arthritis and spondyloarthritis, lupus, Sjögren disease, systemic sclerosis and myositis, vasculitis, gout and crystal disease, autoinflammatory conditions, osteoarthritis and the spine, osteoporosis, tendons and soft tissues, fibromyalgia, paediatric rheumatology and links with the eye, lung and kidney: 79 conditions in 10 areas.", "e"),
        ("symptoms", "Symptoms", "Symptoms: what they might mean", "Joint pain and swelling, morning stiffness, back, shoulder, knee and hand pain, widespread pain and fatigue, dry eyes and mouth, muscle weakness, recurrent fever and skin rashes: causes, warning signs and when to see a doctor.", "s"),
        ("diagnosis", "Tests", "Diagnosis, laboratory and imaging", "CRP and ESR, rheumatoid factor and anti-CCP, ANA and ENA, anti-dsDNA and complement, ANCA, antiphospholipid antibodies, myositis antibodies, HLA-B27, urate and synovial fluid, ultrasound, X-ray and MRI, DXA, capillaroscopy, biopsies and screening before immunosuppression.", "d"),
        ("treatments", "Treatments", "Treatments in rheumatology", "Exercise and physiotherapy, analgesics and NSAIDs, glucocorticoids, conventional DMARDs, biologics and biosimilars, JAK inhibitors, immunosuppressants, gout and osteoporosis treatment, injections, pain and sleep, surgery and rehabilitation.", "t"),
        ("medicines", "Medicines", "Rheumatology medicines", "Methotrexate, hydroxychloroquine, leflunomide and sulfasalazine, anti-TNF, anti-IL-6, anti-IL-17 and anti-IL-23, rituximab and abatacept, belimumab and anifrolumab, anti-IL-1, immunosuppressants, colchicine, allopurinol and febuxostat, bisphosphonates, denosumab and bone-building medicines.", "f"),
        ("treatment-guides", "Guidelines", "Rheumatology treatment guidelines", "The key guidelines of the specialty, explained in depth from their current editions (EULAR, ACR, SER, BSR, NICE, ASAS, GRAPPA, KDIGO): algorithms, treatment steps, when to refer and common mistakes.", "g"),
        ("scores-and-values", "Scores", "Scores, indices and reference values", "DAS28, CDAI and SDAI, ASDAS and BASDAI, DAPSA, SLEDAI and BILAG, HAQ, FRAX and T-score, classification criteria and reference values: what they measure, how they are calculated and their limits.", "v"),
        ("living-well", "Living", "Live, move and look after yourself", "Exercise with a plan, pregnancy and breastfeeding, vaccines and infections, work and independence, heart and metabolism, childhood and transition, diet, sleep and mood, flares and travel.", "c"),
        ("advances", "Advances", "News and advances", "CAR-T therapy in lupus, new targets, lupus nephritis, VEXAS syndrome, preventing rheumatoid arthritis, artificial intelligence, JAK inhibitor safety and new osteoarthritis treatments, with their trials and approval status.", "n"),
        ("people", "People", "The people behind rheumatology", "From Landré-Beauvais and Garrod to Kaposi, Hench and Kendall, Hargraves, Sjögren, Behçet, Kawasaki, Still and Hughes.", "p"),
        ("faq", "FAQ", "Frequently asked questions", "Short, clear answers: a positive ANA, osteoarthritis or arthritis, fibromyalgia, stopping steroids, weather and joints, missed methotrexate, alcohol, joint pain and A&E, and inheritance.", "q"),
    ],
}
EXTRA = {"es": [("examenes", "Exámenes"), ("congresos", "Congresos"), ("blog", "Blog")], "en": [("exams", "Exams"), ("congresses", "Congresses"), ("blog", "Blog")]}
PROJECT = {
    "es": [("quien-esta-detras", "Quién está detrás"), ("enfoque-editorial", "Enfoque editorial"), ("fuentes", "Fuentes"), ("aviso-legal", "Aviso legal"), ("privacidad", "Privacidad"), ("cookies", "Cookies")],
    "en": [("about", "About"), ("editorial-approach", "Editorial approach"), ("sources", "Sources"), ("legal-notice", "Legal notice"), ("privacy", "Privacy"), ("cookies", "Cookies")],
}
MEGA = {
    "es": [("Salud", ["enfermedades", "sintomas", "diagnostico", "escalas-y-valores"]),
           ("Tratar", ["tratamientos", "farmacos", "guias-de-actuacion", "novedades"]),
           ("Vivir y aprender", ["vivir-con-una-enfermedad-reumatica", "preguntas-frecuentes", "personajes", "blog", "examenes", "congresos"])],
    "en": [("Health", ["conditions", "symptoms", "diagnosis", "scores-and-values"]),
           ("Treat", ["treatments", "medicines", "treatment-guides", "advances"]),
           ("Live and learn", ["living-well", "faq", "people", "blog", "exams", "congresses"])],
}
TOPNAV = {"es": ["enfermedades", "sintomas", "diagnostico", "tratamientos", "guias-de-actuacion", "vivir-con-una-enfermedad-reumatica", "blog"],
          "en": ["conditions", "symptoms", "diagnosis", "treatments", "treatment-guides", "living-well", "blog"]}
PAIR = {"": "", "quien-esta-detras/": "about/", "enfoque-editorial/": "editorial-approach/", "aviso-legal/": "legal-notice/",
        "privacidad/": "privacy/", "cookies/": "cookies/", "fuentes/": "sources/", "examenes/": "exams/", "congresos/": "congresses/", "temas/": "topics/", "blog/": "blog/", "buscar/": "search/"}
for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
    PAIR[a + "/"] = b + "/"

T = {
    "es": dict(skip="Saltar al contenido", menu="Menú", other="EN", other_full="English", otherlang="en", tagline="Comprender el dolor. Preservar el movimiento.",
               desc="Enciclopedia de reumatología, autoinmunidad y salud musculoesquelética en castellano: artritis, lupus, vasculitis, gota, artrosis, osteoporosis, fibromialgia, síntomas, pruebas, tratamientos, fármacos, guías y vida diaria. Con fuentes y escrita por un médico.",
               foot="Reumatología, autoinmunidad y salud musculoesquelética. Información educativa para comprender, preguntar y decidir con tu equipo sanitario. No ofrece diagnóstico ni consejo médico individual.",
               help="¿Articulaciones hinchadas, rigidez por la mañana que dura más de media hora, dolor de espalda que mejora al moverte o un análisis alterado? Habla con tu <b>médico de familia</b>. No cambies ni suspendas tu medicación por tu cuenta. Ante una articulación caliente y muy dolorosa con fiebre, pérdida de visión con dolor de cabeza nuevo o debilidad brusca, llama al <b>112</b>. <a href=\"@@BASE@@preguntas-frecuentes/cuando-ir-a-urgencias-por-dolor-articular/\" style=\"display:inline\">Cuándo ir a urgencias</a>",
               sec="Secciones", proj="Proyecto", net="Red de webs", read="Leer →", upd="Actualizado", refs="Fuentes",
               err="¿Has visto un error? Escríbenos a", by="Texto: Alejandro Rosàs, médico de familia",
               author="Creada por Alejandro Rosàs, médico de familia con más de 38 años de experiencia en atención primaria, especialista en Medicina Preventiva y Salud Pública (col. 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Contenido bajo licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, salvo las imágenes, que conservan la licencia indicada en cada una',
               more="En esta sección", home="Inicio", explore="Explorar", alltopics="Todos los temas →", toc="En este artículo",
               disclaimer="Información educativa con fuentes. No sustituye la valoración de un profesional sanitario. No inicies, cambies ni suspendas tu medicación sin consultarlo. Ante una articulación caliente y muy dolorosa con fiebre, pérdida de visión o debilidad brusca, llama al 112.",
               posts="Entradas recientes", allposts="Todas las entradas", locale="es_ES"),
    "en": dict(skip="Skip to content", menu="Menu", other="ES", other_full="Español", otherlang="es", tagline="Understand pain. Preserve movement.",
               desc="An encyclopedia of rheumatology, autoimmunity and musculoskeletal health: arthritis, lupus, vasculitis, gout, osteoarthritis, osteoporosis, fibromyalgia, symptoms, tests, treatments, medicines, guidelines and daily life. Sourced, written by a doctor.",
               foot="Rheumatology, autoimmunity and musculoskeletal health. Educational information to help you understand, ask and decide with your healthcare team. It does not provide diagnosis or individual medical advice.",
               help="Swollen joints, morning stiffness lasting more than half an hour, back pain that improves with movement or an abnormal blood test? Talk to your <b>family doctor</b>. Do not change or stop your medicines on your own. For a hot, very painful joint with fever, loss of vision with a new headache or sudden weakness, call <b>emergency services</b> at once. <a href=\"@@BASE@@faq/when-should-joint-pain-send-me-to-a-e/\" style=\"display:inline\">When to go to A&amp;E</a>",
               sec="Sections", proj="Project", net="Sister sites", read="Read →", upd="Updated", refs="Sources",
               err="Spotted a mistake? Write to", by="Text: Alejandro Rosàs, family physician",
               author="Created by Alejandro Rosàs, a family physician with over 38 years in primary care and a specialist in Preventive Medicine and Public Health (licence 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Content licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, except images, which keep the licence shown on each',
               more="In this section", home="Home", explore="Explore", alltopics="All topics →", toc="In this article",
               disclaimer="Educational information with sources. It does not replace advice from a health professional. Do not start, change or stop your medicines without advice. For a hot, very painful joint with fever, loss of vision or sudden weakness, call emergency services.",
               posts="Latest posts", allposts="All posts", locale="en_GB"),
}
NETWORK = [("Medpedia", "https://medpedia.net"), ("Medicapedia", "https://medicapedia.org"), ("Farmacos.ai", "https://farmacos.ai"), ("Microbiolopedia", "https://microbiolopedia.com"), ("Gastroenteropedia", "https://gastroenteropedia.com"), ("Oncolopedia", "https://oncolopedia.com"), ("Hormonapedia", "https://hormonapedia.com"), ("Uronephropedia", "https://uronephropedia.com"), ("Pulmonopedia", "https://pulmonopedia.com"), ("Cardiolopedia", "https://cardiolopedia.com"), ("Neurolopedia", "https://neurolopedia.com"),
           ("Geneticapedia", "https://geneticapedia.com"), ("Psycholopedia", "https://psycholopedia.com"), ("Enciclopedias.si", "https://enciclopedias.si")]
MONTHS = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def fdate(d, lang):
    y, m, dd = d[:4], int(d[5:7]), int(d[8:10])
    return f"{dd} de {MONTHS[m-1]} de {y}" if lang == "es" else f"{dd} {MONTHS_EN[m-1]} {y}"


esc = html.escape


def prefix(path):
    d = path.count("/")
    return "./" if d == 0 else "../" * d


AVAIL = {"es": None, "en": None}


def avail(lang):
    if AVAIL[lang] is None:
        a = set()
        for s in SECTIONS[lang]:
            d = os.path.join(SRC, lang, s[0])
            if os.path.isdir(d) and any(f.endswith(".md") for f in os.listdir(d)):
                a.add(s[0])
        if os.path.exists(os.path.join(SRC, lang, "datos.py")):
            a.update(u for u, _ in EXTRA[lang] if u != "blog")
        bd = os.path.join(SRC, lang, "blog")
        if os.path.isdir(bd) and any(f.endswith(".md") for f in os.listdir(bd)):
            a.add("blog")
        if os.path.exists(os.path.join(SRC, "eventos.json")):
            a.add("congresos" if lang == "es" else "congresses")
        if os.path.exists(os.path.join(SRC, "examenes.ok")):
            a.add("examenes" if lang == "es" else "exams")
        AVAIL[lang] = a
    return AVAIL[lang]


def label(lang, slug):
    for s in SECTIONS[lang]:
        if s[0] == slug:
            return s[1]
    for u, n in EXTRA[lang]:
        if u == slug:
            return n
    return slug


def nav(lang, r):
    base = r + ("en/" if lang == "en" else "")
    t = T[lang]
    tops = list(TOPNAV[lang])
    if lang == "en" and not any(u in avail("en") for u in tops):
        # La versión inglesa aún no tiene secciones: el menú lleva a las secciones en español
        es_of = {s[0]: e[0] for s, e in zip(SECTIONS["en"], SECTIONS["es"])}
        es_of.update({u: e for (u, _), (e, _) in zip(EXTRA["en"], EXTRA["es"])})
        items = "".join(f'<a class="mtop" href="{r}{es_of[u]}/" hreflang="es" title="In Spanish">{esc(label(lang, u))}</a>' for u in tops)
        cols = "".join(f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>' + "".join(f'<li><a href="{r}{es_of[u]}/" hreflang="es">{esc(label(lang, u))} <small>(ES)</small></a></li>' for u in slugs) + '</ul></div>' for h, slugs in MEGA[lang])
        cols += f'<div class="mcol"><p class="mh">Project</p><ul><li><a href="{base}about/">About</a></li><li><a href="{base}editorial-approach/">Editorial approach</a></li></ul></div>'
        return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
                f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall">The full encyclopedia is currently in Spanish. <a href="{r}temas/" hreflang="es">All topics (ES)</a></p></div>')
    items = "".join(f'<a class="mtop" href="{base}{u}/">{esc(label(lang, u))}</a>' for u in tops if u in avail(lang))
    cols = ""
    for h, slugs in MEGA[lang]:
        lis = "".join(f'<li><a href="{base}{u}/">{esc(label(lang, u))}</a></li>' for u in slugs if u in avail(lang))
        if lis:
            cols += f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>{lis}</ul></div>'
    if not cols:
        return items
    return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
            f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall"><a href="{base}{"temas" if lang == "es" else "topics"}/">{t["alltopics"]}</a></p></div>')


def page(lang, path, title, desc, body, *, ldtype="WebPage", extra_ld=None, full_title=False, alt=None, og_type="website", og_img=None):
    t = T[lang]
    r = prefix(path)
    base = r + ("en/" if lang == "en" else "")
    url = SITE + path
    if alt is None:
        rel = path[3:] if lang == "en" else path
        if lang == "es":
            alt = ("en/" + PAIR[rel]) if rel in PAIR else None
            seg = PAIR.get(rel, "").strip("/").split("/")[0]
            proj = [u for u, _ in PROJECT["en"]]
            if alt and seg and seg not in avail("en") and seg not in proj and seg != "topics":
                alt = None
        else:
            inv = {v: k for k, v in PAIR.items()}
            alt = inv.get(rel)
    es_url, en_url = (path, alt) if lang == "es" else (alt, path)
    hreflang = ""
    if es_url is not None and en_url is not None:
        hreflang = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_url}"><link rel="alternate" hreflang="en" href="{SITE}{en_url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_url}">')
    other_href = r + (en_url if lang == "es" else es_url) if (es_url is not None and en_url is not None) else r + ("en/" if lang == "es" else "")
    has_pair = es_url is not None and en_url is not None
    lang_title = t['other_full'] if has_pair else ("English: esta página solo existe en español; el enlace lleva a la portada en inglés" if lang == "es" else "Español: this page is only in English; the link goes to the Spanish home page")
    ft = title if full_title else f"{title} · {NAME}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "#org", "name": NAME, "url": SITE, "logo": SITE + "assets/favicon.svg"},
        {"@type": "WebSite", "@id": SITE + "#web", "name": NAME, "url": SITE, "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "#org"}},
        dict({"@type": ldtype, "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
              "isPartOf": {"@id": SITE + "#web"}, "dateModified": TODAY}, **(extra_ld or {}))]}
    sections_links = "".join(f'<a href="{base}{s[0]}/">{esc(s[1])}</a>' for s in SECTIONS[lang] if s[0] in avail(lang)) + "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in EXTRA[lang] if u in avail(lang))
    if lang == "en" and not sections_links:
        sections_links = "".join(f'<a href="{r}{es[0]}/" hreflang="es">{esc(en[1])} <small>(ES)</small></a>' for es, en in zip(SECTIONS["es"], SECTIONS["en"])) + "".join(f'<a href="{r}{es}/" hreflang="es">{esc(n)} <small>(ES)</small></a>' for (es, _), (_, n) in zip(EXTRA["es"], EXTRA["en"]))
    proj_links = "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in PROJECT[lang])
    net_links = "".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in NETWORK)
    rss = f'<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{base}blog/feed.xml">' if "blog" in avail(lang) else ""
    noindex = '<meta name="robots" content="noindex">' if path.endswith("404.html") else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">'
    ogi = SITE + "assets/img/" + og_img + ".jpg" if og_img else SITE + "assets/og-rheumatopedia.jpg"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(ft)}</title>
<meta name="description" content="{esc(desc)}">{noindex}
{canon}
{hreflang}
<meta property="og:title" content="{esc(ft)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{ogi}">
<meta name="theme-color" content="#164b48">
{rss}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/fonts.css?v={V}">
<link rel="stylesheet" href="{r}assets/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}" aria-label="{NAME}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
  <nav class="menu" id="menu" aria-label="{t['sec']}">{nav(lang, r)}</nav>
  <a class="lang" href="{other_href}" hreflang="{t['otherlang']}" lang="{t['otherlang']}" aria-label="{lang_title}" title="{lang_title}">{t['other']}</a>
</div></header>

<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{base}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a><p style="margin-top:10px">{t['foot']}</p><div class="help">{t['help'].replace('@@BASE@@', base)}</div></div>
    <div><h2 class="fh">{t['sec']}</h2>{sections_links}</div>
    <div><h2 class="fh">{t['proj']}</h2>{proj_links}</div>
    <div><h2 class="fh">{t['net']}</h2>{net_links}</div>
  </div>
  <p style="margin:22px 0 0">{t['author']} <a style="display:inline" href="{base}{PROJECT[lang][0][0]}/">{PROJECT[lang][0][1]}</a></p><p style="margin:6px 0 0">{t['tagline']}</p><p style="margin:6px 0 0">{t['lic']}</p>
</div></footer>
<script src="{r}assets/app.js?v={V}" defer></script>
<script src="{r}assets/buscar.js?v={V}" defer></script>
</body>
</html>
"""


_ROTOS_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "linkcheck", "rotos.json")
ROTOS = set(json.load(open(_ROTOS_F))) if os.path.exists(_ROTOS_F) else set()


def _desenlaza(html):
    """Quita el enlace (deja el texto y la cita) de las URL comprobadas como rotas."""
    if not ROTOS:
        return html
    def f(m):
        return m.group(2) if m.group(1).replace("&amp;", "&") in ROTOS else m.group(0)
    return re.sub(r'<a [^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>(?: ↗)?', f, html, flags=re.S)


def write(path, content):
    content = _desenlaza(content)
    fp = os.path.join(OUT, path if path.endswith(".html") or "." in os.path.basename(path) else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def read_md(fp):
    raw = open(fp, encoding="utf-8").read()
    meta = {}
    if raw.startswith("---"):
        head, raw = raw[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, raw.strip()


IMG = json.load(open(os.path.join(SRC, "imagenes.json"), encoding="utf-8")) if os.path.exists(os.path.join(SRC, "imagenes.json")) else {}


# Autores limpios para créditos importados de Wikimedia con cadenas técnicas: (autor, obra original de)
ART_FIX = {}
ART_EN = {}


def credit(key, lang="es", plain=False):
    c = IMG.get(key)
    if not c:
        return ""
    art = re.sub(r"\s+", " ", c.get("artist") or "").strip()
    if key in ART_FIX:
        a, orig = ART_FIX[key]
        if lang != "es":
            a, orig = ART_EN.get(a, a), (ART_EN.get(orig, orig) if orig else None)
        art = a + ((", a partir de " if lang == "es" else ", after ") + orig if orig else "")
    if len(art) > 80:
        art = art[:77].rsplit(" ", 1)[0] + "…"
    lic_t = c.get("license") or ""
    if lang == "es":
        art = art.replace("Unknown author", "Autor desconocido").replace("Unknown", "Desconocido")
        lic_t = {"Public domain": "Dominio público", "No restrictions": "Sin restricciones", "Copyrighted free use": "Uso libre con copyright"}.get(lic_t, lic_t)
    src = c.get("source", "Wikimedia Commons")
    if plain:
        return f'{"Imagen" if lang == "es" else "Image"}: {art} · {lic_t} · {src}'
    lic = f'<a href="{esc(c["license_url"])}" rel="license noopener">{esc(lic_t)}</a>' if c.get("license_url") else esc(lic_t)
    return f'<span class="credit">{"Imagen" if lang == "es" else "Image"}: {esc(art)} · {lic} · <a href="{esc(c["page"])}" rel="noopener">{esc(src)}</a></span>'


def has_img(key):
    return bool(key) and (os.path.exists(os.path.join(ROOT, "assets", "img", key + ".jpg")) or (bool(IMG.get(key, {}).get("remoto")) and os.environ.get("GX_REMOTO") == "1"))


def isrc(key, r="@@R@@"):
    return f"{r}assets/img/{key}.jpg"


ALT = {}
if os.path.exists(os.path.join(ROOT, "tools", "fotos", "alt.tsv")):
    for _l in open(os.path.join(ROOT, "tools", "fotos", "alt.tsv"), encoding="utf-8"):
        _p = _l.rstrip("\n").split("|")
        if len(_p) == 3:
            ALT[_p[0]] = {"es": _p[1], "en": _p[2]}


def figure(key, alt, cap, lang, cls="fig"):
    if not has_img(key):
        return ""
    alt = ALT.get(key, {}).get(lang, alt)
    c = IMG.get(key, {})
    wh = f' width="{c["w"]}" height="{c["h"]}"' if c.get("w") else ""
    return f'<figure class="{cls}"><img src="{isrc(key)}" alt="{esc(alt)}"{wh} loading="lazy" decoding="async"><figcaption>{esc(cap)} {credit(key, lang)}</figcaption></figure>'


def figs(text, lang):
    def rep(m):
        parts = [x.strip() for x in m.group(1).split("|")]
        return "\n" + figure(parts[0], parts[1], parts[2] if len(parts) > 2 else "", lang) + "\n"
    return re.sub(r"^!fig (.+)$", rep, text, flags=re.M)


def _inl(t):
    h = markdown.markdown(t.strip())
    return re.sub(r"^<p>|</p>$", "", h.strip()).replace(" // ", "<br>")


def esquemas(text):
    """Bloques :::esquema (diagrama de flujo) y :::escalones (escalera de tratamiento) dentro de los .md."""
    def flow(m):
        title, body = m.group(2).strip(), m.group(3)
        kind = m.group(1)
        out = []
        if kind == "escalones":
            rows = [l.split("::", 1) for l in body.strip().splitlines() if "::" in l]
            cells = "".join(f'<li style="--i:{i}"><span class="esc-k">{_inl(a)}</span><span class="esc-v">{_inl(b)}</span></li>' for i, (a, b) in enumerate(rows))
            return f'\n<figure class="esq esc"><figcaption class="esq-t">{_inl(title)}</figcaption><ol class="esc-l">{cells}</ol></figure>\n'
        for line in body.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            tag, txt = line[0], line[1:].strip()
            if out:
                out.append('<div class="esq-ar" aria-hidden="true"></div>')
            if tag == "|":
                br = [b.split("::", 1) if "::" in b else ("", b) for b in txt.split("||")]
                cells = "".join(f'<div class="esq-b">' + (f'<span class="esq-l">{_inl(a)}</span>' if a.strip() else "") + f'{_inl(b)}</div>' for a, b in br)
                out.append(f'<div class="esq-br" style="--n:{len(br)}">{cells}</div>')
            else:
                cls = {">": "", "?": " q", "!": " alarm", "=": " ok"}.get(tag, "")
                out.append(f'<div class="esq-n{cls}">{_inl(txt if tag in ">?!=" else line)}</div>')
        return f'\n<figure class="esq"><figcaption class="esq-t">{_inl(title)}</figcaption><div class="esq-flow">{"".join(out)}</div></figure>\n'
    return re.sub(r"^:::(esquema|escalones)[ \t]+(.*?)\n(.*?)^:::[ \t]*$", flow, text, flags=re.M | re.S)


def md(text, lang):
    text = esquemas(figs(text, lang))
    h = markdown.markdown(text, extensions=["tables", "attr_list", "sane_lists", "toc"], extension_configs={"toc": {"slugify": lambda s, sep: __import__("build_extra").slugify(s)}})
    ref = T[lang]["refs"]
    h = re.sub(rf'(<h2[^>]*>{ref}</h2>\s*)<ol>', r'\1<ol class="refs">', h)
    h = re.sub(r"<table>", '<div class="table-scroll"><table>', h).replace("</table>", "</table></div>")
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', h)
    # cajas: párrafos que empiezan por «Importante:» o «Acude a urgencias»
    h = re.sub(r'<p><strong>(Señales de alarma|Acude a urgencias|Actúa inmediatamente|Importante|Warning signs|Act immediately|Important)([^<]*)</strong>', r'<p class="disclaim alarm"><strong>\1\2</strong>', h)
    h = re.sub(r'<p><strong>(En resumen|In brief|In short)</strong></p>\s*(<ul>.*?</ul>)', r'<aside class="resumen"><p class="resh">\1</p>\2</aside>', h, count=1, flags=re.S)
    return h


def toc(h, lang):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    if len(hs) < 3:
        return ""
    return f'<nav class="toc" aria-label="{T[lang]["toc"]}"><p class="toch">{T[lang]["toc"]}</p><ol>' + "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", x)}</a></li>' for i, x in hs) + "</ol></nav>"


def strip_tags(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def load_section(lang, slug):
    d = os.path.join(SRC, lang, slug)
    items = []
    if not os.path.isdir(d):
        return items
    def _k(fn):
        m = re.match(r"(\d+)-", fn)
        return (int(m.group(1)) if m else 10**6, fn)
    for fn in sorted(os.listdir(d), key=_k):
        if fn.endswith(".md"):
            meta, body = read_md(os.path.join(d, fn))
            m = re.match(r"(\d+)-(.+)\.md$", fn)
            meta["slug"] = m.group(2) if m else fn[:-3]
            meta["num"] = m.group(1) if m else fn[:-3]
            meta["body"] = body
            meta["sec"] = slug
            items.append(meta)
    return items


_GLOS = {}
_GLOS_SKIP = {"sangre", "blood", "célula", "cell", "digestión", "digestion", "intestino", "gut", "hígado", "liver", "estómago", "stomach"}


def glos_terms(lang):
    if lang not in _GLOS:
        import runpy
        from build_extra import slugify as _sl
        fp = os.path.join(SRC, lang, "datos.py")
        terms = []
        if os.path.exists(fp):
            for term, d in runpy.run_path(fp)["GLOSARIO"]:
                if term.lower() in _GLOS_SKIP or len(term) < 3:
                    continue
                plain = html.unescape(re.sub(r"<[^>]+>", "", d)).strip()
                if len(plain) > 160:
                    plain = plain[:157].rsplit(" ", 1)[0] + "…"
                terms.append((term, _sl(term), plain))
        terms.sort(key=lambda x: -len(x[0]))
        _GLOS[lang] = terms
    return _GLOS[lang]


def glos_link(h, lang, gl_prefix, maxn=12):
    """Enlaza la primera aparición de cada término del glosario en párrafos y listas."""
    gl = gl_prefix + ("glosario/" if lang == "es" else "glossary/")
    terms = glos_terms(lang)
    if not terms:
        return h
    parts = re.split(r"(<[^>]+>)", h)
    block = {"a": 0, "h": 0, "skip": 0}
    inside = 0
    used = set()
    n = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            tag = m.group(1).lower() if m else ""
            dlt = -1 if part.startswith("</") else 1
            if tag == "a": block["a"] += dlt
            elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"): block["h"] += dlt
            elif tag in ("table", "figcaption", "code", "pre", "aside", "blockquote", "summary", "strong"): block["skip"] += dlt
            elif tag in ("p", "li") and not part.endswith("/>"): inside += dlt
            continue
        if n >= maxn or inside <= 0 or any(v > 0 for v in block.values()) or not part.strip():
            continue
        reps = []
        for term, slug, plain in terms:
            if slug in used or n >= maxn:
                continue
            mm = re.search(r"(?<![\w-])(" + re.escape(term) + r")(?![\w-])", part, re.I)
            if not mm or "\x00" in part[mm.start():mm.end()]:
                continue
            reps.append(f'<a class="gl" href="{gl}#{slug}" title="{esc(plain)}">{mm.group(1)}</a>')
            part = part[:mm.start()] + f"\x00{len(reps)-1}\x00" + part[mm.end():]
            used.add(slug)
            n += 1
        parts[i] = re.sub(r"\x00(\d+)\x00", lambda m2: reps[int(m2.group(1))], part)
    return "".join(parts)


def related(item, allitems, lang, base):
    """Lecturas relacionadas: campo «rel» con rutas sección/slug separadas por comas."""
    out = []
    idx = {f'{i["sec"]}/{i["slug"]}': i for i in allitems}
    for k in [x.strip() for x in item.get("rel", "").split(",") if x.strip()]:
        if k in idx:
            out.append(idx[k])
    if not out:
        return ""
    return (f'<div class="box"><h4>{"Lecturas relacionadas" if lang == "es" else "Related reading"}</h4><ul>'
            + "".join(f'<li><a href="{base}{o["sec"]}/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in out) + "</ul></div>")


ENL = runpy.run_path(os.path.join(SRC, "enlaces.py")) if os.path.exists(os.path.join(SRC, "enlaces.py")) else {}


def red_links(lang, sec, item):
    """Recuadros hacia Medicapedia (historia de la enfermedad) y Farmacos.ai (fichas de fármacos)."""
    if not ENL:
        return "", ""
    en = lang == "en"
    k = f'{sec[0]}/{item["slug"]}'
    if en:
        inv = {v: kk for kk, v in PAIR.items()}
        k = inv.get(k + "/", "").rstrip("/")
    box = callout = ""
    med = ENL["MEDICA"].get(k, [])
    if med:
        if en:
            lis = "".join(f'<li><a href="https://medicapedia.org/en/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_EN"].get(m, ENL["MEDICA_T"][m]))}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>On Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">History · Medicapedia</p><h2 class="red-h">The history of this condition</h2>'
                        f'<p>How it was described, who studied it and how its treatment has changed over the centuries, on Medicapedia, our sister encyclopedia of the history of medicine.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://medicapedia.org/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_T"][m])}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>En Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de esta enfermedad</h2>'
                        f'<p>Cómo se describió, quién la estudió y cómo ha cambiado su tratamiento a lo largo de los siglos, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    mf = ENL.get("MEDICA_F", {}).get(k, [])
    if mf and not en:
        lis = "".join(f'<li><a href="https://medicapedia.org/f/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_FT"][m])}</a> ↗</li>' for m in mf)
        box += f'<div class="box red-med"><h4>Historia de los fármacos</h4><ul>{lis}</ul></div>'
        callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de estos fármacos</h2>'
                    f'<p>Cómo se descubrió cada medicamento y cómo cambió el tratamiento, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    fa = ENL["FARMA"].get(k, [])
    if fa:
        if en:
            lis = "".join(f'<li><a href="https://farmacos.ai/en/drugs/{ENL["DRUG_EN"][m]}" target="_blank" rel="noopener">{esc(ENL["DRUG_EN_T"][ENL["DRUG_EN"][m]])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Drug pages on Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicines · Farmacos.ai</p><h2 class="red-h">Drug information pages</h2>'
                        f'<p>What each medicine is for, how to take it, side effects and interactions, based on the official product information, on Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://farmacos.ai/es/farmacos/{m}" target="_blank" rel="noopener">{esc(ENL["DRUG"][m])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Fichas en Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicamentos · Farmacos.ai</p><h2 class="red-h">Fichas de los fármacos</h2>'
                        f'<p>Para qué sirve cada medicamento, cómo se toma, efectos adversos e interacciones, con la ficha técnica oficial, en Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
    return box, callout


ES_OF_EN = {}


def en_links(text, es_sec):
    """Fichas inglesas escritas con rutas españolas: apuntan a la ficha inglesa si existe y, si no, a la española."""
    secs = {s[0] for s in SECTIONS["es"]} | {u for u, _ in EXTRA["es"]}

    def target(es_path):
        en = PAIR.get(es_path)
        top = es_path.split("/")[0]
        if en and (en.split("/")[0] in avail("en")):
            return "../../" + en
        return "../../../" + es_path

    def rep2(m):
        a, b, h = m.group(1), m.group(2), m.group(3) or ""
        if a not in secs:
            return m.group(0)
        return "](" + target(f"{a}/{b}/" if b else f"{a}/") + h + ")"

    text = re.sub(r"\]\(\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?(#[^)]*)?\)", rep2, text)
    text = re.sub(r"\]\(\.\./([a-z0-9-]+)/(#[^)]*)?\)", lambda m: "](" + target(f"{es_sec}/{m.group(1)}/") + (m.group(2) or "") + ")", text)
    return text


def to_en(text):
    """Convierte rutas relativas españolas (../enfermedades/asma/) a sus equivalentes ingleses, si existen."""
    def rep(m):
        pre, a, b = m.group(1), m.group(2), m.group(3)
        if b:
            en = PAIR.get(f"{a}/{b}/")
            return pre + en if en else m.group(0)
        en = PAIR.get(f"{a}/")
        return pre + en if en else m.group(0)
    return re.sub(r"((?:\.\./)+)([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", rep, text)


def en_rel(rel):
    out = []
    for k in [x.strip() for x in rel.split(",") if x.strip()]:
        en = PAIR.get(k + "/")
        if en:
            out.append(en.rstrip("/"))
    return ", ".join(out)


def article_page(lang, sec, item, siblings, search, allitems):
    t = T[lang]
    if lang == "en" and not item.get("_mapped"):
        es_sec = ES_OF_EN.get(sec[0], sec[0])
        item["body"] = en_links(item["body"], es_sec)
        item["rel"] = en_rel(item.get("rel", ""))
        item["_mapped"] = True
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/{item['slug']}/"
    r = prefix(path)
    base = r + lp
    body_html = glos_link(md(item["body"], lang), lang, r + lp)
    red_box, red_call = red_links(lang, sec, item)
    if red_call:
        i = body_html.rfind('<h2 id="fuentes"')
        body_html = body_html[:i] + red_call + body_html[i:] if i >= 0 else body_html + red_call
    disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if item.get("health") == "si" else ""
    hero = ficha = ""
    if item.get("vida"):
        rows = ([("Vida", "vida"), ("País", "pais"), ("Campo", "campo"), ("Aportación clave", "aporte"), ("Reconocimientos", "premio")] if lang == "es" else
                [("Life", "vida"), ("Country", "pais"), ("Field", "campo"), ("Key contribution", "aporte"), ("Honours", "premio")])
        img = f'<img src="{isrc(item["img"])}" alt="{esc(item["title"])}" loading="lazy">' if has_img(item.get("img")) else ""
        cred = f'<p class="fcred">{credit(item["img"], lang)}</p>' if has_img(item.get("img")) else ""
        ficha = f'<div class="box ficha">{img}<h4>{esc(item["title"])}</h4><dl>' + "".join(f'<dt>{a}</dt><dd>{esc(item[k])}</dd>' for a, k in rows if item.get(k)) + f'</dl>{cred}</div>'
    elif item.get("img"):
        hero = figure(item["img"], item.get("img_alt", item["title"]), item.get("img_pie", ""), lang, "fig hero")
    # Barra lateral corta: primero las fichas del mismo grupo, como máximo 8, y un enlace al catálogo completo
    others = [s for s in siblings if s["slug"] != item["slug"]]
    same = [s for s in others if s.get("grupo") and s.get("grupo") == item.get("grupo")]
    pick = (same + [s for s in others if s not in same])[:8]
    sib = "".join(f'<li><a href="{base}{sec[0]}/{s["slug"]}/">{esc(s["title"])}</a></li>' for s in pick)
    if len(others) > len(pick):
        sib += f'<li class="all"><a href="{base}{sec[0]}/"><b>{"Ver las" if lang == "es" else "See all"} {len(siblings)} →</b></a></li>'
    crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="{base}">{t["home"]}</a> › <a href="{base}{sec[0]}/">{esc(sec[1])}</a></nav>'
    upd = item.get("updated", FECHA_FICHAS)
    byline = f'<p class="byline"><a href="{base}{PROJECT[lang][0][0]}/">{t["by"]}</a> · {t["upd"]}: <time datetime="{upd}">{fdate(upd, lang)}</time></p>'
    body = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">{esc(sec[1])}</span><h1>{esc(item['title'])}</h1><p class="lead">{esc(item['desc'])}</p>{byline}</header>
<div class="wrap article{' has-ficha' if ficha else ''}"><article class="prose">{disc}{hero}{toc(body_html, lang)}{body_html}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside">{ficha}{related(item, allitems, lang, base)}{red_box}<div class="box"><h4>{t['more']}: {esc(sec[1])}</h4><ul>{sib}</ul></div></aside></div>"""
    body = body.replace("@@R@@", r)
    ldtype = "MedicalWebPage" if item.get("health") == "si" else "Article"
    extra = {"headline": item["title"], "author": {"@type": "Person", "@id": SITE + "quien-esta-detras/#autor", "name": "Alejandro Rosàs", "url": SITE + "quien-esta-detras/",
             "jobTitle": "Médico de familia" if lang == "es" else "Family physician", "hasCredential": "Medicina Preventiva y Salud Pública"}, "datePublished": upd}
    if has_img(item.get("img")):
        extra["image"] = SITE + "assets/img/" + item["img"] + ".jpg"
    if ldtype == "MedicalWebPage" and item.get("revisado"):
        extra["lastReviewed"] = item["revisado"]  # solo si consta una revisión real en el campo «revisado»
    write(path, page(lang, path, item["title"], item["desc"], body, ldtype=ldtype, extra_ld=extra, og_type="article", alt=item.get("alt"),
                     og_img=item.get("img") if has_img(item.get("img")) else None))
    _hs = " · ".join(strip_tags(x) for x in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", body_html))[:400]
    search.append({"t": item["title"], "d": item["desc"], "u": path[len(lp):], "k": sec[1] + (" · " + item["grupo"] if item.get("grupo") and item["grupo"] != sec[1] else ""), "h": _hs, "n": strip_tags(body_html.replace("@@R@@", ""))[:2500]})


# Mientras llega la foto propia de una guía, su tarjeta usa una foto local del mismo órgano.
CARD_FALLBACK = {"g-erge": "gastroscopia", "g-dispepsia": "aparato", "g-crohn": "delgado", "g-cu": "colon", "g-sii": "microbiota",
                 "g-estrenimiento": "c-fibra", "g-pancreatitis": "pancreas", "g-cdiff": "biopsia", "g-cirrosis": "higado",
                 "g-diarrea": "inmune", "g-diverticulitis": "capsula", "g-litiasis": "vesicula", "g-hepatitis": "higado",
                 "g-hp": "gastroscopia", "g-hda": "gastroscopia", "g-celiaca": "delgado", "g-cribado": "colon", "g-masld": "higado"}


def card_img(key, r, w=640, h=360):
    if key and not has_img(key) and has_img(CARD_FALLBACK.get(key)):
        key = CARD_FALLBACK[key]
    if not has_img(key):
        return ""
    return f'<span class="cimg"><img src="{isrc(key, r)}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'


def section_index(lang, sec, items, search):
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/"
    r = prefix(path)
    groups = {}
    order = []
    breves = [it for it in items if it.get("breve")]
    items_all, items = items, [it for it in items if not it.get("breve")]
    for it in items:
        g = it.get("grupo", "")
        if g not in groups:
            groups[g] = []; order.append(g)
        groups[g].append(it)

    def card(i, it):
        sub = f'<span class="tag">{esc(it["vida"])}</span>' if it.get("vida") else (f'<span class="tag">{esc(it["grupo"])}</span>' if it.get("grupo") else "")
        return f'<a class="card{" person" if it.get("vida") else ""}" href="./{it["slug"]}/">{card_img(it.get("img"), r)}{sub}<h3>{esc(it["title"])}</h3><p>{esc(it["desc"])}</p><span class="more">{t["read"]}</span></a>'
    if len(order) > 1 and sec[0] not in ("guias-de-actuacion", "treatment-guides"):
        chips = "".join(f'<a class="tchip" href="#{__import__("build_extra").slugify(g)}">{esc(g)} <small>{len(groups[g])}</small></a>' for g in order)
        grids = "".join(f'<h2 id="{__import__("build_extra").slugify(g)}" class="gh">{esc(g)}</h2><div class="grid">' + "".join(card(i, it) for i, it in enumerate(groups[g], 1)) + "</div>" for g in order)
        content = f'<div class="tchips" style="margin:0 0 18px">{chips}</div>{grids}'
    else:
        content = '<div class="grid">' + "".join(card(i, it) for i, it in enumerate(items, 1)) + "</div>"
    if breves:
        bh = "Guías breves" if lang == "es" else "Short guides"
        content += f'<h2 class="gh">{bh}</h2><p class="tchips">' + "".join(f'<a class="tchip" href="./{it["slug"]}/">{esc(it["title"])}</a>' for it in breves) + "</p>"
    items = items_all
    body = f"""<header class="phead wrap"><span class="eyebrow">{esc(sec[1])}</span><h1>{esc(sec[2])}</h1><p class="lead">{esc(sec[3])}</p></header>
<section class="wrap section" style="padding-top:0">{content}</section>"""
    write(path, page(lang, path, sec[2], sec[3], body, ldtype="CollectionPage", og_img=sec[4] if has_img(sec[4]) else None))
    search.append({"t": sec[2], "d": sec[3], "u": path[len(lp):], "k": sec[1], "n": " ".join(i["title"] for i in items)})


def topics_page(lang, allsec, search):
    lp = "en/" if lang == "en" else ""
    slug = "temas" if lang == "es" else "topics"
    path = f"{lp}{slug}/"
    r = prefix(path)
    title = "Todos los temas" if lang == "es" else "All topics"
    desc = ("Todas las secciones de Rheumatopedia: enfermedades, síntomas, pruebas, tratamientos, fármacos, guías de actuación, escalas, vivir con una enfermedad reumática, novedades, personajes y preguntas frecuentes." if lang == "es"
            else "Every section of Rheumatopedia.")
    word = "artículos" if lang == "es" else "articles"
    cards = "".join(f'<a class="card" href="../{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(s[1])}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p><span class="more">{len(allsec.get(s[0], []))} {word} →</span></a>'
                    for s in SECTIONS[lang] if allsec.get(s[0]))
    body = f"""<header class="phead wrap"><span class="eyebrow">{"Mapa del sitio" if lang == "es" else "Site map"}</span><h1>{title}</h1><p class="lead">{desc}</p></header>
<section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>"""
    write(path, page(lang, path, title, desc, body, ldtype="CollectionPage"))
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": title, "n": ""})


def simple_page(lang, slug, search):
    lp = "en/" if lang == "en" else ""
    meta, body = read_md(os.path.join(SRC, lang, "pages", slug + ".md"))
    path = f"{lp}{slug}/"
    h = md(body, lang).replace("@@R@@", prefix(path))
    out = f"""<header class="phead wrap"><span class="eyebrow">{esc(meta.get('eyebrow', ''))}</span><h1>{esc(meta['title'])}</h1><p class="lead">{esc(meta['desc'])}</p></header>
<div class="wrap narrow prose">{h}</div>"""
    write(path, page(lang, path, meta["title"], meta["desc"], out))
    search.append({"t": meta["title"], "d": meta["desc"], "u": path[len(lp):], "k": meta.get("eyebrow", ""), "n": strip_tags(h)[:400]})
    return meta


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    shutil.copytree(os.path.join(ROOT, "tools", "_img"), os.path.join(OUT, "_img"))  # traer.php: el servidor descarga las fotos de Commons
    for f in os.listdir(os.path.join(ROOT, "static")):
        shutil.copy(os.path.join(ROOT, "static", f), OUT)
    import build_extra
    bd = os.path.join(SRC, "en", "blog")
    if os.path.isdir(bd):
        for fn in os.listdir(bd):
            if fn.endswith(".md"):
                m = re.search(r"^es:\s*(\S+)", open(os.path.join(bd, fn), encoding="utf-8").read().split("\n---", 1)[0], re.M)
                if m:
                    PAIR[f"blog/{m.group(1)}/"] = f"blog/{fn[11:-3]}/"
    for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
        ES_OF_EN[b] = a
        en_items = {i["num"]: i["slug"] for i in load_section("en", b)}
        for i in load_section("es", a):
            if i["num"] in en_items:
                PAIR[f"{a}/{i['slug']}/"] = f"{b}/{en_items[i['num']]}/"
    for lang in ("es", "en"):
        search = []
        allsec = {}
        allitems = []
        for sec in SECTIONS[lang]:
            allsec[sec[0]] = load_section(lang, sec[0])
            allitems += allsec[sec[0]]
        for sec in SECTIONS[lang]:
            items = allsec[sec[0]]
            if not items:
                continue
            section_index(lang, sec, items, search)
            for it in items:
                article_page(lang, sec, it, items, search, allitems)
        if any(allsec.values()):
            topics_page(lang, allsec, search)
        if lang == "es":
            globals()["ALLSEC_ES"] = allsec
        build_extra.build(lang, globals(), allsec, search)
        if lang == "es":
            SEARCH_ES = list(search)
        if lang == "en" and not any(allsec.values()):
            search = search + [dict(x, l=1) for x in SEARCH_ES]  # la edición inglesa busca también en los artículos en español
        with open(os.path.join(OUT, "assets", f"search-{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(search, f, ensure_ascii=False)
    # Exámenes tipo test: 5 preguntas gratuitas (lote 1, nivel est) con el motor común de las pedias
    cfg = os.path.join(ROOT, "tools", "examenes", "rheumatopedia-5.json")
    if os.path.exists(os.path.join(SRC, "examenes.ok")) and os.path.exists(cfg):
        import subprocess, tempfile
        c = open(cfg, encoding="utf-8").read().replace("@@OUT@@", OUT).replace("@@Q@@", os.path.join(ROOT, "tools", "exam", "out", "lote1"))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            tf.write(c)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "examenes", "build_examen.py"), tf.name], check=True)
        os.unlink(tf.name)
    # Portada: rodilla animada, Lectura accesible y cabecera sin buscador (tools/organo/rheuma.py)
    import subprocess
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "organo", "rheuma.py"), OUT, os.path.join(ROOT, "tools", "organo", "rheumatopedia.json")], check=True)
    urls = []
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            if f == "index.html":
                urls.append(os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")[:-10])
    urls.sort(key=lambda u: (u.startswith("en/"), u.count("/"), u))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(OUT, "5c2e9a71d4b84f0e8a3c6b19f27d40e1.txt"), "w").write("5c2e9a71d4b84f0e8a3c6b19f27d40e1")  # clave IndexNow
    print(len(urls), "páginas")


if __name__ == "__main__":
    main()
