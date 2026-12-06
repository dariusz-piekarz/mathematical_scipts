# ALG-20 — 2+1: pierwszy odczyt

Data: 06.12.2026. Raport jest uporządkowanym wyciągiem z dziewięciu rzeczywiście wykonanych partii zapisanych w planie lokalnym (commit `f8164eacaa03656e3d1559356a7943251cdda3d4`, blob planu `cf38c29614a1857c53f452849998b0ae82b75b87`), nie nowym odczytem i nie dodatkowym zaliczeniem. Źródło odczytów: `drafts/pl/algebraic_geometry/20-grupy-algebraiczne-reduktywnosc-dzialania-przestrzenie-jednorodne.tex`, blob `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Aktualny blob po korekcie wyłącznie językowej: `858838fd5b94ac132e5f94320e3febdce69ae0d0`, commit `b15d05d3947f81bf0fa7ccf0248f016a1a27d82f`. Porównanie całych źródeł wykazało zmianę tylko w wierszach 4200, 4202, 7868, 10147–10148: cztery wystąpienia niedopuszczonego przez DG-01 określenia zastąpiono dokładnością funktora iloczynu tensorowego i rozszerzeniem skalarów. Odwrócenie czterech zamian odzyskuje dokładnie stary tekst. Zachowano wszystkie etykiety, odsyłacze (z wielokrotnościami), przykłady i znaczenie dowodów. Zgodnie z AGENTS.md §5.1 nie zeruje to stabilizacji.

## Dowody pokrycia

**Pierwsza czysta stabilizacja, sekcje 1–4 (06.12.2026):** odczytano 1090 wierszy, 23 jednostek, w tym 11 dowodów i 6 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono aksjomaty schematów grupowych i algebr Hopfa, jądra niezredukowane, komoduły i wierne zanurzenia, składowe neutralne oraz torsory fppf; w szczególności przypadki n=1, V=0 i charakterystyki dodatniej. Zweryfikowano 5 różnych lokalnych celów odsyłaczy i 5 różnych odsyłaczy zewnętrznych do AA-03 (blob `d2b44890cfcb5c23363d6f587337de2d5622fe0a`), ALG-17 (blob `99497485480622f6a5ba2af3eb9146d916bb6eb6`) oraz ALG-19 (blob `1fd41293caa8024a513e6275efa6aa979bbc5403`). Nie wykryto koniecznych poprawek. Pierwszy odczyt czysty w tym zakresie: 4/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 5–8.

**Pierwsza czysta stabilizacja, sekcje 5–8 (06.12.2026):** odczytano 1345 wierszy, 33 jednostki, w tym 18 dowodów i 7 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono konstrukcję derywacji niezmienniczych i znak komutatora, różniczkę homomorfizmu i jądra niegładkie, klasyfikację schematów diagonalizowalnych i dokładność niezmienników (również dla komodułów nieskończenie wymiarowych), dowód Burnside'a i triangularyzację unipotentną bez dzielenia przez wymiar, tożsamości formalnych szeregów w charakterystyce zero, przypadek niespójnej grupy unipotentnej oraz wewnętrzność i naturalność rozkładu Jordana–Chevalleya w obu charakterystykach. Zweryfikowano 10 różnych lokalnych celów odsyłaczy i dwa zewnętrzne: LIE-02 (blob `15839b6ae12f38bbd0ea6b0423f058d08915d0a0`) oraz AA-17 (blob `b15987f20c458a3c1ac64ba62edd548f10af2563`). Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 8/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 9–12.

**Pierwsza czysta stabilizacja, sekcje 9–12 (06.12.2026):** odczytano 984 wiersze, 22 jednostki, w tym 11 dowodów i 6 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono domknięty szereg pochodny i jego spójność, twierdzenie Liego–Kolchina bez dzielenia przez wymiar, iloczyn normalnych podgrup i istnienie radykałów, reduktywność GL_n i półprostotę SL_n także gdy charakterystyka dzieli n, lokalną domkniętość orbit grup niespójnych, wymiar włókna generycznego z niegładkim stabilizatorem oraz twierdzenie o punkcie stałym w niekoniecznie zredukowanym podschemacie rzutowym. Zweryfikowano 12 różnych lokalnych celów odsyłaczy oraz bezpośrednio treść Stacks 054K, 00P0, 05F7 i zgodność ich hipotez. Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 12/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 13–16.

**Pierwsza czysta stabilizacja, sekcje 13–16 (06.12.2026):** odczytano 1033 wierszy, 19 jednostek, w tym 8 dowodów i 6 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono minimalną orbitę domkniętą, sprzężoność podgrup Borela bez założenia gładkości stabilizatora, konstrukcję funktora flag i lokalne trywializacje torsora, przypadki n=1 i d=0, kraty charakterów GL_n i SL_n oraz rozróżnienie charakteru i jego różniczki w dodatniej charakterystyce, realizację stabilizatora przez Chevalleya nad dowolną k-algebrą, płaskość i reprezentowalność ilorazów fppf i przykład ilorazu przez alpha_p. Zweryfikowano 18 różnych lokalnych celów odsyłaczy i 3 odsyłacze zewnętrzne do ALG-16 (blob `be2c6dc74a77c5958f813b2b8f46c142f45676f7`) oraz LIE-01 (blob `14300490b7d76c9588a2ad1ca0e9ad3cbb7c59ec`), a także twierdzenia 5.9–5.10 Görtza w notatkach Algebraic Geometry 3 (2023/24) i Stacks 0529 (Prop. 29.28.1) oraz 02YJ (Lem. 35.23.29). Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 16/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 17–20.

**Pierwsza czysta stabilizacja, sekcje 17–20 (06.12.2026):** odczytano 1229 wierszy, 19 jednostek, w tym 14 dowodów i 2 przykłady na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono ogólne twierdzenie Borela dla schematów właściwych, identyfikację włókna ilorazu jako snopa K/H, zstępowanie skończoności w topologii fpqc, przypadek niegładkiego stabilizatora Frobeniusa, eliminację macierzową i rozkład na komórki Bruhata, gładkość centralizatora torusa przez uzupełnione pierścienie lokalne, dominację morfizmu sprzężenia, podniesienie torusa przez punkt generyczny i zejście do k, rozkład grupy rozwiązalnej, sprzężoność torów i rachunek danych pierwiastkowych SL₂/PGL₂ w charakterystyce dwa. Zweryfikowano 20 różnych lokalnych celów odsyłaczy i 2 odsyłacze do ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`), bezpośrednio Stacks 02LA (lem. 35.23.25) i 0C0S (lem. 10.160.10). Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 20/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 21–24.

**Pierwsza czysta stabilizacja, sekcje 21–24 (06.12.2026):** odczytano 1270 wierszy, 24 jednostek, w tym 15 dowodów i 5 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono kryterium rangowe i degeneracje flag w typie A, reprezentowalność zamkniętego warunku incydencji w przykładzie X_231, centralizatory blokowe GL i SL, rachunek w SL₂ również w charakterystyce dwa, generowanie całej kraty charakterów przez wagi reprezentacji wiernej schematowo, znaki komutatorów i generowanie SL_n, reprezentowalność i gładkość podgrup kocharakterowych, spójność U_lambda oraz centralizatora torusa przez otwarty rozkład. Zweryfikowano 18 różnych lokalnych celów odsyłaczy i zgodność użycia wcześniej sprawdzonego Stacks 025G (tw. 41.14.1) z hipotezami etalnego monomorfizmu. Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 24/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 25–28.

**Pierwsza czysta stabilizacja, sekcje 25–28 (06.12.2026):** odczytano 1826 wierszy, 25 jednostek, w tym 22 dowodów i 1 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono zstępowanie istnienia torusów, charakterystykę rangi zero przez punkt generyczny, skończoność przecięcia centralnego torusa z grupą pochodną także w przypadku jąder niezredukowanych, nilpotentność centralizatora torusa maksymalnego, pokrycie grupy sprzężeniami podgrup Borela, gładkość miejsc punktów stałych i dokładność niezmienników, generowanie przez centralizatory podtorów, geometrię rangi jeden i konstrukcję morfizmu do PGL₂, normalność podgrupy unipotentnej kowymiaru jeden oraz porównanie wymiarów przestrzeni wagowych w dowodzie twierdzenia o przecięciu radykałów Borela. Sprawdzono kolejność głównych zależności dowodowych bez używania późniejszej reduktywności centralizatorów. Zweryfikowano 31 różnych lokalnych celów odsyłaczy i odsyłacz do kryterium waluacyjnego ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`). Odwołania do Humphreysa mają charakter kontekstowy; nie wykonywano w tej partii ponownej niezależnej kontroli tekstu książki. Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 28/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 29–32.

**Pierwsza czysta stabilizacja, sekcje 29–32 (06.12.2026):** odczytano 2478 wierszy, 23 jednostek, w tym 18 dowodów i 2 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono równość schematową radykałów centralizatora, centralność diagonalizowalnego jądra działania na flagach także w charakterystyce dwa, kontrakcje w PGL₂ nad dowolną bazą, konstrukcję centralnej izogenii i sklejenie podniesień SL₂, argument o jednostkach pierścieni współrzędnych, zstępowanie obrazów torusa i podgrup addytywnych, jedyność podgrup pierwiastkowych, całkowity wzór odbicia i jednoznaczność kopierwiastków, aksjomaty danych pierwiastkowych, bijekcję komór i podgrup Borela, samonormalizowanie B i generowanie grupy Weyla przez odbicia, konstrukcję bazy prostych pierwiastków, kontrakcję afinicznego gładkiego schematu oraz ogólny rozkład Bruhata z identyfikacją schematową komórek i ich przeciwobrazów. Zweryfikowano 34 różnych lokalnych celów odsyłaczy oraz kryterium waluacyjne ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`). Sprawdzono zastosowanie wcześniej zweryfikowanego Stacks 025G. Nie ponawiano niezależnej kontroli kontekstowego odwołania do Milne'a, rozdział 20. Nie wykryto koniecznych poprawek. Pierwsza stabilizacja: 32/36 sekcji; pełna stabilizacja nadal 0/2. Bez zmian źródła, formalnych E3/DG-01 i kompilacji. Następnie sekcje 33–36.

**Pierwsza czysta stabilizacja, sekcje 33–36 (06.12.2026):** odczytano 2236 wierszy, 33 jednostek, w tym 24 dowodów i 5 przykładów na blobie `809488604cc81ec1a3f931a07c0a8d5d9d116ebb`. Sprawdzono klasyfikację blokową GL_n i SL_n oraz przypadek n=1, klasyfikację ogólną przez podzbiory prostych pierwiastków, standardowy rozkład Leviego i sprzężoność czynników Leviego, rachunek Sp₄ także w charakterystyce dwa, minimalnych reprezentantów warstw i addytywność długości, schemat punktów stałych oraz komórki częściowych odmian flag, lokalną trywialność minimalnych projekcji, konstrukcję Bott–Samelsona i kryterium podwyrażeń, regularność odwrotności nad otwartą komórką oraz biracjonalność rezolucji pełnych i częściowych odmian Schuberta. Zweryfikowano 29 różnych lokalnych celów odsyłaczy oraz kryterium waluacyjne ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`). Nie ponawiano niezależnego odczytu wcześniej sprawdzonych wskazań Milne'a dotyczących Sp₄. Nie wykryto koniecznych poprawek. Źródło niezmienione.

## Indeks sprawdzonych przykładów

Indeks odtworzony z aktualnego źródła; pokrycie wynika z powyższych pełnych odczytów i ich kontroli szczegółowej, nie z samego zliczenia środowisk. 40 środowisk przyklad, wszystkie identyczne tekstowo z wersją odczytów. W tekście ciągłym osobno uwzględniono motywację działania macierzy na przestrzeniach afinicznej i rzutowej (§1, rozwiniętą w przykładach grup macierzowych i działania na prostej rzutowej), niegładki przeciwobraz Borela przez Frobeniusa (§18, ga:rem:alg-group-proper-quotient-nonsmooth), przecięcie torusa skalarnego z SL_n (§25, ga:lem:alg-group-central-torus-derived-finite). Ostatnie wystąpienie zwrotu „na przykład” w §28 jest wyborem znaku w dowodzie, nie dodatkowym przykładem. Brak źródeł rysunków/listingów w szkicu.

| Sekcja | Liczba | Etykiety |
|---|---:|---|
| 1 | 2 | `ga:ex:alg-group-gl-sl`, `ga:ex:alg-group-frobenius-kernel` |
| 2 | 1 | `ga:ex:alg-group-hopf-ga-gm` |
| 3 | 2 | `ga:ex:alg-group-linearization-ga`, `ga:ex:alg-group-linearization-frobenius` |
| 4 | 1 | `ga:ex:alg-group-component-semidir` |
| 5 | 2 | `ga:ex:alg-group-lie-nonsmooth`, `ga:ex:alg-group-lie-trace-char` |
| 6 | 2 | `ga:ex:alg-group-diagonalizable-mu`, `ga:ex:alg-group-torus-kernel` |
| 7 | 2 | `ga:ex:alg-group-heisenberg`, `ga:ex:alg-group-unipotent-disconnected` |
| 8 | 1 | `ga:ex:alg-group-jordan-triangular` |
| 9 | 2 | `ga:ex:alg-group-lie-kolchin-disconnected`, `ga:ex:alg-group-upper-triangular-weights` |
| 10 | 2 | `ga:ex:alg-group-radicals-torus-triangular`, `ga:ex:alg-group-reductive-gl-sl` |
| 11 | 1 | `ga:ex:alg-group-action-frobenius` |
| 12 | 1 | `ga:ex:alg-group-action-p1` |
| 13 | 1 | `ga:ex:alg-group-borel-torus-gl-sl` |
| 14 | 2 | `ga:ex:alg-group-parabolic-block`, `ga:ex:alg-group-grassmann-parabolic` |
| 15 | 2 | `ga:ex:alg-group-root-subgroups-gl`, `ga:ex:alg-group-sl-roots-weyl` |
| 16 | 1 | `ga:ex:alg-group-quotient-alpha-p` |
| 17 | 0 | — |
| 18 | 0 | — |
| 19 | 1 | `ga:ex:alg-group-bruhat-sl3-flags` |
| 20 | 1 | `ga:ex:alg-group-root-datum-sl2-pgl2` |
| 21 | 1 | `ga:ex:alg-group-schubert-closure-231` |
| 22 | 2 | `ga:ex:alg-group-torus-centralizer-gl`, `ga:ex:alg-group-rank-one-sl2` |
| 23 | 1 | `ga:ex:alg-group-weight-lattice-frobenius` |
| 24 | 1 | `ga:ex:alg-group-cocharacter-block-cell` |
| 25 | 1 | `ga:ex:alg-group-cartan-nonreductive` |
| 26 | 0 | — |
| 27 | 0 | — |
| 28 | 0 | — |
| 29 | 1 | `ga:ex:alg-group-centralizer-nonreductive` |
| 30 | 1 | `ga:ex:alg-group-rank-one-three-models` |
| 31 | 0 | — |
| 32 | 0 | — |
| 33 | 1 | `ga:ex:alg-group-parabolics-gl3` |
| 34 | 2 | `ga:ex:alg-group-parabolic-c2`, `ga:ex:alg-group-levi-conjugacy-gl2` |
| 35 | 1 | `ga:ex:alg-group-partial-flag-p2` |
| 36 | 1 | `ga:ex:alg-group-bott-samelson-a2` |

## Zależności

Osiem aktualnych blobów zależności porównano z dowodami odczytów; wszystkie zgodne.

- AA-03: `d2b44890cfcb5c23363d6f587337de2d5622fe0a`
- AA-17: `b15987f20c458a3c1ac64ba62edd548f10af2563`
- ALG-12: `af684ec0835a528e895e07805d4a25257a7bdb53`
- ALG-16: `be2c6dc74a77c5958f813b2b8f46c142f45676f7`
- ALG-17: `99497485480622f6a5ba2af3eb9146d916bb6eb6`
- ALG-19: `1fd41293caa8024a513e6275efa6aa979bbc5403`
- LIE-01: `14300490b7d76c9588a2ad1ca0e9ad3cbb7c59ec`
- LIE-02: `15839b6ae12f38bbd0ea6b0423f058d08915d0a0`

## Wynik i ograniczenia

Pokrycie 36/36 sekcji, 221 jednostek, 141 dowodów i 40 oznaczonych przykładów; zakres nieprzejrzany w odczycie: brak. Odpowiednia faza procedury 2+1 zaliczona na podstawie zapisanych odczytów. Odbiór techniczny, pełne CI, kontrola PDF, integracja i formalne statusy pozostają otwarte. Nie wykonano nowej kompilacji, nie ponawiano odczytów bez potrzeby ani nie deklaruje się niezależnej recenzji ludzkiej.
