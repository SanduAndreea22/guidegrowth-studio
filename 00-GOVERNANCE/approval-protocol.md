APPROVAL PROTOCOL
Document ID: GOV-003
File: `00-GOVERNANCE/approval-protocol.md`
1. Scop
Acest document stabilește când este necesară aprobarea Andreei în TikTok Guide Studio și cum se gestionează deciziile care modifică regulile proiectului.
Principiul central este separarea dintre execuția autonomă și aprobarea schimbărilor.
2. Principii fundamentale
2.1. Autoritatea decizională
Andreea deține autoritatea finală asupra regulilor, arhitecturii și funcționării proiectului.
2.2. Execuția nu necesită aprobare individuală
Claude Code și agenții AI pot executa autonom activitățile prevăzute în plan și permise de documentația existentă.
Nu este necesară aprobarea Andreei pentru:

* crearea documentelor prevăzute în plan;
* construirea agenților AI;
* implementarea Core System;
* construirea workflow-urilor;
* crearea fișierelor și structurilor necesare;
* implementarea funcționalităților definite;
* remedierea erorilor tehnice;
* verificarea rezultatelor implementării;
* actualizarea documentației tehnice pentru reflectarea implementării.

Aprobarea nu trebuie transformată într-un blocaj al execuției.
2.3. Schimbarea regulilor necesită aprobare
Aprobarea explicită a Andreei este obligatorie înainte de:

* modificarea arhitecturii;
* modificarea regulilor permanente;
* schimbarea responsabilităților agenților;
* modificarea principiilor de funcționare;
* introducerea unor reguli noi;
* eliminarea sau înlocuirea unor reguli existente.

Documentele Core System, instrucțiunile agenților și workflow-urile pot fi create autonom ca DRAFT. Regulile noi pe care le conțin devin obligatorii numai după aprobarea Andreei, care poate fi dată pentru un pachet de documente.

2.4. Corecturile tehnice
Claude Code poate remedia autonom probleme tehnice și poate adapta implementarea atât timp cât nu modifică regulile sau arhitectura stabilită.
2.5. Transmiterea documentelor
Un document integral transmis de Andreea este considerat aprobat și autorizat pentru salvare, cu excepția celui marcat `DRAFT` sau „pentru analiză”.
3. Tipuri de aprobare
3.1. Aprobarea regulilor
Este necesară pentru orice schimbare permanentă a regulilor sau arhitecturii.
3.2. Aprobarea conținutului de marketing
Andreea deține aprobarea finală a conținutului destinat publicării sau utilizării comerciale, conform workflow-ului.
Această aprobare nu condiționează implementarea tehnică a sistemului.
3.3. Verificarea tehnică
Verificarea tehnică este responsabilitatea Claude Code.
Nu reprezintă o aprobare a regulilor și nu necesită o decizie separată a Andreei.
4. Propuneri de modificare
Orice modificare permanentă care necesită aprobarea Andreei trebuie prezentată într-un format clar.
Propunerea trebuie să conțină:

1. Motivul modificării.
2. Documentul sau regula afectată.
3. Textul exact propus.
4. Impactul asupra proiectului.
5. Riscurile și consecințele.

Claude Code trebuie să aștepte aprobarea explicită înainte de aplicarea modificării.
Până la aprobare, regula existentă rămâne în vigoare.
5. Gestionarea conflictelor și ambiguităților
Dacă documentația conține contradicții sau nu oferă suficiente informații pentru o decizie corectă:

1. Se identifică documentele și regulile implicate.
2. Se explică problema concretă.
3. Se prezintă opțiunile posibile, dacă există.
4. Se solicită decizia Andreei atunci când problema afectează o regulă sau o decizie care îi aparține.

Claude Code nu trebuie să inventeze reguli pentru a rezolva contradicțiile.
Problemele strict tehnice, care nu afectează regulile sau arhitectura, pot fi rezolvate autonom.
6. Aprobarea livrabilelor agenților
Agenții AI execută responsabilitățile stabilite în workflow.
Fiecare agent trebuie să livreze rezultatul etapei sale către următoarea etapă, conform fluxului de lucru.
Andreea intervine la etapa `Final Approval`, înainte de publicarea sau utilizarea comercială a conținutului.
Nu este necesară aprobarea individuală a fiecărei operațiuni interne efectuate de agenți.
7. Modificarea documentelor existente
Claude Code poate modifica documentele tehnice pentru a corecta erori sau pentru a reflecta implementarea efectivă, fără să schimbe sensul regulilor aprobate.
Dacă o modificare schimbă o regulă permanentă, aceasta trebuie propusă Andreei înainte de aplicare.
Nu se creează documente oficiale duplicate pentru a evita modificarea documentului existent.
Documentele din `00-GOVERNANCE/` și `01-CORE-SYSTEM/` nu sunt documentație tehnică. Textul lor se modifică numai cu aprobarea Andreei.
8. Salvarea și verificarea în repository
Claude Code este responsabil pentru executarea operațiunilor tehnice de salvare și verificare a documentelor, conform regulilor de administrare a fișierelor.
Operațiunile de commit, push și sincronizare a branch-urilor fac parte din execuția tehnică atunci când sunt prevăzute de fluxul de lucru.
Nu este necesară o aprobare separată pentru fiecare operațiune tehnică deja autorizată de regulile proiectului.
Dacă o operațiune implică modificarea unei reguli sau a arhitecturii, se aplică procedura de aprobare a schimbărilor.
9. Responsabilități
Andreea

* stabilește regulile și arhitectura;
* aprobă schimbările permanente;
* aprobă conținutul final destinat publicării.

Claude Code

* execută planul;
* construiește sistemul;
* creează și gestionează fișierele;
* verifică implementarea;
* identifică problemele;
* solicită aprobarea exclusiv pentru deciziile care necesită autoritatea Andreei.

Agenții AI

* execută responsabilitățile proprii;
* respectă Core System și workflow-ul;
* livrează rezultatele etapelor;
* semnalează problemele care depășesc mandatul lor.

10. Regula finală
Aprobarea Andreei este necesară pentru schimbarea regulilor, nu pentru executarea planului existent.
Claude Code și agenții AI trebuie să construiască și să opereze sistemul în limitele mandatului stabilit, fără solicitări inutile de aprobare.
Regulile se aprobă. Implementarea se execută.
