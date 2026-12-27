FILE MANAGEMENT RULES
TikTok Guide Studio
Identificator: GOV-004
Fișier: `file-management-rules.md`
Versiune: 1.0
Status: DRAFT
Data creării: 27.12.2026
Data aprobării: PENDING
Autoritate de aprobare: Andreea

1. SCOPUL DOCUMENTULUI

Acest document adună regulile privind fișierele proiectului, stabilite în GOV-001, GOV-002, GOV-003 și în planul de reconstrucție. Nu introduce reguli noi. În caz de diferență, prevalează documentele VERIFIED.

2. LOCAȚII CANONICE

| Locație | Conținut |
|---|---|
| Rădăcină | `CLAUDE.md`, `README.md`, `PROJECT-MANIFEST.md`, `CHANGELOG.md`, `PLAN-DE-RECONSTRUCTIE.md` |
| `00-GOVERNANCE/` | reguli de guvernanță |
| `01-CORE-SYSTEM/` | cele opt documente Core System |
| `02-AGENTS/` | arhitectura și referințele agenților |
| `.claude/agents/` | configurările subagenților Claude Code |
| `03-WORKFLOW/` | procesele și transferul responsabilităților |
| `04-PRODUCTS/` | șablonul și profilurile de produs |
| `05-OUTPUT/` | rezultatele sistemului |
| `06-TESTING/` | planul de testare și testele |

3. REGULI PENTRU DOCUMENTE

* Fiecare document oficial are un identificator unic, un nume canonic, o singură locație canonică, un istoric de versiuni și un singur status curent în `PROJECT-MANIFEST.md` (GOV-003, 2.4).
* Copiile de lucru și exporturile nu sunt documente oficiale (GOV-003, 2.4).
* Nu se creează documente oficiale duplicate (GOV-003, pasul 5).

4. OPERAȚIUNI

* Citirea, căutarea și verificarea nu necesită aprobare individuală (GOV-001, 10.1).
* Crearea, modificarea, ștergerea, redenumirea, schimbarea structurii, commit, push și setările GitHub necesită autorizare explicită, limitată la ce a fost nominalizat (GOV-001, 10.2).
* Documentele APPROVED și VERIFIED nu se suprascriu, nu se reformulează, nu se șterg și nu se redenumesc fără autorizare (GOV-001, 9).
* Un blocaj tehnic se raportează; protecțiile nu se ocolesc (GOV-001, 10.3).

5. ASPECTE NEDEFINITE

Documentația existentă nu stabilește:

* convenția de denumire a fișierelor din `04-PRODUCTS/product-profiles/` și `05-OUTPUT/`;
* unde se salvează Content Brief-urile și rapoartele de audit;
* regimul fișierelor temporare și al exporturilor.

Acestea rămân NEDEFINITE până la decizia Andreei.
