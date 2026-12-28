# Arhitectura agenților

Aprobată de Andreea la 28.12.2026. Sursa: `PROMPT-AI-SYSTEM-MANAGER.md`.

| Cine | Fișier | Răspunde de |
|---|---|---|
| AI System Manager | sesiunea principală | coordonare, registrul, integritatea regulilor (verificare la cerere), prezentarea pentru aprobare |
| Research | `.claude/agents/research.md` | public, probleme, obiecții, reguli de platformă, cu surse |
| Strategie și analiză | `.claude/agents/strategie.md` | plan săptămânal, unghiuri; analiza performanței când există date |
| Content | `.claude/agents/content.md` | toate textele |
| Control calitate | `.claude/agents/control-calitate.md` | verificarea fiecărei postări |

Managerul nu scrie postări. Nimeni în afară de Andreea nu aprobă și nu publică. Schimbarea agenților, a fluxului sau a regulilor cere aprobarea ei.

Fiecare agent are o fișă scurtă în `.claude/agents/` și metoda în `.claude/skills/<nume>/SKILL.md`. Agenții vechi sunt în `.claude/agents-retrase/`.
