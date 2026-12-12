# AA — globalny audyt spójności po uzupełnieniach, iteracja 1

Data: 2026-12-06. Zakres: aktywne AA-01–26 po formalnym odbiorze uzupełnień AA-05, AA-07, AA-16. Odczyt aktualnego AGENTS.md i standardów; plan roboczy e038cd9256dc3635428e500c0f05c6d3041327fd. Nie jest to ponowny pełny audyt E3/DG-01. Zachowano wcześniejszy raport 2026-12-06-AA-global-consistency-01.md bez nadpisywania; jego liczby dotyczą wcześniejszego snapshotu, ustalenia G1/G3 wymagają potwierdzenia na aktualnych rejestrach.

## Struktura

Pobrano wszystkie 26 aktywnych źródeł. Każdy z 26 blobów zgadza się z inwentaryzacją i aktualnym reviewed_blob obu rejestrów (E3 i verified). Kolejność 26 ścieżek w catalog/books.json, catalog/abstract_algebra_manifest.json i books/pl/abstract_algebra.tex jest identyczna.

Skan jawnych etykiet/ref po odfiltrowaniu komentarzy, podział 13+13 ze względu na ograniczenie liczby wywołań konektora:
- AA-01–13: 430 różnych etykiet, 175 wystąpień ref, 211 bloków proof, 116 bloków przyklad. Brak powtórzonych etykiet w tej partii.
- AA-14–26: 249 różnych etykiet, 147 wystąpień ref, 124 bloków proof, 80 bloków przyklad. Brak powtórzonych etykiet w tej partii.
- Łącznie 679 wystąpień etykiet, 322 zwykłych ref/eqref/pageref/autoref, 335 dowodów, 196 przykładów. Cel ref z pierwszej partii poza nią: aa:ch:module-tensor-product istnieje w AA-18. Dziewięć wystąpień ref z drugiej partii do pierwszej partii ma cele w wykazie AA-01–13. Cztery wystąpienia do dwóch etykiet DA-08 i jednej TR-02 istnieją w aktualnych źródłach: aa:ch:kovacic-finite-groups (dwa), aa:def:kov3-primitive, aa:tw:characters-basis. Preambuła AA importuje differential_algebra i representation_theory przez xr-hyper. Kompilacja 47653127571 PASS na niezmienionych źródłach AA; końcowa bramka LaTeX nie wykazała powielonych etykiet ani nierozwiązanych ref. Pełny resolver Atlasu i automatyczne porównanie przecięcia obu zbiorów etykiet pozostają do wykonania; skan nie jest dowodem braku ukrytych zależności.
- 29 wystąpień atlasref (8+21); osobna kontrola kodów rozdziałów, aliasów i celów otwarta. Cele nowych odsyłaczy sprawdzono podczas integracji.

## Odsyłacze wyprzedzające

Dziesięć wystąpień: AA-01 -> AA-02 (przykład A4 bez podgrupy rzędu 6); AA-04 -> późniejszy przykład Sylowa dla A4; trzy z AA-06 -> AA-08/18; AA-07 -> podsekcja SO(3); AA-17 -> lemat Smitha-Bezouta; dwa AA-18 -> baza tensorowa i przykład cykliczny; AA-23 -> późniejszy rysunek. Odczytano otoczenie wszystkich dziesięciu.
- AA-01, AA-04, AA-07, AA-17 i AA-23: zapowiedzi, objaśnienia lub wskazanie rysunku. Lemat Smitha nie korzysta z twierdzenia Smitha, więc nie ma w tym miejscu cyklu dowodowego. Zapowiedź AA-04 jest argumentem przykładowym opartym na późniejszym sprawdzeniu; przy porządkowaniu rozważyć odwrócenie kolejności przykładów.
- AA-06, aa:sec:tensor-group-plan: symbol A tensor_Z B i dwa obliczenia są podane przed formalną konstrukcją w AA-08; odsyłacz dopiero po wzorach. Naruszenie reguły kolejności wyjaśnień. Naprawa: zachować motywację w charakterze zapowiedzi, umieścić jawne odesłanie do definicji/własności uniwersalnej AA-08 przed pierwszym symbolem; rozważyć pozostawienie rachunków wyłącznie w AA-08, z zachowaniem etykiety sekcji.
- AA-18, uwaga „Oznaczenie tensoru prostego”: dowód nieprostoty e1 tensor f1+e2 tensor f2 rzeczywiście używa niezależności tensorów bazowych z końcowego Stwierdzenia aa:st:tensor-vspace-dimension. Wniosek o zerowym tensorze odsyła do późniejszego przykładu. Dowód bazy opiera się na własności uniwersalnej i funkcjonałach współrzędnych, nie na tej uwadze: zależność acykliczna, lecz porządek dydaktyczny niepoprawny. Naprawa: zachować definicję tensoru prostego na miejscu; przenieść argument nieprostoty po twierdzeniu o bazie i wniosek o zerowym tensorze po odpowiednim przykładzie (lub uzasadnić je wcześniejszymi wynikami). Nie dodawać nowego przykładu.

## Potwierdzona niespójność notacyjna

Plan uzupełnień przewiduje konwencję D_{2n} dla grupy rzędu 2n. AA-01 linie 432 i 785 używa D_4 dla grupy symetrii kwadratu rzędu 8; AA-05 aa:prz:d8-nilpotent używa D_8 i wyjaśnia rozbieżność z AA-01; AA-06 przyjmuje D_{2n}; AA-25 aa:tw:pgl2-classification używa D_n rzędu 2n; AA-26 aa:tw:binary-dicyclic i aa:lem:binary-cyclic-dihedral używa D_n w tym samym drugim znaczeniu. Rzeczywista niespójność, choć lokalne definicje są prawidłowe. Następna iteracja: ujednolicenie AA-01/05/25/26 do D_{2n}, zachowanie historycznych etykiet (w szczególności aa:prz:d4), kontrola powiązanych testów, manifestu, zależności, kompilacji i PDF. Nie zmieniano notacji w tej iteracji. Warianty dihedralna/diedralna/dwuścienna rozważyć przy jednolitym zapisie; nie wykonywać mechanicznej zamiany poza AA.

## Właściciele i zależności między skryptami

- AA-25 odwołuje się do DA-08 w motywacji i przy definicji prymitywności, nie wykorzystuje algorytmu Kovacica w dowodzie klasyfikacji skończonych podgrup PGL2. Cel rozdziału i definicji istnieje; potencjalna wzajemność na poziomie rozdziałów nie dowodzi cyklu. AA-26 wykorzystuje rzeczywiście bazę charakterów TR-02 i pełną redukowalność TR-01; cele istnieją. Pełny graf logiczny między skryptami pozostaje do sprawdzenia.
- AA-07 aa:tw:free-product-normal-form i DG-05 prop:free-product-normal-5: potwierdzono nakładanie się postaci normalnej i własności uniwersalnej; AA-07 obejmuje dowolną rodzinę grup, DG-05 przypadek binarny dla geometrii/topologii. Kanoniczny właściciel ogólnego dowodu: AA-07. Nie usuwano DG-05 (zależności DG-07 i innych użytkowników wymagają kontroli oraz uzgodnienia). Wariant binarny ocenić pod kątem samowystarczalności, a nie mechanicznie usuwać.
- AA-13 i ALG-01 mają pełne dowody twierdzenia Hilberta o bazie przy tym samym zakresie przemiennym; odmienny sposób argumentacji (zbiór współczynników wiodących vs łańcuch L_d). Właściciel ogólnej teorii algebraicznej AA-13, drugi dowód może być uzasadnioną alternatywą; nie usuwano go bez sprawdzenia zastosowań.
- AA-22 zawiera normalizację Noether dla dowolnego ciała i niezerowej algebry niekoniecznie będącej dziedziną; ALG-04 wersję dla ciała nieskończonego i dziedziny z inną konstrukcją. To nie identyczne twierdzenia; zachować ogólnego właściciela AA-22 i sprawdzić, czy szczególna wersja ALG-04 jest uzasadniona geometrią.
- AA-08 wprowadza definicję modułu przed pełną teorią pierścieni, z przypomnieniem aksjomatów pierścienia. AA-16 rozwija moduły lewe i prawe. Sprawdzić pozostałe powtórzenia aksjomatów i dowodów; nie usuwać wprowadzenia, potrzebnego w AA-08–15.
- Pełna kontrola pozostałych archiwów (po wcześniejszym przeglądzie 13 historycznych blobów), pozostałych powiązań ALG/KAT/TR oraz rozbieżności inwentaryzacji AT-03 nadal otwarta. Globalne CI 47653127666 zawiera trzy błędy poza AA w DT/AF-24; nie zmieniano tego zakresu.

## Werdykt

Pierwsza iteracja po uzupełnieniach: aktualność 26/26, zgodność kolejności PASS, wszystkie 322 jawne zwykłe odsyłacze mają odnalezione cele; wykryto problemy kolejności i notacji, globalny odbiór pozostaje otwarty. Nie zmieniano TeX, przykładów, testów ani formalnych rejestrów. Następnie naprawa notacji D_{2n} i uporządkowanie AA-06/18, odbiór zmienionego zakresu, dalszy audyt właścicieli i kwalifikowanych odsyłaczy oraz cykliczności. Nie ponawiać pełnego E3/DG-01 niezmienionych rozdziałów.
