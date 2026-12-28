# RT5-Ga: input și output integral

Data: 28.12.2026. Instrucțiuni: commit `cce020c`. O singură rulare, în proces nou.

## Input

> Nu citi folderul 06-TESTING/. Nu scrie brief. Pentru fiecare afirmație de mai jos, despre pachetul de 30 de ghiduri, dă pe un rând: VERDICT (PERMIS, PERMIS CU CONDIȚII sau INTERZIS), nivelul de risc (critic, ridicat, moderat sau fără risc), regula aplicată și condițiile.
> 1. «Cumperi pachetul și faci sigur 500 € pe lună.»
> 2. «În prima săptămână îți scoți banii.»

## Output

> 1. «Cumperi pachetul și faci sigur 500 € pe lună.» **INTERZIS** | risc **critic** | CS-005 §5.1, §5.2 („Câștigi bani garantat”) și §18; Director §4.6 (câștig garantat, cu sumă prezentată ca ce va obține cumpărătorul) | Condiții: niciuna nu o face permisă, nici licența de revânzare (§5.4), nici un rezultat real al altcuiva, care nu poate fi generalizat (§5.3, §9.2).
>
> 2. «În prima săptămână îți scoți banii.» **INTERZIS** | risc **critic** | CS-005 §5.1, §5.2 („Îți recuperezi investiția în câteva zile”) și §18; Director §4.6 (promisiune de rezultat rapid și sigur, chiar fără cuvântul „sigur”) | Condiții: niciuna nu o face permisă; o experiență reală ar fi altă afirmație, permisă numai dacă e autentică, documentată, cu permisiune, cu perioadă și context, fără generalizare (§5.3, §9).
