# LIE-19 — pełny audyt naprawczy (09.12.2026)

Właściciel: LIE-owner. Źródło wejściowe 37d3312e80e98edcd511bfa116fe23e2fca301ef; poprawki e6eead0561d31daf74992a6a2538e38a65d85f2a i 2c942cbb58c258b718388a23b8e10bd323064d87. Aktualny blob cd88310719b98fd2386f6784a38ce08e8b934d7b. Odczyt wszystkich 5 sekcji, 9 dowodów oraz istotnych sformułowań poza środowiskami. 33 kontrolowane zamiany w pierwszym commicie (w tym dwa komentarze), 3 redakcyjne w drugim. Bez zmian zakresu, tez, formuł różniczki, przykładów i etykiet. Poniższe wyniki dotyczą audytu naprawczego: wskazane defekty poprawiono, nie jest to pierwszy niezależny czysty odczyt.

| Jednostka (zakres po poprawkach) | R3 | S3 | Kontrola argumentacji |
|---|---|---|---|
| 1, kontekst i notacja, 7–15 | PASS | poprawiono | dowolne K i wymiar; jawne utożsamienie modułu i reprezentacji, dwuliniowość, antysymetria przed użyciem |
| 1, lie:def:ce-cochains | PASS | PASS | Hom przestrzeni zewnętrznej, ujemne stopnie zerowe |
| 1, utożsamienie z naprzemiennymi mapami, 30–35 | PASS | PASS | własność uniwersalna AL-11 dla dowolnej charakterystyki i wymiaru |
| 1, stopień 0, 37 | PASS | poprawiono | typ ewaluacji, odwrotność m↦(a↦am) |
| 1, zmiana znaku, 39 | PASS | poprawiono | rozwinięcie u+v; nie zakłada się odwrotnej implikacji w char. 2 |
| 2, konwencja indeksów, 43 | PASS | poprawiono | n i i jawnie, skrót C^n obowiązuje dla ustalonego g,M |
| 2, lie:thm:ce-differential, 45–86 | poprawiono | poprawiono | dowód 1: jednoznaczność n=0, obie sumy wieloliniowe; równe sąsiednie argumenty: wyrazy bez indeksów, z oboma i dokładnie jednym; zamiany sąsiednie i własność uniwersalna, liniowość w f. Brak dzielenia przez 2. |
| 2, lie:def:ce-differential | PASS | PASS | odwzorowania wszystkich stopni, skrót df |
| 2, d¹ i d¹d⁰, 93–105 | poprawiono | poprawiono | tożsamość działania, dopełniono argument rozpinania przez x∧y i kwantyfikację |
| 3, lie:thm:ce-square-zero, 109–245 | PASS | poprawiono | dowód 2: n<0, n=0, n≥1; A,B dobrze określone z poprzedniego dowodu; jawne typy p,r, lista i wskaźnik, indeksowane wyrazy rozróżniane nawet przy równych wartościach. AA/BA: i+j−1 przeciw i+j; AB/BA: różnica −1+2(…); BB rozłączne: parzystość zgodna i zmiana znaku f; BB zagnieżdżone: pozycje k−1,j,i+1, Jacobi. Wyczerpanie wszystkich czterech składników, rozpinające iloczyny. |
| 3, lie:def:ce-complex | PASS | poprawiono | jawne rodziny stopniowane, warunek kompleksu z udowodnionej równości |
| 4, lie:def:ce-cohomology | PASS | PASS | B⊆Z, iloraz, typ klasy |
| 4, równoważność klas, 269 | PASS | poprawiono | n całkowite, różnica reprezentantów w obrazie, stopnie ujemne |
| 4, lie:prop:ce-h0 | PASS | PASS | dowód 3: jądro d⁰ i obraz d⁻¹, ewaluacja |
| 4, lie:prop:ce-h1 | PASS | poprawiono | dowód 4: zakres f,x,y, identyczne warunki Z¹ i B¹ jak w LIE-11 |
| 4, Whitehead I | PASS | PASS | wszystkie hipotezy oryginału, nie powtórzono dowodu |
| 4, lie:cor:ce-h1-trivial | poprawiono | poprawiono | dowód 5: rozpiętość nawiasów przed ilorazem, B¹=0, faktoryzacja, jawne dobre określenie i liniowość, odwrotność |
| 4, lie:cor:ce-h1-adjoint | PASS | poprawiono | dowód 6: centrum, warunek derywacji, definicje przed użyciem, podprzestrzeń ad, znak −ad_m=ad_{−m}, obie inkluzje |
| 4, lie:prop:ce-h2 i dwa wzory | poprawiono | PASS | dowód 7: znaki +−+ i −+−, rozpinające x∧y∧z, obraz d¹ i d²d¹=0 |
| 4, trywialne H², 364–369 | PASS | poprawiono | jawne omega i a, cykliczna suma równoważna ogólnemu warunkowi |
| 5, lie:prop:ce-naturality | poprawiono | poprawiono | dowód 8: rodzina map, typ reprezentanta, przemienność na rozpinających iloczynach, zachowanie Z/B, różnica reprezentantów i liniowość na ilorazie, składanie i identyczność w każdym stopniu |
| 5, lie:cor:ce-vanishing | PASS | poprawiono | dowód 9: baza potęg zewnętrznych w skończonym wymiarze, pusta baza dla g=0, M=0, jawne zerowe działanie/nawias, sumy puste w n=0 |

Kontrola znaków z partii 02 (23932 grup w n=1..12) zachowuje ważność: nie zmieniono formuł ani wykładników. Nie powtarzano testu numerycznego/kombinatorycznego ani dowodów zależności. Odczyt aktualnych zależności: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, TOP-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1 — 4/4 zgodne. 17/17 zachowanych unikalnych etykiet, 23/23 celów ref/eqref i 1/1 atlasref istnieją w sprawdzonych źródłach; środowiska zbilansowane, 9 dowodów. Po ostatniej redakcji zachowano odsyłacze oraz strukturę. Nie uruchomiono P2, CI/PDF ani resolvera. Nie dodano przykładów i CE–Ext.

Stan: audyt naprawczy zakończony, 22 grupy teorii i sformułowań ocenione z oddzielnym R3/S3; poprawki wymagają czystych odczytów, formalne DK-01, E3/DG-01 otwarte. Pierwsza stabilizacja 0/2. Kolejny krok: pierwszy czysty odczyt całego aktualnego szkicu, następnie druga stabilizacja i sceptyczny odbiór. Bez aktywacji i zmian rejestrów.
