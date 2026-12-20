# MediRAG evaluation diagnosis



Date: 2026-12-20. Reproduction command: `python -m evals.run`. The evaluator deletes and rebuilds its `storage/eval` collection from all PDFs currently under `Medical_documents/`; this diagnostic indexed 5 PDFs into 3,269 non-empty 500-character chunks. It is not stale or empty.



The evaluator matches exact `metadata.doc == expected_doc` and exact integer `metadata.page == expected_page`. Its own diagnostic index stores 1-based page numbers and exact PDF basenames, so matching conventions agree. The production `RAGEngine.index_documents()` also lacked page metadata. C2 now records the one-based PDF page on each guideline chunk; `tests/test_rag_engine.py` covers pages 1 and 2. The eval still has a separate index and implementation.



Confirmed causes: all 50 golden rows have `needs_review: true`; their expected pages were guessed by searching a broad keyword and falling back to page 1. The ten inspected rows include references pages and cover pages unrelated to their questions. Also, the evaluator uses a SHA-256 byte vector as an embedding, not the Ollama embedding path used by `RAGEngine`. The 4% rerun is therefore an invalid draft-set diagnostic, not measured production retrieval quality. The evaluator now excludes all unreviewed rows. No expected page was changed and no golden row was marked verified.



## Ten-question retrieval trace



### 1. How should diabetes foot ulcers be assessed?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 113 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 64 | . Die integrierte Fußbehandlung sollte von einer oder mehreren entsprechend geschul- ten medizinischen Fachkrä en durchgeführt werden. Menschen mit Diabetes, bei denen  ein Risiko für Fußulzerationen |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 261 | : Bei Patienten mit Diabetes und einem neuropathischen Vorfuß- oder  Mittelfußgeschwür mit leichter Infektion oder leichter Ischämie sollte die Verwendung eines  nicht abnehmbaren kniehohen Entlastung |

| 3 | `dc26sint.pdf` | 1 | available at https://diabetesjournals  .org/journals/pages/license. Diabetes is a complex, chronic condition  requiring continuous care with compre- hensive risk-reduction strategies beyond  glycemic  |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 249 | hes Entlastungshilfsmittel kann eine Lösung sein,  um diese Probleme zu überwinden, wie z. B. ein abnehmbares kniehohes Hilfsmittel oder  ein Verbandsschuh (siehe Glossar für De  nitionen) (11). Auch  |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 302 | Obwohl einige der Studien über positive Auswirkungen auf die Wundheilung berichteten,  einschließlich einer Verringerung der Ulkus  äche, bedeutete das geringe Vertrauen in  die Ergebnisse und die Tat |



Expected source PDF page text (first 500 characters): (52) Wukich DK, Hobizal KB, Brooks MM. Severity of diabetic foot infection and rate of limb  salvage. Foot & ankle international. 2013;34(3):351-8. (53) Bravo-Molina A, Linares-Palomino JP, Vera-Arroyo B, Salmerón-Febres LM, Ros-Díe E.  Inter-observer agreement of the Wagner, University of Texas and PEDIS classi  cation systems  for the diabetic foot syndrome. Foot and Ankle Surgery. 2018;24(1):60-4. (54) Alsabek MB, Abdul Aziz AR. Diabetic foot ulcer, the eﬀ ect of resource-poor  environments o



### 2. What infection signs require urgent attention?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 15 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `dc26sint.pdf` | 1 | available at https://diabetesjournals  .org/journals/pages/license. Diabetes is a complex, chronic condition  requiring continuous care with compre- hensive risk-reduction strategies beyond  glycemic  |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 160 | sue and bone): Update. PROSPERO 2022  CRD42022324812 (41) Alonso-Coello P, Oxman AD, Moberg J, Brignardello-Petersen R, Akl EA,  Davoli M, et al. GRADE Evidence to Decision (EtD) frameworks: a systema |

| 3 | `joslin-clinical-guidelines-for-management-of-adults-with-diabetes_2.pdf` | 34 | isease: A Risk Factor for Diabetes and Cardiovascular Disease. Int. J. Mol. Sci. 20,   (2019).008-0787-6. doi: 10.3390/ijms20061414    Sleep Apnea    Foster GD, Borradaile KE, Sanders MH, et al; Sleep |

| 4 | `joslin-clinical-guidelines-for-management-of-adults-with-diabetes_2.pdf` | 12 |  with aspirin for at least 1 year in patients following an ACS.  This could be either ticagrelor or clopidogrel if no percutaneous coronary intervention was performed and clopidogrel,  ticagrelor, or  |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 71 | h aus- gebildeten medizinischen Fachkra  angeboten und/oder überwacht. Selbstp  ege der Füße: Fußp  egemaßnahmen, die der Menschen mit Diabetes zu Hause  durchführen kann, wie z. B. Fußinspektion, Wa |



Expected source PDF page text (first 500 characters): Praxisleitlinie der IWGDF 4. BEURTEILUNG UND BEHANDLUNG VON FUSSULZERA Tritt bei einer Person mit Diabetes ein Fußulkus auf, sollte dieses sofort untersucht und behandelt werden, und  zwar mit einer einheitlichen Strategie und einem standardisierten Protokoll für die Untersuchung und Behand- lung. 4.1 BEURTEILUNG 4.1.1 Klassi  zierung des Fußulkus In einem ersten Schritt sollte das Fußulkus nach der Bewertung der sechs Punkte des SINBAD-Systems (2) klas- si  ziert werden. Diese Punkte dienen als



### 3. How is peripheral arterial disease evaluated?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 158 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 323 | reits erwähnt, fordern wir kün ige Forscher dringend  auf, sicherzustellen, dass alle Ergebnisse, ob positiv oder negativ, berichtet werden. Auch den Kosten und insbesondere der Kosteneﬃ  zienz wurde |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 409 | Die Arbeitsgruppe  hat dann alle Rückmeldungen zum Konsultationsmanuskript zusammengetragen, geprü  und  diskutiert und es entsprechend überarbeitet, um die endgültige Leitlinie zu erstellen.   5. Ex |

| 3 | `20241107_Leitlinie_IWGDF_2023.pdf` | 147 | ell  erforderlichen chirurgischen Eingriﬀ  und einer angemessenen Stoﬀ wechselkontrolle  und Wundversorgung) können die meisten DFI erfolgreich und mit begrenzten  behandlungsbedingten Schäden behande |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 196 |   klinischen Ergebnisses oder unnötiger, teurerer Untersuchungen groß. Wie bereits  erörtert, sind die meisten Tests am Krankenbett sowohl für den Patienten als auch für das  Gesundheitssystem mit ein |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 367 | von Entzündungsmarkern im Serum (CRP, BSG  und WBC) oder der alkalischen Phosphatase werden häu  g im Rahmen einer aktiven CNO  durchgeführt. Bei unserer systematischen Überprüfung wurden fünf Beobach |



Expected source PDF page text (first 500 characters): (13) Lipsky BA, Senneville É, Abbas ZG, Aragón-Sánchez J, Diggle M, Embil JM,  Kono S, Lavery LA, Malone M, van Asten SA, Urbančič-Rovan V, Peters EJG;  International Working Group on the Diabetic Foot (IWGDF). Guidelines on the diagnosis and treatment of foot infection in persons with diabetes (IWGDF 2019  update). Diabetes Metab Res Rev. 2020 Mar;36 Suppl 1:e3280. doi: 10.1002/ dmrr.3280. (14) Peters EJ, Lipsky BA. Diagnosis and management of infection in the  diabetic foot. Med Clin North Am.



### 4. What are the principles of wound care?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 25 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `CPOC-DiabetesGuideline2023.pdf` | 11 | ion. Insulin should be prescribed in accordance  with NPSA recommendations for safe use of insulin   ■ pre-prescribe rescue treatment for looming hypoglycaemia (for example for glucose levels between  |

| 2 | `Fundamentals_of_Diabetes_Management_1.pdf` | 3 | ypertension, hyperlipidaemia), extent of insulin secre - tion or resistance, side effects (e. g., hypoglycaemia, hypergly- caemia, drug side effects, interactions, intolerances, skin irrita- tions due |

| 3 | `Fundamentals_of_Diabetes_Management_1.pdf` | 2 | that interfere with a self-determined  and healthy life, such as the treatment of a functional impair- ment, the promotion of activities of daily living, the improve - ment of sporting activities, cog |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 258 | Nach unserer Expertenmeinung ist die Achillessehnenverlängerung bei einem  solchen Ulkus und einer Spitzfußstellung des Fußes indiziert. Wenn eine Osteomyelitis  des Mittelfußkopfes oder eine Infektio |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 232 | ntoya  S, et al. European Society for Vascular Surgery (ESVS) 2023 Clinical Practice Guidelines on  Antithrombotic  erapy for Vascular Diseases. Eur J Vasc Endovasc Surg. 2023. (133) Bonaca MP, Bauer |



Expected source PDF page text (first 500 characters): Praxisleitlinie der IWGDFPraxisleitlinie der IWGDFPraxisleitlinie der IWGDFPraxisleitlinie der IWGDF REFERENZEN (1) Bus SA, Sacco ICN, Monteiro-Soares M, Raspovic A, Paton J, Rasmussen A, et al. Guidelines on the preven- tion of foot ulcers in persons with diabetes (IWGDF 2023 update). Diab Metab Res Rev.2023;e3651. (2) Monteiro-Soares M, Hamilton EJ, Russell DA, Sirisawasdi G, Boyko EJ, Mills JL, et al. Guidelines on the   classi  cation of foot ulcers in people with diabetes (IWGDF 2023 update



### 5. When should an ulcer be referred to a specialist?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 77 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `dc26sint.pdf` | 4 | including people with diabetes and their  caregiver s, the opportunity to identify  and address gaps in care. The ADA holds  a ye ar -long public comment period re - questing f eedback on the Stand ar |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 292 | Gerechtigkeit, Akzeptanz und Durchführbarkeit. De  nitionen für diese Punkte   nden sich  in der Tabelle Zusammenfassung der Beurteilungen in den Begleitinformationen S1. Bei  den erforderlichen Resso |

| 3 | `20241107_Leitlinie_IWGDF_2023.pdf` | 206 | ung aufweisen (105). Bei der BEST CLI-Studie handelte es sich  um eine große randomisierte klinische Studie mit geringem Verzerrungsrisiko, in der ein  endovaskuläres Erstverfahren mit einem chirurgis |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 328 | n of the Wound Healing Society [and] the  European Tissue Repair Society. 2013;21(2):216-25. (30) Belcaro G, Cesarone MR, Errichi BM, Ricci A, Dugall M, Pellegrini L, et al. Venous and  diabetic ulcer |

| 5 | `joslin-clinical-guidelines-for-management-of-adults-with-diabetes_2.pdf` | 17 | tor is generally indicated [1A]  8.2.2 For central involved diabetic macular edema (ci DME):   Intravitreous injection of vascular endothelial growth factor (VEGF) inhibitor and/or focal/grid laser p |



Expected source PDF page text (first 500 characters): (36) Keukenkamp R, Van Netten JJ, Busch-Westbroek TE, Bus SA. Custom-made footwear  designed for indoor use increases short-term and long-term adherence in people with diabe- tes at high ulcer risk. BMJ Open DiabetesResearch and Care. 2022;10(1). (37) Price P. How can we improve adherence? Diabetes Metab Res Rev. 2016;32 Suppl 1:201-5. (38) Calle-Pascual AL, Duran A, Benedi A, Calvo MI, Charro A, Diaz JA, et al. Reduction in  foot ulcer incidence: relation to compliance with a prophylactic foot



### 6. How is offloading used in foot ulcer management?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 1 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 367 | Erkrankung fortschreitet und zu einer Verschlimmerung der Deformität und einer erhöhten  Morbidität führt. Wenn eine aktive CNO in Betracht gezogen wird und die Röntgenbilder  normal sind, sollte sofo |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 303 | erbarem Sauerstoﬀ  gegenüber der alleinigen Standardbehandlung  wahrscheinlich begünstigt. Die hyperbare Sauersto  herapie ist jedoch mit hohen Kosten  verbunden, und obwohl mehrere qualitativ minder |

| 3 | `20241107_Leitlinie_IWGDF_2023.pdf` | 356 | Leitfadens sollte Entlastung  nicht als vollständige Gewichtsentlastung interpretiert werden. Die Empfehlungen in dieser Leitlinie sind auf Personen mit aktiver CNO und intakter  Haut ausgerichtet. So |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 195 | Die Vorhersagekra  des Knöchelverschlussdruckes und ABI für die Wundheilung war in den  15 Studien, die in unsere systematische Überprüfung einbezogen wurden, uneinheitlich (44).  Wir konnten keine S |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 340 | ply and course of the diabetic foot in patients with chronic limb-threatening ischaemia: A  randomized controlled trial. Frontiers in Endocrinology. 2022;13:10. (198) Arango-Rodríguez ML, Solarte-Davi |



Expected source PDF page text (first 500 characters): 2023 Praxis Leitfaden 7 Leitlinien Entwicklung  & Methoden IWGDF Guidelines on the  prevention and management  of diabetes-related foot disease Deutsche Übersetzung in Au rag  und Verantwortung der AG-Fuß in der DDG IWGDF Guidelines



### 7. What glucose monitoring is recommended?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 141 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 288 | ersorgung bei der Heilung von postoperativen diabetesbedingten Fußwunden.  (Bedingt; Niedrig) 28a. Verwenden Sie die Unterdruck-Wundtherapie nicht als Zusatztherapie zur  Standardversorgung für die He |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 248 | e möglicherweise mehr Konsultationen  benötigen als nicht abnehmbare Hilfsmittel. Aus ähnlichen Gründen wie in Empfehlung  1 sind wir zu dem Schluss gekommen, dass TCCs im Vergleich zu nicht abnehmbar |

| 3 | `20241107_Leitlinie_IWGDF_2023.pdf` | 409 | itsgruppen schickten den Leitfaden dann an ein Gremium unabhängiger  internationaler Experten und Betroﬀ enen zur kritischen Überprüfung. Die Arbeitsgruppe  überarbeitete das Dokument anschließend auf |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 55 | tigten Einlagen und/oder Zehenorthesen in Betracht ziehen. (Bedingt; niedrig) c. und mit einem abgeheilten plantaren Fußulkus (IWGDF-Risiko 3), verordnen Sie ther- apeutisches Schuhwerk, das nachweisl |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 143 | (da die meisten betroﬀ enen Patienten eine sensorische Neuropathie haben und eine lokale  Anästhesie angeboten werden kann), und Komplikationen sind selten.117,118 Die Entnahme  einer Knochenprobe erf |



Expected source PDF page text (first 500 characters): Begründung: Je nach Situation des Patienten ist eine erweiterte Bildgebung zur Diagnose  von Osteomyelitis bei vielen Patienten nicht erforderlich. Falls erforderlich, ist die  Magnetresonanztomographie (MRT) das am häu  gsten angeforderte fortschrittliche  bildgebende Verfahren zur Diagnose von DFO, dessen Kosten moderat sind (aber etwa  zehnmal höher als die von einfachen Röntgenaufnahmen) und das in Ländern mit  hohem Einkommen weit verbreitet ist. Die MRT wird nicht nur als (sehr emp  ndlich



### 8. How should preventive foot care be organized?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 1 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 33 | ken mit dem Patienten:  o Vermeiden Sie es, barfuß, in Socken ohne Schuhe oder in Hausschuhen mit dünnen Sohlen zu      gehen, egal ob zu Hause oder im Freien.  o Tragen Sie keine Schuhe, die zu eng s |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 242 | , das direkt oder indirekt mit dem  ema dieser Leitlinie zu tun  hat. Vor der ersten und letzten Sitzung der Leitlinien-Arbeitsgruppe wurden die Mitglieder  gebeten, etwaige COI schri lich mitzuteil |

| 3 | `Fundamentals_of_Diabetes_Management_1.pdf` | 2 | are  so important that you do not want to jeopardise them through poor  diabetes control?”.  ▪ Disease-specific goals: These include all goals that are directly  associated with the treatment of diabe |

| 4 | `20241107_Leitlinie_IWGDF_2023.pdf` | 257 | ittel im  Vergleich zu einem Entlastungshilfsmittel allein für gerechtfertigt, wenn nicht-chirurgische  Entlastungsmaßnahmen aufgrund mäßiger erwünschter Eﬀ ekte und trotz mäßiger  unerwünschter Eﬀ ek |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 378 |  die Notwendigkeit einer Vitamin-D- und Kalzium- Supplementierung bei Menschen mit Diabetes mellitus und aktiver Charcot-Neuro- Osteoarthropathie mit intakter Haut während der Phase der Frakturheilung |



Expected source PDF page text (first 500 characters): 2023 Praxis Leitfaden 7 Leitlinien Entwicklung  & Methoden IWGDF Guidelines on the  prevention and management  of diabetes-related foot disease Deutsche Übersetzung in Au rag  und Verantwortung der AG-Fuß in der DDG IWGDF Guidelines



### 9. What clinical examination is needed for a foot ulcer?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 1 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `20241107_Leitlinie_IWGDF_2023.pdf` | 400 | ten erstellt,  die für die Bestimmung der Richtung und der Stärke der Empfehlung wichtig waren,  einschließlich erwünschter und unerwünschter Wirkungen, erforderlicher Ressourcen,  der Sicherheit der  |

| 2 | `joslin-clinical-guidelines-for-management-of-adults-with-diabetes_2.pdf` | 5 | tation with endocrinologists focused on diabetes care.  Refer to a DE, social service professional or behavioral health professional to address possible barriers and/or psychosocial issues Establish  |

| 3 | `CPOC-DiabetesGuideline2023.pdf` | 22 | \| 21 Guideline for Perioperative Care for People with Diabetes Mellitus   Undergoing Elective and Emergency Surgery Insulins Example  medications Day prior to  admission Patient for am surgery Patient |

| 4 | `joslin-clinical-guidelines-for-management-of-adults-with-diabetes_2.pdf` | 20 |  care  Callous formation  Proper footwear  Impact of loss of protective sensation on morbidity  Need for smoking cessation  Action to take when problems arise  Importance of glucose control on disease |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 411 | aben mehr als 100 Experten aus der ganzen Welt  freiwillig ihren Beitrag geleistet. Sie repräsentieren die vielen verschiedenen Disziplinen, die  an der Versorgung von Menschen mit diabetesbedingten F |



Expected source PDF page text (first 500 characters): 2023 Praxis Leitfaden 7 Leitlinien Entwicklung  & Methoden IWGDF Guidelines on the  prevention and management  of diabetes-related foot disease Deutsche Übersetzung in Au rag  und Verantwortung der AG-Fuß in der DDG IWGDF Guidelines



### 10. What multidisciplinary care is recommended?



Expected label: `20241107_Leitlinie_IWGDF_2023.pdf`, page 114 (needs review).



| Rank | Retrieved document | Page | First 200 characters |

|---:|---|---:|---|

| 1 | `CPOC-DiabetesGuideline2023.pdf` | 23 | undertaken to avoid pulmonary aspiration. These include  regional anaesthesia or  intubation using a modified rapid sequence induction using the ramped position. |

| 2 | `20241107_Leitlinie_IWGDF_2023.pdf` | 330 |  R, Udhayasankar V. Role of topical phenytoin in diabetic  foot ulcer care - a randomized control trial. J Evolution Med Dent Sci. 2017;6(4):264-8. (68) Sudhir S, Ganashree MH, Naik D, Dilip DK. To co |

| 3 | `20241107_Leitlinie_IWGDF_2023.pdf` | 92 | len wird, für welche  Personen und unter welchen Umständen. Für jede Empfehlung wurde eine Begründung  angegeben, die sich auf die Tabellen mit den zusammenfassenden Beurteilungen stützte (12,  13). F |

| 4 | `dc26sint.pdf` | 2 | /article/43/3/335/160650/Your-Rights-  and-Care-Standards-A-Guide-for-People. The ADA strives to improve and update  the Standards of Care to ensure that clini- cians, health plans, and policymakers c |

| 5 | `20241107_Leitlinie_IWGDF_2023.pdf` | 297 |  des Debridements, d. h. scharf oder chirurgisch, sollte von einem erfahrenen  Kliniker auf der Grundlage des klinischen Schweregrads und des Vorhandenseins oder  Nichtvorhandenseins von Gliedmaßen be |



Expected source PDF page text (first 500 characters): 65) Margolis DJ, Allen-Taylor L, Hoﬀ stad O, Berlin JA. Diabetic neuropathic foot ulcers:  the association of wound size,wound duration, and wound grade on healing. Diabetes care.  2002;25(10):1835-9. (66) Margolis DJ, Allen-Taylor L, Hoﬀ stad O, Berlin JA. Diabetic neuropathic foot ulcers:  predicting which ones will not heal.  e American journal of medicine. 2003;115(8):627-31. (67) Margolis DJ, Allen-Taylor L, Hoﬀ stad O, Berlin JA. Diabetic neuropathic foot ulcers and  amputation. Wound Rep
