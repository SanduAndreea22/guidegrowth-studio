# CHANGELOG

## 27.12.2026

- GOV-002 Instruction Hierarchy v1.2: aprobat de Andreea și adăugat în `00-GOVERNANCE/instruction-hierarchy.md`. Motiv: ierarhia instrucțiunilor. Commit: `de138cf`.
- GOV-001 Project Rules v1.2: aprobat de Andreea și actualizat în `00-GOVERNANCE/project-rules.md`. Motiv: regulile proiectului. Commit: `1d80362`.
- GOV-003 Approval Protocol v1.0: document nou, aprobat de Andreea, publicat în `00-GOVERNANCE/approval-protocol.md`. Motiv: protocolul de aprobare. Commit: `894eff1`.
- GOV-001 Project Rules: textul versiunii 1.0 a înlocuit versiunea 1.2, la cererea Andreei, în `00-GOVERNANCE/project-rules.md`. Motiv: text nou trimis de Andreea. Commit: `4efe499`.
- GOV-001 Project Rules: eliminat câmpul `Version`, la cererea Andreei. Motiv: documentele nu au versiuni. Commit: `b0f75e3`.
- GOV-002 Instruction Hierarchy: text înlocuit cu cel trimis de Andreea, în `00-GOVERNANCE/instruction-hierarchy.md`. Motiv: text nou trimis de Andreea. Commit: `5405984`.
- GOV-003 Approval Protocol: text înlocuit cu cel trimis de Andreea, în `00-GOVERNANCE/approval-protocol.md`. Motiv: text nou trimis de Andreea. Commit: `dd88b78`.
- GOV-004 File Management Rules: document nou, text trimis de Andreea, în `00-GOVERNANCE/file-management-rules.md`. Motiv: regulile de administrare a fișierelor. Commit: `0fa0aaa`.
- GOV-005 (`00-GOVERNANCE/version-control.md`): document nou, text trimis de Andreea. Motiv: regulile de gestionare a modificărilor. În manifest s-a eliminat coloana de versiune, pentru că documentele nu au versiuni numerotate. Commit: `48d5b27`.
- `00-GOVERNANCE/` (GOV-001 – GOV-005) și `CLAUDE.md`: aplicate corecturile din audit (A1, A2, B1–B8, C1–C4, D). Motiv: eliminarea contradicțiilor și a lacunelor, la cererea Andreei. Commit: `8f6dbbd`.

## 28.12.2026

- `.claude/agents/`: cei trei agenți scriși ca DRAFT, netestați. Motiv: cererea Andreei. Commit: `809d171`.
- `04-PRODUCTS/product-profiles/pachet-business.md`: profil nou, textul de vânzare trimis de Andreea. Motiv: testarea agenților. Commit: `8a6130d`.
- CS-001 (`01-CORE-SYSTEM/01-brand-identity.md`): document nou, text trimis de Andreea. Motiv: identitatea brandului, primul document Core System. Commit: `7914e81`.
- CS-002 (`01-CORE-SYSTEM/02-audience-research-framework.md`): document nou, text trimis de Andreea. Motiv: metodologia de cercetare a audienței. Commit: `97fcd0e`.
- `.claude/agents/tiktok-director.md`: adăugate uneltele WebSearch și WebFetch (rămâne DRAFT). Motiv: cererea Andreei, pentru cercetarea din CS-002. Commit: `4ab92a2`.
- CS-003 (`01-CORE-SYSTEM/03-product-knowledge-framework.md`): document nou, text trimis de Andreea. Motiv: cunoașterea produselor și fișa de produs. Commit: `f608046`.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: fișa de produs, DRAFT, după CS-003. Motiv: Andreea a trimis licența pachetului. Commit: `38698e3`.
- CS-004 (`01-CORE-SYSTEM/04-editorial-guidelines.md`): document nou, text trimis de Andreea. Motiv: regulile editoriale. Commit: `b023d8a`.
- CS-005 (`01-CORE-SYSTEM/05-tiktok-policies.md`): document nou, text trimis de Andreea. Motiv: regulile de conformitate TikTok. Commit: `e94e91d`.
- CS-006 (`01-CORE-SYSTEM/06-conversion-framework.md`): document nou, text trimis de Andreea. Motiv: cadrul de conversie. Commit: `8b351ac`.
- `05-OUTPUT/exemple-de-voce/postare-obosisem.md`: postarea Andreei, salvată ca exemplu de voce; `.claude/agents/tiktok-copywriter.md` (DRAFT) îl citește. Motiv: cererea Andreei. Commit: `08594de`.
- CS-007 (`01-CORE-SYSTEM/07-campaign-framework.md`): document nou, text trimis de Andreea. Motiv: cadrul de campanie. Commit: `313a5c7`.
- CS-008 (`01-CORE-SYSTEM/08-performance-analysis.md`): document nou, text trimis de Andreea. Motiv: analiza performanței; Core System complet. Commit: `593b6b9`.
- CS-001, CS-002, CS-003, CS-004, CS-006, CS-007, CS-008: corecturile din auditul Core System (K1, I1–I5, M1–M3 și sugestiile pentru Core System), autorizate de Andreea. `PROJECT-MANIFEST.md`: scos rândul exemplului de voce din `05-OUTPUT/` (M4). `CHANGELOG.md`: completate commit-urile lipsă (M5). Motiv: coerența Core System înaintea agenților. Commit: `3f82551`.
- `02-AGENTS/agent-architecture.md`: document nou, text trimis de Andreea. Motiv: arhitectura comună a celor trei agenți. Commit: `4fdffd5`.
- `02-AGENTS/tiktok-director-reference.md`: document nou, text trimis de Andreea. Motiv: referința agentului TikTok Director. Commit: `d0a0ec4`.
- `02-AGENTS/tiktok-copywriter-reference.md`: document nou, text trimis de Andreea. Motiv: referința agentului TikTok Copywriter. Commit: `0518a87`.
- `02-AGENTS/muse-tiktok-reference.md`: document nou, text trimis de Andreea. Motiv: referința agentului Muse TikTok. Commit: `77fbd7a`.
- `.claude/agents/tiktok-director.md`: definiția DRAFT înlocuită cu textul trimis de Andreea; corectată calea `02-CORE-SYSTEM/` în `01-CORE-SYSTEM/`; netestat. Motiv: configurarea TikTok Director. Commit: `976449e`.
- `.claude/agents/tiktok-copywriter.md`: definiția DRAFT înlocuită cu textul trimis de Andreea; păstrată limita de unelte (Read, Grep, Glob); netestat. Motiv: configurarea TikTok Copywriter. Commit: `c8c245f`.
- `.claude/agents/muse-tiktok.md`: definiția DRAFT înlocuită cu textul trimis de Andreea; netestat. Motiv: configurarea Muse TikTok. Commit: `6975ad3`.
- `.claude/agents/tiktok-copywriter.md`: adăugate uneltele Write și Edit, în textul trimis de Andreea; netestat. Motiv: cererea Andreei. Commit: `3399886`.
- `02-AGENTS/`, `.claude/agents/`, `.claude/hooks/limita-scriere-copywriter.py`: aplicate corecturile din auditul 02-AGENTS (A-01–A-10, m-01–m-08) și decizia Andreei privind verificarea brief-ului de către Muse; ID-uri AG-001–AG-004; scrierea Copywriterului limitată la 05-OUTPUT/. Agenții sunt netestați. Motiv: cererea Andreei. Commit: `9922998`.
- `.claude/agents/tiktok-copywriter.md`, `02-AGENTS/agent-architecture.md`: scoase uneltele Write și Edit; livrabilele sunt salvate de sesiunea principală. Eliminat `.claude/hooks/limita-scriere-copywriter.py`, ignorat de Claude Code în foldere neacceptate ca „de încredere”. Motiv: decizia Andreei după testul cu agentul pornit. Commit: `d2faf72`.
- `.claude/agents/tiktok-copywriter.md` §2, `.claude/agents/muse-tiktok.md` §9, `02-AGENTS/muse-tiktok-reference.md` §11: clarificate formulările ambigue privind deciziile Andreei și problemele CRITICAL/HIGH, fără schimbarea ierarhiei. Motiv: autorizarea Andreei. Commit: `7c51bed`.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: fișa refăcută după structura CS-003 §5, cu sursa la fiecare drept și contradicțiile din licență; rămâne DRAFT până la verificarea Andreei. Motiv: cererea Andreei.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: consemnată confirmarea Andreei că are dovada achiziției (document neverificat); fișa rămâne DRAFT.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: Andreea confirmă că dovada achiziției are numele complet, data și emitentul cerute; fișa rămâne DRAFT.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: fișa completată din folderul pachetului (într-o altă sesiune), trimisă și aprobată de Andreea; readăugată confirmarea dovezii de achiziție. Datele din ghiduri, listă, folder și licența Marketing nu au fost reverificate de Claude Code. Motiv: aprobarea Andreei. Commit: `b357875`.
- `04-PRODUCTS/product-profiles/pachet-business-fisa.md`: adăugat prețul de vânzare (70 €) și prețul cu reducere (64,99 €). Motiv: confirmarea Andreei. Commit: `77957d4`.
- `06-TESTING/test-tiktok-director.md`: primul test documentat al TikTok Director (PASS WITH CORRECTIONS, în așteptarea evaluării Andreei). Motiv: cererea Andreei.
- `06-TESTING/test-plan.md`: planul de testare trimis de Andreea; raportul Directorului mutat în `06-TESTING/agent-tests/`, conform §14. Motiv: stabilirea metodologiei de testare. Commit: `8e55ce9`.
- `06-TESTING/agent-tests/test-tiktok-director-TD.md` și `director-td/`: testele TD-01–TD-09 ale TikTok Director conform planului (PASS WITH CORRECTIONS, nevalidat, în așteptarea evaluării Andreei). Motiv: cererea Andreei.
- `.claude/agents/tiktok-director.md` (poarta de risc, identificatori, preț, separare video/descriere, citarea politicilor) și `pachet-business-fisa.md` (B.5, B.6, restricția denumirii, preț activ, eligibilitate). Motiv: corecturile P1–P5 și F1, autorizate de Andreea. Commit: `6c04bdc`.
- `06-TESTING/agent-tests/retest-tiktok-director.md` și `director-td/RT-*`: retestare după corecturi (PASS WITH CORRECTIONS); erată P5 în raportul TD. Motiv: cererea Andreei.
- `.claude/agents/tiktok-director.md` (criterii de risc, CTA, revânzarea în lanț, sursele politicilor) și `pachet-business-fisa.md` (lanț nu ca argument; F1 NOT TESTED). Motiv: O1–O3 și F1, autorizate de Andreea. Commit: `a8968d3`.
- `.claude/agents/tiktok-director.md`: departajarea rândurilor din tabelul de risc (O1, runda 2). Motiv: inconsistență constatată la retest. Commit: `73ba625`.
- `06-TESTING/`: rezultatele O1–O3 și F1 (RT2, RT3); O1–O3 trec, F1 NOT TESTED, O5 deschisă. Motiv: cererea Andreei.
- `.claude/agents/tiktok-director.md` (decizia de a scrie materialul; referirile la venituri) și `pachet-business-fisa.md` (H.5). Motiv: O5 și O6, a treia rundă autorizată de Andreea. Commit: `841a9d6`.
- `06-TESTING/`: a treia rundă (RT4) și inventarul blocajelor; O5 PASS, O6 FAIL, F1 NOT TESTED. Motiv: cererea Andreei.
- `01-CORE-SYSTEM/05-tiktok-policies.md` (§5.3, interpretare aprobată de Andreea: posibilitatea fără rezultat nu e afirmație despre venituri) și `.claude/agents/tiktok-director.md` (aliniere). Motiv: O6; aprobare explicită a Andreei. Commit: `cce020c`.
- `06-TESTING/`: retest după interpretarea §5.3 (RT5). Motiv: aprobarea Andreei.
- `.claude/agents/`: echipă reconstruită de la zero după lista Andreei: Director, Copywriter, Muse (auditor), research, editor-carusel, arbitru, auditor-reguli (status DRAFT; AG-001 și GOV-001 neactualizate). Flux în `05-OUTPUT/flux-echipa.md`, test în `06-TESTING/agent-tests/test-echipa-noua.md`, prima postare în `05-OUTPUT/PB-CAR-01-PENTRU-ANDREEA.md`. Motiv: cererea Andreei.
- Sistemul v1 (agenți, arhitectura `02-AGENTS/`, postarea PB-CAR-01, testele agenților) mutat în `arhiva/v1/`, la cererea Andreei. Salvat textul ei `PROMPT-AI-SYSTEM-MANAGER.md`. Motiv: sistemul nou se face după acest prompt.
- `JURNAL-ETAPE.md`: jurnal nou al etapelor din prompt, cu date și stări, la cererea Andreei.
- Sistemul v2, după arhitectura aprobată de Andreea (manager + 4 agenți): arhitectură, reguli de conținut, flux, agenți și registru (DRAFT, în testare). Motiv: promptul AI System Manager.

- Core System, Governance, testele vechi, planul vechi și manifestul mutate în `arhiva/v1/`, la cererea Andreei («fara ele»). `CLAUDE.md` actualizat.
- Corecție: mutarea Core System și Governance din rândul de mai sus eșuase; este făcută acum. Structură nouă: fișă scurtă + skill pentru fiecare agent; agenții vechi în `.claude/agents-retrase/`.
- Echipă refăcută după modelul SageBeauty, la cererea Andreei («Fă-l ca SageBeauty»): 7 agenți, 2 skill-uri, prompt de postare, orchestrator, lista de greșeli.
- `context/`: brand, audiență, ton, strategie, hashtaguri, plan, preferințe (după modelul SageBeauty).
- PB-001, prima postare aprobată de Andreea, în `05-OUTPUT/postari/`; trecută în registru.
- Adăugați `verificator-fapte` și `verificator-imagini`, la cererea Andreei («agenti cu verificari cu de toate»).
