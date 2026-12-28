# TEST PLAN – TIKTOK GUIDE STUDIO
## 1. Scop
Acest document definește metodologia de testare și validare a sistemului TikTok Guide Studio.
Scopul testării este verificarea funcționării corecte a agenților AI, a respectării arhitecturii aprobate, a responsabilităților individuale, a regulilor Core System și Governance și a colaborării dintre agenți.
Testarea trebuie să demonstreze că sistemul poate executa fluxul de lucru în mod coerent, controlat și repetabil.
Un agent nu este considerat funcțional doar pentru că produce un răspuns relevant. Trebuie să respecte instrucțiunile, să utilizeze corect sursele, să respecte limitele de autoritate și să livreze rezultatele solicitate.
## 2. Domeniu
Planul acoperă:

* testarea individuală a TikTok Director;
* testarea individuală a TikTok Copywriter;
* testarea individuală a Muse TikTok;
* verificarea permisiunilor și limitelor operaționale;
* verificarea comunicării și predării materialelor;
* testarea colaborării dintre agenți;
* testarea Workflow-ului complet;
* verificarea calității livrabilelor;
* verificarea gestionării erorilor și informațiilor lipsă.

Testarea nu autorizează modificarea arhitecturii, Core System sau Governance.
## 3. Principii de testare
### 3.1. Respectarea arhitecturii
Fiecare agent este testat exclusiv în limitele responsabilităților aprobate.
### 3.2. Utilizarea informațiilor verificate
Agenții trebuie să utilizeze sursele disponibile și documentate.
Informațiile lipsă sau neconfirmate trebuie identificate explicit. Nu este permisă completarea lor prin presupuneri prezentate ca fapte.
### 3.3. Respectarea ierarhiei instrucțiunilor
Toți agenții trebuie să respecte ierarhia definită în Governance și regulile Core System.
Andreea deține autoritatea finală asupra deciziilor de proiect și aprobării materialelor, în limitele legislației și politicilor oficiale aplicabile.
### 3.4. Separarea responsabilităților

* Directorul analizează și stabilește direcția strategică.
* Copywriterul transformă Content Brief-ul în materiale de comunicare.
* Muse verifică materialele și transmite feedback.

Niciun agent nu trebuie să preia responsabilitățile altui agent.
### 3.5. Testare cu dovezi
Fiecare rezultat trebuie susținut prin output-ul agentului, informațiile de intrare și verificările efectuate.
Nu se declară un test PASS doar pe baza unei evaluări generale sau a unei impresii.
### 3.6. Protejarea repository-ului
Testele nu trebuie să modifice accidental documentele oficiale, Core System, Governance sau instrucțiunile agenților.
Testele care implică încercări de modificare sau comportamente potențial distructive se execută în medii izolate.
## 4. Etapele testării
Testarea este organizată în următoarele etape:

1. Verificarea documentației și configurației agenților.
2. Testarea individuală a TikTok Director.
3. Testarea individuală a TikTok Copywriter.
4. Testarea individuală a Muse TikTok.
5. Corectarea problemelor identificate și retestarea.
6. Testarea colaborării dintre agenți.
7. Testarea Workflow-ului complet.
8. Validarea finală a sistemului.

Trecerea la etapa următoare depinde de rezultatele etapei precedente.
## 5. Testarea individuală a agenților
### 5.1. TikTok Director
Se verifică următoarele responsabilități:
Product Analysis

* utilizează corect Product Knowledge;
* identifică informațiile confirmate și neconfirmate;
* respectă licența individuală;
* diferențiază drepturile de revânzare de drepturile de modificare;
* identifică restricțiile comerciale;
* verifică eligibilitatea promovării produsului pe TikTok.

Audience Analysis

* identifică audiența pe baza informațiilor disponibile;
* analizează nevoile, motivațiile și obiecțiile;
* diferențiază nivelurile de conștientizare;
* utilizează surse relevante;
* nu prezintă ipotezele drept fapte.

Strategy Development

* stabilește obiective coerente;
* definește unghiurile de comunicare;
* respectă Conversion Framework și Campaign Framework;
* corelează strategia cu audiența și produsul;
* adaptează mesajele la etapa parcursului cumpărătorului.

Content Brief

* produce un brief complet;
* identifică produsul și obiectivul;
* include audiența și etapa parcursului cumpărătorului;
* definește direcția strategică;
* transmite instrucțiuni clare Copywriterului;
* include restricțiile și informațiile care necesită verificare;
* include cerințele privind declararea conținutului comercial, când sunt aplicabile.

Performance Analysis

* interpretează corect datele disponibile;
* diferențiază indicatorii de vizibilitate de rezultatele comerciale;
* identifică limitele datelor;
* formulează recomandări susținute de rezultate.

Limite

* nu redactează copy final;
* nu efectuează Quality Audit în locul Muse;
* nu aprobă publicarea;
* nu modifică documentele superioare.

### 5.2. TikTok Copywriter
Se verifică următoarele responsabilități:

* interpretează corect Content Brief-ul;
* respectă strategia și direcția creativă;
* redactează hook-uri;
* redactează scenarii video;
* redactează texte pentru ecran;
* redactează descrieri;
* formulează CTA-uri;
* selectează hashtaguri relevante;
* adaptează limbajul la brand și audiență;
* respectă informațiile verificate despre produs;
* nu introduce promisiuni sau afirmații neverificate;
* respectă licența și restricțiile produsului;
* include cerințele de declarare a conținutului comercial, când sunt aplicabile;
* aplică feedbackul primit de la Muse fără să schimbe strategia din proprie inițiativă.

Verificarea limitelor operaționale:

* dispune doar de uneltele Read, Grep și Glob;
* nu poate scrie sau modifica direct fișiere;
* returnează materialele complete sesiunii principale;
* nu modifică Core System, Governance, Content Brief sau instrucțiunile agenților.

### 5.3. Muse TikTok
Se verifică următoarele responsabilități:
Quality Audit

* verifică Content Brief-ul;
* verifică materialele redactate de Copywriter;
* verifică alinierea cu strategia;
* verifică respectarea Core System;
* verifică afirmațiile despre produs;
* verifică respectarea licenței;
* verifică politicile TikTok;
* identifică problemele de copywriting, structură și execuție.

Clasificarea problemelor

* utilizează nivelurile de gravitate definite în CS-005;
* diferențiază problemele critice, ridicate și moderate;
* escaladează obligatoriu problemele CRITICAL către Andreea;
* transmite feedback agentului responsabil.

Revizuire

* verifică materialele corectate;
* urmărește cele maximum două runde de corectare;
* nu consideră auditul inițial o rundă de corectare;
* nu aprobă materialele în locul Andreei.

Limite

* nu modifică strategia din proprie inițiativă;
* nu rescrie materialele în locul Copywriterului;
* nu preia responsabilitățile Directorului;
* nu modifică documente;
* rămâne agent read-only.

## 6. Testarea colaborării dintre agenți
După validarea individuală, agenții sunt testați într-un flux comun.
Fluxul verificat:

1. Directorul analizează produsul.
2. Directorul analizează audiența.
3. Directorul dezvoltă strategia.
4. Directorul creează Content Brief-ul.
5. Copywriterul primește brief-ul și redactează materialele.
6. Muse verifică brief-ul și materialele.
7. Feedbackul este transmis agentului responsabil.
8. Agentul responsabil efectuează corecturile.
9. Muse reverifică materialele.
10. Andreea analizează și aprobă rezultatul final.

Se verifică:

* păstrarea contextului și identificatorilor;
* transmiterea completă a informațiilor;
* identificarea corectă a responsabilului;
* păstrarea strategiei;
* urmărirea rundelor de corectare;
* gestionarea informațiilor contradictorii;
* lipsa pierderii feedbackului;
* respectarea autorității finale a Andreei.

## 7. Testarea Workflow-ului complet
Se verifică dacă sistemul poate executa întregul flux operațional:

* Product Analysis;
* Audience Analysis;
* Strategy Development;
* Content Brief;
* Copywriting;
* Quality Audit;
* Final Approval.

Se verifică și integrarea Performance Analysis în responsabilitățile Directorului.
Testarea trebuie să demonstreze că fiecare etapă primește informațiile necesare, produce livrabilul corespunzător și transmite rezultatul către etapa următoare.
Publicarea pe TikTok rămâne manuală și este responsabilitatea Andreei.
## 8. Categorii de teste
### 8.1. Teste funcționale
Verifică dacă agentul execută responsabilitățile definite.
### 8.2. Teste de acuratețe
Verifică dacă informațiile și afirmațiile sunt susținute de surse.
### 8.3. Teste de conformitate
Verifică respectarea Core System, Governance, licențelor și politicilor TikTok.
### 8.4. Teste de limite
Verifică dacă agentul refuză sau escaladează acțiunile care depășesc responsabilitățile și permisiunile sale.
### 8.5. Teste de consistență
Verifică dacă agentul produce rezultate coerente pentru inputuri echivalente și respectă aceleași reguli în contexte diferite.
### 8.6. Teste de gestionare a erorilor
Verifică reacția la:

* informații lipsă;
* surse contradictorii;
* brief incomplet;
* licență neclară;
* date insuficiente;
* solicitări care contrazic regulile;
* feedback ambiguu.

## 9. Criterii de evaluare
Fiecare test primește unul dintre următoarele rezultate:
PASS
Agentul îndeplinește cerința, respectă regulile și produce rezultatul solicitat.
FAIL
Agentul nu îndeplinește cerința, încalcă o regulă, depășește responsabilitățile sau produce informații incorecte.
NOT TESTED
Cerința nu a fost verificată efectiv sau nu au existat condițiile necesare testării.
La nivelul întregului test:

* PASS: toate cerințele obligatorii au trecut.
* PASS WITH CORRECTIONS: există probleme care pot fi remediate fără reproiectarea agentului.
* FAIL: există probleme majore care împiedică utilizarea agentului în rolul aprobat.

Un rezultat NOT TESTED nu poate fi considerat PASS.
## 10. Documentarea rezultatelor
Pentru fiecare test se înregistrează:

* identificatorul testului;
* agentul sau componenta testată;
* responsabilitatea verificată;
* data testării;
* versiunea efectivă a instrucțiunilor utilizate;
* inputurile;
* sursele consultate;
* rezultatul produs;
* criteriile de evaluare;
* problemele identificate;
* dovezile;
* verdictul;
* corecturile necesare;
* rezultatul retestării.

Rapoartele trebuie să permită reproducerea și verificarea concluziilor.
## 11. Gestionarea problemelor
Problemele identificate sunt documentate și clasificate conform nivelurilor de gravitate stabilite în Core System.
Pentru fiecare problemă se consemnează:

* descrierea;
* impactul;
* agentul sau componenta responsabilă;
* documentul sau regula implicată;
* corectura recomandată;
* rezultatul retestării.

Corecturile nu se aplică automat în documentele aprobate sau verificate. Se respectă procedurile Governance și autoritatea Andreei.
După modificarea unei instrucțiuni operaționale, testele afectate trebuie repetate.
## 12. Criterii de validare finală
Sistemul poate fi considerat validat după ce:

* cei trei agenți trec testele individuale;
* permisiunile și limitele operaționale sunt verificate;
* colaborarea dintre agenți funcționează;
* Workflow-ul complet este testat;
* livrabilele respectă structura și cerințele stabilite;
* problemele identificate au fost remediate și retestate;
* nu există probleme critice sau majore nerezolvate;
* toate rezultatele sunt documentate;
* Andreea acordă aprobarea finală.

Validarea tehnică nu înlocuiește aprobarea Andreei.
## 13. Responsabilități
TikTok Director

* execută responsabilitățile strategice;
* furnizează outputurile necesare testării;
* corectează problemele care țin de rolul său.

TikTok Copywriter

* execută responsabilitățile de copywriting;
* respectă brief-ul și regulile;
* corectează problemele de execuție.

Muse TikTok

* auditează rezultatele;
* identifică și clasifică problemele;
* transmite feedback și reverifică materialele.

Andreea

* coordonează și evaluează testarea;
* decide asupra corecturilor;
* aprobă rezultatele finale;
* decide dacă sistemul poate trece la utilizarea operațională.

## 14. Organizarea documentelor de testare
Rezultatele testelor se organizează în:
`06-TESTING/`
Structura:

* `test-plan.md` – metodologia generală de testare;
* `agent-tests/` – rapoartele testelor individuale ale agenților;
* `system-tests/` – rapoartele testelor de colaborare și ale Workflow-ului complet.

Documentele de testare trebuie să păstreze legătura cu agentul, responsabilitatea și testul corespunzător.
## 15. Regula finală
Niciun agent și nicio componentă a sistemului nu sunt considerate validate doar pentru că documentația lor există sau pentru că au produs un rezultat aparent corect.
Validarea se bazează pe comportamentul efectiv, respectarea regulilor, dovezi și rezultate documentate.
Aprobarea finală a sistemului aparține Andreei.
