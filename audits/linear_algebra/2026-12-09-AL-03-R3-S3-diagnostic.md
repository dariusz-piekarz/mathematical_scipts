# AL-03 — diagnostyka R3/S3 (09.12.2026)

Właściciel AL-DK01-R3S3-2026-12-09. Rewizja wejściowa fb924e132d1db6a77a662499b9967d5ab8c9cb57; źródło `chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex`, blob `640ffe69fe40434bd0fac40e3cd0bf5200ca20ac`. Pełny ręczny odczyt 1–1064, bez edycji źródła. E3 i DG-01 zgodne z tym blobem według rejestrów E/M odczytanych w inicjalizacji AL (raport AL-01). Bez powtarzania audytów poprawności dowodów; wykonawczy P2 niedostępny.

| ID | Wiersze | Jednostka | R3 | S3 | Zakres naprawy |
|---|---|---|---|---|---|
| AL03-01 | 129–140 | prz:lin3-nieliniowe | PASS | defekt | Ustalić V,W jako przestrzenie nad K, A:V→W przed regułą afiniczną; oddzielić rzeczywisty kontrprzykład z f(x)=x² jako lokalną zmianę ciała. |
| AL03-02 | 224–243 | prz:lin3-przesuniecia-wielomianow | PASS | defekt | Przed przepisami na bazie jawnie ustalić T,R:K[X]→K[X]. Dla rozwoju p ustalić d∈N₀ i współczynniki w K (także p=0); zapis ilorazu rozumieć jako dzielenie wielomianu przez X, nie dzielenie wartości przy X=0. |
| AL03-03 | 356–383 | prz:lin3-jadro-przesuniecia | PASS | defekt | W równości ker R=K wyjaśnić jawnie utożsamienie K z podprzestrzenią wielomianów stałych; równoważnie zapisać ker R=K[X]_{≤0}. Zachować pozostałe rachunki. |
| AL03-04 | 404–474 | thm:lin3-rzad-nullity, dowód 441–447 | PASS | defekt | W nowym teście niezależności jawnie ustalić dowolne b_d∈K dla d∈G oraz a_c∈K dla c∈F. W teście nie dziedziczyć arbitralnego F,G z poprzedniego, zakończonego rozumowania. |
| AL03-05 | 631–651 | prz:lin3-ewaluacja | PASS | defekt | Przed sprawdzeniem liniowości ustalić p,q∈K[X] i a,b∈K. Wybór wielomianu stałego c jest już poprawnie określony. |
| AL03-06 | 789–805 | prz:lin3-infty-nie-rownowazne | PASS | defekt | Zapisać (T∘R)(p)=p−p(0) dla p∈K[X] zamiast T∘R(p), które sugeruje złożenie funkcji z wektorem; zgodnie z konwencją składania. |
| AL03-07 | 810–826 | def:lin3-hom-end | PASS | defekt | Podać S,T∈Hom_K(V,W), a∈K i v∈V przed wzorami; określić typ dodawania i mnożenia przez skalar. Domknięcie jest wykazane w następnym twierdzeniu. |
| AL03-08 | 828–896 | thm:lin3-hom-przestrzen, dowód 860–889 | PASS | defekt | Ustalić k∈{1,…,n} w regule E_ji(v_k), zakres podwójnego sumowania i c_ji∈K w teście niezależności. Przypadki zerowe są już omówione. |
| AL03-09 | 1023–1048 | prz:lin3-projekcja-os | PASS | defekt | Ustalić lokalnie K=R, P,P':R²→R² i drugie dopełnienie jako rzeczywistą podprzestrzeń; przy teście jednoznaczności a,b∈R. Reguła wyboru składowej pozostaje bez zmian. |

Pokrycie: 1–31 wstęp; 32–141 definicja; 142–244 wartości na bazie; 245–384 jądro i obraz; 385–523 wymiary; 524–652 izomorfizm; 653–806 składanie i odwracalność; 807–941 przestrzenie odwzorowań; 942–1049 projekcje; 1050–1064 podsumowanie. Odczyt obejmuje sformułowania, kontekst, dowody w zakresie kompletności, przykłady, tekst ciągły i podpisy. W pozostałych jednostkach nie stwierdzono defektu R3/S3 w tym odczycie. Zgodne konwencje jawnie ustalone wcześniej nie wymagają mechanicznego powtarzania. 9 zgłoszeń wyłącznie S3, zero R3; otwarte do naprawy, klasyfikacja wstępna do lokalnej rewalidacji. Formalne DK-01 niezamknięte. Bez CI, manifestu i zmian rejestrów.
