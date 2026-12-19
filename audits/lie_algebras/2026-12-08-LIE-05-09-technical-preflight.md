# LIE-05–09 — zbiorczy preflight odbioru technicznego (08.12.2026)

Odczyt c21faceafdcb65f0ea689f27d06dd174c6521ebf; aktualizacja przed żądaniem 2238335278394550cabe806eb71e0b94e8a97d50 (dwa dodatkowe raporty bez zmian wejść). Zachowano zakończone odbiory matematyczne, bez powtarzania dowodów, przykładów i historycznych regresji.

| Rozdział | Blob źródła | Dowody | Przykłady | Zależności zgodne |
|---|---|---:|---:|---:|
| 05 | 7316c39e9fb5d1f93f24a03157fad02509676d0c | 8 | 2 | 7/7 |
| 06 | ee6d0d9bab3a6159adfc713b98807fda5e1731a3 | 7 | 1 | 5/5 |
| 07 | a8dbca79570b44f821b61bdb22aeb4be0500eb20 | 8 | 1 | 6/6 |
| 08 | c99722dfcdc570c0ab5cd510a81f5022ef14cf40 | 5 | 3 | 7/7 |
| 09 | 689ff3ea47b3658773453b1d1638d2d2a0877419 | 5 | 2 | 4/4 |

Odczytano raporty naprawcze 05–09 i końcowe sceptyczne (05–07 skeptical-theory-review, 08–09 skeptical-closure-01) oraz lokalny plan. Bezpośrednio porównano bloby LIE-01–09 oraz LA-12/19/20 z zapisanymi zależnościami; 29/29 wystąpień zgodnych. Pokrycie 33 dowodów i 9 przykładów pozostaje ważne.

CI 48104621107 manifesty algebraiczne PASS, 48104621154 terminologia PASS. CI 48104621119 FAIL: AT-33 wiersz 906 embedding-context; CI 48104621171 FAIL: nieaktualny control_theory_manifest.json. Bez ingerencji w AT/TS. Historyczne wspólne CI 48093143952 PASS (job 147571959053, artefakt 16186872201, head 0d2e6ff0c2477dca55ad932c74bb430d154e5ced); od tego czasu zmieniły się rozdziały 07–09 i manifest. Nie przypisujemy starego PDF nowym wejściom, nie wykonano jego wizualnego odbioru.

Złożono jedno zbiorcze żądanie aa-tg-validation w commicie 79ad5f5b27047f0be2526c344c4ee3626a4a58cf. Porównanie z reviewed_sha wykazuje dokładnie jeden commit i jeden zmieniony znacznik .github/ci-requests/aa-tg-validation.json. Przy pierwszym odczycie lista przebiegów push pusta; nie deklarujemy wykonania CI. Workflow obejmuje regresje i stabilizowaną kompilację pięciu książek algebraicznych; brak izolowanego LIE. Odbiór PDF, formalne E3/DG-01 i uzgodnienie rejestrów pozostają otwarte. Nie zmieniano TeX, manifestów ani statusów. Pilotaż przyrostowy zachowany, bez deklaracji formalnego PASS P2.

Następnie: odbiór przebiegu, kontrola PDF LIE-05–09 i rejestrów, potem LIE-10.
