#!/usr/bin/env python3
"""Genera CATALOGO.txt de Gastroenteropedia.
sección ES|sección EN|nº|slug ES|slug EN|Título ES|Title EN|grupo ES|grupo EN|img"""
import os
G = lambda es, en: (es, en)
SECS = [
 ("aparato-digestivo", "the-digestive-system", [
  (G("Anatomía y función", "Anatomy and function"), [
   ("el-aparato-digestivo", "the-digestive-system-overview", "El aparato digestivo: un viaje de nueve metros", "The digestive system: a nine-metre journey", "aparato"),
   ("boca-y-esofago", "mouth-and-oesophagus", "Boca, deglución y esófago", "Mouth, swallowing and the oesophagus", "esofago"),
   ("el-estomago", "the-stomach", "El estómago y el ácido gástrico", "The stomach and gastric acid", "estomago"),
   ("intestino-delgado", "small-intestine", "El intestino delgado: digestión y absorción", "The small intestine: digestion and absorption", "delgado"),
   ("colon-recto-y-ano", "colon-rectum-and-anus", "Colon, recto y ano", "Colon, rectum and anus", "colon"),
   ("el-higado", "the-liver", "El hígado: el laboratorio del cuerpo", "The liver: the body's chemical factory", "higado"),
   ("vesicula-y-vias-biliares", "gallbladder-and-bile-ducts", "Vesícula y vías biliares", "Gallbladder and bile ducts", "vesicula"),
   ("el-pancreas", "the-pancreas", "El páncreas exocrino", "The exocrine pancreas", "pancreas"),
   ("microbiota-intestinal", "gut-microbiota", "La microbiota intestinal", "The gut microbiota", "microbiota"),
   ("eje-intestino-cerebro", "gut-brain-axis", "El eje intestino-cerebro", "The gut-brain axis", "eje"),
   ("sistema-inmunitario-intestinal", "gut-immune-system", "El intestino como órgano inmunitario", "The gut as an immune organ", "inmune"),
   ("como-se-digieren-los-alimentos", "how-food-is-digested", "Cómo se digieren grasas, proteínas e hidratos", "How fats, proteins and carbohydrates are digested", "digestion"),
  ]),
 ]),
 ("enfermedades", "conditions", [
  (G("Esófago", "Oesophagus"), [
   ("enfermedad-por-reflujo-gastroesofagico", "gastro-oesophageal-reflux-disease", "Enfermedad por reflujo gastroesofágico (ERGE)", "Gastro-oesophageal reflux disease (GORD)", "erge"),
   ("esofago-de-barrett", "barretts-oesophagus", "Esófago de Barrett", "Barrett's oesophagus", "barrett"),
   ("esofagitis-eosinofilica", "eosinophilic-oesophagitis", "Esofagitis eosinofílica", "Eosinophilic oesophagitis", "eoe"),
   ("acalasia-y-trastornos-motores-del-esofago", "achalasia-and-oesophageal-motility-disorders", "Acalasia y trastornos motores del esófago", "Achalasia and oesophageal motility disorders", "acalasia"),
   ("hernia-de-hiato", "hiatus-hernia", "Hernia de hiato", "Hiatus hernia", "hiato"),
   ("cancer-de-esofago", "oesophageal-cancer", "Cáncer de esófago", "Oesophageal cancer", "cancer-esofago"),
  ]),
  (G("Estómago y duodeno", "Stomach and duodenum"), [
   ("infeccion-por-helicobacter-pylori", "helicobacter-pylori-infection", "Infección por Helicobacter pylori", "Helicobacter pylori infection", "hpylori"),
   ("ulcera-peptica", "peptic-ulcer", "Úlcera péptica (gástrica y duodenal)", "Peptic ulcer (gastric and duodenal)", "ulcera"),
   ("gastritis", "gastritis", "Gastritis aguda, crónica y atrófica", "Acute, chronic and atrophic gastritis", "gastritis"),
   ("dispepsia-funcional", "functional-dyspepsia", "Dispepsia funcional", "Functional dyspepsia", "dispepsia"),
   ("gastroparesia", "gastroparesis", "Gastroparesia", "Gastroparesis", "gastroparesia"),
   ("cancer-gastrico", "gastric-cancer", "Cáncer gástrico", "Gastric cancer", "cancer-gastrico"),
   ("hemorragia-digestiva-alta", "upper-gastrointestinal-bleeding", "Hemorragia digestiva alta", "Upper gastrointestinal bleeding", "hda"),
  ]),
  (G("Intestino delgado", "Small intestine"), [
   ("enfermedad-celiaca", "coeliac-disease", "Enfermedad celíaca", "Coeliac disease", "celiaca"),
   ("sensibilidad-al-gluten-no-celiaca", "non-coeliac-gluten-sensitivity", "Sensibilidad al gluten/trigo no celíaca", "Non-coeliac gluten/wheat sensitivity", "gluten"),
   ("intolerancia-a-la-lactosa", "lactose-intolerance", "Intolerancia a la lactosa y otras malabsorciones de azúcares", "Lactose intolerance and other sugar malabsorption", "lactosa"),
   ("sobrecrecimiento-bacteriano-sibo", "small-intestinal-bacterial-overgrowth", "Sobrecrecimiento bacteriano del intestino delgado (SIBO)", "Small intestinal bacterial overgrowth (SIBO)", "sibo"),
   ("malabsorcion", "malabsorption", "Síndromes de malabsorción", "Malabsorption syndromes", "malabsorcion"),
   ("gastroenteritis-aguda", "acute-gastroenteritis", "Gastroenteritis aguda", "Acute gastroenteritis", "gastroenteritis"),
   ("intoxicacion-alimentaria", "food-poisoning", "Intoxicación alimentaria", "Food poisoning", "intoxicacion"),
   ("infeccion-por-clostridioides-difficile", "clostridioides-difficile-infection", "Infección por Clostridioides difficile", "Clostridioides difficile infection", "cdiff"),
   ("parasitos-intestinales", "intestinal-parasites", "Parásitos intestinales", "Intestinal parasites", "parasitos"),
  ]),
  (G("Enfermedad inflamatoria intestinal", "Inflammatory bowel disease"), [
   ("enfermedad-de-crohn", "crohns-disease", "Enfermedad de Crohn", "Crohn's disease", "crohn"),
   ("colitis-ulcerosa", "ulcerative-colitis", "Colitis ulcerosa", "Ulcerative colitis", "cu"),
   ("colitis-microscopica", "microscopic-colitis", "Colitis microscópica", "Microscopic colitis", "microscopica"),
   ("eii-embarazo-y-vida-diaria", "ibd-pregnancy-and-daily-life", "EII: embarazo, viajes, trabajo y vida diaria", "IBD: pregnancy, travel, work and daily life", "eii-vida"),
   ("manifestaciones-extraintestinales-de-la-eii", "extraintestinal-manifestations-of-ibd", "Manifestaciones extraintestinales de la EII", "Extraintestinal manifestations of IBD", "eii-extra"),
  ]),
  (G("Colon, recto y ano", "Colon, rectum and anus"), [
   ("sindrome-del-intestino-irritable", "irritable-bowel-syndrome", "Síndrome del intestino irritable", "Irritable bowel syndrome", "sii"),
   ("estrenimiento-cronico", "chronic-constipation", "Estreñimiento crónico", "Chronic constipation", "estrenimiento"),
   ("enfermedad-diverticular", "diverticular-disease", "Diverticulosis y diverticulitis", "Diverticulosis and diverticulitis", "diverticulos"),
   ("polipos-de-colon", "colon-polyps", "Pólipos de colon", "Colon polyps", "polipos"),
   ("cancer-colorrectal", "colorectal-cancer", "Cáncer colorrectal", "Colorectal cancer", "ccr"),
   ("sindrome-de-lynch-y-poliposis", "lynch-syndrome-and-polyposis", "Síndrome de Lynch y poliposis hereditarias", "Lynch syndrome and inherited polyposis", "lynch"),
   ("colitis-isquemica", "ischaemic-colitis", "Colitis isquémica e isquemia mesentérica", "Ischaemic colitis and mesenteric ischaemia", "isquemica"),
   ("hemorroides", "haemorrhoids", "Hemorroides", "Haemorrhoids", "hemorroides"),
   ("fisura-anal-y-fistula", "anal-fissure-and-fistula", "Fisura anal, absceso y fístula", "Anal fissure, abscess and fistula", "fisura"),
   ("incontinencia-fecal", "faecal-incontinence", "Incontinencia fecal", "Faecal incontinence", "incontinencia"),
   ("hemorragia-digestiva-baja", "lower-gastrointestinal-bleeding", "Hemorragia digestiva baja", "Lower gastrointestinal bleeding", "hdb"),
   ("apendicitis", "appendicitis", "Apendicitis aguda", "Acute appendicitis", "apendicitis"),
  ]),
  (G("Hígado", "Liver"), [
   ("enfermedad-hepatica-metabolica-masld", "metabolic-liver-disease-masld", "Hígado graso: enfermedad hepática metabólica (MASLD)", "Fatty liver: metabolic dysfunction-associated steatotic liver disease (MASLD)", "masld"),
   ("enfermedad-hepatica-por-alcohol", "alcohol-related-liver-disease", "Enfermedad hepática por alcohol", "Alcohol-related liver disease", "alcohol"),
   ("hepatitis-viricas", "viral-hepatitis", "Hepatitis víricas A, B, C, D y E", "Viral hepatitis A, B, C, D and E", "hepatitis"),
   ("hepatitis-b-cronica", "chronic-hepatitis-b", "Hepatitis B crónica", "Chronic hepatitis B", "vhb"),
   ("hepatitis-c", "hepatitis-c", "Hepatitis C", "Hepatitis C", "vhc"),
   ("cirrosis-hepatica", "liver-cirrhosis", "Cirrosis hepática", "Liver cirrhosis", "cirrosis"),
   ("ascitis", "ascites", "Ascitis y peritonitis bacteriana espontánea", "Ascites and spontaneous bacterial peritonitis", "ascitis"),
   ("varices-esofagicas", "oesophageal-varices", "Hipertensión portal y varices esofágicas", "Portal hypertension and oesophageal varices", "varices"),
   ("encefalopatia-hepatica", "hepatic-encephalopathy", "Encefalopatía hepática", "Hepatic encephalopathy", "encefalopatia"),
   ("hepatitis-autoinmune", "autoimmune-hepatitis", "Hepatitis autoinmune", "Autoimmune hepatitis", "hai"),
   ("colangitis-biliar-primaria", "primary-biliary-cholangitis", "Colangitis biliar primaria", "Primary biliary cholangitis", "cbp"),
   ("colangitis-esclerosante-primaria", "primary-sclerosing-cholangitis", "Colangitis esclerosante primaria", "Primary sclerosing cholangitis", "cep"),
   ("hemocromatosis-y-wilson", "haemochromatosis-and-wilson-disease", "Hemocromatosis y enfermedad de Wilson", "Haemochromatosis and Wilson disease", "hemocromatosis"),
   ("hepatotoxicidad-por-farmacos", "drug-induced-liver-injury", "Hepatotoxicidad por fármacos y plantas", "Drug- and herb-induced liver injury", "dili"),
   ("insuficiencia-hepatica-aguda", "acute-liver-failure", "Insuficiencia hepática aguda", "Acute liver failure", "iha"),
   ("cancer-de-higado", "liver-cancer", "Cáncer de hígado (hepatocarcinoma)", "Liver cancer (hepatocellular carcinoma)", "chc"),
   ("sindrome-de-gilbert", "gilbert-syndrome", "Síndrome de Gilbert", "Gilbert syndrome", "gilbert"),
  ]),
  (G("Vesícula, vías biliares y páncreas", "Gallbladder, bile ducts and pancreas"), [
   ("calculos-biliares", "gallstones", "Cálculos biliares y cólico biliar", "Gallstones and biliary colic", "calculos"),
   ("colecistitis-y-colangitis", "cholecystitis-and-cholangitis", "Colecistitis y colangitis agudas", "Acute cholecystitis and cholangitis", "colecistitis"),
   ("pancreatitis-aguda", "acute-pancreatitis", "Pancreatitis aguda", "Acute pancreatitis", "pancreatitis"),
   ("pancreatitis-cronica", "chronic-pancreatitis", "Pancreatitis crónica e insuficiencia pancreática", "Chronic pancreatitis and pancreatic insufficiency", "pc"),
   ("quistes-pancreaticos", "pancreatic-cysts", "Quistes de páncreas (TPMI y otros)", "Pancreatic cysts (IPMN and others)", "quistes"),
   ("cancer-de-pancreas", "pancreatic-cancer", "Cáncer de páncreas", "Pancreatic cancer", "cancer-pancreas"),
   ("cancer-de-vias-biliares", "biliary-tract-cancer", "Cáncer de vesícula y vías biliares", "Gallbladder and bile duct cancer", "colangio"),
  ]),
  (G("Infancia y otras situaciones", "Children and special situations"), [
   ("problemas-digestivos-en-ninos", "digestive-problems-in-children", "Problemas digestivos en niños: cólico, reflujo y estreñimiento", "Digestive problems in children: colic, reflux and constipation", "ninos"),
   ("alergia-a-la-proteina-de-leche", "cows-milk-protein-allergy", "Alergia a la proteína de la leche de vaca", "Cow's milk protein allergy", "aplv"),
   ("problemas-digestivos-en-el-embarazo", "digestive-problems-in-pregnancy", "Aparato digestivo y embarazo", "The digestive system in pregnancy", "embarazo"),
   ("tumores-neuroendocrinos-y-gist", "neuroendocrine-tumours-and-gist", "Tumores neuroendocrinos y GIST", "Neuroendocrine tumours and GIST", "net"),
   ("obstruccion-intestinal", "bowel-obstruction", "Obstrucción intestinal e íleo", "Bowel obstruction and ileus", "obstruccion"),
   ("cuerpos-extranos-y-causticos", "foreign-bodies-and-caustics", "Cuerpos extraños e ingestión de cáusticos", "Swallowed foreign bodies and caustic ingestion", "cuerpos"),
  ]),
  (G("Esófago", "Oesophagus"), [
   ("diverticulos-y-estenosis-del-esofago", "oesophageal-diverticula-and-strictures", "Divertículos y estenosis del esófago", "Oesophageal diverticula and strictures", "zenker"),
  ]),
  (G("Estómago y duodeno", "Stomach and duodenum"), [
   ("gastritis-autoinmune-atrofia-y-metaplasia", "autoimmune-gastritis-atrophy-and-metaplasia", "Gastritis autoinmune, atrofia y metaplasia intestinal gástricas", "Autoimmune gastritis, gastric atrophy and intestinal metaplasia", "atrofia"),
  ]),
  (G("Estómago y duodeno", "Stomach and duodenum"), [
   ("polipos-gastricos", "gastric-polyps", "Pólipos gástricos", "Gastric polyps", "polipos-gastricos"),
  ]),
  (G("Estómago y duodeno", "Stomach and duodenum"), [
   ("sindrome-de-dumping", "dumping-syndrome", "Síndrome de dumping y problemas tras cirugía gástrica", "Dumping syndrome and problems after gastric surgery", "dumping"),
  ]),
  (G("Intestino delgado", "Small intestine"), [
   ("sindrome-de-intestino-corto", "short-bowel-syndrome", "Síndrome de intestino corto", "Short bowel syndrome", "intestino-corto"),
  ]),
  (G("Intestino delgado", "Small intestine"), [
   ("diarrea-por-acidos-biliares", "bile-acid-diarrhoea", "Diarrea por ácidos biliares", "Bile acid diarrhoea", "acidos-biliares"),
  ]),
  (G("Intestino delgado", "Small intestine"), [
   ("enfermedad-de-whipple-y-enteropatias-raras", "whipple-disease-and-rare-enteropathies", "Enfermedad de Whipple y otras enteropatías raras", "Whipple disease and other rare enteropathies", "whipple"),
  ]),
  (G("Colon, recto y ano", "Colon, rectum and anus"), [
   ("prolapso-rectal-y-defecacion-obstructiva", "rectal-prolapse-and-obstructed-defecation", "Prolapso rectal, defecación obstructiva y suelo pélvico", "Rectal prolapse, obstructed defecation and the pelvic floor", "prolapso"),
  ]),
  (G("Estómago y duodeno", "Stomach and duodenum"), [
   ("rumiacion-y-vomitos-ciclicos", "rumination-and-cyclic-vomiting", "Síndrome de rumiación y vómitos cíclicos", "Rumination syndrome and cyclic vomiting", "rumiacion"),
  ]),
  (G("Vesícula, vías biliares y páncreas", "Gallbladder, bile ducts and pancreas"), [
   ("coledocolitiasis-y-estenosis-biliares", "bile-duct-stones-and-strictures", "Coledocolitiasis y estenosis biliares", "Bile duct stones and biliary strictures", "coledocolitiasis"),
  ]),
  (G("Vesícula, vías biliares y páncreas", "Gallbladder, bile ducts and pancreas"), [
   ("polipos-de-vesicula", "gallbladder-polyps", "Pólipos de vesícula", "Gallbladder polyps", "polipos-vesicula"),
  ]),
  (G("Vesícula, vías biliares y páncreas", "Gallbladder, bile ducts and pancreas"), [
   ("pancreatitis-autoinmune-e-igg4", "autoimmune-pancreatitis-and-igg4-disease", "Pancreatitis autoinmune y enfermedad relacionada con IgG4", "Autoimmune pancreatitis and IgG4-related disease", "igg4"),
  ]),
  (G("Vesícula, vías biliares y páncreas", "Gallbladder, bile ducts and pancreas"), [
   ("colecciones-y-necrosis-pancreaticas", "pancreatic-collections-and-necrosis", "Pseudoquistes, colecciones y necrosis pancreáticas", "Pancreatic pseudocysts, collections and necrosis", "necrosis"),
  ]),
  (G("Infancia y otras situaciones", "Children and special situations"), [
   ("aparato-digestivo-en-personas-mayores", "the-digestive-system-in-older-people", "Aparato digestivo en personas mayores", "The digestive system in older people", "mayores"),
  ]),
  (G("Infancia y otras situaciones", "Children and special situations"), [
   ("diabetes-y-aparato-digestivo", "diabetes-and-the-digestive-system", "Diabetes y aparato digestivo", "Diabetes and the digestive system", "diabetes"),
  ]),
  (G("Infancia y otras situaciones", "Children and special situations"), [
   ("nutricion-tras-cirugia-bariatrica", "nutrition-after-bariatric-surgery", "Nutrición y problemas digestivos tras cirugía bariátrica", "Nutrition and digestive problems after bariatric surgery", "post-bariatrica"),
  ]),
  (G("Infancia y otras situaciones", "Children and special situations"), [
   ("aparato-digestivo-en-inmunodeprimidos-y-trasplantados", "the-gut-in-immunosuppression-and-transplantation", "Aparato digestivo en personas inmunodeprimidas y trasplantadas", "The gut in immunosuppression and transplantation", "inmunodeprimidos"),
  ]),
 ]),
 ("sintomas", "symptoms", [
  (G("Síntomas", "Symptoms"), [
   ("dolor-abdominal", "abdominal-pain", "Dolor abdominal: qué puede ser", "Abdominal pain: what it might be", "dolor"),
   ("ardor-y-acidez", "heartburn", "Ardor y acidez (pirosis)", "Heartburn", "ardor"),
   ("dificultad-para-tragar", "difficulty-swallowing", "Dificultad para tragar (disfagia)", "Difficulty swallowing (dysphagia)", "disfagia"),
   ("nauseas-y-vomitos", "nausea-and-vomiting", "Náuseas y vómitos", "Nausea and vomiting", "nauseas"),
   ("diarrea", "diarrhoea", "Diarrea aguda y crónica", "Acute and chronic diarrhoea", "diarrea"),
   ("estrenimiento", "constipation", "Estreñimiento", "Constipation", "estrenido"),
   ("hinchazon-y-gases", "bloating-and-wind", "Hinchazón abdominal y gases", "Bloating and wind", "gases"),
   ("sangre-en-las-heces", "blood-in-stools", "Sangre en las heces", "Blood in the stools", "sangre"),
   ("heces-negras", "black-stools", "Heces negras (melena)", "Black stools (melaena)", "melena"),
   ("ictericia", "jaundice", "Ictericia: piel y ojos amarillos", "Jaundice: yellow skin and eyes", "ictericia"),
   ("perdida-de-peso", "unintentional-weight-loss", "Pérdida de peso sin motivo", "Unintentional weight loss", "peso"),
   ("anemia-ferropenica-digestiva", "iron-deficiency-anaemia-and-the-gut", "Anemia por falta de hierro y aparato digestivo", "Iron deficiency anaemia and the gut", "anemia"),
   ("transaminasas-altas", "raised-liver-enzymes", "Transaminasas altas en un análisis", "Raised liver enzymes on a blood test", "transaminasas"),
   ("mal-aliento-y-eructos", "bad-breath-and-belching", "Mal aliento, eructos e hipo", "Bad breath, belching and hiccups", "eructos"),
   ("picor-anal", "anal-itching", "Picor y dolor anal", "Anal itching and pain", "picor"),
  ]),
 ]),
 ("diagnostico", "diagnosis", [
  (G("Endoscopia", "Endoscopy"), [
   ("gastroscopia", "gastroscopy", "Gastroscopia (endoscopia digestiva alta)", "Gastroscopy (upper GI endoscopy)", "gastroscopia"),
   ("colonoscopia", "colonoscopy", "Colonoscopia", "Colonoscopy", "colonoscopia"),
   ("preparacion-para-la-colonoscopia", "bowel-preparation-for-colonoscopy", "Cómo prepararse para la colonoscopia", "How to prepare for a colonoscopy", "preparacion"),
   ("sedacion-en-endoscopia", "sedation-for-endoscopy", "Sedación en endoscopia", "Sedation for endoscopy", "sedacion"),
   ("capsula-endoscopica", "capsule-endoscopy", "Cápsula endoscópica y enteroscopia", "Capsule endoscopy and enteroscopy", "capsula"),
   ("ecoendoscopia", "endoscopic-ultrasound", "Ecoendoscopia", "Endoscopic ultrasound (EUS)", "ecoendoscopia"),
   ("cpre", "ercp", "CPRE (colangiopancreatografía retrógrada endoscópica)", "ERCP (endoscopic retrograde cholangiopancreatography)", "cpre"),
   ("biopsia-y-anatomia-patologica", "biopsy-and-pathology", "Biopsias digestivas: cómo leer el informe", "GI biopsies: how to read the report", "biopsia"),
  ]),
  (G("Pruebas funcionales y de laboratorio", "Function and laboratory tests"), [
   ("pruebas-de-helicobacter-pylori", "helicobacter-pylori-tests", "Pruebas de Helicobacter pylori: aliento, heces y biopsia", "Helicobacter pylori tests: breath, stool and biopsy", "test-hp"),
   ("ph-metria-e-impedanciometria", "ph-monitoring-and-impedance", "pH-metría e impedanciometría", "pH monitoring and impedance testing", "phmetria"),
   ("manometria-esofagica-y-anorrectal", "oesophageal-and-anorectal-manometry", "Manometría esofágica y anorrectal", "Oesophageal and anorectal manometry", "manometria"),
   ("test-de-aliento", "hydrogen-breath-tests", "Test de aliento de hidrógeno (lactosa, fructosa, SIBO)", "Hydrogen breath tests (lactose, fructose, SIBO)", "aliento"),
   ("sangre-oculta-en-heces", "faecal-immunochemical-test", "Sangre oculta en heces (test FIT)", "Faecal immunochemical test (FIT)", "fit"),
   ("calprotectina-fecal", "faecal-calprotectin", "Calprotectina fecal", "Faecal calprotectin", "calprotectina"),
   ("analisis-de-heces", "stool-tests", "Análisis de heces: cultivo, parásitos, elastasa y toxinas", "Stool tests: culture, parasites, elastase and toxins", "heces"),
   ("perfil-hepatico", "liver-function-tests", "Perfil hepático: cómo leer el análisis del hígado", "Liver blood tests: how to read them", "perfil"),
   ("serologia-de-celiaquia-y-genetica", "coeliac-serology-and-genetics", "Serología de celiaquía y estudio genético HLA", "Coeliac serology and HLA genetics", "serologia"),
  ]),
  (G("Imagen", "Imaging"), [
   ("ecografia-abdominal", "abdominal-ultrasound", "Ecografía abdominal", "Abdominal ultrasound", "ecografia"),
   ("elastografia-hepatica", "liver-elastography", "Elastografía hepática (FibroScan) y FIB-4", "Liver elastography (FibroScan) and FIB-4", "elastografia"),
   ("tc-y-colonografia", "ct-and-ct-colonography", "TC abdominal y colonografía por TC", "Abdominal CT and CT colonography", "tc"),
   ("resonancia-y-colangiorresonancia", "mri-and-mrcp", "Resonancia, colangiorresonancia y enterorresonancia", "MRI, MRCP and MR enterography", "rm"),
   ("estudios-baritados-y-vaciamiento", "barium-studies-and-gastric-emptying", "Estudios con bario y vaciamiento gástrico", "Barium studies and gastric emptying", "bario"),
  ]),
  (G("Genética y riesgo", "Genetics and risk"), [
   ("estudio-genetico-y-riesgo-familiar", "genetic-testing-and-family-risk", "Estudio genético y riesgo familiar de cáncer digestivo", "Genetic testing and family risk of digestive cancer", "genetica"),
  ]),
 ]),
 ("tratamientos", "treatments", [
  (G("Endoscopia terapéutica", "Therapeutic endoscopy"), [
   ("polipectomia-y-reseccion-endoscopica", "polypectomy-and-endoscopic-resection", "Polipectomía y resección endoscópica (EMR y ESD)", "Polypectomy and endoscopic resection (EMR and ESD)", "polipectomia"),
   ("tratamiento-endoscopico-de-la-hemorragia", "endoscopic-haemostasis", "Tratamiento endoscópico de la hemorragia y ligadura de varices", "Endoscopic haemostasis and variceal banding", "hemostasia"),
   ("protesis-y-dilataciones", "stents-and-dilatation", "Prótesis, dilataciones y POEM", "Stents, dilatation and POEM", "protesis"),
   ("ablacion-del-esofago-de-barrett", "barrett-ablation", "Ablación del esófago de Barrett", "Ablation for Barrett's oesophagus", "ablacion"),
  ]),
  (G("Cirugía y otros procedimientos", "Surgery and other procedures"), [
   ("colecistectomia", "cholecystectomy", "Colecistectomía", "Cholecystectomy", "colecistectomia"),
   ("cirugia-antirreflujo", "anti-reflux-surgery", "Cirugía antirreflujo (funduplicatura)", "Anti-reflux surgery (fundoplication)", "funduplicatura"),
   ("cirugia-de-la-eii-y-ostomias", "ibd-surgery-and-stomas", "Cirugía de la EII y ostomías", "IBD surgery and stomas", "ostomia"),
   ("cirugia-bariatrica", "bariatric-surgery", "Cirugía bariátrica y endoscopia bariátrica", "Bariatric surgery and endoscopic bariatric therapy", "bariatrica"),
   ("tips-y-paracentesis", "tips-and-paracentesis", "TIPS y paracentesis", "TIPS and paracentesis", "tips"),
   ("trasplante-hepatico", "liver-transplant", "Trasplante hepático", "Liver transplant", "trasplante"),
   ("trasplante-de-microbiota-fecal", "faecal-microbiota-transplant", "Trasplante de microbiota fecal", "Faecal microbiota transplant", "tmf"),
  ]),
  (G("Nutrición y estilo de vida", "Nutrition and lifestyle"), [
   ("dieta-baja-en-fodmap", "low-fodmap-diet", "Dieta baja en FODMAP", "The low-FODMAP diet", "fodmap"),
   ("dieta-sin-gluten", "gluten-free-diet", "Dieta sin gluten", "The gluten-free diet", "singluten"),
   ("nutricion-enteral-y-parenteral", "enteral-and-parenteral-nutrition", "Nutrición enteral y parenteral", "Enteral and parenteral nutrition", "enteral"),
   ("rehidratacion-oral", "oral-rehydration", "Rehidratación oral", "Oral rehydration", "rehidratacion"),
   ("terapias-psicologicas-e-hipnoterapia", "gut-directed-psychological-therapies", "Terapias psicológicas e hipnoterapia dirigidas al intestino", "Gut-directed psychological therapies and hypnotherapy", "hipnosis"),
   ("biofeedback-y-rehabilitacion-del-suelo-pelvico", "biofeedback-and-pelvic-floor-rehabilitation", "Biofeedback y rehabilitación del suelo pélvico", "Biofeedback and pelvic floor rehabilitation", "biofeedback"),
  ]),
  (G("Oncología digestiva", "Digestive oncology"), [
   ("tratamiento-del-cancer-digestivo", "treating-digestive-cancer", "Cómo se trata el cáncer digestivo: cirugía, quimioterapia, inmunoterapia y cuidados", "How digestive cancer is treated: surgery, chemotherapy, immunotherapy and supportive care", "oncologia"),
  ]),
 ]),
 ("guias-de-actuacion", "treatment-guides", [
  (G("Guías", "Guides"), [
   ("guia-erge", "gord-guide", "ERGE: guía de tratamiento", "GORD: treatment guide", "g-erge"),
   ("guia-helicobacter-pylori", "helicobacter-pylori-guide", "Helicobacter pylori: guía de erradicación", "Helicobacter pylori: eradication guide", "g-hp"),
   ("guia-dispepsia", "dyspepsia-guide", "Dispepsia: guía de actuación", "Dyspepsia: management guide", "g-dispepsia"),
   ("guia-hemorragia-digestiva-alta", "upper-gi-bleeding-guide", "Hemorragia digestiva alta: guía de actuación", "Upper GI bleeding: management guide", "g-hda"),
   ("guia-enfermedad-de-crohn", "crohns-disease-guide", "Enfermedad de Crohn: guía de tratamiento", "Crohn's disease: treatment guide", "g-crohn"),
   ("guia-colitis-ulcerosa", "ulcerative-colitis-guide", "Colitis ulcerosa: guía de tratamiento", "Ulcerative colitis: treatment guide", "g-cu"),
   ("guia-celiaquia", "coeliac-disease-guide", "Enfermedad celíaca: guía de diagnóstico y seguimiento", "Coeliac disease: diagnosis and follow-up guide", "g-celiaca"),
   ("guia-sindrome-intestino-irritable", "ibs-guide", "Síndrome del intestino irritable: guía de tratamiento", "IBS: treatment guide", "g-sii"),
   ("guia-estrenimiento-cronico", "chronic-constipation-guide", "Estreñimiento crónico: guía de tratamiento", "Chronic constipation: treatment guide", "g-estrenimiento"),
   ("guia-diverticulitis", "diverticulitis-guide", "Diverticulitis: guía de actuación", "Diverticulitis: management guide", "g-diverticulitis"),
   ("guia-cribado-cancer-colorrectal", "colorectal-cancer-screening-guide", "Cribado del cáncer colorrectal y vigilancia tras pólipos", "Colorectal cancer screening and post-polypectomy surveillance", "g-cribado"),
   ("guia-masld", "masld-guide", "Hígado graso (MASLD): guía de actuación", "Fatty liver (MASLD): management guide", "g-masld"),
   ("guia-cirrosis-y-complicaciones", "cirrhosis-guide", "Cirrosis y sus complicaciones: guía de actuación", "Cirrhosis and its complications: management guide", "g-cirrosis"),
   ("guia-pancreatitis-aguda", "acute-pancreatitis-guide", "Pancreatitis aguda: guía de actuación", "Acute pancreatitis: management guide", "g-pancreatitis"),
   ("guia-hepatitis-b-y-c", "hepatitis-b-and-c-guide", "Hepatitis B y C: guía de tratamiento", "Hepatitis B and C: treatment guide", "g-hepatitis"),
   ("guia-clostridioides-difficile", "clostridioides-difficile-guide", "Clostridioides difficile: guía de tratamiento", "Clostridioides difficile: treatment guide", "g-cdiff"),
   ("guia-diarrea-aguda", "acute-diarrhoea-guide", "Diarrea aguda: guía de actuación", "Acute diarrhoea: management guide", "g-diarrea"),
   ("guia-litiasis-biliar", "gallstone-disease-guide", "Litiasis biliar: guía de actuación", "Gallstone disease: management guide", "g-litiasis"),
  ]),
 ]),
 ("farmacos", "medicines", [
  (G("Ácido y motilidad", "Acid and motility"), [
   ("inhibidores-de-la-bomba-de-protones", "proton-pump-inhibitors", "Inhibidores de la bomba de protones (omeprazol y otros)", "Proton pump inhibitors (omeprazole and others)", "ibp"),
   ("antiacidos-y-alginatos", "antacids-and-alginates", "Antiácidos, alginatos y antihistamínicos H2", "Antacids, alginates and H2 blockers", "antiacidos"),
   ("procineticos-y-antiemeticos", "prokinetics-and-antiemetics", "Procinéticos y antieméticos", "Prokinetics and antiemetics", "antiemeticos"),
   ("laxantes", "laxatives", "Laxantes y secretagogos", "Laxatives and secretagogues", "laxantes"),
   ("antidiarreicos-y-antiespasmodicos", "antidiarrhoeals-and-antispasmodics", "Antidiarreicos y antiespasmódicos", "Antidiarrhoeals and antispasmodics", "antidiarreicos"),
   ("neuromoduladores-intestinales", "gut-brain-neuromodulators", "Neuromoduladores en los trastornos digestivos funcionales", "Neuromodulators for functional gut disorders", "neuromoduladores"),
  ]),
  (G("Enfermedad inflamatoria", "Inflammatory disease"), [
   ("aminosalicilatos", "aminosalicylates", "Aminosalicilatos (mesalazina)", "Aminosalicylates (mesalazine)", "mesalazina"),
   ("corticoides-en-digestivo", "corticosteroids-in-gastroenterology", "Corticoides en digestivo (budesonida y prednisona)", "Corticosteroids in gastroenterology (budesonide and prednisolone)", "corticoides"),
   ("inmunomoduladores-tiopurinas-y-metotrexato", "immunomodulators-thiopurines-and-methotrexate", "Inmunomoduladores: tiopurinas y metotrexato", "Immunomodulators: thiopurines and methotrexate", "tiopurinas"),
   ("biologicos-anti-tnf", "anti-tnf-biologics", "Biológicos anti-TNF (infliximab, adalimumab)", "Anti-TNF biologics (infliximab, adalimumab)", "antitnf"),
   ("otros-biologicos-vedolizumab-e-il-23", "other-biologics-vedolizumab-and-il-23", "Vedolizumab, ustekinumab y anti-IL-23", "Vedolizumab, ustekinumab and anti-IL-23", "vedolizumab"),
   ("moleculas-pequenas-jak-y-s1p", "small-molecules-jak-and-s1p", "Moléculas pequeñas: inhibidores JAK y moduladores S1P", "Small molecules: JAK inhibitors and S1P modulators", "jak"),
  ]),
  (G("Hígado, páncreas e infección", "Liver, pancreas and infection"), [
   ("antivirales-de-hepatitis", "hepatitis-antivirals", "Antivirales de las hepatitis B y C", "Hepatitis B and C antivirals", "antivirales"),
   ("acido-ursodesoxicolico-y-farmacos-colestasis", "ursodeoxycholic-acid-and-cholestasis-drugs", "Ácido ursodesoxicólico y fármacos de la colestasis", "Ursodeoxycholic acid and cholestasis drugs", "urso"),
   ("farmacos-de-la-cirrosis", "medicines-for-cirrhosis", "Fármacos de la cirrosis: diuréticos, betabloqueantes, lactulosa y rifaximina", "Medicines for cirrhosis: diuretics, beta blockers, lactulose and rifaximin", "cirrosis-farmacos"),
   ("enzimas-pancreaticas", "pancreatic-enzymes", "Enzimas pancreáticas", "Pancreatic enzyme replacement", "enzimas"),
   ("antibioticos-en-digestivo", "antibiotics-in-gastroenterology", "Antibióticos en digestivo (erradicación, C. difficile, rifaximina)", "Antibiotics in gastroenterology (eradication, C. difficile, rifaximin)", "antibioticos"),
   ("probioticos", "probiotics", "Probióticos: qué dice la evidencia", "Probiotics: what the evidence says", "probioticos"),
   ("farmacos-que-danan-el-aparato-digestivo", "medicines-that-harm-the-gut", "Fármacos que dañan el aparato digestivo (AINE, anticoagulantes)", "Medicines that harm the gut (NSAIDs, anticoagulants)", "aine"),
  ]),
 ]),
 ("novedades", "advances", [
  (G("Novedades", "Advances"), [
   ("resmetirom-y-farmacos-para-mash", "resmetirom-and-mash-drugs", "Resmetirom y nuevos fármacos para la esteatohepatitis (MASH)", "Resmetirom and new drugs for steatohepatitis (MASH)", "n-mash"),
   ("agonistas-glp-1-e-higado-graso", "glp-1-agonists-and-fatty-liver", "Semaglutida y agonistas GLP-1 en el hígado graso", "Semaglutide and GLP-1 agonists in fatty liver", "n-glp1"),
   ("nuevos-farmacos-para-la-eii", "new-drugs-for-ibd", "Nuevos fármacos para la EII: anti-IL-23, anti-TL1A y combinaciones", "New drugs for IBD: anti-IL-23, anti-TL1A and combinations", "n-eii"),
   ("vonoprazan", "vonoprazan", "Vonoprazan y los bloqueadores de ácido competitivos con el potasio", "Vonoprazan and potassium-competitive acid blockers", "n-vonoprazan"),
   ("dupilumab-en-esofagitis-eosinofilica", "dupilumab-for-eosinophilic-oesophagitis", "Dupilumab y biológicos en la esofagitis eosinofílica", "Dupilumab and biologics for eosinophilic oesophagitis", "n-dupilumab"),
   ("inteligencia-artificial-en-colonoscopia", "artificial-intelligence-in-colonoscopy", "Inteligencia artificial en colonoscopia", "Artificial intelligence in colonoscopy", "n-ia"),
   ("cribado-con-analisis-de-sangre", "blood-based-colorectal-screening", "Cribado del cáncer colorrectal con análisis de sangre", "Blood-based colorectal cancer screening", "n-sangre"),
   ("seladelpar-y-elafibranor", "seladelpar-and-elafibranor", "Seladelpar y elafibranor en la colangitis biliar primaria", "Seladelpar and elafibranor for primary biliary cholangitis", "n-cbp"),
   ("bulevirtida-y-hepatitis-d", "bulevirtide-and-hepatitis-d", "Bulevirtida y el tratamiento de la hepatitis D", "Bulevirtide and the treatment of hepatitis D", "n-bulevirtida"),
   ("microbiota-terapeutica", "microbiome-therapeutics", "Terapias de microbiota aprobadas y en investigación", "Approved and investigational microbiome therapies", "n-microbiota"),
  ]),
 ]),
 ("valores-normales", "normal-values", [
  (G("Valores y escalas", "Values and scores"), [
   ("transaminasas-got-y-gpt", "alt-and-ast", "Transaminasas: GOT (AST) y GPT (ALT)", "Transaminases: AST and ALT", "v-transaminasas"),
   ("bilirrubina", "bilirubin", "Bilirrubina", "Bilirubin", "v-bilirrubina"),
   ("ggt-y-fosfatasa-alcalina", "ggt-and-alkaline-phosphatase", "GGT y fosfatasa alcalina", "GGT and alkaline phosphatase", "v-ggt"),
   ("albumina-e-inr", "albumin-and-inr", "Albúmina, INR y función del hígado", "Albumin, INR and liver function", "v-albumina"),
   ("amilasa-y-lipasa", "amylase-and-lipase", "Amilasa y lipasa", "Amylase and lipase", "v-lipasa"),
   ("ferritina-hierro-y-vitamina-b12", "ferritin-iron-and-vitamin-b12", "Ferritina, hierro, vitamina B12 y folato", "Ferritin, iron, vitamin B12 and folate", "v-ferritina"),
   ("escalas-child-pugh-y-meld", "child-pugh-and-meld-scores", "Escalas Child-Pugh y MELD", "Child-Pugh and MELD scores", "v-meld"),
   ("escala-de-bristol", "bristol-stool-chart", "Escala de heces de Bristol", "Bristol stool chart", "v-bristol"),
   ("escalas-de-hemorragia-digestiva", "gi-bleeding-scores", "Escalas de hemorragia: Glasgow-Blatchford y Rockall", "Bleeding scores: Glasgow-Blatchford and Rockall", "v-blatchford"),
   ("indices-de-actividad-de-la-eii", "ibd-activity-indices", "Índices de actividad de la EII (Mayo, Harvey-Bradshaw)", "IBD activity indices (Mayo, Harvey-Bradshaw)", "v-mayo"),
   ("escalas-de-pancreatitis", "pancreatitis-severity-scores", "Gravedad de la pancreatitis: BISAP y Atlanta", "Pancreatitis severity: BISAP and Atlanta", "v-bisap"),
   ("marcadores-tumorales-digestivos", "digestive-tumour-markers", "Marcadores tumorales: CEA, CA 19-9 y alfafetoproteína", "Tumour markers: CEA, CA 19-9 and alpha-fetoprotein", "v-marcadores"),
  ]),
 ]),
 ("cuidar-el-aparato-digestivo", "digestive-health", [
  (G("Prevención y hábitos", "Prevention and habits"), [
   ("alimentacion-para-un-buen-intestino", "eating-for-gut-health", "Alimentación para un buen intestino: fibra y dieta mediterránea", "Eating for gut health: fibre and the Mediterranean diet", "c-fibra"),
   ("alcohol-y-aparato-digestivo", "alcohol-and-the-gut", "Alcohol y aparato digestivo", "Alcohol and the digestive system", "c-alcohol"),
   ("tabaco-y-aparato-digestivo", "smoking-and-the-gut", "Tabaco y aparato digestivo", "Smoking and the digestive system", "c-tabaco"),
   ("obesidad-y-aparato-digestivo", "obesity-and-the-gut", "Peso, ejercicio y salud digestiva", "Weight, exercise and digestive health", "c-ejercicio"),
   ("prevenir-el-cancer-digestivo", "preventing-digestive-cancer", "Prevenir el cáncer digestivo", "Preventing digestive cancer", "c-prevenir"),
   ("vacunas-y-aparato-digestivo", "vaccines-and-the-gut", "Vacunas que protegen el aparato digestivo (hepatitis A y B, rotavirus)", "Vaccines that protect the gut (hepatitis A and B, rotavirus)", "c-vacunas"),
   ("seguridad-alimentaria-en-casa", "food-safety-at-home", "Seguridad alimentaria en casa y en viajes", "Food safety at home and when travelling", "c-seguridad"),
   ("mitos-detox-y-limpiezas", "detox-and-cleanse-myths", "Mitos: detox, limpiezas de colon y dietas milagro", "Myths: detox, colon cleansing and miracle diets", "c-mitos"),
   ("habitos-intestinales-saludables", "healthy-bowel-habits", "Hábitos intestinales saludables: ir al baño bien", "Healthy bowel habits", "c-habitos"),
   ("estres-y-digestion", "stress-and-digestion", "Estrés, sueño y digestión", "Stress, sleep and digestion", "c-estres"),
   ("suplementos-y-plantas", "supplements-and-herbal-remedies", "Suplementos, plantas y salud digestiva: riesgos para el hígado", "Supplements, herbal remedies and digestive health: risks to the liver", "c-suplementos"),
  ]),
 ]),
 ("personajes", "people", [
  (G("Personajes", "People"), [
   ("william-beaumont", "william-beaumont", "William Beaumont", "William Beaumont", "p-beaumont"),
   ("ivan-pavlov", "ivan-pavlov", "Iván Pávlov", "Ivan Pavlov", "p-pavlov"),
   ("adolf-kussmaul", "adolf-kussmaul", "Adolf Kussmaul", "Adolf Kussmaul", "p-kussmaul"),
   ("theodor-billroth", "theodor-billroth", "Theodor Billroth", "Theodor Billroth", "p-billroth"),
   ("burrill-crohn", "burrill-crohn", "Burrill B. Crohn", "Burrill B. Crohn", "p-crohn"),
   ("willem-dicke", "willem-dicke", "Willem-Karel Dicke", "Willem-Karel Dicke", "p-dicke"),
   ("rudolf-schindler", "rudolf-schindler", "Rudolf Schindler", "Rudolf Schindler", "p-schindler"),
   ("basil-hirschowitz", "basil-hirschowitz", "Basil Hirschowitz", "Basil Hirschowitz", "p-hirschowitz"),
   ("baruch-blumberg", "baruch-blumberg", "Baruch Blumberg", "Baruch Blumberg", "p-blumberg"),
   ("thomas-starzl", "thomas-starzl", "Thomas Starzl", "Thomas Starzl", "p-starzl"),
   ("marshall-y-warren", "marshall-and-warren", "Barry Marshall y Robin Warren", "Barry Marshall and Robin Warren", "p-marshall"),
   ("houghton-alter-y-rice", "houghton-alter-and-rice", "Houghton, Alter y Rice: el virus de la hepatitis C", "Houghton, Alter and Rice: the hepatitis C virus", "p-houghton"),
  ]),
 ]),
 ("preguntas-frecuentes", "faq", [
  (G("Preguntas frecuentes", "FAQ"), [
   ("cuando-ir-a-urgencias-por-dolor-abdominal", "abdominal-pain-when-to-go-to-a-and-e", "¿Cuándo ir a urgencias por dolor abdominal?", "Abdominal pain: when should I go to A&E?", "f-urgencias"),
   ("es-malo-tomar-omeprazol-mucho-tiempo", "is-long-term-omeprazole-harmful", "¿Es malo tomar omeprazol mucho tiempo?", "Is long-term omeprazole harmful?", "f-omeprazol"),
   ("cuantas-veces-hay-que-ir-al-bano", "how-often-should-i-poo", "¿Cuántas veces hay que ir al baño?", "How often should I open my bowels?", "f-bano"),
   ("me-hago-una-colonoscopia-a-los-50", "should-i-have-colorectal-screening-at-50", "¿Debo hacerme el cribado de colon a los 50?", "Should I have bowel screening at 50?", "f-cribado"),
   ("dieta-sin-gluten-sin-ser-celiaco", "gluten-free-without-coeliac-disease", "¿Sirve la dieta sin gluten si no soy celíaco?", "Is a gluten-free diet useful without coeliac disease?", "f-gluten"),
   ("higado-graso-es-grave", "is-fatty-liver-serious", "Me han dicho que tengo hígado graso: ¿es grave?", "I have been told I have fatty liver: is it serious?", "f-higado"),
   ("cafe-picante-y-estomago", "coffee-spicy-food-and-the-stomach", "Café, picante, leche y estómago: mitos y realidades", "Coffee, spicy food, milk and the stomach: myths and facts", "f-cafe"),
   ("que-comer-con-diarrea", "what-to-eat-with-diarrhoea", "¿Qué comer con diarrea o tras una gastroenteritis?", "What to eat with diarrhoea or after a stomach bug", "f-diarrea"),
   ("son-utiles-los-test-de-intolerancias", "are-food-intolerance-tests-useful", "¿Sirven los test de intolerancias alimentarias?", "Are food intolerance tests any use?", "f-test"),
   ("helicobacter-en-la-familia", "helicobacter-in-the-family", "Helicobacter: ¿se contagia a la familia? ¿Hay que tratar a todos?", "Helicobacter: does it spread in families? Should everyone be treated?", "f-hp"),
   ("analgesicos-y-estomago", "painkillers-and-the-stomach", "¿Qué analgésico es más seguro para el estómago y el hígado?", "Which painkiller is safest for the stomach and liver?", "f-analgesicos"),
   ("hemorroides-o-algo-peor", "piles-or-something-worse", "Sangro al ir al baño: ¿hemorroides o algo peor?", "Bleeding when I open my bowels: piles or something worse?", "f-hemorroides"),
  ]),
 ]),
]

def main():
    out = ["# sección ES | sección EN | nº | slug ES | slug EN | Título ES | Title EN | grupo ES | grupo EN | img"]
    imgs = set()
    for ses, sen, groups in SECS:
        out.append(f"## {ses.upper()} ({ses} / {sen})")
        n = 0
        for (ges, gen), items in groups:
            for sles, slen, tes, ten, img in items:
                n += 1
                assert img not in imgs, img
                imgs.add(img)
                out.append("|".join([ses, sen, f"{n:02d}", sles, slen, tes, ten, ges, gen, img]))
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CATALOGO.txt")
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(sum(1 for l in out if "|" in l and not l.startswith("#")), "fichas")

if __name__ == "__main__":
    main()
