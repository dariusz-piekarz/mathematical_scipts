# AL-01 — diagnostyka R3/S3 (09.12.2026)

Właściciel: AL-DK01-R3S3-2026-12-09. Rewizja wejściowa: ba0e84fe5dd8ae8f6c71a447d9976ba51618403f. Źródło: chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex, blob 8a6f013ac7452532378293eb6fc01029806e424b. Odczyt semantyczny ręczny pełnych wierszy 1–1786 na przypiętej migawce; bez modyfikacji TeX. AGENTS.md §4.1a i §5.1 oraz dokument kampanii DK-01. Dostęp przez API GitHub, bez wykonawczego CLI Git/Node/Python; nie deklarujemy wykonania pilotażowych narzędzi P2.

## Dowody wcześniejszych odbiorów

E3 i DG-01 w rejestrach E/M: 28/28 rozdziałów, wszystkie reviewed_blob zgodne z aktualnym źródłem. Dla AL-01 odpowiednio raporty `2026-12-06-AL-01-04-reconciliation-and-repair.md` oraz `2026-12-06-AL-01-04-technical-acceptance.md`. Rejestr kanoniczny dla AL używa powiązań M/E (linked), nie stanowi odrębnego potwierdzenia aktualnego CI/PDF. Nie odtwarzano dawnych audytów. Brak uprzednich raportów nazwanych R3/S3 lub DK-01 w bezpośrednim katalogu audytów AL; nie dowodzi to braku wszelkich wcześniejszych częściowych kontroli kompletności.

## Rejestr zgłoszeń

| ID | Wiersze | Jednostka | R3 | S3 | Uzasadnienie i zakres naprawy |
|---|---|---|---|---|---|
| AL01-01 | 37–49 | tekst motywacyjny | PASS | defekt | Jawnie ustalić n jako liczbę naturalną, S jako dowolny zbiór, a∈K i s∈S przed wzorami dla funkcji. Nie zmienia działań. |
| AL01-02 | 321–339 | prz:lin-rownania-jednorodne | PASS | defekt | W pierwszym opisie W brak jawnego typu krotki w warunku zbiorowym (kontekst R³ jest wskazany, ale zbiór warto zapisać z przynależnością); ustalić q∈R³ przed równoważnością. |
| AL01-03 | 578–605 | thm:lin-span-minimalny, dowód 590–596 | PASS | defekt | Przed kombinacją cx+dy ustalić x,y∈span(S), c,d∈K; odwołać się do reprezentacji z definicji, a nie do niejawnej dziedziny współczynników. |
| AL01-04 | 655–666 | def:lin-niezaleznosc | PASS | defekt | Związać m jako dowolną liczbę naturalną dodatnią i wskazać I jako zbiór indeksów, v_i∈V. Pusta rodzina już omówiona. |
| AL01-05 | 718–766 | prop:lin-skonczony-charakter, dowód 758–764 | PASS | defekt | Jawnie zapisać, że co najmniej jeden a_l∈K w świadectwie zależności jest niezerowy. Sama równość zero nie odróżnia zależności od niezależności; poprzednie słowa o świadectwie zależności dają poprawną intencję. |
| AL01-06 | 799–814 | rem:lin-zbior-rodzina | defekt | defekt | Rozpocząć od niezależnego S⊆V i v∈V; odrębnie ustalić niezależną rodzinę (v_i) oraz S jako zbiór jej wartości. Kryterium dla dołączania do rodziny jest fałszywe bez założenia jej początkowej niezależności (np. rodzina (0) i v≠0); poprzedni wniosek dotyczył zbioru i v∉S, więc zmiana kontekstu wymaga jawnego zapisu. |
| AL01-07 | 925–938 | thm:lin-steinitz | PASS | defekt | Wskazać, że obie rodziny są rodzinami wektorów w V nad K oraz m,r∈N₀. Ustalenie zerowej długości zachowuje dowód. |
| AL01-08 | 1172–1199 | prz:lin-bazy-macierzy | PASS | defekt | Ustalić całkowite m,n≥1 oraz E_ij∈Mat_{m×n}(K) dla i∈{1,…,m}, j∈{1,…,n} przed definicją. |
| AL01-09 | 1230–1246 | thm:lin-wspolrzedne, dowód | PASS | defekt | Ustalić v,w∈V i λ∈K oraz zakres sum przy sprawdzaniu liniowości; współczynniki pochodzą z jednoznacznego zapisu bazowego. |
| AL01-10 | 1301–1309 | tekst o bazach Hamela | PASS | defekt | Rozróżnić ogólną bazę algebraiczną (także skończoną) od szczególnego przypadku nieskończonego; przy zapisie ustalić v∈V i a_i∈K. Nie definiować tu od nowa bazy Schauderowskiej. |
| AL01-11 | 1519–1619 | thm:lin-wspolrzedne-hamela, dowód 1560–1566 | PASS | defekt | Przed regułą Φ_B jawnie podać dziedzinę K^(I) i przeciwdziedzinę V; ustalić a_i=a(i) w utożsamieniu funkcji z rodziną. |
| AL01-12 | 1700–1753 | prz:lin-rekurencja | PASS | defekt | Jawnie ustalić V jako przestrzeń nad R (lokalne K=R) i n∈N₀ przy sprawdzaniu domknięcia, a,b∈R w teście niezależności; wyniki i rekurencja pozostają bez zmian. |

## Pokrycie odczytu

Pełny odczyt kolejnych rozłącznych zakresów, łącznie z tekstem ciągłym, definicjami, tezami, konstrukcjami, dowodami, przykładami i podpisami: 1–150 (wstęp/aksjomaty), 151–287 (przykłady), 288–548 (podprzestrzenie), 549–646 (rozpiętość), 647–880 (niezależność), 881–1211 (bazy skończone), 1212–1291 (współrzędne), 1292–1696 (bazy algebraiczne), 1697–1754 (rekurencja), 1755–1786 (podsumowanie). W pozostałych jednostkach tych zakresów nie stwierdzono defektu R3/S3 w tym odczycie; nie jest to nowy audyt poprawności wszystkich dowodów, nowe DG-01 ani formalny PASS DK-01. W szczególności nie zgłoszono istniejących jawnych konwencji pustych sum i rodzin ani aksjomatu wyboru, które już są ustalone. 12 zgłoszeń: 11 S3, 1 R3+S3. Wszystkie otwarte do naprawy; klasyfikacja jest wstępna do lokalnej rewalidacji. AL-02–28 pozostają do odczytu. Nie uruchomiono CI ani nie zmieniono formalnych rejestrów.

## Migawka całego AL

| Ścieżka | Blob wejściowy |
|---|---|
| chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex | 8a6f013ac7452532378293eb6fc01029806e424b |
| chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex | 1c73ece0e8677c04b029b49effb15c2ee9608454 |
| chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex | 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac |
| chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex | c075855bcf6add675869b2af83c5b8c16e26f6ca |
| chapters/pl/linear_algebra/05-eliminacja-gaussa-i-uklady-liniowe.tex | f9d89ce11dc6a0b0118edc4a7b2dc6a8fd82dc84 |
| chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex | c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508 |
| chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex | a46d4d5447752bef389a711697654c8de3bd95e0 |
| chapters/pl/linear_algebra/08-odwzorowania-wieloliniowe.tex | b7f12d0427b8c5746d760457231836c04198ee47 |
| chapters/pl/linear_algebra/09-formy-dwuliniowe-i-kwadratowe.tex | 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3 |
| chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex | ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f |
| chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex | ff1ca39cbd4b715c610635abe9ed8768206656d4 |
| chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex | 171edf2ced4448e5c4c00f9c111edaaa930e51bc |
| chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex | 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2 |
| chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex | bee81195df7b4f31eac0b4a1c75628bf0e68d3d7 |
| chapters/pl/linear_algebra/15-rozklady-macierzy.tex | 0ebdd22af0b85d4b0f3449e257394c70258283eb |
| chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex | 77860af906f2b48f5d744d6cc52e762af83f8611 |
| chapters/pl/linear_algebra/17-wartosci-wlasne-i-nierownosci-macierzowe.tex | 9a4e07619eda64faff518ce4a0813e0aefd56146 |
| chapters/pl/linear_algebra/18-normy-macierzowe-i-uwarunkowanie.tex | 390c29d79128505a9a09a077d1c91efd63373a46 |
| chapters/pl/linear_algebra/19-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex | f69eea630279c7d78d4b85dea9e5fe9293f66d22 |
| chapters/pl/linear_algebra/20-postac-jordana.tex | 5c175e72b264b00124b370fb703c6626f6e80abf |
| chapters/pl/linear_algebra/21-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex | 5585eb9cacb929cdb2e8aefc8469a94d7a3e7472 |
| chapters/pl/linear_algebra/22-postac-frobeniusa-i-czynniki-niezmiennicze.tex | ff724e100a4af0c041132e93a2fa63dbfddd64fb |
| chapters/pl/linear_algebra/23-dzielniki-elementarne-i-bloki-pierwotne.tex | a893350161a66a54ba6d664a8738dd3409f07581 |
| chapters/pl/linear_algebra/24-komutant-operatora-i-centralizatory-macierzy.tex | 3a3b3bbe1087228d1bc098a14f8d6689047b4fb2 |
| chapters/pl/linear_algebra/25-grassmanniany.tex | 88852ca138c0eb98b8c3e58073c84fed2b77b196 |
| chapters/pl/linear_algebra/26-algebry-clifforda.tex | df790bb444afeefd295c86ff1d45bcb579f80a4f |
| chapters/pl/linear_algebra/27-grupy-pin-spin-i-spinory.tex | 172b74611e1607b8735286eabf841f19b17b2b60 |
| chapters/pl/linear_algebra/28-twistory.tex | 85ad5c399efde42ac18ac22d7322fd2082e77a57 |
