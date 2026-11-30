# Guía de redacción de Rheumatopedia

Rheumatopedia (rheumatopedia.com) es una enciclopedia divulgativa de **reumatología, autoinmunidad y salud musculoesquelética**: artritis inflamatorias, enfermedades autoinmunes sistémicas, vasculitis, artropatías por cristales, enfermedades autoinflamatorias y raras, artrosis y columna, hueso y osteoporosis, tendones y partes blandas, dolor persistente, reumatología pediátrica y las conexiones con piel, ojo, pulmón y riñón; sus síntomas, pruebas, tratamientos, fármacos, guías y la vida diaria con la enfermedad. Es gemela de Gastroenteropedia, Microbiolopedia, Uronephropedia, Pulmonopedia, Cardiolopedia, Neurolopedia y Hormonapedia. Autor: Alejandro Rosàs, médico de familia y especialista en Medicina Preventiva y Salud Pública. Público: pacientes, familias, estudiantes y profesionales de atención primaria; lenguaje claro pero riguroso, sin infantilizar. Castellano de España. Hoy es **30 de noviembre de 2026**.

Lema de la web (de la portada que diseñó Alex): «Comprender el dolor. Preservar el movimiento.» Ideas que la portada repite y que las fichas deben respetar: **un anticuerpo positivo o una imagen anormal no equivalen por sí solos a una enfermedad**; los **criterios de clasificación** se diseñan para investigación y no sustituyen el juicio diagnóstico; **aliviar el dolor y modificar la enfermedad son objetivos distintos**; el **metotrexato se toma una vez por semana**, no a diario; no suspender bruscamente un corticoide prolongado; la función, el ejercicio, el sueño y el trabajo forman parte del tratamiento.

**Textos propios.** Rheumapedia.online solo sirvió como inspiración de temas. No copies ni parafrasees textos de esa web ni de ninguna otra: redacta de cero.

El catálogo completo de fichas (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/work/rheuma/CATALOGO.txt`. Úsalo para los enlaces internos: **solo enlaza a fichas que estén en el catálogo**.

Modelos reales del formato, de la web gemela Pulmonopedia (léelos antes de empezar: el tono, la densidad de datos y la estructura son el modelo; el contenido debe ser nuevo, de reumatología):
- Enfermedad (y síntoma): `/home/user/work/rheuma/tools/EJEMPLO-pulmo-enfermedad.md` (y su versión inglesa `EJEMPLO-pulmo-enfermedad-EN.md`)
- Prueba diagnóstica: `tools/EJEMPLO-pulmo-prueba.md`
- Guía de actuación: `tools/EJEMPLO-pulmo-guia.md`
- Novedad: `tools/EJEMPLO-pulmo-novedad.md`
- Fármaco: `tools/EJEMPLO-pulmo-farmaco.md`
- Personaje: `tools/EJEMPLO-pulmo-personaje.md`

## Secciones

| ES | EN | Qué contiene |
|---|---|---|
| enfermedades | conditions | 79 enfermedades en 10 áreas |
| sintomas | symptoms | Qué puede ser cada síntoma, cuándo consultar y qué pruebas se piden |
| diagnostico | diagnosis | Laboratorio, autoanticuerpos, líquido sinovial, imagen, densitometría, capilaroscopia, biopsias, cribado antes de inmunosupresión |
| tratamientos | treatments | Panorámica de cada familia de tratamiento (ejercicio, AINE, corticoides, FAME, biológicos, JAK, infiltraciones, cirugía…) |
| farmacos | medicines | Fármacos concretos o familias concretas |
| guias-de-actuacion | treatment-guides | Resúmenes prácticos de guías vigentes |
| escalas-y-valores | scores-and-values | Índices de actividad, función, FRAX, criterios de clasificación, valores de referencia |
| vivir-con-una-enfermedad-reumatica | living-well | Ejercicio, embarazo, vacunas, trabajo, corazón, infancia, alimentación, sueño, brotes, viajes |
| novedades | advances | Avances recientes con sus ensayos |
| personajes | people | Pioneros de la reumatología |
| preguntas-frecuentes | faq | Dudas habituales |

## Dónde se guarda cada ficha

- Castellano: `/home/user/work/rheuma/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/work/rheuma/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española: así se emparejan).

Ejemplo: `src/es/enfermedades/01-artritis-reumatoide.md` y `src/en/conditions/01-rheumatoid-arthritis.md`.

Crea las carpetas si no existen. No toques ningún otro archivo. No ejecutes el generador (`build.py`) ni uses `/mnt/project-files`.

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro (el valor puede contener «:»):

```
---
title: Artritis reumatoide
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: artritis-artritis-reumatoide
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico.
health: si
grupo: Artritis inflamatorias
rel: diagnostico/factor-reumatoide-y-anti-ccp, farmacos/metotrexato, escalas-y-valores/das28-cdai-y-sdai, guias-de-actuacion/guia-de-artritis-reumatoide
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente si es muy largo).
- `img`: la clave de imagen del catálogo, tal cual.
- `img_pie` y `img_alt`: genéricos y prudentes («Ilustración de una articulación de la mano», «Profesional explorando una rodilla»).
- `health: si` en todas las fichas, salvo personajes.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1896–1965`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en enfermedades, síntomas, guías y novedades; recomendable en el resto)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cómo se diagnostica:** …
- **Cómo se trata:** …
- **Cuándo pedir ayuda:** …
```

En inglés: `**In brief**` con `What it is`, `How it is diagnosed`, `How it is treated`, `When to get help`. En síntomas: Qué suele ser · Qué lo hace preocupante · Qué pruebas se piden · Cuándo consultar. En pruebas: Para qué sirve · Cómo se hace · Qué significa el resultado · Límites. En guías: Guía de referencia · Primer paso · Cuándo escalar · Cuándo derivar o ir a urgencias. En novedades: Qué es · Qué ha demostrado · Estado de aprobación · Para quién.

## Enlaces internos

- Dentro del cuerpo, enlaza con rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - a otra ficha de la misma sección: `[artritis psoriásica](../artritis-psoriasica/)`
  - a otra sección: `[metotrexato](../../farmacos/metotrexato/)`
- Pon entre 8 y 18 enlaces internos por ficha, en el texto, donde ayuden al lector. Nunca a fichas que no existan en el catálogo.
- Conecta siempre: **síntoma ↔ enfermedad ↔ prueba ↔ tratamiento/fármaco ↔ guía ↔ escala**.
- **No** pongas enlaces a Medicapedia, Microbiolopedia ni Farmacos.ai: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables: OMS/WHO, Ministerio de Sanidad, AEMPS/CIMA, EMA, FDA, EULAR, ACR, SER (Sociedad Española de Reumatología), SERPE (reumatología pediátrica), BSR, NICE, ASAS, GRAPPA, IOF, SEIOMM, Cochrane, MedlinePlus, PubMed, DOI, NIAMS, Versus Arthritis.

## Estructura y extensión

Usa `##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (pruebas y su rendimiento, interpretación, tipos, comparaciones, fármacos de elección y alternativas, escalones de tratamiento). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), una lista numerada.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Actúa inmediatamente**` o `**Importante**` (en inglés `**Warning signs**`, `**Act immediately**` o `**Important**`) se muestra como recuadro de aviso. Úsalo para urgencias reales (llamar al **112**): articulación caliente, hinchada y muy dolorosa con fiebre (posible artritis séptica), pérdida o alteración de la visión con cefalea nueva en mayores de 50 años (arteritis de células gigantes), debilidad brusca o progresiva que impide levantarse o tragar, falta de aire o dolor torácico, sangre en la orina con edemas o hipertensión en una persona con lupus o vasculitis, fiebre en una persona con inmunosupresión, dolor lumbar con pérdida de fuerza en las piernas o alteración del control de esfínteres (síndrome de cola de caballo), dedos con úlceras o necrosis.

Alex quiere el contenido **amplio y profundo**, sobre todo en **enfermedades**, **pruebas diagnósticas** y **guías de actuación**. Extensión de la ficha española (la inglesa, equivalente y completa, no un resumen):

- **Enfermedades: 1.700-2.600 palabras** (las raras pueden quedarse en 1.400-1.900 si no hay más que decir con rigor). En resumen · Qué es · En cifras (epidemiología con año y fuente, España, Europa y mundo; para España usa el estudio EPISER 2016 de la SER cuando aplique) · Causas y factores de riesgo · Síntomas · Señales de alarma / cuándo ir a urgencias · Diagnóstico (pruebas, con **valores y umbrales** en tabla; criterios de clasificación explicados como tales) · Tratamiento (medidas generales, ejercicio, fármacos por familias con principios activos, estrategia «tratar por objetivos» cuando aplique, cirugía si aplica, enlazando a la guía si existe) · Pronóstico y complicaciones · Seguimiento · Prevención · Vivir con la enfermedad (ejercicio, trabajo, embarazo si aplica) · Mitos y realidades · Qué preguntar en consulta · Fuentes.
- **Síntomas: 1.300-2.000 palabras.** En resumen · Qué es y cómo describirlo · Causas frecuentes y causas graves (tabla: causa, pistas, enlace) · Señales de alarma · Qué hará el médico (preguntas, exploración, pruebas en orden) · Qué puedes hacer en casa y qué no · Cuándo consultar y cuándo ir a urgencias · Mitos · Fuentes.
- **Pruebas diagnósticas: 1.400-2.200 palabras.** Muy didácticas: para qué sirve, indicaciones (y cuándo **no** pedirla), cómo se hace, preparación, si duele, riesgos, cómo se interpreta (**valores, umbrales, sensibilidad y especificidad en tabla**), **ejemplos de informes inventados como ejemplo didáctico** (marcados como «ejemplo»), falsos positivos y negativos, límites, preguntas frecuentes.
- **Tratamientos (panorámicas) y fármacos: 1.100-1.800 palabras.** Fármacos: cómo actúan, principios activos (nombre genérico; dosis solo si son estándar), indicaciones, cómo tomarlos, controles analíticos, efectos adversos (incluidas alertas de la AEMPS/EMA, p. ej. inhibidores de JAK, hidroxicloroquina y retina, metotrexato semanal), interacciones, embarazo y lactancia, vacunas, uso a largo plazo y retirada, preguntas frecuentes.
- **Guías de actuación: 1.500-2.300 palabras.** Guía de referencia (nombre exacto, sociedad y año) · Valoración inicial · Algoritmo o escalones de tratamiento (en tabla, con fármaco de elección y alternativas, ajustado a España) · Criterios de gravedad, de ingreso y de derivación · Seguimiento · **Qué ha cambiado en la última edición** · Errores frecuentes · Fuentes. Deja claro que es un resumen divulgativo, que la decisión es del equipo médico y conserva las **condiciones y excepciones** de cada recomendación, sin simplificarlas.
- **Novedades: 1.000-1.700 palabras.** Qué es y cómo actúa · Ensayos clave (nombre, año, revista, población, resultado con cifras) · Estado de aprobación (EMA, FDA, AEMPS) **solo con lo que sepas con seguridad**, indicando mes y año; si no estás seguro, dilo y remite a CIMA · Para quién · Límites, dudas y coste · Qué falta por saber · Fuentes.
- Escalas y valores: 900-1.500 palabras, con tablas claras (puntos de corte de remisión, actividad baja, moderada y alta), cómo se calcula, para qué sirve y sus límites.
- Vivir con una enfermedad reumática: 900-1.400 palabras, basado en evidencia, separando lo demostrado de los mitos.
- Personajes: 700-1.100 palabras: Quién fue · Su gran aportación (contexto científico) · Otras aportaciones · Anécdotas verificadas · Su legado hoy (enlazando a las fichas clínicas) · Fuentes.
- Preguntas frecuentes: 600-1.000 palabras, empezando por la respuesta corta.

## Rigor: fuentes actuales (2024-2026) y guías vigentes

**Cada ficha clínica debe citar al menos dos fuentes de 2024, 2025 o 2026**, y las guías citadas deben ser **la edición vigente**. Usa la búsqueda web con moderación (unas 3-6 búsquedas por ficha como máximo) para comprobar la edición vigente de la guía principal y los datos de los que dudes. Si no puedes comprobar algo, no lo inventes: cítalo de forma menos detallada o quítalo.

Referencias de partida (comprueba la edición vigente antes de citar):
- **Artritis reumatoide:** EULAR 2025 (actualización de las recomendaciones de manejo, publicada en Ann Rheum Dis 2026, doi:10.1016/j.ard.2026.01.023 según la portada de Alex); ACR 2021; criterios ACR/EULAR 2010; GUIPCAR (SER); NICE NG100.
- **Espondiloartritis y psoriásica:** ASAS-EULAR 2022 axSpA (doi:10.1136/ard-2022-223296); ACR/SAA/SPARTAN 2019; EULAR 2023 PsA (doi:10.1136/ard-2024-225531); GRAPPA 2021; criterios ASAS 2009 y CASPAR.
- **Lupus y conectivopatías:** EULAR 2023 LES (doi:10.1136/ard-2023-224762); KDIGO 2024 nefritis lúpica; ACR 2024 nefritis lúpica si existe; criterios EULAR/ACR 2019; EULAR 2023 esclerosis sistémica (doi:10.1136/ard-2024-226430); criterios ACR/EULAR 2013; EULAR 2019 Sjögren y ACR/EULAR 2016; ACR/EULAR 2017 miopatías inflamatorias; EULAR 2019 síndrome antifosfolípido y criterios ACR/EULAR 2023.
- **Vasculitis:** EULAR 2022 ANCA (doi:10.1136/ard-2022-223764); ACR/VF 2021; EULAR 2023 vasculitis de grandes vasos; criterios ACR/EULAR 2022; EULAR 2018 Behçet; Chapel Hill 2012.
- **Polimialgia:** EULAR/ACR 2015; criterios 2012.
- **Gota y cristales:** EULAR 2016 gota; ACR 2020 gota; criterios ACR/EULAR 2015; EULAR 2011 y criterios ACR/EULAR 2023 de CPPD.
- **Autoinflamación:** EULAR/PReS 2016 FMF y otras; EULAR/PReS 2024 Still si existe.
- **Artrosis, columna y partes blandas:** EULAR 2023 no farmacológico (doi:10.1136/ard-2023-225041); OARSI 2019; ACR 2019; NICE NG226 (2022); NICE NG59 dolor lumbar; EULAR 2018 artrosis de mano.
- **Hueso:** guías de la SEIOMM 2022; ESCEO/IOF 2019 y actualizaciones; AACE 2020; NOGG 2022 (Reino Unido); ACR 2022 osteoporosis por glucocorticoides; FRAX y FRAXplus.
- **Dolor:** EULAR 2016 fibromialgia; NICE NG193 (dolor crónico, 2021).
- **Transversales:** EULAR 2024 embarazo y lactancia (doi:10.1016/j.ard.2025.02.023); EULAR 2022 vacunación; EULAR 2021 riesgo cardiovascular; EULAR 2023 tratar por objetivos; ACR 2022 reproducción.
- Fuentes de datos: estudio EPISER 2016 (SER; Seoane-Mato et al., Reumatol Clin 2019), GBD 2021 (enfermedades musculoesqueléticas, Lancet Rheumatol 2023), OMS, CIMA/AEMPS, EMA, FDA, Cochrane, MedlinePlus.
- Cifras con su fuente y año en el propio texto. No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI. Es preferible una cita menos detallada que una inventada.
- Distingue claramente lo establecido, lo que está en investigación y lo que se vende sin pruebas (dietas «antiinflamatorias» milagro, suplementos, colágeno, «test de intolerancias», terapias no probadas).
- Nunca recomiendes tomar, cambiar o suspender fármacos sin indicación médica. Emergencias: **112** en España (en inglés: «112 in Europe, or your local emergency number»).
- Lenguaje respetuoso y sin estigma: «persona con lupus», «persona con artritis reumatoide», evita «sufrir», «víctima», «reuma» como diagnóstico.
- Términos: AR (RA), LES (SLE), EspA axial (axSpA), APs (PsA), FAME (DMARD), FAMEsc/FAMEb/FAMEsd (csDMARD/bDMARD/tsDMARD), AINE (NSAID), anti-TNF, JAKi, ANA, ENA, anti-CCP (ACPA), ANCA, TC (no TAC), RM, DXA.
- Nombres actuales: «enfermedad de Sjögren» (no «síndrome»), granulomatosis con poliangeítis (antes Wegener: menciónalo una vez), artritis reactiva (no «síndrome de Reiter»; en personajes explica por qué se abandonó el epónimo si sale).
- Inglés: británico (oedema, haemorrhage, anaemia, paediatric, tumour, centre, orthopaedic, oesophagus), mismo contenido y profundidad que la española, adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la del Reino Unido, con NICE/BSR/NHS).

## Imágenes

No hace falta buscar imágenes: la web usa ilustraciones propias. Deja `img_alt` e `img_pie` genéricos.

## Al terminar

Ejecuta `python3 /home/user/work/rheuma/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que todos los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale. Responde con una lista breve de los archivos creados, el número de palabras de cada ficha española y cualquier dato que no pudiste verificar.
