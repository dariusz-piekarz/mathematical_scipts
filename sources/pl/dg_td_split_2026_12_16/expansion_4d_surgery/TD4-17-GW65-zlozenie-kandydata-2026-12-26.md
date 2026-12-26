# TD4-17 / GW-65 — złożenie nieaktywnego kandydata (26.12.2026)

Właściciel: kontynuacja DG/TD, wyłącznie nieaktywny kandydat scalony. Użytkownik polecił kontynuację po propozycji etapu 60. Nie modyfikujemy aktywnego GW ani historycznego szkicu TD4-17. Podstawa odczytu `06bcc20c12e0fe677c658cc8a2212dc30a226cf5`; po równoległych commitach porównano zmiany do `95e56c95730a878c92963cc4c76344fda7af430b`: zmiany GMT/HA/AZ1 i rejestrów, bez zmian źródeł kandydata, zależności i preambuły; porównano wpisy pięciu właściwych książek w zmienionym katalogu, wszystkie identyczne.

## Wejścia i wynik

- TD4-17 historyczny: `b2014aa408023686a366762d3341bf56041bef65` (57 etykiet).
- GW-65 aktywny: `33b374265b9251b13e637d32ae4a4e722bb688d8` (20 etykiet, trzy rysunki).
- [Kandydat](TD4-17-kandydat-scalony-z-GW65.tex): blob `ea1703397ee3eddc10823f97d44881b6d802b340`, 4 884 linie, 13 sekcji, 66 jednostek w środowiskach matematycznych (liczone mechanicznie; nie audyt), 43 dowody. Nadal roboczy ID TD4-17.
- Odczytano bieżące AGENTS, standardy DG-01/terminologiczne/CI, plany, inwentaryzację, rejestry i instrukcję pilotażu. Historyczne dowody pozostawiono na ich własnych blobach.

## Złożenie

| Zakres wyjściowy | Operacja na kandydacie |
|---|---|
| TD4-17 §1–3 / GW-65 §1–3 | Zachowano szczegółowe dowody TD4 wraz z etykietami GW. Dodano z GW rachunek normalizacji, dodatniość przecięcia gałęzi, zanik dla dowolnego parametru oraz oryginalny rysunek. |
| TD4-17 §4–6 / GW-65 §3–4 | Zachowano porządek monodromii TD4 i szczegółowy rachunek z meridianem. Zamiast nieuprawnionego aliasu wprowadzono jawny wariant uchwytowy z brzegiem poziomym i wariant Eulera dla kilku węzłów o jednej wartości krytycznej. |
| GW-65 §5 / TD4-17 §8 | Przeniesiono twierdzenie Gompfa, pęki, rozdmuchanie, twierdzenie Donaldsona i argument ogólnego pęku kubików. Połączono argumenty wymiarowe w jednym lemacie przed E(1); dowód E(1) nadal zawiera konstrukcję, topologię i rachunki, wykorzystuje lemat i ALG-06 bez dowodowej zależności od Parka. |
| GW-65 §6–7 | Zachowano typy I1, I2, In, II, IV*, formę włókna i podmacierzy, oba pozostałe rysunki, relację monodromii i sferę z dwóch dysków, lemat o rozdmuchaniu węzła. Przy konstrukcji C7 zachowano pomost od włókna do sfery i jej klasy z odsyłaczem do jednego rachunku w GW-31. |
| TD4-17 §7–10 | Zachowano relacje torusa z brzegiem, E(n), zmianę bazy, sumy, logarytmiczne transformacje i powierzchnie Dolgacheva. |

Wszystkie 77 etykiet istnieją fizycznie dokładnie raz w kandydacie, bez zmiany nazw. Trzy środowiska tikzpicture są znak w znak zgodne z GW-65; lokalnie dodano ich style i kolory z mastera GW (nie zmieniono wspólnych preambuł). Użycia GW-66 wymagające wersji z brzegiem mają teraz dedykowane sformułowanie `thm:gw65-handles`; rozszerzona charakterystyka Eulera `prop:gw65-euler` nie jest jedynie aliasem węższego wyniku. Nie wykonano migracji bieżącego GW-66 ani innych aktywnych odsyłaczy.

## Kontrole techniczne przygotowania

- 77/77 etykiet wejściowych zachowanych, 0 duplikatów, 143/143 lokalnych wystąpień odsyłaczy ma cel, środowiska LaTeX zagnieżdżone poprawnie.
- 38/38 wystąpień atlasref (34 różne cele, 17 plików) sprawdzone źródłowo na przypiętych źródłach, w tym robocze TD4-15/16. To nie jest produkcyjny resolver.
- Izolowana kompilacja kandydata z preambułą DG `032f7312468b17391d7219f6505833eb9cdaa47d` i istniejącym fallbackiem atlasref z LA `d8209f5c1cca96c4ae4614b8e022e725bc6acb0c`: latexmk PASS. Początkowa awaria wynikała z nieobecnego formatu TeX i map fontów; lokalnie odtworzono format oraz mapy z zainstalowanych zasobów, bez zmiany źródła i preambuły. Końcowo 44 strony A4, 548465 bajtów, 44/44 niepuste strony tekstowe, 77/77 etykiet AUX, brak nierozwiązanych odsyłaczy, brakujących znaków i Overfull. Trzy nieblokujące Underfull hbox (wiersze 1711–1721, 1833–1837, 3917–3933); obejrzano wszystkie 44 miniatury oraz w większej skali strony 5, 32, 33 z rysunkami. Bez dostarczania nowego PDF użytkownikowi.
- SHA-256 PDF: `f3a2e8827b77eca96165c57de239164783700ee8eca1d0d21b69a2f19acc8ae6`; log: `4e8be466bcd9074537a6d97900f05e7b72446e97d4553dd8fda52876c8a8ccba`; AUX: `baeca692a298f08040f92994189e5826a891cbcc4df48a6314c789a6e905b977`. To lokalna kontrola przygotowania, nie formalny odbiór.

### Przypięte cele odsyłaczy

| Źródło | Blob |
|---|---|
| `chapters/pl/algebraic_topology/26-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex` | `d7059bf199e2bb5bced28e132ea949f5a1e2d832` |
| `chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| `chapters/pl/differential_geometry_and_topology/18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex` | `72853541e9f78dbc61faf23bf63bfabe5ce50a1c` |
| `chapters/pl/differential_geometry_and_topology/19-kobordyzmy-i-rachunek-uchwytow.tex` | `b8318c2d0472c73df83520e7d3084bcc77248244` |
| `chapters/pl/graph_and_knot_theory/22-wezly-i-rozmaitosci-czterowymiarowe.tex` | `36f84b6cf5c4899a46ccb144aeb070837fb90db3` |
| `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` | `48b0cbe63af983517b750df1fcc5d74f3963be95` |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| `chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex` | `39c91f05c6c841b0e85e7709ea35c574ad8b629c` |
| `chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex` | `219564f485aa8370427054f4be40b0207358a199` |
| `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex` | `e09e6f3267e4b3143cd05e653d547217deb6932d` |
| `chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex` | `6ca2a0ebab41272f9fe760022f040f85057b8af4` |
| `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex` | `21583003c5ade726c9691d1a839eb0f56e7788ce` |
| `chapters/pl/graph_and_knot_theory/26-wymierna-kontrakcja-od-grafow-plumbingowych-do-egzotycznych-cz.tex` | `71792a1a8946c2c0591c82a230c5fa220e584478` |
| `chapters/pl/graph_and_knot_theory/27-uogolniona-wymierna-kontrakcja-i-lancuchy-cpq.tex` | `15b6f1a33d60932dffc212cb6f5b8ce32dc4200c` |
| `chapters/pl/topological_graph_theory/16-grafy-wazone-plumbing-i-operacje.tex` | `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2` |
| `chapters/pl/graph_and_knot_theory/31-egzotyczna-czterorozmaitosc-parka-konstrukcja-i-topologia.tex` | `70e61310256173a2798f7001f8e128b27c5a27ce` |

## Następny etap

Jednorazowy odczyt naprawczy **tylko delty scalonej**: uogólnienie uchwytów (w tym użycia GW-66), perturbacja wartości krytycznych, dowód ogólnego pęku i kolejność hipotez, kontekst dołączonych jednostek GW-65, poprawność kolejności odsyłaczy i brak cyklu z GW-31. Rozliczenie historycznych statusów GW-65 na zmienionych blobach bez ponownego audytu TD4-17 w niezmienionych fragmentach. Następnie wspólne E3/DG-01 i S3/R3 wyłącznie dotkniętego zakresu zgodnie z procedurą, jeśli wymaga tego delta. Kolejna kompilacja wyłącznie po zmianie albo w ramach produkcyjnego kandydata P0. Dopiero potem katalog i atomowe aktywowanie z uzgodnieniem reszty residualnego GW; obecnie brak produkcyjnego CI, formalizacji i zmian w aktywnym katalogu.
