VERSION CONTROL
TikTok Guide Studio
Identificator: GOV-005
Fișier: `version-control.md`
Versiune: 1.0
Status: DRAFT
Data creării: 27.12.2026
Data aprobării: PENDING
Autoritate de aprobare: Andreea

1. SCOPUL DOCUMENTULUI

Acest document adună regulile de versionare stabilite în GOV-001, GOV-002, GOV-003 și în planul de reconstrucție. Nu introduce reguli noi. În caz de diferență, prevalează documentele VERIFIED.

2. REPOSITORY

* GitHub este sursa oficială a documentelor proiectului.
* Lucrul se desfășoară direct pe `main`, fără Pull Requests (GOV-001, 10).
* Sincronizarea branch-ului de lucru al sesiunii este prevăzută în GOV-003, pașii 6 și 7.

3. STATUSURI

* DRAFT: în redactare sau revizuire.
* APPROVED: conținut aprobat explicit de Andreea.
* VERIFIED: versiunea aprobată, salvată, publicată și verificată pe GitHub. Este singurul status oficial și se înregistrează exclusiv în `PROJECT-MANIFEST.md`, cu commit-ul verificat (GOV-003, 3.3).

4. VERSIUNI

* Fiecare document are număr de versiune, status, dată de aprobare și istoric.
* O modificare permanentă creează o versiune nouă și reia procesul din GOV-003, secțiunea 4.
* Versiunea VERIFIED anterioară rămâne oficială până la verificarea celei noi (GOV-003, 5.2).
* Versiunile anterioare nu se șterg pentru a ascunde modificările (GOV-003, 5.3).

5. EVIDENȚE

* `PROJECT-MANIFEST.md`: inventarul documentelor și statusul curent.
* `CHANGELOG.md`: versiunea publicată, natura modificării, data și documentul (GOV-003, 8).
* Istoricul Git: istoricul tehnic.

6. ASPECTE NEDEFINITE

Documentația existentă nu stabilește:

* când crește prima cifră a versiunii și când a doua;
* procedura de revenire la o versiune anterioară;
* dacă documentele nepublicate ca oficiale (DRAFT) se trec în `CHANGELOG.md`.

Acestea rămân NEDEFINITE până la decizia Andreei.
