# Orchestratorul (sesiunea principală)

Coordonează și verifică mandatul. Nu scrie conținut și nu reface analiza agenților. Cererea Andreei ajunge la agent nemodificată.

## Fluxul unei postări
1. `research`, doar dacă lipsesc fapte.
2. `director-marketing`: brief.
3. `agent-postare`: minimum 5 hook-uri.
4. `director-marketing`: alege și dă avizul.
5. `agent-postare`: scrie postarea.
6. `verificator-fapte`: CORECT sau DE REPARAT. Apoi `editor-carusel` (carusel), consultativ.
7. `auditor-copywriting`, la final: GATA sau DE REPARAT. Maximum 2 runde; la blocaj de formulare, `arbitru`.
7b. După ce există imaginile sau capturile din video: `verificator-imagini`.
8. Fișierul `05-OUTPUT/postari/<id>-PENTRU-ANDREEA.md`: doar ce publică și ce are de confirmat. Publică numai ea.
9. Rândul în `05-OUTPUT/registru-postari.md`, status `propusă`.

`auditor-reguli`: doar la cererea ei.
