# AZ I — przyrostowy odbiór spójności S, 35 aktywnych rozdziałów

15.12.2026. Baza odczytu c8fc0338e983abaedd02c1d6d8f97403383feea2 (9487 wpisów drzewa, truncated=false), rodzic zapisu 32d395008a6f2a5e2f2f69bb3c133d98477e5ff0. Delta od bazy odczytu wyłącznie nowy raport RTPC-28. PR #69 scalony: be4349a70bda811f44ae778169ae8fedf06ebefa. Aktywny blob AZ1-35 77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c. Odczyt AGENTS §7, planu, czterech rejestrów, manifestu, źródła i wcześniejszych świadectw. Bez ponawiania matematyki.

## Zgodność zakresu

- 35/35 rozdziałów: kolejność zgodna w masterze, katalogu, manifeście i czterech rejestrach; E3, DG-01 i CI na zgodnych blobach z inwentaryzacją, wcześniej odebrane 34 źródła zgodne z rzeczywistym drzewem. Aktualny AZ1-35 zgodny z formalnym odbiorem.
- Zachowano audits/complex_analysis_i/2026-12-15-AZ1-global-consistency-34.md. 363 zapisane przypisania zależności S: 329 identycznych w drzewie, 34 rozbieżności wyłącznie master 69c3ab3c99ff63c538e2017018f68065e7295915 -> 7ac90714ec1df59072953c05566dc7db5e9cb94f. Usunięcie dokładnie dwóch dodanych linii (deklaracja operatora supp i input AZ1-35) odtwarza poprzedni master bajtowo. Nie zmieniono kolejności ani matematycznych wejść wcześniej odebranych rozdziałów.
- AZ1-35: pomocniczy skan źródła bez komentarzy: 26 unikalnych etykiet, 32 lokalne wystąpienia (wszystkie istnieją, brak lokalnych odsyłaczy w przód), 27 atlasref (21 wewnętrznych, 6 zewnętrznych; 23 różne cele). Odczytano 14/14 rzeczywistych plików właścicieli: bloby zgodne z final-scope, 23/23 kwalifikowane etykiety jednoznaczne, brak kolizji z etykietami AZ1-35, brak bezpośrednich kwalifikowanych odsyłaczy zwrotnych do AZ1-35; wszystkie odsyłacze do AZ I prowadzą do wcześniejszych pozycji drukowanych. Nie jest to dowód acykliczności wszystkich niejawnych zależności.

## Granice własności i semantyka

- AM2-12: ogólna aproksymacja jednostajna i zespolone Stone–Weierstrass (algebra Laurenta na okręgu: jedynka, rozdzielanie, sprzężenie). AZ1-11: granica holomorficzna; AZ1-07: cykl separujący, globalny Cauchy, Cauchy–Pompeiu, indeks i kryterium pierwiastka; AZ1-10: maksimum na brzegu; AZ1-01: łamana w obszarze. Te wyniki nie są dowodzone na nowo w AZ1-35.
- DT-07: aproksymacja jedności w wymiarze 2; GT-05: Tietze oddzielnie dla części rzeczywistej i urojonej; AZ1-06/08: Cauchy–Goursat, Morera, oszacowania pochodnych; AZ1-12: transformata Cauchy'ego danych ograniczonych i holomorficzność poza nośnikiem. Regularyzacja i szczególne jądra aproksymacyjne należą do dowodu Mergelyana, bez powielania ogólnej teorii.
- GT-08: rozróżnienie łuku jako odwzorowania i łuku Jordana jako obrazu; TOP-11 = AT-11: dualność Aleksandra (zwarty właściwy podzbiór sfery homeomorficzny ze skończonym wielościanem, n=2,i=0). AZ1-28/29: Riemann, model Jordana i Carathéodory. Zastosowania do łuków, klasyczny Walsh, interpolacja i aproksymacja wymierna pozostają AZ1-35.
- Runge, Mergelyan i Walsh: kolejność od algebr aproksymacji i jąder Cauchy'ego przez kryterium topologiczne i pary Rungego do Mergelyana i Walsha. Wykorzystano świadectwa sceptyczne 01–05 oraz formalny odbiór, nie ponawiano dowodów. Oddzielenie składowej zwartego zbioru i lemat Walsh–Deutsch pozostają lokalne zgodnie z preintegration-01 (16/16 AF, 26/26 GT, AM2-12, dwa szkice, 10/10 historycznych nieaktywnych blobów AF); nie potwierdzono równoważnego właściciela. Nie przypisuje się PASS pełnemu skanowi wszystkich wersji historii Git ani niejawnego grafu całej biblioteki.

## Przypisania AZ1-35 (15, w tym master)

- `books/pl/complex_analysis_i.tex`: `7ac90714ec1df59072953c05566dc7db5e9cb94f`
- `chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex`: `4c045857c6b12f5ae86d896cf9a75e273532003b`
- `chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex`: `3a7c49fb086bc2ff9da2e3e8923991fc1e294087`
- `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex`: `462acd8f3e1e350478d921429118ec19ac7f4ca8`
- `chapters/pl/general_topology/08-spojnosc.tex`: `51b5cd2adf19a0345510bd14d5c0ac318cef3ae1`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
- `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`
- `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex`: `eab47f367439aabfbadbf3b7351e2b7886b2ed31`
- `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex`: `364977f823fb630b0b4527625b960e003c1d8ba8`
- `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex`: `d4158fe476e07f3252fc37b62875fd9324c8b03c`
- `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
- `chapters/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex`: `c4fbe001ea89eec48886ba550432cfc00455de99`
- `chapters/pl/complex_analysis_i/28-twierdzenie-riemanna-o-odwzorowaniu.tex`: `cc4de72fad9ec9defb980e93293668c87c721271`

## Dowody techniczne i formalizacja

Zachowano rzeczywisty CI/PDF 49536936634 (502 strony, artefakt 16876129972, oględziny 15/15 nowych stron), manifest/migracje 49536936672, resolver/notację 49536936616 i formalne E3/DG-01 z AZ1-35-final-scope. W zakresie przyrostu nie wykryto nowego defektu. Brak zmian matematycznych; bez nowych przebiegów, bez ponawiania E3/DG-01 i kompilacji. Zapis wyłącznie raportu, planu i kanonicznego S: 35/35 PASS zakresowo, zachowano historyczne źródła dowodów CI/PDF/R i nie awansowano innych skryptów. Pełny audyt końcowy po wszystkich uzgodnionych rozdziałach (obecnie 35/50).
