FILE MANAGEMENT RULES
Document ID: GOV-004
File: `00-GOVERNANCE/file-management-rules.md`
1. Scop
Acest document stabilește regulile de creare, organizare, salvare, modificare și verificare a fișierelor din proiectul TikTok Guide Studio.
Scopul este menținerea unei structuri clare, evitarea duplicatelor și păstrarea coerenței documentației și implementării.
2. Structura proiectului
Claude Code trebuie să respecte structura de directoare stabilită în planul proiectului.
Documentele și fișierele trebuie plasate în directoarele corespunzătoare responsabilității lor.
Structura nu trebuie modificată autonom dacă schimbarea afectează organizarea arhitecturală aprobată.
Din planul proiectului sunt obligatorii structura de directoare și ordinea etapelor. Regulile de aprobare, salvare și versionare sunt cele din `00-GOVERNANCE/` și înlocuiesc prevederile diferite din plan.
3. Crearea fișierelor
Claude Code poate crea autonom toate fișierele prevăzute în planul proiectului.
Nu este necesară aprobarea Andreei pentru crearea:

* documentelor Governance;
* documentelor Core System;
* instrucțiunilor agenților;
* fișierelor de configurare;
* fișierelor de implementare;
* documentației tehnice;
* fișierelor necesare workflow-urilor.

Fiecare fișier trebuie creat în locația corespunzătoare și trebuie să respecte scopul componentei din care face parte.
Nu se creează fișiere fără o responsabilitate clară în proiect.
4. Denumirea fișierelor
Denumirile trebuie să fie:

* clare;
* descriptive;
* consecvente;
* ușor de identificat;
* conforme cu convențiile directorului în care sunt plasate.

Documentele Governance folosesc identificatori unici de forma `GOV-001`, `GOV-002` etc.
Identificatorul documentului nu reprezintă o versiune.
Nu se adaugă în numele fișierelor sufixe artificiale pentru a diferenția copii ale aceluiași document.
5. Documente duplicate
Nu se creează documente oficiale duplicate.
Dacă un document existent trebuie actualizat, se modifică documentul respectiv în locația sa existentă.
Înainte de crearea unui document nou, Claude Code trebuie să verifice dacă există deja un document cu aceeași responsabilitate.
Fișierele temporare și cele generate în timpul implementării trebuie păstrate numai dacă sunt necesare procesului tehnic și nu trebuie confundate cu documentația oficială.
6. Modificarea fișierelor existente
Claude Code poate modifica autonom fișierele pentru:

* corectarea erorilor;
* remedierea problemelor tehnice;
* completarea implementării conform specificațiilor existente;
* actualizarea documentației tehnice pentru reflectarea comportamentului real;
* menținerea coerenței dintre componente.

Dacă modificarea schimbă o regulă permanentă, arhitectura sau responsabilitatea unei componente, trebuie solicitată aprobarea Andreei conform `approval-protocol.md`.
7. Salvarea fișierelor
Fișierele trebuie salvate în repository-ul proiectului, în locația corespunzătoare.
Claude Code trebuie să verifice:

* existența fișierului;
* denumirea corectă;
* locația corectă;
* integritatea conținutului;
* respectarea structurii proiectului.

Un fișier nu trebuie declarat salvat dacă operațiunea nu a fost executată cu succes.
În repository nu se salvează integral conținut comercial plătit sau date personale.
8. Repository și branch-uri
Proiectul utilizează branch-ul `main` pentru integrarea modificărilor.
Lucrul se desfășoară direct pe `main`, fără Pull Requests.
Dacă sesiunea de lucru utilizează și un branch propriu, acesta trebuie sincronizat cu modificările integrate pe `main`, conform fluxului tehnic al proiectului.
Claude Code este responsabil pentru:

* verificarea branch-ului curent;
* identificarea modificărilor existente;
* evitarea suprascrierii modificărilor neintegrate;
* executarea commit-urilor;
* push-ul modificărilor;
* sincronizarea branch-ului sesiunii, atunci când este utilizat.

Nu se șterg sau suprascriu modificări existente fără verificarea impactului.
9. Verificarea pe GitHub
După salvarea și push-ul unui fișier, Claude Code trebuie să verifice existența acestuia în repository-ul GitHub.
Verificarea trebuie să confirme:

* calea fișierului;
* conținutul încărcat;
* commit-ul care conține modificarea;
* concordanța dintre fișierul local și cel din repository.

Dacă verificarea nu poate fi efectuată, fișierul nu trebuie declarat verificat.
10. Documentele oficiale
Documentele oficiale trebuie să aibă o singură locație de referință în repository.
`PROJECT-MANIFEST.md` identifică documentele proiectului și statusul lor.
Un document poate fi marcat `VERIFIED` în manifest numai după verificarea efectivă a fișierului în GitHub.
Marcarea în manifest trebuie să reflecte starea reală a repository-ului.
11. Gestionarea erorilor
Dacă apare o eroare la creare, salvare, commit, push sau sincronizare:

1. Claude Code identifică operațiunea care a eșuat.
2. Verifică dacă există modificări locale care trebuie protejate.
3. Remediază problema tehnică, dacă aceasta poate fi rezolvată fără schimbarea regulilor.
4. Reexecută verificarea.
5. Raportează orice problemă care nu poate fi rezolvată autonom.

Nu se declară finalizată o operațiune care a eșuat.
12. Regula finală
Fiecare fișier trebuie să aibă o locație clară, o responsabilitate definită și un conținut coerent cu arhitectura proiectului.
Claude Code gestionează autonom crearea, organizarea, salvarea și verificarea fișierelor, în limitele regulilor existente.
Modificarea regulilor de organizare sau a arhitecturii necesită aprobarea Andreei.
