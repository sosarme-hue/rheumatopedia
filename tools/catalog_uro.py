NEPHRO_GROUPS = {"Enfermedad renal crónica", "Lesión renal aguda y nefropatías tóxicas", "Enfermedades glomerulares", "Enfermedades renales hereditarias y quísticas",
                 "Agua, electrolitos y equilibrio ácido-base", "Riñón, vasos y embarazo"}
DRUG_ROWS = [
    ("Inhibidores de SGLT2", "SGLT2 inhibitors", "dapagliflozina · empagliflozina · canagliflozina", "dapagliflozin · empagliflozin · canagliflozin", ["farmacos/inhibidores-sglt2"]),
    ("Bloqueo del sistema renina-angiotensina", "Renin-angiotensin blockade", "enalapril · ramipril · losartán · irbesartán · valsartán · telmisartán", "enalapril · ramipril · losartan · irbesartan · valsartan · telmisartan", ["farmacos/ieca-y-ara-ii"]),
    ("Antagonistas mineralocorticoides", "Mineralocorticoid receptor antagonists", "finerenona · espironolactona · eplerenona", "finerenone · spironolactone · eplerenone", ["farmacos/finerenona-y-antagonistas-mineralocorticoides"]),
    ("Agonistas del GLP-1", "GLP-1 receptor agonists", "semaglutida · dulaglutida · liraglutida · tirzepatida (GIP/GLP-1)", "semaglutide · dulaglutide · liraglutide · tirzepatide (GIP/GLP-1)", ["farmacos/agonistas-glp-1-y-rinon"]),
    ("Diuréticos", "Diuretics", "furosemida · torasemida · hidroclorotiazida · clortalidona · indapamida", "furosemide · torasemide · hydrochlorothiazide · chlortalidone · indapamide", ["farmacos/diureticos"]),
    ("Quelantes y calcimiméticos", "Binders and calcimimetics", "patirómero · ciclosilicato de sodio y zirconio · sevelámero · carbonato de lantano · cinacalcet · etelcalcetida", "patiromer · sodium zirconium cyclosilicate · sevelamer · lanthanum carbonate · cinacalcet · etelcalcetide", ["farmacos/quelantes-del-potasio", "farmacos/quelantes-del-fosforo-y-calcimimeticos"]),
    ("Anemia renal", "Renal anaemia", "hierro intravenoso · epoetinas · darbepoetina · roxadustat · daprodustat", "intravenous iron · epoetins · darbepoetin · roxadustat · daprodustat", ["farmacos/tratamientos-de-la-anemia-renal"]),
    ("Inmunosupresores", "Immunosuppressants", "tacrolimus · micofenolato · corticoides · belatacept · rituximab · avacopán", "tacrolimus · mycophenolate · corticosteroids · belatacept · rituximab · avacopan", ["farmacos/inmunosupresores-del-trasplante-renal", "farmacos/farmacos-de-las-glomerulonefritis"]),
    ("Antibióticos urinarios", "Urinary antibiotics", "fosfomicina · nitrofurantoína · pivmecilinam · cefalosporinas · fluoroquinolonas (uso restringido)", "fosfomycin · nitrofurantoin · pivmecillinam · cephalosporins · fluoroquinolones (restricted use)", ["farmacos/antibioticos-de-la-infeccion-urinaria"]),
    ("Alfabloqueantes e inhibidores de la 5-alfa-reductasa", "Alpha-blockers and 5-alpha-reductase inhibitors", "tamsulosina · silodosina · alfuzosina · finasterida · dutasterida", "tamsulosin · silodosin · alfuzosin · finasteride · dutasteride", ["farmacos/alfabloqueantes", "farmacos/inhibidores-de-la-5-alfa-reductasa"]),
    ("Fármacos para la vejiga", "Bladder medicines", "solifenacina · fesoterodina · oxibutinina · mirabegrón · vibegrón · desmopresina", "solifenacin · fesoterodine · oxybutynin · mirabegron · vibegron · desmopressin", ["farmacos/antimuscarinicos-y-agonistas-beta-3", "farmacos/desmopresina"]),
    ("Inhibidores de la PDE5", "PDE5 inhibitors", "sildenafilo · tadalafilo · vardenafilo · avanafilo", "sildenafil · tadalafil · vardenafil · avanafil", ["farmacos/inhibidores-de-la-fosfodiesterasa-5"]),
    ("Hormonoterapia del cáncer de próstata", "Prostate cancer hormone therapy", "leuprorelina · degarelix · relugolix · abiraterona · enzalutamida · apalutamida · darolutamida", "leuprorelin · degarelix · relugolix · abiraterone · enzalutamide · apalutamide · darolutamide", ["farmacos/tratamiento-hormonal-del-cancer-de-prostata"]),
]


def spec_block(l, base):
    """Dos puertas de la portada (idea de la propuesta de ChatGPT): Urología y Nefrología."""
    cards = ""
    for key, h, p, links in l["spec"]:
        lis = "".join(f'<a class="tchip" href="{base}{u}">{esc(nm)}</a>' for u, nm in links)
        cards += (f'<div class="door spec {key}"><span class="tag">{esc(h)}</span><h3><a href="{base}enfermedades/#catalogo-{key}" class="specl" data-spec="{key}">{esc(h)}</a></h3>'
                  f'<p style="color:var(--mute)">{esc(p)}</p><div class="tchips" style="margin:0">{lis}</div></div>')
    note = l["spec_note"].replace("@@BASE@@", base)
    return f"""<section class="section wrap" id="especialidades">
  <div class="shead"><div><span class="eyebrow">{l['spec_e']}</span><h2>{l['spec_h']}</h2></div></div>
  <div class="doors two">{cards}</div>
  <p class="meta" style="margin-top:12px">{note}</p>
</section>"""


def catalog_block(lang, g, allsec, base, ui):
    """Catálogo de todas las enfermedades con buscador y filtros por especialidad y familia (idea de la propuesta de ChatGPT)."""
    es = ui == "es"
    root = os.path.dirname(os.path.abspath(__file__))
    GEN, TEN, TES = {}, {}, {}
    for ln in open(os.path.join(root, "CATALOGO.txt"), encoding="utf-8"):
        c = ln.rstrip("\n").split("|")
        if len(c) > 9 and not ln.startswith("#"):
            GEN[c[7]] = c[8]
            TEN[f"{c[0]}/{c[3]}"] = c[6]
            TES[f"{c[0]}/{c[3]}"] = c[5]
    endesc = {}
    if not es:
        for it in g["load_section"]("en", "conditions"):
            endesc[it["num"]] = it.get("desc", "")
    items = []
    for it in allsec.get("enfermedades", []):
        grp = it.get("grupo", "")
        items.append({"t": it["title"] if es else TEN.get(f"enfermedades/{it['slug']}", it["title"]), "o": it["title"] if not es else TEN.get(f"enfermedades/{it['slug']}", ""),
                      "d": it["desc"] if es else endesc.get(it["num"], it["desc"]), "g": grp if es else GEN.get(grp, grp), "f": slugify(grp),
                      "s": "nephro" if grp in NEPHRO_GROUPS else "uro", "u": f"{base}enfermedades/{it['slug']}/"})
    if not items:
        return "", ""
    items.sort(key=lambda x: slugify(x["t"]))
    groups = []
    for it in allsec.get("enfermedades", []):
        if it.get("grupo") and it["grupo"] not in groups:
            groups.append(it["grupo"])
    nu = sum(1 for x in items if x["s"] == "uro")
    chips = (f'<button type="button" class="chip on" data-f="*">{"Todas" if es else "All"} <small>{len(items)}</small></button>'
             f'<button type="button" class="chip" data-f="uro">{"Urología" if es else "Urology"} <small>{nu}</small></button>'
             f'<button type="button" class="chip" data-f="nephro">{"Nefrología" if es else "Nephrology"} <small>{len(items) - nu}</small></button>')
    chips2 = "".join(f'<button type="button" class="chip" data-f="{slugify(gname)}">{esc(gname if es else GEN.get(gname, gname))} <small>{sum(1 for x in items if x["f"] == slugify(gname))}</small></button>' for gname in groups)
    cards = "".join(f'<a class="ccard" href="{x["u"]}" data-f="{x["f"]}" data-sp="{x["s"]}" data-s="{esc(slugify(x["t"] + " " + x["o"]))}"><span class="tag">{"Urología" if (es and x["s"] == "uro") else "Nefrología" if es else "Urology" if x["s"] == "uro" else "Nephrology"} · {esc(x["g"])}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></a>' for x in items)
    head = f'<span class="eyebrow">{"Explorar por especialidad" if es else "Explore by specialty"}</span><h2>{"Enfermedades y problemas clínicos" if es else "Diseases and clinical problems"}</h2>'
    intro = (f"{len(items)} enfermedades y problemas clínicos en {len(groups)} familias. Busca por nombre en castellano o en inglés, o filtra por especialidad y familia: cada entrada lleva a la ficha completa que la explica." if es
             else f"{len(items)} conditions and clinical problems in {len(groups)} families. Search by name in English or Spanish, or filter by specialty and family: each entry leads to the full article that explains it.")
    js = """<script>(function(){var box=document.getElementById('catalogo');if(!box)return;var q=box.querySelector('input'),cs=box.querySelectorAll('.chip'),cards=box.querySelectorAll('.ccard'),n=box.querySelector('.ccount'),f='*';function norm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}var mb=box.querySelector('.cmore'),open=false;function run(){var t=norm(q.value.trim()),k=0,lim=(!open&&f==='*'&&!t)?16:1e9;cards.forEach(function(c){var ok=(f==='*'||c.dataset.f===f||c.dataset.sp===f)&&(!t||c.dataset.s.indexOf(t.replace(/[^a-z0-9]+/g,'-'))>=0||norm(c.textContent).indexOf(t)>=0);if(ok)k++;c.hidden=!ok||k>lim});n.textContent=k;mb.hidden=k<=lim}mb.addEventListener('click',function(){open=true;run()});cs.forEach(function(b){b.addEventListener('click',function(){f=b.dataset.f;cs.forEach(function(x){x.classList.toggle('on',x===b)});run()})});q.addEventListener('input',run);document.querySelectorAll('.specl').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var b=box.querySelector('.chip[data-f="'+a.dataset.spec+'"]');if(b)b.click();box.scrollIntoView({behavior:'smooth'})})});run()})();</script>"""
    block = f"""<section class="section wrap" id="catalogo">
  <div class="shead"><div>{head}</div><a class="btn" href="{base}enfermedades/">{"Ver las fichas por grupos →" if es else "Browse articles by group →"}</a></div>
  <p style="margin:-6px 0 14px;color:var(--mute);max-width:760px">{intro}</p>
  <div class="csearch"><input type="search" placeholder="{"Filtrar: próstata, cálculos, nefropatía IgA…" if es else "Filter: prostate, stones, IgA nephropathy…"}" aria-label="{"Filtrar el catálogo" if es else "Filter the catalogue"}"><span><b class="ccount">{len(items)}</b> {"entradas" if es else "entries"}</span></div>
  <div class="tlchips cchips">{chips}</div>
  <div class="tlchips cchips" style="margin-top:-4px">{chips2}</div>
  <div class="cgrid">{cards}</div>
  <p style="text-align:center;margin:16px 0 0"><button type="button" class="btn cmore">{"Ver las " if es else "Show all "}{len(items)}{" entradas" if es else " entries"}</button></p>
</section>{js}"""
    have = {f'farmacos/{it["slug"]}' for it in allsec.get("farmacos", [])}
    rows = "".join(f'<tr><th scope="row">{esc(a if es else b)}</th><td>{esc(c if es else d)}</td><td>' + " · ".join(f'<a href="{base}{u}/">{esc(TEN.get(u, u) if not es else TES.get(u, u))}</a>' for u in links if u in have) + "</td></tr>" for a, b, c, d, links in DRUG_ROWS)
    drugs = f"""<section class="section wrap" id="familias-farmacos">
  <div class="shead"><div><span class="eyebrow">{"Medicamentos con contexto" if es else "Medicines in context"}</span><h2>{"Familias de fármacos en urología y nefrología" if es else "Families of medicines in urology and nephrology"}</h2></div><a class="btn" href="{base}farmacos/">{"Todos los fármacos →" if es else "All medicines →"}</a></div>
  <div class="table-scroll"><table class="dtable"><thead><tr><th>{"Familia" if es else "Family"}</th><th>{"Ejemplos de principios activos" if es else "Examples of active ingredients"}</th><th>{"Fichas" if es else "Articles"}</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="meta">{"Ejemplos orientativos, sin dosis ni pautas. La indicación y la seguridad se comprueban en la ficha técnica vigente (CIMA, EMA). Muchos fármacos necesitan ajuste según la función renal. No inicies, suspendas ni cambies medicación a partir de esta tabla." if es else "Illustrative examples, without doses or regimens. Indications and safety must be checked in the current product information. Many medicines need adjusting to kidney function. Do not start, stop or change medicines based on this table."}</p>
</section>"""
    return block, drugs
