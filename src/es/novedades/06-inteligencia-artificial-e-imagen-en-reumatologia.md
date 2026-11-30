---
title: Inteligencia artificial e imagen en reumatología
desc: La inteligencia artificial ya lee radiografías de rodilla, detecta fracturas vertebrales ocultas y busca inflamación en la resonancia de las sacroilíacas. Qué hace bien, dónde falla, qué está aprobado y qué cambia para el paciente.
img: n-inteligencia-artificial
img_alt: Ilustración de una radiografía analizada en una pantalla de ordenador
img_pie: Los algoritmos de inteligencia artificial aprenden a reconocer patrones en miles de imágenes médicas.
health: si
grupo: Novedades
rel: diagnostico/radiografia-y-resonancia, diagnostico/ecografia-y-doppler, enfermedades/espondiloartritis-axial, diagnostico/densitometria-dxa, enfermedades/fracturas-por-fragilidad, preguntas-frecuentes/esta-web-puede-diagnosticarme
---
**En resumen**

- **Qué es:** Programas de **aprendizaje automático** (sobre todo redes neuronales «profundas») entrenados con miles de imágenes para reconocer patrones: erosiones, pinzamiento articular, inflamación en la resonancia, fracturas vertebrales o sinovitis en la ecografía.
- **Qué ha demostrado:** En estudios retrospectivos alcanzan una precisión **cercana a la de un radiólogo o reumatólogo experto** en tareas concretas, pero su rendimiento **baja al probarlos en otros hospitales**, y casi no hay ensayos que demuestren que mejoran la salud de los pacientes.
- **Estado de aprobación:** Existen herramientas con marcado CE y autorización de la FDA, sobre todo para **medir la artrosis de rodilla**, **detectar fracturas** y la **edad ósea**. Ninguna diagnostica por sí sola una enfermedad reumática. En la UE se regulan como productos sanitarios y por el **Reglamento de Inteligencia Artificial (2024)**.
- **Para quién:** Hoy, sobre todo como **apoyo** al médico (segunda lectura, cribado oportunista de osteoporosis, cuantificación). La decisión diagnóstica sigue siendo humana.

## Qué es y cómo funciona

La reumatología depende mucho de la imagen: la [radiografía y la resonancia](../../diagnostico/radiografia-y-resonancia/) muestran erosiones, pinzamiento o edema óseo; la [ecografía](../../diagnostico/ecografia-y-doppler/) ve la sinovitis y las arterias inflamadas; la [densitometría](../../diagnostico/densitometria-dxa/) mide el hueso; la [capilaroscopia](../../diagnostico/capilaroscopia/) observa los capilares de las uñas. Leer bien esas imágenes exige experiencia, y los expertos no siempre coinciden entre sí.

La **inteligencia artificial (IA)** aplicada a la imagen suele basarse en **redes neuronales convolucionales**: programas que, en lugar de recibir reglas escritas por un programador, **aprenden de ejemplos**. Se les muestran miles de imágenes ya etiquetadas por expertos («esta sacroilíaca tiene edema», «esta no») y ajustan millones de parámetros hasta reproducir la etiqueta. Después se prueban en imágenes que no han visto nunca.

Hay tres tipos de tareas:

| Tarea | Qué hace | Ejemplo en reumatología |
|---|---|---|
| **Detección o clasificación** | Dice si algo está presente o no | ¿Hay sacroileítis? ¿Hay fractura vertebral? |
| **Cuantificación o segmentación** | Mide o delimita una estructura | Grosor del cartílago, espacio articular, volumen de edema |
| **Predicción** | Estima un riesgo futuro | Progresión de la artrosis, riesgo de fractura |

Más recientemente han llegado los **grandes modelos de lenguaje** (como los asistentes conversacionales), que leen texto e imágenes a la vez. Se estudian para redactar informes o responder dudas, pero **pueden inventar datos** con apariencia convincente, por lo que no deben usarse para diagnosticar (ver [¿puede esta web diagnosticarme?](../../preguntas-frecuentes/esta-web-puede-diagnosticarme/)).

## Cómo leer las cifras de un estudio de IA

Los artículos sobre IA hablan de sensibilidad, especificidad y área bajo la curva. Esta tabla ayuda a interpretarlas:

| Medida | Qué significa | Cómo valorarla |
|---|---|---|
| **Sensibilidad** | De las personas con el hallazgo, cuántas detecta | Alta = pocos falsos negativos |
| **Especificidad** | De las personas sin el hallazgo, cuántas descarta bien | Alta = pocas falsas alarmas |
| **AUC (área bajo la curva ROC)** | Capacidad global de distinguir, de 0,5 (azar) a 1 (perfecto) | 0,7-0,8 aceptable; 0,8-0,9 buena; >0,9 excelente |
| **Concordancia con expertos (kappa)** | Si coincide con los lectores humanos | >0,6 buena; >0,8 muy buena |
| **Validación externa** | Prueba en otro hospital, con otras máquinas y pacientes | **Imprescindible**; sin ella, las cifras suelen estar infladas |

**Importante**: una AUC alta en el hospital donde se entrenó el modelo no garantiza el mismo resultado en otro centro. Y una buena precisión no demuestra que el paciente esté mejor: para eso hacen falta ensayos que midan resultados clínicos.

## Dónde se aplica: estudios clave

### Espondiloartritis axial: la resonancia de las sacroilíacas

Diagnosticar la [espondiloartritis axial](../../enfermedades/espondiloartritis-axial/) es difícil: la radiografía tarda años en mostrar cambios y la resonancia requiere lectores entrenados. Un equipo alemán (Bressem y colaboradores) publicó en *Radiology* en 2022 un modelo que detectaba cambios inflamatorios en la resonancia de las sacroilíacas con una **AUC de 0,94**; en un conjunto externo, la sensibilidad fue del **88 %** y la especificidad del **71 %**. Antes, en 2021, el mismo grupo había mostrado un rendimiento de nivel experto en la radiografía.

Estudios posteriores enseñan el problema de la generalización. Se ha descrito que modelos que funcionan bien en el hospital donde se entrenaron pierden precisión de forma notable al aplicarse en otros centros, y otros modelos recientes segmentan automáticamente la metaplasia grasa de las sacroilíacas. Ninguno sustituye a los [criterios de clasificación ASAS](../../escalas-y-valores/criterios-de-clasificacion-que-son-y-que-no-son/) ni al juicio clínico: un edema en la sacroilíaca también aparece en deportistas, tras el parto o en personas sanas.

### Artrosis de rodilla y mano

La [artrosis de rodilla](../../enfermedades/artrosis-de-rodilla/) fue de las primeras áreas: desde 2018 hay modelos que gradúan la radiografía según la escala de **Kellgren-Lawrence** con concordancia similar a la de los radiólogos, y existen programas comerciales con marcado CE y autorización de la FDA que miden el espacio articular. En investigación, la IA mide el **grosor del cartílago** en resonancia, lo que acelera los ensayos de fármacos para la artrosis (ver [nuevos tratamientos para la artrosis](../nuevos-tratamientos-para-la-artrosis/)). Recuerda que **la radiografía se correlaciona mal con el dolor**: una imagen «muy mala» puede doler poco y al revés.

### Artritis reumatoide

En la [artritis reumatoide](../../enfermedades/artritis-reumatoide/), el daño radiográfico se puntúa con el método de Sharp modificado por van der Heijde, una tarea lenta que solo se hace en ensayos. Varios grupos han desarrollado modelos que **detectan erosiones y pinzamiento** en radiografías de manos y pies y estiman la puntuación automáticamente. En ecografía, desde 2019 se publican redes neuronales que gradúan la sinovitis según la escala **EULAR-OMERACT** con concordancia cercana a la de expertos. Todavía son herramientas de investigación.

### Osteoporosis y fracturas vertebrales: el cribado oportunista

Es probablemente la aplicación con más impacto práctico a corto plazo. Se estima que **dos de cada tres fracturas vertebrales** no llegan a diagnosticarse, a pesar de que aparecen en radiografías o TC hechas por otros motivos. Los algoritmos pueden revisar automáticamente esas imágenes y:

- **Señalar fracturas vertebrales** que el informe no mencionaba ([fracturas por fragilidad](../../enfermedades/fracturas-por-fragilidad/)).
- **Estimar la densidad ósea** a partir de un TC de tórax o abdomen, o incluso de una radiografía, para identificar a quién conviene hacer una [densitometría DXA](../../diagnostico/densitometria-dxa/) y calcular el [FRAX](../../escalas-y-valores/frax-y-t-score/).

Varias herramientas de detección de fracturas vertebrales tienen ya autorización regulatoria. Su valor depende de que el hallazgo active un circuito real: valoración, densitometría y, si procede, [tratamiento de la osteoporosis](../../tratamientos/tratamiento-de-la-osteoporosis/).

### Otras áreas en investigación

- **Arteritis de células gigantes**: clasificación automática del «signo del halo» en la ecografía de las arterias temporales y axilares (trabajos presentados en congresos recientes, todavía preliminares; ver [arteritis de células gigantes](../../enfermedades/arteritis-de-celulas-gigantes/)).
- **Pulmón**: cuantificación de la [enfermedad pulmonar intersticial](../../enfermedades/enfermedad-pulmonar-intersticial-autoinmune/) en el TC de personas con [esclerosis sistémica](../../enfermedades/esclerosis-sistemica/) y predicción de su progresión.
- **Capilaroscopia**: clasificación de los patrones de esclerodermia en imágenes de los capilares del pliegue ungueal, útil para estudiar el [fenómeno de Raynaud](../../enfermedades/fenomeno-de-raynaud/).

## Estado de aprobación y regulación

- En la **Unión Europea**, un programa que ayuda a diagnosticar es un **producto sanitario** (Reglamento 2017/745) y necesita marcado CE. Además, el **Reglamento de Inteligencia Artificial** (Reglamento (UE) 2024/1689), en vigor desde agosto de 2024, clasifica la IA médica como de **alto riesgo**; sus obligaciones para estos productos se aplican de forma escalonada hasta **2027** (transparencia, supervisión humana, calidad de los datos).
- En **Estados Unidos**, la FDA mantiene una lista pública de dispositivos con IA autorizados, que ya supera el millar; la gran mayoría son de radiología, y solo unos pocos tienen relación con el aparato locomotor (fracturas, edad ósea, artrosis de rodilla, densidad ósea).
- **EULAR** publicó en 2020 unos puntos a considerar sobre **big data** que incluyen la IA (privacidad, calidad de los datos, transparencia de los algoritmos). Se ha propuesto actualizar esos puntos con un enfoque específico en la IA. A fecha de redacción **no existe una recomendación de EULAR, ACR ni SER** que indique usar un algoritmo concreto en la práctica clínica.

## Para quién

Para el paciente, la IA es casi siempre **invisible**: trabaja detrás del radiólogo o del reumatólogo. Puedes encontrarla como:

1. Un aviso en el informe de un TC de que hay una posible fractura vertebral o densidad ósea baja.
2. Una medición automática del espacio articular o del cartílago.
3. Una segunda lectura en hospitales con programas piloto.

Tienes derecho a preguntar si en tu informe ha intervenido un sistema automático y quién lo ha revisado. **Un hallazgo de imagen, lo detecte una persona o una máquina, no equivale por sí solo a una enfermedad**: debe interpretarse con tus síntomas, la exploración y los análisis.

## Límites, dudas y coste

- **Sesgos de los datos**: si un modelo se entrena sobre todo con una población (por ejemplo, de un solo país, edad o sexo), funciona peor en otras.
- **Cambio de equipo**: un escáner, un protocolo de resonancia o un ecógrafo distintos pueden degradar el rendimiento sin que nadie lo note.
- **Caja negra**: muchos modelos no explican por qué deciden; existen mapas de calor que señalan la zona, pero son una explicación parcial.
- **Sesgo de automatización**: los profesionales tienden a fiarse en exceso de la máquina, también cuando se equivoca.
- **Sobrediagnóstico**: detectar más hallazgos menores (pequeños edemas, osteofitos) puede llevar a pruebas y tratamientos innecesarios.
- **Privacidad y responsabilidad**: quién responde si el algoritmo falla, y cómo se protegen las imágenes usadas para entrenarlo.
- **Coste**: las licencias, la integración en los sistemas del hospital y la supervisión continua tienen un coste que debe compararse con el beneficio real.

## Qué falta por saber

- **Ensayos prospectivos** que demuestren que usar IA mejora el diagnóstico precoz, reduce las fracturas o evita pruebas, no solo que «acierta».
- Cómo mantener el rendimiento en el tiempo (vigilancia poscomercialización).
- Si la combinación de imagen, análisis e historia clínica en un mismo modelo permite predecir brotes o respuesta a un fármaco.
- Cómo usar con seguridad los modelos de lenguaje en la consulta y en la información al paciente.

## Fuentes

1. Bressem KK, Adams LC, Proft F, et al. Deep learning detects changes indicative of axial spondyloarthritis at MRI of sacroiliac joints. *Radiology*. 2022;305. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Deep+learning+detects+changes+indicative+of+axial+spondyloarthritis+at+MRI+of+sacroiliac+joints)
2. Bressem KK, Vahldiek JL, Adams L, et al. Deep learning for detection of radiographic sacroiliitis: achieving expert-level performance. *Arthritis Res Ther*. 2021;23. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Deep+learning+for+detection+of+radiographic+sacroiliitis%3A+achieving+expert-level+performance)
3. Gossec L, Kedra J, Servy H, et al. EULAR points to consider for the use of big data in rheumatic and musculoskeletal diseases. *Ann Rheum Dis*. 2020;79:69-76. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=EULAR+points+to+consider+for+the+use+of+big+data+in+rheumatic+and+musculoskeletal+diseases)
4. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, por el que se establecen normas armonizadas en materia de inteligencia artificial. [*Diario Oficial de la Unión Europea*](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). 2024.
5. Tiulpin A, Thevenot J, Rahtu E, et al. Automatic knee osteoarthritis diagnosis from plain radiographs: a deep learning-based approach. *Sci Rep*. 2018;8:1727. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Automatic+knee+osteoarthritis+diagnosis+from+plain+radiographs%3A+a+deep+learning-based+approach)
6. U.S. Food and Drug Administration. Artificial Intelligence-Enabled Medical Devices (lista pública, actualizada periódicamente). fda.gov
