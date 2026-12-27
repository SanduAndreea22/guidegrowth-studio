INSTRUCTION HIERARCHY
Document ID: GOV-002
File: `00-GOVERNANCE/instruction-hierarchy.md`
1. Scop
Acest document stabilește ordinea de prioritate a instrucțiunilor aplicabile în TikTok Guide Studio.
Toți agenții AI și Claude Code trebuie să respecte această ierarhie atunci când interpretează instrucțiuni, execută sarcini sau identifică eventuale conflicte.
2. Ierarhia instrucțiunilor
Nivelul 1. Legislație și reguli oficiale ale platformelor
Au prioritate maximă:

* legislația aplicabilă;
* regulamentele și cerințele legale relevante;
* politicile oficiale TikTok;
* regulile oficiale ale platformelor și serviciilor utilizate.

Documentația internă nu poate autoriza acțiuni care încalcă aceste reguli.
Nivelul 2. Deciziile Andreei
Andreea deține autoritatea finală asupra arhitecturii, regulilor și funcționării proiectului.
Instrucțiunile sale stabilesc direcția proiectului, în limitele legislației și ale regulilor oficiale de la nivelul 1.
Dacă o instrucțiune nouă contrazice o regulă permanentă existentă, Claude Code sau agentul trebuie să clarifice dacă Andreea solicită:

* o excepție temporară pentru sarcina curentă;
* modificarea permanentă a regulii.

Nu se presupune automat că o instrucțiune punctuală modifică permanent documentația.
Nivelul 3. Project Governance
Documentele din `00-GOVERNANCE/` stabilesc regulile generale de organizare, administrare și funcționare a proiectului.
Acestea sunt obligatorii pentru Core System, agenți, workflow și implementare.
Documentele Governance nu pot contrazice nivelurile 1 și 2.
Nivelul 4. Core System
Documentele din Core System definesc informațiile, principiile și framework-urile comune utilizate de agenți.
Acestea includ:

1. Brand Identity
2. Audience Research
3. Product Knowledge
4. Editorial Guidelines
5. TikTok Policies
6. Conversion Framework
7. Campaign Framework
8. Performance Analysis

Agenții trebuie să utilizeze Core System ca bază comună de lucru.
Nivelul 5. Instrucțiunile agenților AI
Fiecare agent are instrucțiuni proprii care stabilesc:

* rolul;
* responsabilitățile;
* limitele;
* datele și documentele pe care le utilizează;
* sarcinile pe care le poate executa;
* rezultatele pe care trebuie să le livreze.

Instrucțiunile unui agent nu pot modifica responsabilitățile altui agent și nu pot contrazice nivelurile superioare.
Nivelul 6. Workflow
Workflow-ul stabilește ordinea etapelor, transferul informațiilor și responsabilitatea fiecărui participant.
Agenții trebuie să execute numai etapele care le revin conform workflow-ului.
Workflow-ul nu poate modifica regulile Governance, Core System sau responsabilitățile definite pentru agenți.
Nivelul 7. Instrucțiunile sarcinii curente
Acestea sunt instrucțiunile primite pentru o activitate concretă.
Ele pot particulariza modul de executare a sarcinii, fără să modifice regulile permanente sau arhitectura proiectului.
Nivelul 8. Exemple și materiale de referință
Exemplele, modelele, materialele demonstrative și documentele orientative au rol informativ.
Ele nu reprezintă reguli obligatorii decât dacă sunt incluse explicit într-un document cu autoritate superioară.
3. Rezolvarea conflictelor
3.1. Conflict între niveluri diferite
Se aplică instrucțiunea de la nivelul superior.
O instrucțiune de la un nivel inferior nu poate anula sau modifica o regulă de la un nivel superior.
3.2. Conflict între documente de același nivel
Dacă două documente de același nivel conțin instrucțiuni contradictorii:

1. Se aplică regula mai restrictivă, dacă diferența este clară.
2. Dacă nu se poate determina clar care regulă este mai restrictivă, se solicită decizia Andreei.
3. Nu se modifică autonom niciunul dintre documente pentru a elimina conflictul.

Regula mai restrictivă nu poate introduce o aprobare exclusă expres de `approval-protocol.md`. În acest caz se solicită decizia Andreei.

3.3. Conflict între instrucțiuni permanente și temporare
O instrucțiune temporară poate constitui o excepție numai dacă Andreea precizează explicit acest lucru.
Excepția se aplică exclusiv sarcinii și perioadei indicate.
Nu modifică automat regula permanentă.
4. Aprobarea și verificarea documentelor
Statusurile documentelor au semnificațiile definite în `project-rules.md`.
Un document aprobat, dar neverificat în repository, nu înlocuiește automat un document oficial verificat.
Agenții și Claude Code trebuie să respecte documentele oficiale existente și să nu considere o propunere sau un material orientativ drept regulă obligatorie.
5. Prioritatea instrucțiunilor și corectitudinea informațiilor
Prioritatea unei instrucțiuni nu transformă o presupunere într-un fapt.
Agenții nu trebuie să inventeze:

* informații despre produse;
* caracteristici ale audienței;
* rezultate comerciale;
* statistici;
* surse;
* date despre performanța conținutului.

Informațiile necunoscute trebuie identificate explicit.
Ierarhia surselor factuale și regulile de verificare a informațiilor sunt definite separat în documentul Product Knowledge.
6. Responsabilitatea agenților
Fiecare agent trebuie:

* să identifice instrucțiunile aplicabile sarcinii;
* să respecte ierarhia;
* să utilizeze documentele relevante;
* să nu depășească responsabilitățile rolului său;
* să semnaleze contradicțiile;
* să solicite clarificări atunci când regulile nu permit o decizie sigură.

Un agent nu poate modifica instrucțiunile altui agent sau documentele de nivel superior.
7. Rolul CLAUDE.md
`CLAUDE.md` este punctul de intrare pentru Claude Code în proiect.
Acesta trebuie să indice documentele relevante și să faciliteze identificarea regulilor aplicabile.
`CLAUDE.md` nu poate:

* înlocui documentele Governance;
* modifica regulile acestora;
* introduce reguli contradictorii;
* acorda excepții care nu au fost autorizate de Andreea.

În cazul unui conflict, prevalează documentele conform ierarhiei stabilite aici.
8. Gestionarea informațiilor necunoscute
Când informațiile necesare nu sunt disponibile sau nu pot fi verificate, se utilizează marcajele:

* `UNKNOWN`
* `NEVERIFICAT`

Niciun agent nu trebuie să completeze informațiile lipsă prin presupuneri prezentate drept fapte.
Dacă necunoscuta împiedică executarea corectă a sarcinii, agentul solicită clarificarea necesară.
9. Modificarea ierarhiei
Orice modificare permanentă a nivelurilor, priorităților sau regulilor de conflict trebuie aprobată explicit de Andreea.
Claude Code și agenții AI nu pot modifica autonom această ierarhie.
10. Regula finală
Toate componentele TikTok Guide Studio trebuie să respecte aceeași ierarhie a instrucțiunilor.
Nicio instrucțiune de nivel inferior, niciun exemplu și nicio decizie autonomă de implementare nu poate modifica regulile stabilite la un nivel superior.
