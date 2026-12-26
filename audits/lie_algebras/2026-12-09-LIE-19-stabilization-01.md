# LIE-19 — pierwsza czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Odrębny odczyt 440 wierszy źródła `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex` (wliczając końcowy pusty wiersz), blob cd88310719b98fd2386f6784a38ce08e8b934d7b, zgodny z końcem audytu naprawczego. Nie wprowadzono zmian do TeX-u.

| Jednostka | R3 | S3 | Dowód poprawności i szczegółowości odczytanego zakresu |
|---|---|---|---|
| 1: kontekst i notacja, 7–15 | PASS | PASS | Dowolne ciało, dowolny wymiar, lewy moduł. Antysymetria z alternowania nie wymaga dzielenia przez 2. Hom i potęgi zewnętrzne zdefiniowane przed użyciem. |
| 1: lie:def:ce-cochains | PASS | PASS | Każdy całkowity stopień określony, Hom z potęgi zewnętrznej do M. |
| 1: utożsamienie map, 30–35 | PASS | PASS | Wieloliniowe naprzemienne mapy odpowiadają jednoznacznie Hom przez własność uniwersalną. Wymiar dowolny. |
| 1: stopień 0, 37 | PASS | PASS | Ewaluacja w 1 i liniowa odwrotność m↦(a↦am), jawna konwencja pustej listy. |
| 1: zmiana znaku, 39 | PASS | PASS | Rozwinięcie wartości na u+v usuwa składniki diagonalne. Nie użyto odwrotnej implikacji w char. 2. |
| 2: indeksowanie, 43 | PASS | PASS | Skrót zależy od ustalonego g,M; n całkowite; pominięcia w porządku pierwotnym. |
| 2: lie:thm:ce-differential | PASS | PASS | Dowód 1: w stopniu 0 jednoznaczność z Λ¹g=g; dla n≥1 wieloliniowość obu sum, przy równych sąsiadach składniki działania kasują się, w sumie nawiasowej trzy rozłączne przypadki. Dla par z jednym wspólnym indeksem kolejność nawiasu i pozostałej listy jest identyczna, znaki przeciwne. Przesunięcie powtórzonego argumentu do sąsiedniej pozycji uzasadnia alternowanie, nie tylko antysymetrię. Własność uniwersalna i liniowość w f kończą konstrukcję. |
| 2: lie:def:ce-differential | PASS | PASS | Ujemne stopnie mają jedyne odwzorowanie z przestrzeni zerowej. |
| 2: d¹ i d¹d⁰, 93–105 | PASS | PASS | Tożsamość działania z LIE-02; przejście od wartości na x∧y do całej potęgi. |
| 3: lie:thm:ce-square-zero | PASS | PASS | Dowód 2: wszystkie stopnie i typy A,B; indeksy wyrazów odróżniane nawet przy równych wartościach. Rozkład AA/BA, AB/BA, BB rozłączne i BB zagnieżdżone wyczerpuje rozwinięcie. Pozycje po pominięciu indeksów i wstawieniu nawiasu jawne; wcześniejszy test znaków zachowany. Składniki AA i działanie nawiasu znoszą się przez tożsamość modułu, mieszane przez nieparzystą różnicę wykładników, rozłączne BB przez zamianę dwóch argumentów f, zagnieżdżone BB przez Jacobiego. W char. 2 również suma dwóch przeciwnych wartości jest zerem. Rozpinające iloczyny zapewniają równość odwzorowań. |
| 3: lie:def:ce-complex | PASS | PASS | Rodziny C^bullet i d^bullet jawne, kompleks nad K. |
| 4: lie:def:ce-cohomology | PASS | PASS | Z i B podprzestrzenie, B zawarte w Z dzięki d²=0; iloraz poprawnie określony. |
| 4: klasy, 269 | PASS | PASS | Równość klas równoważna różnicy w obrazie poprzedniej różniczki; n<0 zerowe. |
| 4: lie:prop:ce-h0 | PASS | PASS | Dowód 3: ker d⁰=M^g przy ewaluacji, B⁰=0. |
| 4: lie:prop:ce-h1 | PASS | PASS | Dowód 4: warunek kocyklu i kobrzegu dokładnie jak w LIE-11; rozpinanie przez x∧y. |
| 4: Whitehead I | PASS | PASS | Zachowane wszystkie hipotezy oryginału, nie rozszerzono wyniku na dowolne ciało. |
| 4: lie:cor:ce-h1-trivial | PASS | PASS | Dowód 5: B¹=0, f znika na rozpiętości nawiasów; faktoryzacja niezależna od reprezentanta, odwrotność przez projekcję. |
| 4: lie:cor:ce-h1-adjoint | PASS | PASS | Dowód 6: centrum, warunek derywacji, obie inkluzje B¹=ad(g) z uwzględnieniem znaku −ad_m=ad_{−m}. Iloraz przestrzeni wektorowych. |
| 4: lie:prop:ce-h2 i dwa wzory | PASS | PASS | Dowód 7: rozwinięcie d² na x,y,z i d¹a, zerowanie na rozpinających iloczynach, każdy kobrzeg jest kocyklem. |
| 4: trywialne H², 364–369 | PASS | PASS | Po zaniku działania i zmianie znaku otrzymuje się cykliczną sumę, kobrzeg −a([x,y]) z jawnym kwantyfikatorem. |
| 5: lie:prop:ce-naturality | PASS | PASS | Dowód 8: wszystkie typy map, u przechodzi przez działanie i sumy, zgodność z różniczkami na rozpinających iloczynach. Zachowanie Z/B, różnicy reprezentantów, liniowość, składanie i identyczność; stopień 0 przez ewaluację i ujemne przez zerową dziedzinę. |
| 5: lie:cor:ce-vanishing | PASS | PASS | Dowód 9: baza potęg zewnętrznych dla skończonego wymiaru, g=0, M=0, zerowy nawias i działanie. Puste sumy w stopniu 0. |

## Zależności i kontrola techniczna źródła

Ponownie odczytano cztery bezpośrednie zależności i właściwe definicje/tezy: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, TOP-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1. 4/4 zgodne z audytem naprawczym. 17/17 unikalnych etykiet, 23/23 celów ref/eqref, 1/1 celu atlasref w odczytanych źródłach, środowiska poprawnie zagnieżdżone, 9 dowodów, 0 jawnych przykładów. Kontrola 23932 grup znaków z partii 02 zachowana jako wcześniejszy dowód; nie ponawiano rachunków. Nie wykonano P2, CI/PDF ani wykonawczego resolvera. Nie dodano przykładów i CE–Ext.

Wynik: pierwszy czysty odczyt teorii 22/22 grup, dowodów 9/9, R3 22/22, S3 22/22, brak koniecznych poprawek. Stabilizacja 1/2, sceptyczny odbiór i formalne DK-01/E3/DG-01 otwarte. Bez aktywacji i zmian rejestrów. Następnie drugi odrębny czysty odczyt aktualnego blobu, potem sceptyczny.
