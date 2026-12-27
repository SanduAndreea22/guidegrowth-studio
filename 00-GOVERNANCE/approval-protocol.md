APPROVAL PROTOCOL
TikTok Guide Studio
Identificator: GOV-003
Fișier: `approval-protocol.md`
Versiune: 1.0
Status: APPROVED
Autoritate de aprobare: Andreea
1. SCOPUL DOCUMENTULUI
Acest document stabilește procedura unică prin care documentele, deciziile, livrabilele și modificările din TikTok Guide Studio sunt revizuite, aprobate, salvate și verificate.
Protocolul urmărește:

* să păstreze autoritatea finală a Andreei;
* să prevină aprobările presupuse sau implicite;
* să separe aprobarea conținutului de verificarea tehnică;
* să asigure trasabilitatea modificărilor;
* să împiedice publicarea unor documente care nu corespund versiunii aprobate;
* să stabilească dovezile necesare pentru declararea unui document ca VERIFIED.

Acest protocol se aplică tuturor documentelor oficiale și tuturor modificărilor care afectează repository-ul proiectului.
2. PRINCIPII DE APROBARE
2.1. Autoritatea finală
Andreea este singura persoană care poate acorda aprobarea finală pentru documentele, deciziile și livrabilele proiectului.
Niciun agent AI, instrument sau proces automat nu poate aproba în numele ei.
2.2. Aprobare explicită
Aprobarea trebuie exprimată clar și trebuie să identifice documentul, versiunea sau livrabilul la care se referă.
Comentariile, sugestiile, solicitările de corectare sau lipsa unui răspuns nu reprezintă aprobare.
2.3. Separarea aprobării de verificare
Aprobarea confirmă acceptarea conținutului de către Andreea.
Verificarea confirmă că versiunea aprobată a fost salvată corect și publicată în repository conform regulilor proiectului.
Un document APPROVED, dar neverificat, nu este încă versiunea oficială. Devine versiunea oficială numai după atribuirea statusului VERIFIED conform acestui protocol.
2.4. O singură versiune oficială
Fiecare document oficial are:

* un identificator unic;
* un nume canonic de fișier;
* o singură locație canonică în repository;
* un istoric de versiuni;
* un singur status curent în `PROJECT-MANIFEST.md`.

Copiile de lucru și exporturile nu sunt documente oficiale.
2.5. Fără aprobare implicită
Un document nu devine APPROVED sau VERIFIED prin simpla transmitere către Claude Code, prin salvarea locală, prin commit sau prin push.
Fiecare etapă trebuie confirmată prin acțiunea corespunzătoare și prin dovezi.
3. STATUSURILE DOCUMENTELOR
3.1. DRAFT
Documentul este în curs de redactare sau revizuire.
Poate fi modificat liber în etapa de lucru și nu reprezintă o regulă oficială.
3.2. APPROVED
Andreea a aprobat explicit conținutul unei versiuni identificate.
Documentul APPROVED este protejat împotriva modificărilor neautorizate. Poate fi salvat și verificat conform pașilor de mai jos, dar nu înlocuiește versiunea VERIFIED anterioară.
Dacă nu există o versiune VERIFIED anterioară, documentul rămâne neoficial până la verificarea sa.
3.3. VERIFIED
Versiunea aprobată a fost salvată, publicată și verificată efectiv pe GitHub.
VERIFIED este singurul status care conferă documentului caracter oficial în repository.
Statusul VERIFIED trebuie înregistrat exclusiv în `PROJECT-MANIFEST.md`, împreună cu identificatorul commit-ului verificat.
3.4. UNKNOWN / NEVERIFICAT
Informațiile sau stările care nu au fost confirmate trebuie marcate `UNKNOWN` sau `NEVERIFICAT`, după context.
Nicio persoană sau agent nu poate transforma o stare necunoscută într-o confirmare prin presupunere.
4. FLUXUL OBLIGATORIU DE APROBARE ȘI PUBLICARE
Fiecare document oficial urmează acești șapte pași.
Pasul 1. Redactarea documentului
Responsabilul redactează documentul integral și îi atribuie:

* identificator;
* nume de fișier;
* număr de versiune;
* scop;
* conținut complet.

Documentul primește status DRAFT.
Pasul 2. Revizuirea documentului
Documentul este verificat înainte de prezentarea pentru aprobare.
Revizuirea trebuie să acopere:

* corectitudinea conținutului;
* coerența internă;
* compatibilitatea cu arhitectura aprobată;
* compatibilitatea cu documentele de guvernanță existente;
* identificarea contradicțiilor;
* identificarea informațiilor lipsă;
* corectitudinea referințelor la fișiere, identificatori și versiuni;
* respectarea legislației și a regulilor oficiale ale platformelor, unde este relevant.

Problemele identificate trebuie corectate înainte de prezentarea versiunii finale.
Pasul 3. Aprobarea explicită de către Andreea
Versiunea integrală este prezentată Andreei.
Andreea poate:

* aproba versiunea;
* solicita modificări;
* respinge versiunea.

Dacă solicită modificări, documentul rămâne DRAFT și se actualizează înainte de o nouă prezentare.
Aprobarea trebuie să identifice fără ambiguitate documentul și versiunea.
După aprobare, versiunea respectivă primește status APPROVED și nu mai poate fi modificată fără o nouă autorizare.
Pasul 4. Autorizarea salvării
După aprobare, Andreea autorizează explicit salvarea documentului nominalizat în repository.
Autorizarea trebuie să permită identificarea:

* documentului;
* versiunii aprobate;
* locației canonice, dacă aceasta nu este deja stabilită;
* operațiunilor de salvare, verificare, actualizare a evidențelor, commit și push descrise în acest protocol.

Autorizarea este limitată la documentul nominalizat și la operațiunile necesare publicării și verificării sale.
Nu autorizează modificări fără legătură cu documentul respectiv.
Pasul 5. Salvarea și verificarea locală
Claude Code execută operațiunile autorizate:

1. scrie versiunea aprobată în locația canonică;
2. recitește fișierul salvat;
3. verifică dacă textul corespunde integral versiunii aprobate;
4. verifică numele, identificatorul și numărul versiunii;
5. verifică dacă nu a creat un document oficial duplicat;
6. raportează orice diferență sau eroare.

Dacă verificarea locală eșuează, procesul se oprește. Documentul nu poate continua către statusul VERIFIED.
Pasul 6. Actualizarea evidențelor și prima publicare
După verificarea locală, Claude Code:

1. actualizează `PROJECT-MANIFEST.md` cu documentul, versiunea și statusul `APPROVED`;
2. actualizează `CHANGELOG.md` cu modificarea și versiunea publicată;
3. execută commit pe branch-ul `main`;
4. execută push pe `main`;
5. sincronizează branch-ul de lucru al sesiunii conform fluxului tehnic utilizat.

Lucrul se desfășoară direct pe `main`, fără Pull Requests.
Autorizarea acordată la Pasul 4 acoperă operațiunile necesare publicării documentului nominalizat, inclusiv sincronizarea branch-ului de lucru al sesiunii. Nu acoperă alte modificări ale repository-ului sau setărilor GitHub.
Pasul 7. Verificarea pe GitHub și marcarea VERIFIED
Claude Code verifică versiunea publicată pe GitHub.
Verificarea trebuie să confirme:

* existența fișierului în locația canonică;
* numele și identificatorul corecte;
* numărul versiunii;
* corespondența integrală cu versiunea aprobată;
* existența commit-ului care a publicat documentul.

Numai dacă toate verificările reușesc, Claude Code:

1. actualizează exclusiv `PROJECT-MANIFEST.md`, atribuind statusul `VERIFIED`;
2. înregistrează în manifest identificatorul commit-ului verificat care conține documentul;
3. execută un al doilea commit pe `main`;
4. execută push pe `main`;
5. sincronizează branch-ul de lucru al sesiunii.

Al doilea commit și push sunt incluse în aceeași autorizare acordată la Pasul 4.
Dacă verificarea pe GitHub eșuează, documentul rămâne APPROVED. Claude Code nu poate marca documentul VERIFIED și trebuie să raporteze exact blocajul.
După finalizarea cu succes, Claude Code raportează:

* fișierul și locația;
* identificatorul și versiunea;
* rezultatul verificării locale;
* commit-ul care conține documentul;
* commit-ul care actualizează manifestul;
* rezultatul push-urilor;
* sincronizarea branch-ului de lucru al sesiunii;
* statusul VERIFIED.

5. MODIFICAREA UNUI DOCUMENT EXISTENT
Orice modificare a unui document APPROVED sau VERIFIED trebuie autorizată explicit de Andreea.
5.1. Propunerea modificării
Propunerea trebuie să conțină:

1. motivul modificării;
2. documentul afectat și versiunea curentă;
3. textul exact propus pentru modificare;
4. impactul asupra altor documente, agenți sau workflow-uri;
5. riscurile și contradicțiile identificate.

Propunerea nu reprezintă autorizare pentru modificarea fișierului.
5.2. Crearea noii versiuni
După autorizare, se creează o versiune nouă a documentului.
Versiunea VERIFIED anterioară rămâne versiunea oficială până când noua versiune parcurge integral procesul de aprobare și verificare.
Noua versiune urmează cei șapte pași din secțiunea 4.
5.3. Păstrarea istoricului
Versiunile anterioare nu se șterg pentru a ascunde modificările.
Istoricul trebuie să permită identificarea versiunilor, a modificărilor și a commit-urilor asociate.
6. APROBAREA LIVRABILELOR PRODUSE DE AGENȚI
Livrabilele generate de agenți respectă responsabilitățile și limitele definite în arhitectură și în documentația fiecărui agent.
6.1. TikTok Director
TikTok Director poate livra analize, strategii și Content Brief-uri în limitele responsabilităților sale.
Nu poate acorda aprobarea finală pentru propriile rezultate.
6.2. TikTok Copywriter
TikTok Copywriter poate livra materiale de copywriting conform Content Brief și regulilor Core System.
Nu poate modifica unilateral strategia sau cerințele aprobate.
6.3. Muse TikTok
Muse TikTok efectuează Quality Audit și raportează problemele identificate.
Nu poate aproba final un material și nu poate modifica direct strategia sau copy-ul.
6.4. Aprobarea finală
Andreea acordă aprobarea finală pentru livrabilele care necesită aprobare umană înainte de utilizare sau publicare.
Un rezultat generat, verificat de un agent sau trecut prin Quality Audit nu este automat aprobat pentru publicare.
7. EXCEPȚII ȘI SITUAȚII DE BLOCAJ
7.1. Excepții pentru o sarcină
Andreea poate autoriza explicit o excepție limitată la o anumită sarcină.
Excepția trebuie să identifice regula vizată și domeniul în care se aplică.
O excepție temporară nu modifică documentul de referință și nu devine regulă permanentă.
7.2. Blocaje tehnice
Dacă o operațiune autorizată eșuează sau este blocată de GitHub, repository ori de o restricție tehnică, Claude Code trebuie:

* să oprească operațiunea afectată;
* să păstreze starea existentă fără a ocoli protecțiile;
* să descrie eroarea și pasul la care a apărut;
* să indice ce operațiuni au fost finalizate și care nu;
* să nu declare documentul VERIFIED.

Orice remediere care depășește autorizarea inițială necesită o autorizare nouă.
7.3. Contradicții între documente
Dacă procesul identifică o contradicție între documente, aceasta trebuie semnalată înainte de aprobarea versiunii afectate.
Se aplică ierarhia definită în `instruction-hierarchy.md`.
8. EVIDENȚE ȘI TRASABILITATE
Pentru fiecare document publicat trebuie să existe suficiente informații pentru a reconstitui procesul.
`PROJECT-MANIFEST.md` trebuie să conțină cel puțin:

* identificatorul documentului;
* numele fișierului;
* locația canonică;
* versiunea;
* statusul curent;
* data aprobării;
* identificatorul commit-ului verificat pentru statusul VERIFIED.

`CHANGELOG.md` trebuie să înregistreze:

* versiunea publicată;
* natura modificării;
* data publicării;
* referința la documentul afectat.

Dovezile trebuie să provină din repository și GitHub. O declarație textuală a unui agent, fără verificarea operațiunilor, nu este suficientă pentru atribuirea statusului VERIFIED.
9. RESPONSABILITĂȚI
Andreea

* aprobă sau respinge documentele și livrabilele;
* autorizează modificările și operațiunile care afectează repository-ul;
* decide excepțiile și rezolvă conflictele care necesită decizie umană.

ChatGPT

* redactează și revizuiește documentele;
* identifică probleme și contradicții;
* prezintă versiunile complete pentru aprobare;
* nu declară salvarea sau verificarea fără dovezi.

Claude Code

* execută operațiunile tehnice autorizate;
* verifică fișierele și publicarea;
* actualizează manifestul și changelog-ul;
* raportează dovezile și blocajele;
* nu aprobă conținutul în numele Andreei.

10. DOCUMENTE ASOCIATE
Acest protocol se aplică împreună cu:

* `project-rules.md` (GOV-001);
* `instruction-hierarchy.md` (GOV-002);
* `file-management-rules.md` (GOV-004);
* `version-control.md` (GOV-005);
* `PROJECT-MANIFEST.md`;
* `CHANGELOG.md`;
* `CLAUDE.md`.

În caz de conflict se aplică ierarhia stabilită în GOV-002 și regulile de guvernanță VERIFIED.
11. REGULA FINALĂ
Niciun document nu devine oficial doar prin redactare, aprobare, salvare locală, commit sau push.
Un document devine oficial numai după:

1. aprobarea explicită a Andreei;
2. autorizarea operațiunilor de salvare;
3. salvarea și verificarea locală;
4. publicarea pe `main`;
5. verificarea versiunii publicate pe GitHub;
6. marcarea `VERIFIED` în `PROJECT-MANIFEST.md`;
7. publicarea și verificarea commit-ului care înregistrează statusul VERIFIED.

VERIFIED este singurul status care conferă caracter oficial documentului în repository.
