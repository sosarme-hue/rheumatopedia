#!/usr/bin/env python3
"""Genera CATALOGO.txt de Rheumatopedia. Formato: secES|secEN|nº|slugES|slugEN|TítuloES|TitleEN|grupoES|grupoEN|img"""
import json, os, re, unicodedata
HOME = "/tmp/claude-0/rh/home.html"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def slug(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

d = json.loads(re.search(r'id="catalogue-data">(.*?)</script>', open(HOME).read(), re.S).group(1))
G = {g["id"]: (g["es"], g["en"]) for g in d["groups"]}
order = [g["id"] for g in d["groups"]]
rows = []
def add(se, sn, items):
    for i, (tes, ten, ges, gen, img) in enumerate(items, 1):
        rows.append((se, sn, f"{i:02d}", slug(tes.split(" (")[0]), slug(ten.split(" (")[0]), tes, ten, ges, gen, img))

dis = sorted(d["diseases"], key=lambda x: (order.index(x["g"]), x["id"]))
add("enfermedades", "conditions", [(x["es"], x["en"], *G[x["g"]], x["g"]) for x in dis])

S = ("Síntomas", "Symptoms")
add("sintomas", "symptoms", [(a, b, *S, "s") for a, b in [
 ("Dolor articular: cómo distinguir sus causas", "Joint pain: telling the causes apart"),
 ("Articulaciones hinchadas", "Swollen joints"),
 ("Rigidez matutina", "Morning stiffness"),
 ("Dolor de espalda inflamatorio o mecánico", "Inflammatory or mechanical back pain"),
 ("Dolor de hombro", "Shoulder pain"),
 ("Dolor de rodilla", "Knee pain"),
 ("Dolor de manos y dedos", "Hand and finger pain"),
 ("Dolor generalizado y fatiga", "Widespread pain and fatigue"),
 ("Sequedad de ojos y boca", "Dry eyes and dry mouth"),
 ("Debilidad muscular", "Muscle weakness"),
 ("Fiebre recurrente e inflamación sin causa clara", "Recurrent fever and unexplained inflammation"),
 ("Manchas en la piel, fotosensibilidad y aftas", "Skin rashes, photosensitivity and mouth ulcers"),
]])
D = ("Pruebas", "Tests")
add("diagnostico", "diagnosis", [(x[0], x[1], *D, "d") for x in d["labs"]])
add("tratamientos", "treatments", [(x[0], x[1], "Tratamientos", "Treatments", "t") for x in d["treats"]])
F = [("Metotrexato", "Methotrexate", "FAME convencionales", "Conventional DMARDs"),
 ("Hidroxicloroquina", "Hydroxychloroquine", "FAME convencionales", "Conventional DMARDs"),
 ("Leflunomida", "Leflunomide", "FAME convencionales", "Conventional DMARDs"),
 ("Sulfasalazina", "Sulfasalazine", "FAME convencionales", "Conventional DMARDs"),
 ("Fármacos anti-TNF", "Anti-TNF medicines", "Biológicos", "Biologics"),
 ("Anti-IL-6: tocilizumab y sarilumab", "Anti-IL-6: tocilizumab and sarilumab", "Biológicos", "Biologics"),
 ("Anti-IL-17 y anti-IL-23", "Anti-IL-17 and anti-IL-23 medicines", "Biológicos", "Biologics"),
 ("Rituximab y abatacept", "Rituximab and abatacept", "Biológicos", "Biologics"),
 ("Belimumab y anifrolumab", "Belimumab and anifrolumab", "Biológicos", "Biologics"),
 ("Anti-IL-1: anakinra y canakinumab", "Anti-IL-1: anakinra and canakinumab", "Biológicos", "Biologics"),
 ("Micofenolato, azatioprina y ciclofosfamida", "Mycophenolate, azathioprine and cyclophosphamide", "Inmunosupresores", "Immunosuppressants"),
 ("Colchicina", "Colchicine", "Gota", "Gout"),
 ("Alopurinol y febuxostat", "Allopurinol and febuxostat", "Gota", "Gout"),
 ("Bisfosfonatos", "Bisphosphonates", "Hueso", "Bone"),
 ("Denosumab", "Denosumab", "Hueso", "Bone"),
 ("Teriparatida, abaloparatida y romosozumab", "Teriparatide, abaloparatide and romosozumab", "Hueso", "Bone"),
]
add("farmacos", "medicines", [(a, b, c, e, "f") for a, b, c, e in F])
GU = ("Guías", "Guidelines")
add("guias-de-actuacion", "treatment-guides", [(a, b, *GU, "g") for a, b in [
 ("Guía de artritis reumatoide", "Rheumatoid arthritis guideline"),
 ("Guía de lupus eritematoso sistémico", "Systemic lupus erythematosus guideline"),
 ("Guía de artritis psoriásica", "Psoriatic arthritis guideline"),
 ("Guía de espondiloartritis axial", "Axial spondyloarthritis guideline"),
 ("Guía de gota", "Gout guideline"),
 ("Guía de osteoporosis", "Osteoporosis guideline"),
 ("Guía de polimialgia reumática y arteritis de células gigantes", "Polymyalgia rheumatica and giant cell arteritis guideline"),
 ("Guía de vasculitis asociadas a ANCA", "ANCA-associated vasculitis guideline"),
 ("Guía de esclerosis sistémica", "Systemic sclerosis guideline"),
 ("Guía de artrosis de cadera, rodilla y mano", "Hip, knee and hand osteoarthritis guideline"),
 ("Guía de fibromialgia", "Fibromyalgia guideline"),
 ("Guía de embarazo y lactancia en enfermedades reumáticas", "Pregnancy and breastfeeding in rheumatic disease guideline"),
]])
V = ("Escalas", "Scores")
add("escalas-y-valores", "scores-and-values", [(a, b, *V, "v") for a, b in [
 ("DAS28, CDAI y SDAI", "DAS28, CDAI and SDAI"),
 ("ASDAS y BASDAI", "ASDAS and BASDAI"),
 ("DAPSA y MDA en artritis psoriásica", "DAPSA and MDA in psoriatic arthritis"),
 ("SLEDAI, BILAG y SLICC en lupus", "SLEDAI, BILAG and SLICC in lupus"),
 ("HAQ y medidas de función", "HAQ and measures of function"),
 ("FRAX y T-score", "FRAX and T-score"),
 ("Criterios de clasificación: qué son y qué no son", "Classification criteria: what they are and are not"),
 ("Valores de referencia en reumatología", "Reference values in rheumatology"),
]])
L = ("Vivir", "Living")
add("vivir-con-una-enfermedad-reumatica", "living-well", [(a, b, *L, "c") for a, b in [
 ("Moverse con un plan: ejercicio en enfermedades reumáticas", "Moving with a plan: exercise in rheumatic disease"),
 ("Embarazo, fertilidad y lactancia", "Pregnancy, fertility and breastfeeding"),
 ("Vacunas e infecciones con tratamiento inmunosupresor", "Vaccines and infections on immunosuppressive treatment"),
 ("Trabajo, descanso y autonomía", "Work, rest and independence"),
 ("Corazón, tabaco y metabolismo", "Heart, smoking and metabolism"),
 ("Infancia, adolescencia y transición", "Childhood, adolescence and transition"),
 ("Alimentación, peso y suplementos", "Diet, weight and supplements"),
 ("Sueño, ánimo y dolor", "Sleep, mood and pain"),
 ("Cómo afrontar un brote", "How to manage a flare"),
 ("Viajar con una enfermedad reumática", "Travelling with a rheumatic condition"),
]])
N = ("Novedades", "Advances")
add("novedades", "advances", [(a, b, *N, "n") for a, b in [
 ("Terapia CAR-T en lupus y otras enfermedades autoinmunes", "CAR-T therapy in lupus and other autoimmune diseases"),
 ("Anifrolumab y nuevas dianas en lupus", "Anifrolumab and new targets in lupus"),
 ("Obinutuzumab y voclosporina en nefritis lúpica", "Obinutuzumab and voclosporin in lupus nephritis"),
 ("Síndrome VEXAS: una enfermedad descubierta en 2020", "VEXAS syndrome: a disease discovered in 2020"),
 ("Prevención de la artritis reumatoide en personas en riesgo", "Preventing rheumatoid arthritis in people at risk"),
 ("Inteligencia artificial e imagen en reumatología", "Artificial intelligence and imaging in rheumatology"),
 ("Inhibidores de JAK: lo que enseñó el estudio ORAL Surveillance", "JAK inhibitors: lessons from ORAL Surveillance"),
 ("Nuevos tratamientos para la artrosis", "New treatments for osteoarthritis"),
]])
P = ("Personajes", "People")
add("personajes", "people", [(a, b, *P, "p") for a, b in [
 ("Philip Hench y Edward Kendall: la cortisona", "Philip Hench and Edward Kendall: cortisone"),
 ("Alfred Baring Garrod y la gota", "Alfred Baring Garrod and gout"),
 ("Augustin Jacob Landré-Beauvais y la artritis reumatoide", "Augustin Jacob Landré-Beauvais and rheumatoid arthritis"),
 ("Moriz Kaposi y el lupus", "Moriz Kaposi and lupus"),
 ("Malcolm Hargraves y la célula LE", "Malcolm Hargraves and the LE cell"),
 ("Henrik Sjögren", "Henrik Sjögren"),
 ("Hulusi Behçet", "Hulusi Behçet"),
 ("Tomisaku Kawasaki", "Tomisaku Kawasaki"),
 ("Graham Hughes y el síndrome antifosfolípido", "Graham Hughes and antiphospholipid syndrome"),
 ("George Frederic Still", "George Frederic Still"),
]])
Q = ("Preguntas", "Questions")
add("preguntas-frecuentes", "faq", [(a, b, *Q, "q") for a, b in [
 ("¿Un ANA positivo significa lupus?", "Does a positive ANA mean lupus?"),
 ("¿Artrosis y artritis son lo mismo?", "Are osteoarthritis and arthritis the same?"),
 ("¿La fibromialgia es una enfermedad real?", "Is fibromyalgia a real condition?"),
 ("¿Se pueden dejar los corticoides de golpe?", "Can steroids be stopped suddenly?"),
 ("¿El frío y la humedad empeoran el reuma?", "Do cold and damp weather make rheumatism worse?"),
 ("¿Qué hago si me olvido una dosis de metotrexato?", "What should I do if I miss a methotrexate dose?"),
 ("¿Puedo tomar alcohol con mi tratamiento?", "Can I drink alcohol with my treatment?"),
 ("¿Cuándo ir a urgencias por dolor articular?", "When should joint pain send me to A&E?"),
 ("¿Las enfermedades reumáticas se heredan?", "Are rheumatic diseases inherited?"),
 ("¿Esta web puede diagnosticarme?", "Can this website diagnose me?"),
]])
# claves de imagen únicas
for i, r in enumerate(rows):
    rows[i] = r[:9] + (f"{r[9]}-{r[3][:24]}".strip("-"),)
seen = set()
for r in rows:
    assert (r[0], r[3]) not in seen, r; seen.add((r[0], r[3]))
with open(os.path.join(ROOT, "CATALOGO.txt"), "w") as f:
    f.write("# sección ES | sección EN | nº | slug ES | slug EN | Título ES | Title EN | grupo ES | grupo EN | img\n")
    cur = None
    for r in rows:
        if r[0] != cur:
            cur = r[0]; f.write(f"## {r[0].upper()} ({r[0]} / {r[1]})\n")
        f.write("|".join(r) + "\n")
print(len(rows), "fichas")
