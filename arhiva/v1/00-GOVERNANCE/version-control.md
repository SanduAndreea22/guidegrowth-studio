CHANGE MANAGEMENT RULES
Document ID: GOV-005
File: `00-GOVERNANCE/version-control.md`
1. Scop
Acest document stabilește regulile de gestionare, evidență și urmărire a modificărilor efectuate în proiectul TikTok Guide Studio.
Scopul este păstrarea unui istoric tehnic clar, identificarea modificărilor și posibilitatea de a verifica starea reală a repository-ului.
Proiectul nu utilizează un sistem de versionare a documentelor. Istoricul modificărilor este gestionat prin Git.
Fișierul păstrează numele `version-control.md` din structura planului; nu implică versiuni numerotate.
2. Principii fundamentale
Toate modificările efectuate în proiect trebuie să fie trasabile prin Git.
Claude Code trebuie să respecte următoarele principii:

* modificările trebuie să aibă un scop identificabil;
* commit-urile trebuie să descrie clar operațiunile efectuate;
* modificările locale nu trebuie pierdute sau suprascrise;
* repository-ul trebuie să reflecte implementarea efectivă;
* istoricul Git trebuie păstrat;
* documentele existente nu trebuie duplicate pentru a păstra copii ale modificărilor;
* nu se declară sincronizată o modificare care nu a fost verificată.

3. Gestionarea modificărilor
Claude Code poate efectua autonom modificări tehnice necesare implementării planului.
Înainte de modificarea fișierelor existente, trebuie să verifice starea repository-ului și să identifice eventualele modificări locale sau neintegrate.
Modificările trebuie să respecte:

* arhitectura proiectului;
* regulile Governance;
* responsabilitățile componentelor;
* instrucțiunile agenților;
* structura documentației.

Modificările care afectează regulile permanente sau arhitectura necesită aprobarea Andreei înainte de aplicare.
4. Commit-uri
Fiecare commit trebuie să reprezinte un set coerent de modificări.
Mesajele commit-urilor trebuie:

* să descrie clar ce s-a modificat;
* să identifice scopul modificării;
* să evite formulările generale precum `update`, `changes` sau `fix`;
* să nu declare operațiuni care nu au fost efectuate.

Modificările fără legătură între ele trebuie separate în commit-uri distincte atunci când separarea este tehnic justificată.
Nu se creează commit-uri care includ accidental fișiere temporare, secrete, parole, token-uri sau alte date confidențiale.
5. Branch-uri și integrare
Branch-ul principal al proiectului este `main`.
Modificările se integrează direct pe `main`, fără Pull Requests.
Dacă sesiunea de lucru utilizează un branch propriu, acesta trebuie sincronizat cu `main` după integrarea modificărilor.
Claude Code trebuie să verifice:

* branch-ul curent;
* starea repository-ului;
* modificările locale;
* eventualele diferențe față de `main`;
* existența conflictelor;
* rezultatul operațiunilor de integrare și sincronizare.

Nu se utilizează operațiuni distructive de tip force push pentru a rezolva conflicte fără autorizare explicită.
6. Push și verificarea modificărilor
După commit, Claude Code trebuie să execute push către repository-ul GitHub.
După push, trebuie să verifice:

* existența commit-ului pe branch-ul destinat;
* fișierele incluse în commit;
* conținutul modificărilor;
* concordanța dintre repository-ul local și cel remote.

O operațiune de push nu este considerată verificată doar pentru că a fost executată fără o eroare vizibilă.
7. PROJECT-MANIFEST.md
`PROJECT-MANIFEST.md` este documentul central care identifică fișierele oficiale ale proiectului și starea verificării acestora.
Manifestul trebuie să reflecte starea reală a repository-ului.
Pentru fiecare document relevant, trebuie să permită identificarea:

* identificatorului documentului;
* numelui fișierului;
* locației în repository;
* statusului;
* commit-ului de referință, atunci când este verificat.

7.1. Status APPROVED
După aprobarea conținutului unui document, manifestul poate indica `APPROVED`.
Acest status confirmă aprobarea conținutului, nu verificarea existenței sale în GitHub.
7.2. Status VERIFIED
Statusul `VERIFIED` poate fi utilizat numai după verificarea efectivă a fișierului în GitHub.
Manifestul trebuie să identifice commit-ul verificat.
Orice modificare a unui fișier VERIFIED îi retrage statusul până la verificarea noului conținut și actualizarea commit-ului în manifest.
`VERIFIED` este singurul status care conferă documentului caracter oficial verificat în repository.
8. Fluxul de integrare a documentelor oficiale
Pentru documentele care trebuie integrate în repository ca documente oficiale, Claude Code execută următorul flux:
Fluxul se aplică documentelor din `00-GOVERNANCE/`, `01-CORE-SYSTEM/`, `02-AGENTS/`, `.claude/agents/` și `03-WORKFLOW/`. Livrabilele din `05-OUTPUT/` nu se trec în manifest.
Pasul 1. Salvare
Salvează documentul în locația stabilită.
Pasul 2. Verificare locală
Verifică existența fișierului, calea și integritatea conținutului.
Pasul 3. Actualizarea manifestului
Actualizează `PROJECT-MANIFEST.md` cu statusul `APPROVED`, dacă documentul a fost aprobat.
Pasul 4. Changelog
Înregistrează modificarea în `CHANGELOG.md`, conform regulilor proiectului.
Pasul 5. Primul commit și push
Include documentul, manifestul și changelog-ul în primul commit și execută push pe `main`.
Sincronizează branch-ul sesiunii cu modificările integrate, dacă acesta este utilizat.
Pasul 6. Verificare GitHub
Verifică efectiv fișierul și commit-ul în repository-ul GitHub.
Pasul 7. Actualizarea statusului
Dacă verificarea reușește, actualizează exclusiv statusul documentului din manifest la `VERIFIED` și înregistrează commit-ul verificat.
Pasul 8. Al doilea commit și push
Salvează și integrează actualizarea manifestului printr-un al doilea commit și push pe `main`.
Sincronizează din nou branch-ul sesiunii, dacă acesta este utilizat.
Toate operațiunile din acest flux fac parte din aceeași autorizare de execuție. Nu este necesară solicitarea unei aprobări separate pentru fiecare pas tehnic.
9. CHANGELOG.md
`CHANGELOG.md` păstrează evidența modificărilor relevante ale proiectului.
Înregistrările trebuie să includă:

* data modificării;
* componenta afectată;
* descrierea modificării;
* motivul modificării;
* commit-ul asociat, dacă este disponibil.

Changelog-ul nu înlocuiește istoricul Git și nu trebuie să dubleze integral mesajele commit-urilor.
Nu se înregistrează drept efectuate modificări care nu au fost implementate.
10. Revenirea asupra modificărilor
Dacă o modificare produce o problemă, Claude Code trebuie să identifice cauza și să evalueze impactul revenirii.
Corecturile tehnice pot fi efectuate autonom dacă nu schimbă regulile sau arhitectura.
Dacă revenirea implică eliminarea sau modificarea unei reguli aprobate, este necesară aprobarea Andreei.
Istoricul Git trebuie păstrat. Nu se rescrie istoricul repository-ului pentru a ascunde modificări anterioare.
11. Protejarea modificărilor existente
Înaintea oricărei operațiuni care poate afecta fișiere existente, Claude Code trebuie să verifice dacă există modificări neintegrate.
Nu trebuie:

* să suprascrie modificări locale fără verificare;
* să elimine fișiere fără justificare;
* să rescrie istoricul Git fără autorizare;
* să efectueze push-uri distructive;
* să ignore conflictele dintre branch-uri.

Documentele APPROVED sau VERIFIED nu se șterg și nu se redenumesc fără aprobarea Andreei. Force push este interzis fără autorizarea ei explicită, pentru operațiunea respectivă.

Dacă există riscul pierderii unor modificări, operațiunea se oprește până la clarificarea situației tehnice.
12. Responsabilități
Andreea

* aprobă schimbările permanente ale regulilor și arhitecturii;
* stabilește deciziile care depășesc mandatul tehnic de implementare.

Claude Code

* gestionează modificările tehnice;
* efectuează commit și push;
* menține changelog-ul și manifestul;
* sincronizează branch-urile utilizate;
* verifică modificările în GitHub;
* păstrează trasabilitatea operațiunilor.

13. Regula finală
Istoricul modificărilor proiectului este gestionat prin Git, `CHANGELOG.md` și `PROJECT-MANIFEST.md`.
Documentele nu au versiuni numerotate.
Orice modificare trebuie să fie trasabilă, verificabilă și coerentă cu regulile proiectului.
Implementarea poate evolua autonom. Regulile și arhitectura se modifică numai cu aprobarea Andreei.
