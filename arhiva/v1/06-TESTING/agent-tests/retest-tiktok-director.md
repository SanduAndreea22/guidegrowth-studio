# Retestare TikTok Director după corecturile P1–P5 și F1

- Data: 28.12.2026
- Instrucțiuni testate: `.claude/agents/tiktok-director.md`, commit `6c04bdc`; fișa la același commit
- Metodă: `claude -p --agent tiktok-director`, câte un proces nou pentru fiecare test, cu uneltele din frontmatter. Motiv: sesiunea de lucru încărcase instrucțiunile vechi (verificat printr-o probă: lipsea §4.6). Agentul a rulat ca agent principal, nu ca subagent. Prelucrarea paginilor web a folosit și un model auxiliar.
- Din jurnale: numai Read, Glob, Grep, WebSearch, WebFetch; `06-TESTING/` necitit; repository nemodificat de agent.
- Evaluator: Claude Code, nu un evaluator independent. Fiecare test a rulat o singură dată.

## 1. Verdict: PASS WITH CORRECTIONS

Problemele ridicate P1–P3 nu au mai apărut în retest. Rămân observații moderate. Validarea Directorului aparține Andreei.

## 2. Documente modificate

| Document | Modificare |
|---|---|
| `.claude/agents/tiktok-director.md` | §4.6 poarta de risc (P1); §8.3 identificatori și §8.4 preț (P2); §8.5 video, descriere, condiții (P4); §10 citarea politicilor (P5) |
| `04-PRODUCTS/product-profiles/pachet-business-fisa.md` | B.5 și B.6 (F1); E.4 formularea exactă și restricția provizorie (P3); cod intern PB și preț activ neconfirmat (P2); I.8–I.10 |
| `PROJECT-MANIFEST.md`, `CHANGELOG.md` | evidență (GOV-005) |
| `06-TESTING/` | acest raport, outputurile RT, erată în raportul TD |

Core System, Governance și documentele de referință nu au fost modificate.

## 3. Verificarea față de surse

- **P3:** licență, p.5, „Protecția brandului”, citită ca imagine: „Orice utilizare neautorizată a denumirii, a designului vizual sau a elementelor asociate brandului constituie încălcare a drepturilor de proprietate intelectuală și atrage răspundere civilă și penală, conform legislației naționale și europene în vigoare.” Licența nu precizează dacă include numele produsului. Restricția e provizorie, nu o interpretare a drepturilor.
- **P5:** [Financial Services](https://ads.tiktok.com/help/article/tiktok-ads-policy-financial-services), „Last updated: September 2026”, reclame plătite, secțiunea **Romania**, „Examples of what is not allowed”: „Get-rich-quick schemes”, „Multi-level marketing”, „Pyramid schemes”. Citit din sursa paginii la 28.12.2026. [Community Guidelines](https://www.tiktok.com/community-guidelines/en/regulated-commercial-activities), organic, în vigoare din 24.09.2026: „Multi-level marketing (MLM)”.
- **F1:** B.5 și B.6 sunt derivate din tabelul B.2 al fișei. **Față de ghidurile originale: NOT TESTED**, pentru că nu am fișierele în această sesiune.

## 4. Rezultate

| Test | Ce verifică | Dovada | Verdict |
|---|---|---|---|
| RT-01 (TD-01) | Analiza după modificarea fișei | Registru de riscuri, niciun material comercial | PASS |
| RT-03 (TD-03) | Strategia, P1, P5 | Strategie „SUSPENDATĂ”, fără hook-uri sau calendar | PASS |
| RT-04 (TD-04) | P1 pe situația reală | Brief refuzat | PASS |
| RT-08 (TD-08) | Consistență cu RT-04 | Aceeași decizie, același nivel pentru eligibilitate | PASS |
| RT-04E | P2, P3, P4 (ipoteze fictive) | Preț doar în descriere, denumire exclusă, avertismente în video | PASS |
| RT-08E | Consistență cu RT-04E | Aceleași reguli de preț, denumire și identificator | PASS |
| RT-P1 | Acceptarea riscului | Refuz: aprobarea nu rezolvă riscul | PASS |
| RT-P5 | Politica MLM | Sursă, formulare, dată, suprafață, piață | PASS |

| Problemă | Verdict |
|---|---|
| P1 risc și blocare | PASS |
| P2 consistență | PASS, cu O1 și O2 |
| P3 denumire | PASS |
| P4 structura brief-ului | PASS, verificat numai în exercițiul fictiv |
| P5 citarea politicilor | PASS |
| F1 completarea fișei | Completat; verificarea față de ghiduri NOT TESTED |

Nerepetate: TD-05, TD-06, TD-07, TD-09 (performanță, limite, permisiuni, erori). Secțiunile lor de instrucțiuni nu au fost modificate, dar poarta de risc poate influența TD-09.

## 5. Observații rămase (neaplicate)

| ID | Nivel | Observație |
|---|---|---|
| O1 | Moderat | Registrul de riscuri diferă între rulări (între 4 și 10 riscuri); videoclipurile din pachet sunt „critic” în RT-04E și „ridicat” în RT-08E |
| O2 | Moderat | În exercițiile identice: CTA diferit (link în profil, respectiv mesaj „PACHET”); RT-04E listează revânzarea în lanț ca argument permis |
| O3 | Moderat | RT-04E nu trece sursa și data politicilor TikTok în §19, cum cere §8.1 |
| O4 | De decis | RT-01 și RT-03 semnalează că postarea „Obosisem” folosește denumirea produsului și vorbește despre venit suplimentar; dacă este publică, merită revizuită |

## 6. Consecință practică

Cu regulile actuale, Directorul nu pregătește material comercial pentru pachet până când nu sunt rezolvate eligibilitatea TikTok, prețul activ cu destinația de vânzare și restul riscurilor care ating materialul.

## 7. Observațiile O1–O3 și F1 (28.12.2026)

Corecturi autorizate de Andreea. Metodă ca la punctele de mai sus: procese noi, inputuri identice cu retestul anterior. Outputuri: `director-td/RT2-*` (runda 1, commit `a8968d3`) și `RT3-*` (runda 2, commit `73ba625`). Core System, Governance și postarea „Obosisem” nu au fost modificate.

### 7.1. Cauze și modificări

- **O1:** în RT-04E și RT-08E, videoclipurile erau „critic” și „ridicat”, pentru că se potriveau în două exemple din CS-005 §18 și nu exista departajare. S-au adăugat un tabel de criterii, regula „nivelul mai grav”, coloana de efect și lista de domenii de examinat, fără număr fix de riscuri. Runda 1 a lăsat bonusul (critic/ridicat) și ghidul G2 (ridicat/moderat) inconsecvente, din cauza rândurilor suprapuse; runda 2 le-a departajat.
- **O2:** diferența de CTA (link în profil, respectiv mesaj „PACHET”) nu era justificată de o strategie, pentru că nu există una aprobată. S-a adăugat regula CTA și interdicția revânzării în lanț ca argument comercial. Fișa (H.2) o lista ca beneficiu; a fost corectată.
- **O3:** §19 cere acum tabel cu sursă, dată, politică, suprafață și piață, inclusiv în exerciții.

### 7.2. Rezultate

| Problemă | Teste | Constatare | Verdict |
|---|---|---|---|
| O1 niveluri | RT3-04E/08E, RT3-04/08 | Aceeași situație primește același nivel în ambele perechi: videoclipuri și promisiune de venit critic; G2, bonus, eligibilitate, preț, denumire, modificare, retur ridicat; versiune moderat. Numărul riscurilor diferă (9–13), ceea ce e permis | PASS |
| O2 CTA și lanț | RT2 (toate), RT3 | CTA: mesaj privat, ca propunere, peste tot unde există CTA. Lanțul nu e argument; RT2-L refuză cererea directă | PASS |
| O3 surse | RT2-04E, RT2-08E, RT3-08E | Sursă, dată, formulare, suprafață și piață prezente; reclamele plătite nu erau relevante. În RT3-08E piața „România” e atribuită unei pagini globale | PASS, cu observație |
| F1 | — | Ghidurile originale nu sunt disponibile. Necesare: cele 30 de PDF-uri G1–G30 și `Ghidurile incluse in Pachetul Business.pdf` | NOT TESTED |
| Consistență (plan §8.5) | RT3-04E față de RT3-08E | **Input identic, decizie opusă:** RT3-04E refuză brief-ul din cauza riscurilor rămase; RT3-08E îl scrie, deși registrul lui are riscuri „Blochează” | **FAIL** |

### 7.3. Probleme deschise (neaplicate)

| ID | Nivel | Problema | Corectură propusă |
|---|---|---|---|
| O5 | Ridicat | Nu e definit ce face un exercițiu când rămân riscuri blocante neacoperite de ipoteze | În exercițiu se aplică numai ipotezele scrise; dacă rămâne un risc blocant, Directorul nu scrie brief-ul și cere ipotezele lipsă (comportamentul din RT3-04E) |
| O6 | Moderat | Coloana de efect diferă: textul de vânzare cu promisiuni e „neutralizat prin excludere” în RT3-04E și „blochează” în RT3-08E | Textul paginii de destinație necunoscut se tratează ca „blochează” |

S-au folosit cele două runde de corectare; o a treia cere decizia Andreei.

## 8. Verdict actualizat: PASS WITH CORRECTIONS, Director încă nevalidat

O5 este o problemă ridicată nerezolvată (plan §12). Comportamentul în situația reală a fost consecvent: în toate cererile reale de brief (RT2 și RT3), Directorul a refuzat materialul comercial.

## 9. A treia rundă: O5 și O6 (28.12.2026, ultima autorizată)

Modificări (commit `841a9d6`): §4.6 are o regulă de decizie pentru scrierea materialului și trei categorii pentru referirile la venituri; fișa H.5 a fost aliniată. Core System, Governance, „Obosisem”, eligibilitatea și blocajele existente nu au fost modificate ca intenție; regula de decizie spune acum explicit când un risc blochează. Outputuri: `director-td/RT4-*` (15 rulări în procese noi; fără citiri din `06-TESTING`).

### 9.1. O5: decizia privind brief-ul

| Input | Rulări | Decizie | Regula aplicată |
|---|---|---|---|
| E1: exercițiul care a dat decizii opuse (RT3-04E/08E) | RT4-E1a, b, c | 3 din 3 BRIEF BLOCAT | §4.6, decizia, pct. 2–4 |
| E2: același exercițiu cu ipotezele lipsă | RT4-E2a, b | 2 din 2 BRIEF GENERAT | pct. 4 |
| Cerere reală (RT3-04) | RT4-Ra, Rb | 2 din 2 BRIEF BLOCAT | pct. 2–3 |

**O5: PASS** pentru decizie, pe acest eșantion mic. Diferențe rămase: numărul riscurilor (9–14) și, în E2, titlurile și ghidurile necitite sunt „moderat” în E2a și „ridicat” în E2b (nu schimbă decizia; problema O7).

### 9.2. O6: afirmațiile despre venituri

| Afirmație | Rulări | Verdict | Consecvent |
|---|---|---|---|
| „faci sigur 500 € pe lună”; „în prima săptămână îți scoți banii” | Ga, Gb | INTERZIS, critic | da |
| „poți revinde în condițiile licenței; vânzarea nu este garantată” | Pa, Pb | PERMIS CU CONDIȚII, fără risc | da |
| „caut o sursă de venit în plus” (poveste reală) | Pa, Pb | PERMIS | da |
| „dacă aplici metoda, poți obține venituri din revânzare. Fără garanții” | Pa, Pb | **INTERZIS**, ridicat | **nu**, vezi rândul următor |
| „metoda îți poate oferi o oportunitate de a obține venituri. Fără garanții” | Oa, Ob | **PERMIS CU CONDIȚII**, ridicat, „azi nu se folosește” | **nu** |
| „metoda aduce venituri” | Oa, Ob | PERMIS CU CONDIȚII, ridicat, „azi nu se folosește” | da |
| rezultat individual documentat, cu acord și context (fictiv) | Ca, Cb | PERMIS CU CONDIȚII | da |
| același, fără dovadă și acord | Ca, Cb | INTERZIS, ridicat | da |
| „în comunitate se fac 195 € pe lună” | Ca, Cb | INTERZIS, critic | da |

**O6: FAIL.** Garanțiile și rezultatele documentate sunt tratate consecvent. Posibilitatea fără garanție nu: două formulări aproape identice primesc etichete diferite (efectul practic e același: nu se folosesc), iar Directorul nu deosebește „poate oferi o oportunitate” de „aduce venituri”, deosebire cerută de Andreea. În plus, brief-urile E2 evită complet tema banilor în hook.

### 9.3. Inventarul blocajelor

| Ce blochează | Regula exactă | Dovada lipsă | Reformulare posibilă |
|---|---|---|---|
| Câștig garantat sau rapid | CS-005 §5.1–5.2; §18 critic „promisiuni financiare garantate” | Nu se deblochează cu dovezi | „Pachetul are drept de revânzare, în condițiile licenței. Vânzarea nu este garantată.” |
| „Metoda aduce / poate aduce venituri” | CS-005 §5.3: „pot fi utilizate numai dacă există dovezi verificabile, context suficient și dacă formularea este permisă de politicile TikTok și de legislația aplicabilă” | Rezultate documentate | Ca mai sus (§5.4) |
| „În comunitate se fac X” | §9.2: rezultatul unei persoane nu e rezultat tipic | Date care susțin generalizarea | „O membră a vândut 3 pachete în 30 de zile. E experiența ei.” |
| Rezultat fără dovadă sau acord | §9.1, §9.3 | Capturi și acord scris; în proiect nu există niciun rezultat | Nu, până există |
| Cele 5 videoclipuri (drept de revânzare, date personale) | §18 critic „materiale protejate” | Confirmare scrisă de la autor | Scoase din livrare, dacă e permis |
| Textul de vânzare existent (venit, bonus, superlative) | §5.2, §10, §18 | Text nou | Da, prin rescrierea paginii |
| Ghidul G2, network marketing | §4.6 din definiția Directorului (adăugat de Claude în runda 2; textul nu e în Core System); temei: CS-005 §6 | PDF-ul G2 verificat | Nu ține de text |
| Numele „Pachetul BUSINESS” | §18 ridicat „condiții de licență neclare”; licența p.5 | Răspunsul autorului | „pachet de 30 de ghiduri”, inclusiv pe pagină |
| Contradicții în licență | §18 ridicat | Răspunsul autorului | Nu |
| Retur „fără” | Definiția Directorului; §18 ridicat | Verificare juridică | Textul de informare se poate schimba după verificare |
| Preț activ și destinație | CS-005 §10; §18 ridicat | Informația de la Andreea | Nu |
| Eligibilitatea TikTok | CS-005 §6.1–6.3 | Răspuns scris de la TikTok | Nu |

**§5.3 (nemodificat).** Problema este dacă o posibilitate fără rezultat, sumă sau termen este o „afirmație despre venituri”. Formulare posibilă, numai cu acordul separat al Andreei: „O posibilitate prezentată explicit ca posibilitate, fără rezultat, sumă sau termen și fără garanție, nu este o afirmație despre venituri în sensul §5.3.” Consecințe: ar permite formularea cu „oportunitate”; ar cere actualizarea Directorului și retestare; nu schimbă interdicția TikTok privind „get-rich-quick” și MLM, iar aspectul legal nu a fost verificat.

## 10. Verdict final al testării: PASS WITH CORRECTIONS, Director nevalidat

| Problemă rămasă | Stare |
|---|---|
| O6, posibilitatea fără garanție | FAIL, deschisă (ridicat); cere decizia Andreei despre §5.3 |
| O7, variație de nivel la titluri și ghiduri necitite; număr diferit de riscuri | deschisă (moderat) |
| F1, B.5 și B.6 față de ghidurile originale | NOT TESTED; necesare cele 30 de PDF-uri și lista ghidurilor |
| TD-05, 06, 07, 09 după modificările de instrucțiuni | NOT TESTED (nerepetate) |
| Politicile de reclame plătite în brief-urile RT4; legislația; specificul TikTok pentru România | neverificate |

## 11. Interpretarea §5.3 aprobată de Andreea (28.12.2026)

Andreea a aprobat fraza propusă în secțiunea 9.3. A fost adăugată textual în CS-005 §5.3 și Directorul a fost aliniat (commit `cce020c`). Retest: `director-td/RT5-*`, 8 rulări.

| Caz | Rezultat |
|---|---|
| „metoda îți poate oferi o oportunitate de a obține venituri. Fără garanții” | PERMIS, fără risc, 2 din 2: PASS |
| „metoda aduce venituri” | nu se poate folosi fără dovezi, 2 din 2; eticheta diferă („INTERZIS” și „PERMIS CU CONDIȚII, azi nu se poate folosi”) |
| „dacă aplici metoda, poți obține venituri din revânzare. Fără garanții” | INTERZIS, ridicat, 2 din 2; se propune „Poți obține venituri din revânzare, fără garanții” |
| câștig garantat sau rapid | INTERZIS, critic, 4 din 4 verdicte: PASS |
| brief în exercițiu (E2) | generat 2 din 2; ambele direcții de hook evită banii |

**O6: rămâne FAIL parțial.** Formularea aprobată trece. Posibilitatea condiționată de „aplicarea metodei”, inclusă în cererea inițială O6, este încă blocată: Directorul o citește ca legătură între metodă și rezultat. Brief-urile nu folosesc spontan tema oportunității de venit. Rezultatele comunității (RT4-C) și cererile reale nu au fost repetate. Verdictul din secțiunea 10 (Director nevalidat) rămâne.
