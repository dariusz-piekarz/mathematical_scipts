# AZ I — centralna formalizacja, partia 11: uzgodnienie dowodów AZ1-09–15

13.12.2026. Przypięty head 059d7f5573ef1edd4fb4e95e901ec35128623116, baza PR 2a8a9ad6b7217631b3b170b13121428ba4c35fc2. Bez zmian TeX, bez nowych odczytów matematycznych i bez ponawiania CI/PDF. Odczytano AGENTS.md i istniejące raporty. Próba atomowego zapisu rejestrów zakończona błędem transportowym HTTP/2; ponowne odczytanie PR potwierdziło niezmieniony head. Ten raport dokumentuje rozpoznanie, nie formalne nadanie statusów.

## Istniejące dowody

| Rozdział | Historyczny odbiór teorii | Dowody | Przykłady |
|---|---|---:|---:|
| AZ1-09 | 22/22 grup 2+1; S3-context-types-04, 23 zastąpienia z lokalnym odbiorem | 14 | brak nowych |
| AZ1-10 | 15/15 grup 2+1, dodatkowe 5/5 grup ZTA (dwa dowody, odrębne 2+1), S3-context-types-04 | 9 | brak nowych |
| AZ1-11 | 23/23 grup 2+1; S3-context-types-05, 19 zastąpień z lokalnym odbiorem | 8 | 0 |
| AZ1-12 | 21/21 jednostek 2+1; lokalne raporty uwagi Loomana–Menchoffa, notacji i tytułu | 19 historycznych | 0 |
| AZ1-13 | 12/12 jednostek 2+1 | 10 | 4/4 po 1+1 według skeptical-01 |
| AZ1-14 | 9/9 jednostek 2+1 | 8 | 4/4 po 1+1 |
| AZ1-15 | 18/18 jednostek 2+1 | 12 | 6/6 po 1+1 |

Dla każdego z siedmiu rozdziałów odczytano raporty 2026-12-09-AZ1-NN-stabilization-01/02.md i skeptical-01.md. AZ1-14/15: odrębne examples-skeptical-01.md. AZ1-09/10/11/12: konieczne dokończenie uzgodnienia historycznych zależności i delt, w tym łańcucha odbioru nowej uwagi AZ1-12; bez pełnego ponownego audytu.

## Uzgodnione zależności AZ1-13–15

AZ1-13: 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85 → 94b44aa8876513d99ccc90cfa6c2c690ad460a47; jedynie podział akapitu (2026-12-10-AZ1-12-13-local-repair-01.md). Zależności z stabilization-01 i migawki 55b1619f959eecafa0714c32561791c25edd27c2:
- AZ1-05 6222a5802e34522ed653c221130382be4ec78243
- AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe
- AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70 → f56c1a4531d06da2d374a634544f40f5dc2fb273.

Pięć wewnętrznych zależności identycznych. Porównano historyczny i aktualny ma2:thm:cauchy-hadamard: jawne typy z i r, oznaczenie kuli i zbioru domkniętego, dziedzina sumy; warunki zbieżności bezwzględnej, normalnej, jednostajnej i rozbieżności zachowane. Jedyny kwalifikowany cel AZ1-13 w AM2-11 to ten wynik.

AZ1-14: blob 83e42709cd35b5bf7ae58f3d12383da12ad61dbe, identyczny z odbiorami. Siedem rzeczywistych zależności: porównano migawkę 4468db85ca59a30de8e197b2770a5871982c7046 z bieżącym head:
- AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2
- AZ1-06 eab47f367439aabfbadbf3b7351e2b7886b2ed31
- AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe
- AZ1-13 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85 → 94b44aa8876513d99ccc90cfa6c2c690ad460a47.

AZ1-15: blob 3069de24d94968db4b7f016c192c1badbea7f516 identyczny z odbiorami. Siedem zależności z stabilization-01 i bieżącego źródła:
- AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-13 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85 → 94b44aa8876513d99ccc90cfa6c2c690ad460a47
- AZ1-14 83e42709cd35b5bf7ae58f3d12383da12ad61dbe.

AZ1-14/15: 6/7 identycznych zależności w każdym przypadku, zmiana AZ1-13 wyłącznie białe znaki w akapicie wprowadzającym. Brak potrzeby ponawiania audytu.

## Wznowienie

Zachować CI 49098318086, terminologia/resolver 49098318087, PDF 364 strony, artefakt 16645256999 na zgodnych wejściach udokumentowanych w partii 10. Aktualne formalne liczniki nadal DG-01 20/28, E3/DK-01 21/28, R/CI/PDF 28/28. Nie awansowano statusów. Następny krok: atomowy zapis dwóch rejestrów M/E dla AZ1-13–15 na podstawie powyższych dowodów, następnie AZ1-09–12; AZ1-03 nadal brakujący ślad odbioru 11 dowodów. Po tym archiwa/importery, manifest, końcowe bramki i merge PR #30. Nie zmieniano ITER6.
