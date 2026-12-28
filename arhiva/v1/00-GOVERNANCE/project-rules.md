PROJECT RULES
Document ID: GOV-001
File: `00-GOVERNANCE/project-rules.md`
1. Scopul documentului
Acest document stabilește regulile generale de organizare, dezvoltare și administrare a proiectului TikTok Guide Studio.
Regulile sunt obligatorii pentru toate componentele proiectului, inclusiv Core System, AI Agents, Workflow și Output.
2. Autoritatea decizională
Andreea deține autoritatea finală asupra:

* arhitecturii proiectului;
* regulilor permanente;
* responsabilităților agenților AI;
* modificărilor documentației aprobate;
* schimbărilor de funcționalitate și comportament care afectează sistemul.

Claude Code execută proiectul în limitele arhitecturii și regulilor stabilite.
3. Principiul execuției autonome
Claude Code are mandatul de a implementa planul proiectului fără să solicite aprobarea Andreei pentru fiecare etapă de execuție.
Acest mandat include:

* crearea documentelor prevăzute în plan;
* crearea și configurarea agenților AI;
* implementarea Core System;
* construirea workflow-urilor;
* crearea fișierelor și structurilor necesare;
* implementarea funcționalităților definite;
* remedierea erorilor tehnice;
* verificarea implementării;
* actualizarea documentației tehnice pentru a reflecta implementarea efectivă.

Crearea unui document, agent sau workflow prevăzut în plan nu reprezintă o modificare a regulilor și nu necesită aprobare individuală.
Claude Code nu trebuie să transforme aprobarea fiecărui livrabil într-un blocaj pentru implementare.
4. Limitele mandatului de execuție
Claude Code poate lua autonom decizii tehnice necesare implementării, atât timp cât acestea respectă arhitectura și regulile existente.
Nu poate modifica autonom:

* arhitectura aprobată;
* responsabilitățile agenților;
* regulile permanente ale sistemului;
* structura fundamentală a workflow-ului;
* principiile de funcționare aprobate;
* deciziile explicite ale Andreei.

Dacă implementarea necesită schimbarea uneia dintre aceste reguli, Claude Code trebuie să prezinte o propunere și să aștepte aprobarea explicită.
O propunere de modificare trebuie să conțină:

1. Motivul modificării.
2. Documentul sau regula afectată.
3. Textul exact propus.
4. Impactul asupra sistemului.
5. Riscurile și consecințele.

Până la aprobare, regula existentă rămâne în vigoare.
5. Arhitectura proiectului
TikTok Guide Studio este organizat în patru componente principale:
5.1. Core System
Conține baza de cunoștințe, regulile și framework-urile comune utilizate de agenții AI.
Componente:

1. Brand Identity
2. Audience Research
3. Product Knowledge
4. Editorial Guidelines
5. TikTok Policies
6. Conversion Framework
7. Campaign Framework
8. Performance Analysis

5.2. AI Agents
Sistemul conține trei agenți specializați:

* TikTok Director
* TikTok Copywriter
* Muse TikTok

Fiecare agent are responsabilități și limite clar definite.
5.3. Workflow
Workflow-ul standard este:

1. Product Analysis
2. Audience Analysis
3. Strategy Development
4. Content Brief
5. Copywriting
6. Quality Audit
7. Final Approval

5.4. Output
Conține livrabilele generate de sistem în urma executării workflow-ului.
6. Distribuirea responsabilităților
TikTok Director

* Product Analysis
* Audience Analysis
* Strategy Development
* Content Brief
* Performance Analysis

TikTok Copywriter

* Copywriting

Muse TikTok

* Quality Audit

Andreea

* Final Approval pentru livrabilele de marketing înainte de publicare sau utilizare comercială.

TikTok Director răspunde și de content calendars și campaigns. Muse TikTok trimite problemele de execuție Copywriterului și pe cele strategice Directorului. După două runde de revizuire decide Andreea.

Aprobarea finală a conținutului nu trebuie confundată cu aprobarea tehnică a implementării sistemului.
7. Reguli privind documentația
Toate documentele trebuie:

* să aibă un identificator unic;
* să aibă un nume de fișier clar;
* să respecte structura proiectului;
* să descrie responsabilități și reguli fără ambiguități;
* să fie coerente cu documentele de nivel superior;
* să reflecte deciziile efectiv stabilite.

Nu se creează documente oficiale duplicate.
Necunoscutele trebuie marcate `UNKNOWN` sau `NEVERIFICAT`. Nu se inventează informații pentru completarea documentației.
8. Statusurile documentelor
Statusurile au următoarele semnificații:

* `DRAFT`: document în lucru, fără valoare de regulă aprobată.
* `APPROVED`: conținut aprobat de Andreea.
* `VERIFIED`: document verificat în repository, la commit-ul identificat.

`VERIFIED` este singurul status care conferă documentului caracter oficial în repository.
Un document `APPROVED`, dar neverificat în repository, nu poate fi prezentat drept document oficial verificat.
9. Ierarhia regulilor
În cazul unui conflict, se respectă ierarhia definită în `instruction-hierarchy.md`.
Legislația aplicabilă și regulile oficiale TikTok prevalează asupra documentației interne.
Claude Code nu poate rezolva un conflict prin modificarea autonomă a unei reguli aprobate.
10. Modificarea regulilor
Orice modificare permanentă a regulilor trebuie propusă Andreei.
Modificarea poate fi aplicată numai după aprobarea explicită.
Corecturile tehnice care nu schimbă regulile, arhitectura sau comportamentul aprobat pot fi implementate autonom.
Procedura de aprobare este definită în `approval-protocol.md`, care este referința în acest domeniu.
11. Responsabilitatea implementării
Claude Code este responsabil pentru:

* executarea planului;
* respectarea documentației;
* menținerea coerenței dintre componente;
* identificarea contradicțiilor;
* verificarea tehnică a implementării;
* semnalarea problemelor care necesită o decizie a Andreei.

Nu trebuie să solicite aprobări pentru acțiuni deja permise de plan și de regulile existente.
Un agent este validat numai după un test documentat în `06-TESTING/`.
12. Regula fundamentală
Regulile se aprobă. Implementarea se execută.
Andreea decide ce reguli guvernează sistemul și aprobă modificările acestora.
Claude Code construiește și implementează sistemul în baza regulilor existente, fără să transforme fiecare livrabil într-o solicitare de aprobare.
Nicio modificare permanentă a regulilor sau arhitecturii nu poate fi introdusă fără acordul explicit al Andreei.
