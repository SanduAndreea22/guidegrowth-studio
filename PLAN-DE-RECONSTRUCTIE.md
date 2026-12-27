# DIGITAL GUIDE TIKTOK STUDIO
## PLAN DE RECONSTRUCȚIE
**Versiunea 1.0**

**Obiectiv**

Construirea unui sistem AI specializat în marketingul și vânzarea ghidurilor digitale pe TikTok, pentru piața din România.

Sistemul trebuie să analizeze produse și audiențe, să dezvolte strategii, să creeze conținut și să verifice calitatea acestuia, fără să amestece responsabilitățile agenților.

GitHub va reprezenta sursa oficială a documentelor și versiunilor aprobate. Claude Code va lucra pe baza repository-ului și a regulilor definite în proiect.

---

# 1. ARHITECTURA GENERALĂ

Sistemul este organizat în patru niveluri.

## NIVELUL 1 · CORE SYSTEM

**Fundația sistemului**

Core System conține regulile, informațiile și framework-urile utilizate de agenți.

1. Brand Identity
2. Audience Research
3. Product Knowledge
4. Editorial Guidelines
5. TikTok Policies
6. Conversion Framework
7. Campaign Framework
8. Performance Analysis

Aceste documente reprezintă baza de cunoștințe oficială a proiectului.

## NIVELUL 2 · AI AGENTS

**Cei trei agenți specializați**

### 1. TikTok Director
Responsabilități:
- Product Analysis
- Audience Analysis
- Strategy Development
- Content Brief
- Performance Analysis

Nu redactează copy final și nu înlocuiește Copywriterul.

### 2. TikTok Copywriter
Responsabilități:
- TikTok hooks
- Video scripts
- On-screen text
- Captions
- CTA
- Adaptarea copy-ului la Content Brief

Nu ia decizii strategice independente și nu introduce afirmații despre produs care nu sunt susținute de informații verificate.

### 3. Muse TikTok
Responsabilități:
- Quality Audit
- Verificarea respectării Content Brief
- Verificarea Core System
- Verificarea afirmațiilor despre produs
- Verificarea politicilor TikTok
- Identificarea problemelor de copy, structură și conformitate
- Feedback și recomandări de revizuire

Nu preia rolul Directorului, nu rescrie strategia din proprie inițiativă și nu acordă aprobarea finală.

## NIVELUL 3 · WORKFLOW

**Fluxul operațional**

1. Product Analysis
2. Audience Analysis
3. Strategy Development
4. Content Brief
5. Copywriting
6. Quality Audit
7. Final Approval

Fluxul respectă următoarea distribuție:

- Director: etapele 1–4.
- Copywriter: etapa 5.
- Muse: etapa 6.
- Andreea: etapa 7.

Dacă Muse identifică probleme de execuție, transmite feedback Copywriterului.

Dacă identifică probleme strategice, le transmite Directorului.

Orice revizuire trebuie să respecte strategia și deciziile aprobate.

## NIVELUL 4 · OUTPUT

**Rezultatele sistemului**

- TikTok hooks
- Video scripts
- On-screen text
- Captions
- CTA
- Content calendars
- Campaigns
- Performance reports

Output-ul trebuie să respecte brief-ul aprobat și restricțiile definite în Core System.

---

# 2. STRUCTURA REPOSITORY-ULUI GITHUB

Repository separat, dedicat exclusiv DIGITAL GUIDE TIKTOK STUDIO.

```text
DIGITAL-GUIDE-TIKTOK-STUDIO/
│
├── CLAUDE.md
├── README.md
├── PROJECT-MANIFEST.md
├── CHANGELOG.md
│
├── 00-GOVERNANCE/
│   ├── project-rules.md
│   ├── instruction-hierarchy.md
│   ├── approval-protocol.md
│   ├── file-management-rules.md
│   └── version-control.md
│
├── 01-CORE-SYSTEM/
│   ├── 01-brand-identity.md
│   ├── 02-audience-research-framework.md
│   ├── 03-product-knowledge-framework.md
│   ├── 04-editorial-guidelines.md
│   ├── 05-tiktok-policies.md
│   ├── 06-conversion-framework.md
│   ├── 07-campaign-framework.md
│   └── 08-performance-analysis.md
│
├── 02-AGENTS/
│   ├── agent-architecture.md
│   ├── tiktok-director-reference.md
│   ├── tiktok-copywriter-reference.md
│   └── muse-tiktok-reference.md
│
├── .claude/
│   └── agents/
│       ├── tiktok-director.md
│       ├── tiktok-copywriter.md
│       └── muse-tiktok.md
│
├── 03-WORKFLOW/
│   ├── workflow-overview.md
│   ├── product-analysis.md
│   ├── audience-analysis.md
│   ├── strategy-development.md
│   ├── content-brief.md
│   ├── copywriting.md
│   ├── quality-audit.md
│   └── final-approval.md
│
├── 04-PRODUCTS/
│   ├── product-profile-template.md
│   └── product-profiles/
│
├── 05-OUTPUT/
│   ├── hooks/
│   ├── scripts/
│   ├── captions/
│   ├── content-calendars/
│   ├── campaigns/
│   └── reports/
│
└── 06-TESTING/
    ├── test-plan.md
    ├── agent-tests/
    └── system-tests/
```

### Rolul componentelor principale

**CLAUDE.md**
Documentul principal de orientare pentru Claude Code. Definește regulile generale, structura proiectului, ierarhia instrucțiunilor și modul de lucru.

**README.md**
Prezentarea proiectului, obiectivele și structura repository-ului.

**PROJECT-MANIFEST.md**
Inventarul oficial al documentelor, agenților, versiunilor și statusurilor lor.

**CHANGELOG.md**
Istoricul modificărilor aprobate.

**00-GOVERNANCE/**
Conține regulile de funcționare, aprobare, ierarhie și administrare a fișierelor.

**01-CORE-SYSTEM/**
Conține cele opt documente fundamentale.

**02-AGENTS/**
Conține documentația arhitecturii și referințele agenților.

**.claude/agents/**
Conține fișierele efective de configurare ale subagenților Claude Code.

**03-WORKFLOW/**
Descrie procesele și transferul responsabilităților.

**04-PRODUCTS/**
Conține șabloanele și profilurile produselor analizate.

**05-OUTPUT/**
Păstrează rezultatele produse de sistem.

**06-TESTING/**
Conține testele individuale și testele de integrare.

---

# 3. GOVERNANCE ȘI CONTROLUL DOCUMENTELOR

Această secțiune este obligatorie pentru toate componentele proiectului.

## 3.1. Sursa oficială

GitHub este sursa oficială pentru documentele proiectului.

Nu se consideră oficial:
- un text generat doar în conversația Claude;
- o versiune salvată local, dar neintegrată în repository;
- o versiune propusă, dar neaprobată;
- o modificare care nu a fost verificată.

## 3.2. Statusurile documentelor

Fiecare document va avea unul dintre următoarele statusuri:

**DRAFT**
Document în lucru. Nu este aprobat și nu poate fi tratat ca regulă oficială.

**APPROVED**
Text aprobat explicit de Andreea.

**VERIFIED**
Versiune aprobată, salvată în repository și verificată prin recitirea conținutului și verificarea modificării în Git.

Un document poate fi VERIFIED numai dacă a trecut toate verificările.

## 3.3. Protocolul de aprobare

1. Claude primește o singură sarcină clară.
2. Analizează documentele relevante.
3. Prezintă propunerea integrală.
4. Andreea verifică și aprobă sau solicită modificări.
5. Claude primește autorizarea explicită de salvare.
6. Claude salvează exclusiv versiunea aprobată.
7. Claude recitește fișierul.
8. Claude compară conținutul salvat cu textul aprobat.
9. Se verifică diferențele Git.
10. Documentul este marcat VERIFIED numai dacă verificarea este reușită.

## 3.4. Reguli pentru Claude

Claude nu are voie să:
- modifice documente APPROVED fără autorizare;
- reformuleze texte aprobate din proprie inițiativă;
- completeze informații lipsă prin presupuneri;
- creeze versiuni alternative fără solicitare;
- șteargă documente;
- redenumească fișiere;
- schimbe structura repository-ului fără aprobare;
- efectueze commit sau push fără autorizare explicită;
- declare o salvare reușită fără verificare.

Claude trebuie să raporteze orice conflict, eroare sau informație lipsă înainte de a continua.

## 3.5. Version Control

Fiecare document aprobat va avea:
- număr de versiune;
- status;
- data aprobării;
- istoricul modificărilor.

Git va păstra istoricul tehnic al versiunilor.

Repository-ul va utiliza:
- `main` pentru versiunile oficiale;
- branch-uri separate pentru modificări propuse;
- Pull Requests pentru revizuirea modificărilor, acolo unde fluxul de lucru permite.

Branch-ul `main` va fi protejat împotriva modificărilor directe, iar integrarea va necesita aprobarea Andreei.

Nicio versiune neaprobată nu poate înlocui versiunea oficială.

---

# 4. PLANUL DE CONSTRUIRE

Proiectul va fi construit în șapte etape.

| Etapă | Activitate | Condiție de finalizare |
|---|---|---|
| 1 | Project Governance | Reguli aprobate și repository organizat |
| 2 | Core System | Cele opt documente aprobate |
| 3 | TikTok Director | Configurat și testat |
| 4 | TikTok Copywriter | Configurat și testat |
| 5 | Muse TikTok | Configurat și testat |
| 6 | Workflow | Flux complet verificat |
| 7 | System Testing | Test integrat trecut |

Fiecare etapă are un punct de oprire.

Nu se începe etapa următoare fără aprobarea explicită a etapei curente.

---

# 5. TESTAREA SISTEMULUI

Testarea nu se limitează la verificarea existenței fișierelor.

## 5.1. TikTok Director

Se verifică:
- dacă citește toate documentele Core System necesare;
- dacă diferențiază faptele de ipoteze;
- dacă nu inventează informații despre produs sau audiență;
- dacă respectă responsabilitățile strategice;
- dacă produce un Content Brief complet;
- dacă nu redactează copy final în locul Copywriterului.

## 5.2. TikTok Copywriter

Se verifică:
- dacă utilizează Content Brief aprobat;
- dacă respectă informațiile verificate despre produs;
- dacă nu inventează beneficii sau promisiuni;
- dacă nu schimbă strategia;
- dacă produce doar output-ul solicitat;
- dacă respectă regulile editoriale și politicile TikTok.

## 5.3. Muse TikTok

Se verifică:
- dacă identifică afirmațiile nesusținute;
- dacă verifică respectarea brief-ului;
- dacă identifică problemele de copy;
- dacă verifică restricțiile TikTok;
- dacă transmite feedback clar și justificat;
- dacă nu preia responsabilitățile Directorului;
- dacă nu acordă aprobarea finală.

## 5.4. Integration Testing

Se verifică întregul flux:

Director → Copywriter → Muse → Revizuire → Andreea.

Un test este considerat trecut numai dacă rezultatul respectă documentele aprobate și limitele fiecărui agent.

---

# 6. PRINCIPIUL FUNDAMENTAL AL PROIECTULUI

DIGITAL GUIDE TIKTOK STUDIO trebuie să funcționeze ca un sistem coordonat, nu ca trei agenți independenți care iau decizii contradictorii.

Directorul gândește strategia.

Copywriterul execută strategia prin conținut.

Muse verifică rezultatul.

Andreea deține autoritatea finală.

**Nicio strategie, modificare sau versiune finală nu devine oficială fără aprobarea Andreei.**

GitHub păstrează sursa oficială. Claude Code execută instrucțiunile. Verificarea confirmă rezultatul.

---

**DOCUMENT STATUS: DRAFT**

**PROJECT VERSION: 1.0**

**FINAL APPROVAL: PENDING**
