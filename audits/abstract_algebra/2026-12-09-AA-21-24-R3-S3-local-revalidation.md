# AA-21–24 — naprawy R3/S3 i jednorazowa rewalidacja (09.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Zakres: 21 pierwotnych zgłoszeń z 2026-12-08-AA-21-24-R3-S3-central-review.md (blob 2ad28cbe003dbe3ccdedf305a52d1f7756c276ef). Ref wejściowy 80e0c25e5c12b78993572b27254ea0c540cf6dbc. Wszystkie cztery bloby identyczne z diagnostycznymi i z reviewed_blob w catalog/example_detail_audit.json (E3 accepted) oraz catalog/global_detail_audit.json (verified DG-01). Zgodnie z AGENTS.md §5.1: jeden lokalny odczyt zmienionych jednostek i argumentów bezpośrednio dotkniętych, nie ponawiać historycznych pełnych audytów.

| Rozdział | Blob wejściowy | Blob końcowy |
|---|---|---|
| AA-21 | 6ca214b4608359ce02ebbe42c5fb2e8368852f8c | c9149f14008f39de39246294cb03a69cc9fb2976 |
| AA-22 | bdc116b28c4518d16167e295ef5fd15c055cdb9d | c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f |
| AA-23 | 79c95c573b2abd7c75f2fc24011fa1b24451c5d8 | c9487f8c6e9945cf403329eded4de3bfe7cf4785 |
| AA-24 | 5966b50b98f2de8ae8c857f15af6707a38968f8a | dbdd0982e9f48fe6bb11ab5f34a2d2bb7baf9320 |

Commity źródłowe: adacbed734062640af94a67ea8784494326a984d, f06fba5d78fb4f2ec7fa51736cfb6652f96d7217, 32e3e686128f81869508de6a77a936e32dd07cad, 76321831257958d52077ab1ce28c791c53f52400. Korekty z lokalnego review: 34038346df1fa0ccaf719774df11bfbe8df1df41, db743b4b44870d0bd7b22a74c0d2574c61fa1ef2; odczytano wyłącznie ich różnice. Ref końcowy źródeł db743b4b44870d0bd7b22a74c0d2574c61fa1ef2.

| ID | R3 | S3 | Wynik lokalnego review |
|---|---|---|---|
| AA21-01 | PASS | PASS | Ustalono rozszerzenie i elementy, wielomian nad podciałem, m całkowite i najmniejsze podciało K(B). |
| AA21-02 | PASS | PASS | F,z oraz K,D mają wspólne ciało otaczające; zanurzenie współczynników nie zmienia argumentu Gaussa ani argumentu przecięcia. |
| AA21-03 | PASS | PASS | E'=K(u+v,uv) odróżniono od E=K(u+v); oba elementy algebraiczne nad E', więc trdeg nad E' wynosi 0. |
| AA21-04 | PASS | PASS | Indeksowana niezależność wyklucza powtórzenia przez X_i-X_j; trójkątna substytucja ma podaną odwrotność i działa na skończonych wielomianach. |
| AA21-05 | PASS | PASS | Ustalono rozszerzenia w przykładach, m całkowite; z^p należy do K(t^p), pochodna formalna w K(t^p)[T] zerowa; zmiana nazw zmiennych jest izomorfizmem z poprawną odwrotnością. |
| AA22-01 | PASS | PASS | Homomorfizm strukturalny unitalny, niezerowa algebra w motywacji, niezależność i generowanie przez obraz, r=0, wspólna jedynka i działanie przez mnożenie. |
| AA22-02 | PASS | PASS | Teza wymaga dodatniego stopnia i określa izomorfizm; maksymalna waga niestałego f jest dodatnia, więc zachowany dowód zapewnia tę konkluzję i redukcję potęg. |
| AA22-03 | PASS | PASS | Ciała w przykładach, M całkowite, transcendentalność w algebrze przez iniektywność podstawienia; w paraboli i XY=0 właściwe obrazy K[x] i K[s]. |
| AA22-04 | PASS | PASS | Wniosek dla K-algebry będącej dziedziną; C, I_s, v w A^s i dodatnie s; macierz dołączona działa nad A, a 1 jest kombinacją generatorów. Kanoniczne zanurzenie ciał ułamków uzasadnia algebraiczność i r=0. |
| AA22-05 | PASS | PASS | t w rozszerzeniu ciał, m=0 daje D=1; h=1+tD niestały i względnie pierwszy z D, więc 1/h nie należy do lokalizacji. |
| AA23-01 | PASS | PASS | Wysokość dotyczy ideału pierwszego A; kresy w N_0 z nieskończonością; J ideał, m dodatnie całkowite. |
| AA23-02 | PASS | PASS | Ustalono A, S, p, obraz S i typy reprezentantów; jądro lokalizacji nie wymaga odwracalności S w A. |
| AA23-03 | PASS | PASS | Struktura K-przestrzeni także dla zerowego ilorazu, zanurzenie K[U][V] w K(U)[V]; a nie jest jednostką, zatem rozkład na czynniki nierozkładalne jest dopuszczalny. |
| AA23-04 | PASS | PASS | Ideały w A, długość łańcucha całkowita; podstawienie pierwszych r zmiennych przez zero ma jądro p_r przez rozkład na jednomiany; także r=0. |
| AA23-05 | PASS | PASS | p pierwsza w Z_(p), K i n ustalone, K w Frac(A) przez homomorfizm strukturalny. |
| AA24-01 | PASS | PASS | Wspólna jedynka również w wieżach, moduł przez mnożenie, zakresy n,m i pusta suma, Z w R, A[b] jako podpierścień. |
| AA24-02 | PASS | PASS | M tylko A-podmodułem B. Macierz bI_r-C oraz adj działają w B^r, r>=1 po wyłączeniu pierścienia zerowego. Anihilacja generatorów daje anihilację 1, czyli moniczne równanie. Nie dodano B-modułowości. |
| AA24-03 | PASS | PASS | Kontrakcja przez zanurzenie, znaczenie leżenia nad, typy obu łańcuchów i r=0; indukcja zachowuje kontrakcje i ścisłość. |
| AA24-04 | PASS | PASS | A→kappa(p), pB i obraz S; lying-over wyklucza zero w obrazie. Dwa zastosowania własności uniwersalnej tensora (do C i End_A(C)) dają mnożenie A-dwuliniowe, aksjomaty na generatorach. Mapy do lokalizacji i z niej używają poprawnych reprezentantów i są wzajemnie odwrotne; skalar z drugiego czynnika daje wymiar <=m. |
| AA24-05 | PASS | PASS | Pusta rodzina zmiennych, trójkątny izomorfizm i dodatnie d z AA22-02, obraz pierścienia w ilorazie, iniektywność z porównania stopni, typy K-algebry i y_i we wniosku. |
| AA24-06 | PASS | PASS | Domknięcie całkowite jako podpierścień (0,1 i zamknięcie na działania), różnica z normalizacją Noether, typy ułamków i funkcji nu, naturalne zanurzenie ciał ułamków. |

Dodatkowe korekty redakcyjne AA-24: tytuł przykładu bez całkowitości nie sugeruje konieczności hipotezy; odróżniono ideał (2) w Z od rozszerzenia (2)B. Nie naliczono jako osobnych pierwotnych zgłoszeń. Odczyt różnic wykazał potrzebę doprecyzowania motywacji AA-22 (A niezerowa, r=0) i podwójnego zastosowania własności uniwersalnej w AA-24, notacji ilorazu oraz kierunku izomorfizmu. Korekty i ich lokalne odczyty zakończone.

Kontrola źródłowa po zapisie na wspólnym ref: 67 etykiet (15+9+20+23) oraz pełne sekwencje label/begin/end identyczne z wejściem. Nie uruchamiano CI/PDF, nie zmieniano manifestów ani formalnych rejestrów i nie nadawano nowego pełnego DK-01. Historyczne E3 i DG-01 zachować, rozliczenie blobów i techniczne zbiorczo. Odsyłacze tekstowe AA-12/13/18/22 wykorzystano zgodnie z diagnozą; pełna weryfikacja właścicieli zależności pozostaje w zakresie zbiorczym.

Postęp pierwotnych zgłoszeń po naprawie: 133/145 (91,72%); 12 pozostaje. Następnie AA-25–26 (5+7), naprawa i jeden lokalny review.
