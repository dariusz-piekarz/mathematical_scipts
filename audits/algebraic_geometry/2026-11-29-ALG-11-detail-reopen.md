# ALG-11 — ponowny audyt szczegółowości, część I

Standard DG-01; źródło przed zmianą: blob `4c6e70f26f1d1522092946254dde52c532da6321`.

Zakres faktycznie przejrzany: ga:sec:scheme-open, ga:st:local-morphisms, ga:sec:scheme-gluing, ga:thm:scheme-gluing. Dodano stwierdzenie ga:st:affine-open-basis z pełnym dowodem odpowiedniości ideałów pierwszych po lokalizacji, homeomorfizmu i zgodności snopów na bazie otwartych. Rozpisano sklejanie morfizmów: definicja odwzorowania, ciągłość, homomorfizmy sekcji, ograniczenia, lokalność na źdźbłach i jedyność. W twierdzeniu o sklejaniu rozpisano wszystkie własności relacji równoważności, topologię ilorazową, otwartość zanurzeń, oba aksjomaty snopa, zgodność kocyklu na sekcjach, izomorfizm snopów, zgodność zanurzeń jako morfizmów (nie tylko na punktach), własność uniwersalną i przypadek pustej rodziny.

Kontrola statyczna etykiet, odsyłaczy wewnętrznych i środowisk: PASS. Kompilacja oraz PDF niepotwierdzone. Pozostałe pięć sekcji wymagają przeglądu, następnie niezależnego audytu i stabilizacji. Status OTWARTY.

## Część II

Źródło przed zmianą: blob `caaeb6d7d39be5a1faf01ca8f32d339a30342ad9`. Ponownie opracowano sekcje scheme-gluing-examples i generic-points. Rozpisano homomorfizmy i ich odwrotności w sklejaniu P1, sprawdzenie warunku kocyklu, pierścienie stopnia zero, pełny rachunek sekcji globalnych przez porównanie współczynników, argument nieafiniczności. W podwojonym początku rozpisano równość ułamków, oba ciała reszt i jądra ewaluacji, nieafiniczność. W twierdzeniu o punktach generycznych rozpisano obie implikacje pierwszości pierwiastnika, kryterium dwóch otwartych, gęstość, lokalne i globalne domknięcia, jednoznaczność. Dodano oznaczony wniosek ga:cor:irreducible-components z pełnym dowodem Zorna i odwróceniem inkluzji. W przykładzie Spec Z wyznaczono wszystkie ideały pierwsze, zbiory domknięte i oba typy ciał reszt przez jawne homomorfizmy. Kontrola statyczna PASS. CI i PDF tej wersji oraz pozostałe trzy sekcje otwarte.

## Część III

Źródło przed zmianą: blob `cdc3c2add9257b475e9533058926a971b0f5880c`. Ponowny audyt ga:sec:scheme-reduction. Rozpisano ga:lem:reduced-local, ga:thm:scheme-reduction i ga:thm:integral-scheme, w tym oba aksjomaty podsnopa nilpotentów, identyfikację jego źdźbeł, nilradykał lokalizacji, jawne jądro homomorfizmu do lokalizacji ilorazu, homeomorfizm, izomorfizm snopa ilorazowego na źdźbłach, lokalność faktoryzacji i jej jednoznaczność. W przykładzie trzech zachowań obliczono ideały pierwsze, nilpotenty, odwrotności, redukcję, składowe i całkowitość. W uwadze rozpisano sekcje na sumie rozłącznej i dowód quasi-zwartego przypadku, w tym pusty otwarty. Kontrola statyczna etykiet, odsyłaczy i środowisk PASS. CI poprzedniego tomu II 46290329132, ALG-12 46290329126, ALG-13 46290329182, terminologia 46290329097, AT-DG-AG 46290329113 SUCCESS; aplikacja 46290329110 CANCELLED. Najnowsza kompilacja, PDF oraz dwie pozostałe sekcje i audyt niezależny otwarte.
