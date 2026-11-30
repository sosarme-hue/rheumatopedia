---
title: Artificial intelligence and imaging in rheumatology
desc: Artificial intelligence already reads knee X-rays, spots hidden vertebral fractures and looks for inflammation on sacroiliac MRI. What it does well, where it fails, what is approved and what it changes for patients.
img: n-inteligencia-artificial
img_alt: Illustration of an X-ray being analysed on a computer screen
img_pie: Artificial intelligence algorithms learn to recognise patterns in thousands of medical images.
health: si
grupo: Advances
rel: diagnostico/radiografia-y-resonancia, diagnostico/ecografia-y-doppler, enfermedades/espondiloartritis-axial, diagnostico/densitometria-dxa, enfermedades/fracturas-por-fragilidad, preguntas-frecuentes/esta-web-puede-diagnosticarme
---
**In brief**

- **What it is:** **Machine learning** programs (mostly "deep" neural networks) trained on thousands of images to recognise patterns: erosions, joint space narrowing, inflammation on MRI, vertebral fractures or synovitis on ultrasound.
- **What it has shown:** In retrospective studies they reach accuracy **close to that of an expert radiologist or rheumatologist** for specific tasks, but performance **drops when they are tested in other hospitals**, and there are almost no trials showing that they improve patients' health.
- **Approval status:** Some tools carry a CE mark, UKCA mark or FDA clearance, mainly for **measuring knee osteoarthritis**, **detecting fractures** and **bone age**. None diagnoses a rheumatic disease on its own. In the EU they are regulated as medical devices and under the **Artificial Intelligence Act (2024)**.
- **Who it is for:** Today, mainly as **support** for clinicians (second reading, opportunistic osteoporosis screening, quantification). The diagnostic decision remains human.

## What it is and how it works

Rheumatology relies heavily on imaging: [X-rays and MRI](../../diagnostico/radiografia-y-resonancia/) show erosions, narrowing or bone marrow oedema; [ultrasound](../../diagnostico/ecografia-y-doppler/) shows synovitis and inflamed arteries; [bone densitometry](../../diagnostico/densitometria-dxa/) measures bone; [capillaroscopy](../../diagnostico/capilaroscopia/) looks at the capillaries of the nail fold. Reading these images well takes experience, and experts do not always agree with each other.

**Artificial intelligence (AI)** applied to imaging is usually based on **convolutional neural networks**: programs that, rather than following rules written by a programmer, **learn from examples**. They are shown thousands of images already labelled by experts ("this sacroiliac joint has oedema", "this one does not") and adjust millions of parameters until they reproduce the label. They are then tested on images they have never seen.

There are three kinds of task:

| Task | What it does | Example in rheumatology |
|---|---|---|
| **Detection or classification** | Says whether something is present | Is there sacroiliitis? Is there a vertebral fracture? |
| **Quantification or segmentation** | Measures or outlines a structure | Cartilage thickness, joint space, volume of oedema |
| **Prediction** | Estimates a future risk | Progression of osteoarthritis, fracture risk |

More recently, **large language models** (such as conversational assistants) have arrived; they read text and images together. They are being studied for drafting reports or answering questions, but they **can invent plausible-sounding facts**, so they should not be used for diagnosis (see [can this website diagnose me?](../../preguntas-frecuentes/esta-web-puede-diagnosticarme/)).

## How to read the numbers in an AI study

Papers on AI talk about sensitivity, specificity and area under the curve. This table helps interpret them:

| Measure | What it means | How to judge it |
|---|---|---|
| **Sensitivity** | Of people with the finding, how many it detects | High = few false negatives |
| **Specificity** | Of people without the finding, how many it correctly rules out | High = few false alarms |
| **AUC (area under the ROC curve)** | Overall ability to discriminate, from 0.5 (chance) to 1 (perfect) | 0.7-0.8 acceptable; 0.8-0.9 good; >0.9 excellent |
| **Agreement with experts (kappa)** | Whether it agrees with human readers | >0.6 good; >0.8 very good |
| **External validation** | Testing in another hospital, with other scanners and patients | **Essential**; without it the figures are usually inflated |

**Important**: a high AUC in the hospital where the model was trained does not guarantee the same result elsewhere. And good accuracy does not prove that patients are better off: that requires trials measuring clinical outcomes.

## Where it is being used: key studies

### Axial spondyloarthritis: sacroiliac MRI

Diagnosing [axial spondyloarthritis](../../enfermedades/espondiloartritis-axial/) is difficult: X-rays take years to show changes and MRI requires trained readers. A German team (Bressem and colleagues) published a model in *Radiology* in 2022 that detected inflammatory changes on sacroiliac MRI with an **AUC of 0.94**; in an external dataset sensitivity was **88%** and specificity **71%**. In 2021 the same group had shown expert-level performance on plain X-rays.

Later studies illustrate the problem of generalisation. Models that perform well in the hospital where they were trained have been reported to lose accuracy markedly when applied in other centres, and other recent models automatically outline fat metaplasia in the sacroiliac joints. None replaces the [ASAS classification criteria](../../escalas-y-valores/criterios-de-clasificacion-que-son-y-que-no-son/) or clinical judgement: sacroiliac oedema also appears in athletes, after childbirth and in healthy people.

### Knee and hand osteoarthritis

[Knee osteoarthritis](../../enfermedades/artrosis-de-rodilla/) was one of the first areas: since 2018 there have been models that grade X-rays on the **Kellgren-Lawrence** scale with agreement similar to radiologists, and there are commercial programs with a CE mark and FDA clearance that measure joint space. In research, AI measures **cartilage thickness** on MRI, which speeds up trials of osteoarthritis drugs (see [new treatments for osteoarthritis](../nuevos-tratamientos-para-la-artrosis/)). Remember that **X-ray appearance correlates poorly with pain**: a "very bad" image may hurt little, and vice versa.

### Rheumatoid arthritis

In [rheumatoid arthritis](../../enfermedades/artritis-reumatoide/), X-ray damage is scored with the van der Heijde-modified Sharp method, a slow task done only in trials. Several groups have developed models that **detect erosions and joint space narrowing** on hand and foot X-rays and estimate the score automatically. On ultrasound, neural networks grading synovitis on the **EULAR-OMERACT** scale with agreement close to experts have been published since 2019. These remain research tools.

### Osteoporosis and vertebral fractures: opportunistic screening

This is probably the application with the greatest short-term practical impact. An estimated **two in three vertebral fractures** are never diagnosed, even though they appear on X-rays or CT scans done for other reasons. Algorithms can automatically review those images and:

- **Flag vertebral fractures** that the report did not mention ([fragility fractures](../../enfermedades/fracturas-por-fragilidad/)).
- **Estimate bone density** from a chest or abdominal CT, or even from an X-ray, to identify who should have a [DXA scan](../../diagnostico/densitometria-dxa/) and a [FRAX](../../escalas-y-valores/frax-y-t-score/) calculation.

Several vertebral fracture detection tools already have regulatory clearance. Their value depends on the finding triggering a real pathway: assessment, densitometry and, where appropriate, [osteoporosis treatment](../../tratamientos/tratamiento-de-la-osteoporosis/). In the UK, this fits naturally with Fracture Liaison Services.

### Other areas under research

- **Giant cell arteritis**: automatic classification of the "halo sign" on ultrasound of the temporal and axillary arteries (recent, still preliminary congress presentations; see [giant cell arteritis](../../enfermedades/arteritis-de-celulas-gigantes/)).
- **Lungs**: quantifying [interstitial lung disease](../../enfermedades/enfermedad-pulmonar-intersticial-autoinmune/) on CT in people with [systemic sclerosis](../../enfermedades/esclerosis-sistemica/) and predicting its progression.
- **Capillaroscopy**: classifying scleroderma patterns in images of nail-fold capillaries, useful when investigating [Raynaud's phenomenon](../../enfermedades/fenomeno-de-raynaud/).

## Approval status and regulation

- In the **European Union**, software that helps make a diagnosis is a **medical device** (Regulation 2017/745) and needs a CE mark. In addition, the **Artificial Intelligence Act** (Regulation (EU) 2024/1689), in force since August 2024, classes medical AI as **high risk**; its obligations for these products apply in stages up to **2027** (transparency, human oversight, data quality).
- In the **United Kingdom**, the MHRA regulates AI as software as a medical device and runs a programme to adapt the rules to AI; NICE assesses some digital tools through its early value assessments.
- In the **United States**, the FDA keeps a public list of authorised AI-enabled devices, which now exceeds a thousand; the great majority are in radiology, and only a few relate to the musculoskeletal system (fractures, bone age, knee osteoarthritis, bone density).
- **EULAR** published points to consider on **big data** in 2020 that include AI (privacy, data quality, algorithm transparency). An update of these points focused specifically on AI has been proposed. At the time of writing there is **no EULAR, ACR, BSR or Spanish Society of Rheumatology (SER) recommendation** to use a particular algorithm in clinical practice.

## Who it is for

For patients, AI is almost always **invisible**: it works behind the radiologist or rheumatologist. You may come across it as:

1. A note in a CT report that there may be a vertebral fracture or low bone density.
2. An automatic measurement of joint space or cartilage.
3. A second reading in hospitals running pilot programmes.

You are entitled to ask whether an automated system was involved in your report and who checked it. **An imaging finding, whether spotted by a person or a machine, is not in itself a disease**: it must be interpreted alongside your symptoms, examination and blood tests.

## Limits, doubts and cost

- **Data bias**: if a model is trained mostly on one population (for example one country, age group or sex), it works less well in others.
- **Equipment changes**: a different scanner, MRI protocol or ultrasound machine can degrade performance without anyone noticing.
- **Black box**: many models do not explain their decisions; heat maps highlighting the area exist but are only a partial explanation.
- **Automation bias**: clinicians tend to over-trust the machine, including when it is wrong.
- **Overdiagnosis**: detecting more minor findings (small areas of oedema, osteophytes) can lead to unnecessary tests and treatment.
- **Privacy and liability**: who is responsible if the algorithm fails, and how the images used to train it are protected.
- **Cost**: licences, integration into hospital systems and ongoing monitoring cost money, which must be weighed against real benefit.

## What we still need to know

- **Prospective trials** showing that using AI improves early diagnosis, reduces fractures or avoids tests, not merely that it "gets it right".
- How to keep performance stable over time (post-market surveillance).
- Whether combining imaging, blood tests and clinical records in a single model can predict flares or response to a drug.
- How to use language models safely in clinics and in patient information.

## Sources

1. Bressem KK, Adams LC, Proft F, et al. Deep learning detects changes indicative of axial spondyloarthritis at MRI of sacroiliac joints. *Radiology*. 2022;305. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Deep+learning+detects+changes+indicative+of+axial+spondyloarthritis+at+MRI+of+sacroiliac+joints)
2. Bressem KK, Vahldiek JL, Adams L, et al. Deep learning for detection of radiographic sacroiliitis: achieving expert-level performance. *Arthritis Res Ther*. 2021;23. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Deep+learning+for+detection+of+radiographic+sacroiliitis%3A+achieving+expert-level+performance)
3. Gossec L, Kedra J, Servy H, et al. EULAR points to consider for the use of big data in rheumatic and musculoskeletal diseases. *Ann Rheum Dis*. 2020;79:69-76. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=EULAR+points+to+consider+for+the+use+of+big+data+in+rheumatic+and+musculoskeletal+diseases)
4. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. [*Official Journal of the European Union*](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). 2024.
5. Tiulpin A, Thevenot J, Rahtu E, et al. Automatic knee osteoarthritis diagnosis from plain radiographs: a deep learning-based approach. *Sci Rep*. 2018;8:1727. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Automatic+knee+osteoarthritis+diagnosis+from+plain+radiographs%3A+a+deep+learning-based+approach)
6. U.S. Food and Drug Administration. Artificial Intelligence-Enabled Medical Devices (public list, updated regularly). fda.gov
