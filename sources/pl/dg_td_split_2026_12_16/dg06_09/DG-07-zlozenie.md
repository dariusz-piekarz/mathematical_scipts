# DG-07 — złożenie istniejącego materiału (02.01.2027)

## Zakres

- Właściciel: kontynuacja podstawowego DG. Odczyt i podstawa zapisu: `93ae351f05a7914ee69519f230b6fbe3253b3ed1`.
- Kandydat `sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-koneksje-i-transport-rownolegly.tex`, blob `b53d3f84107e9c6ebf8fb08238d4c906677c0328`. Nieaktywny, bez zmian DG01–06, DG4/TD4/TG3, aktywnego katalogu i rejestrów.
- Stary DG12: aktywne źródło `chapters/pl/differential_geometry_and_topology/12-koneksje-i-transport-rownolegly.tex` oraz surowa kopia `sources/pl/dg_td_split_2026_12_16/raw/DG/DG12-12-koneksje-i-transport-rownolegly.tex` identyczne (`f48e3bf423b972633da5ea1c541e955cacf11a0c`). Wcześniejszy plik `sources/pl/differential_geometry_and_topology/12-koneksje(2).tex` ma blob `044df18bbf359012b86bd571d5cecdad7ca65149`; diff: wersja aktualna dodaje odsyłacz RTPC i znacznie pełniejsze wyprowadzenie koneksji spinorowej, szczególnie w sygnaturze nieokreślonej. Wybrano aktualny materiał, a nie starszy skrót.

## Porównanie właścicieli i zakresu

| Materiał | Decyzja |
|---|---|
| DG12: koneksja afiniczna, lokalność, współczynniki, torsja, Koszul, rzut na styczną, geometrie modelowe, transport, tensorowa pochodna kowariantna | Zachowano istniejące definicje, twierdzenia, dowody i rachunki; AT31, AT13 i DG01 nie zawierają pełniejszej ogólnej koneksji. |
| DG06: `prop:metryka-dyfeo-izometria` | Pełniejszy już audytowany dowód naturalności koneksji, geodezyjnej i krzywizny zastępuje powtórzenie w starym DG12, w DG07 zapis konsekwencji i rzeczywisty odsyłacz. |
| RRZ-13: `rrz:thm:variable-linear-global` | Pełny wynik globalnego istnienia i jednoznaczności układu ciągłego, przez twierdzenie o liniowym wzroście w Banachu i Picarda. Zastępuje lokalną powtórkę Grönwalla i argument ucieczki. Hipotezy: ciągła macierz, przedział; na domkniętym odcinku przedłużenie macierzy stałymi wartościami brzegowymi do otwartego przedziału, przypadek rzędu 0 osobno. Zachowano geometryczne sklejenie, składanie, liniowość, izometrię transportu. RRZ-13 zgodny z formalnym M verified i E3 na blobie `bc43485063b8de135531afd256493529cc077e71`. |
| RTPC-17: `thm:chain14` | Istniejący odsyłacz do reguły łańcuchowej; M verified i E3 na aktualnym blobie. |
| R27, DG12: prawo transformacji koneksji spinorowej | Uogólniono istniejący rachunek przejścia ramki na dowolną rzeczywistą lub zespoloną wiązkę: $\nabla^E s$, lokalna postać, prawo transformacji, istnienie przez podział jedności i afiniczność, transport wzdłuż krzywej. Związek z $TM$ jawny. Nowe uogólnienie należy do zatwierdzonego DG07 w planie nadrzędnym; wymaga audytów. 6 nowych etykiet, brak nowych przykładów i rysunków. |
| AT27 | Płaska koneksja holomorficzna i Gauss–Manin pozostają w AT27, nie zastępują dowolnej gładkiej koneksji na wiązce. |
| GMK61 | Pełniejsza algebraiczna klasyfikacja koneksji niezmienniczych na przestrzeniach reduktywnych i wynik Nomizu pozostają w GMK; 6 przychodzących odsyłaczy DG-12 ma fizyczne cele w DG07. Nie powtarzamy teorii przestrzeni jednorodnych. |
| R28: `subsec:dirac-koneksja`, `eq:dirac-koneksja-lokalna`, `def:operator-diraca-riemann` | R28 zawiera pełniejsze riemannowskie opracowanie operatora Diraca. Docelowy DG16 łączy je z niepokrytym rachunkiem pseudoortonormalnym i prawem transformacji ze starego DG12:1214–1325. Nie przenosimy materiału 4D ani nie piszemy drugiego dowodu. |
| DG12: FLRW, Schwarzschild, Kerr | Specjalistyczne symbole wraz z obliczeniami pozostają rozliczone w archiwalnym zakresie DG19. |
| DG12: pierwsza wariacja energii | Ogólna teoria geodezyjnych i stacjonarności energii należy do DG08, nie DG19. Zachowano cały rachunek źródłowy, jego etykiety, kontrprzykład parametru oraz zdanie o metryce lorentzowskiej w depozycie. Przy DG08 scalić z DG13 i ogólniejszym wzorem pierwszej wariacji w DG14; DG19 stosuje wynik. To świadome doprecyzowanie propozycji legacy routingu. |

## Rozliczenie całego źródła DG12

| Wiersze starego pliku | Docelowy zakres | Historyczne etykiety |
|---|---|---:|
| 1–425 | DG-07 | 21 |
| 426–451 | DG-19 | 2 |
| 452–1213 | DG-07 | 30 |
| 1214–1325 | DG-16 | 3 |
| 1326–1491 | DG-19 | 6 |
| 1492–1605 | DG-08 | 4 |
| 1606–1614 | DG-07 (Meinrenken) / DG-19 (MIT, Oregon) | 0 |

Wiersze 1–1614 rozliczone bez luk. 51/66 etykiet fizycznie w DG07, 15/66 odłożonych do późniejszych kandydatów:
- DG-19 (426–451): `prz:flrw-christoffel`, `eq:flrw-christoffel`.
- DG-16 (1214–1325): `sec:koneksja-spinorowa-transformacja`, `prop:pola-spinorowe-transformacja-koneksji`, `eq:pola-spinorowe-transformacja-koneksji`.
- DG-19 (1326–1491): `sec:koneksja-schwarzschild-kerr`, `prz:koneksja-schwarzschild`, `eq:gamma-schwarzschild`, `prz:koneksja-kerr`, `eq:gamma-kerr-proste`, `eq:gamma-kerr-mieszany`.
- DG-08 (1492–1605): `sec:energia-koneksja`, `eq:energia-lokalna-koneksja`, `eq:rownanie-geodezyjnej-zapowiedz`, `eq:pierwsza-wariacja-koneksja`.
Archiwum niezmienione; przy tym etapie nie tworzono konkurencyjnych DG08/16/19. MIT i Oregon z bibliografii należą do depozytu DG19.

## Statyka

- 1614 → 1325 wierszy; 57 unikatowych etykiet (51 historycznych, 6 nowych), 0 kolizji z 268 etykietami zamrożonych DG01–06, 325/325 łącznie. 5/5 bloków TikZ identycznych bajtowo, 10 dowodów (8 z zachowanego zakresu, uogólnienie istniejącego dowodu spinowego i dowód istnienia), 7/10 jawnych przykładów zachowanych (3 w DG19).
- 30/55 odsyłaczy wewnątrz DG07, 20/55 w DG01–06, 5/55 w aktywnych historycznych DG13/14; 3/3 kwalifikowanych źródłowo. Weryfikacja statyczna etykiet nie jest produkcyjnym resolverem.
- `eq:riemann-wspolrzedne` → `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex`.
- `ch:krzywizna` → `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex`.
- `eq:exp-hiperboloida` → `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex`.
- `prz:thur-dop-krzywizna-nil` → `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex`.
- `ch:geodezyjne-exp` → `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex`.
- DG06 odsyła do `thm:levi-civita` i `eq:pochodna-kowariantna-krzywa`: oba fizyczne. W GMK61 6/6 historycznych celów `DG-12::...` fizycznie w kandydacie, wymaga uzgodnienia aliasu centralnego.
- Skanery matematyczny, terminologia map, Lebesgue: self-testy PASS (6 testów Lebesgue'a), brak diagnostyk w kandydacie. Środowiska zbilansowane. Nie uruchomiono kompilacji, CI, formalnego resolvera ani nie nadano statusu audytu.
- DG12 w rejestrach M pending i E0; wcześniejsze świadectwa RRZ i RTPC dotyczyły wyłącznie ich własnych zgodnych blobów, nie nadają odbioru DG07.

## Przypięte źródła odczytu

- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex` — `8903ab26a5e4b474c284344ea41f1a7b850bcde7`.
- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex` — `d8907d0d22b035d655d53da89b276927eb9a89e0`.
- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-pola-wektorowe-i-przeplywy.tex` — `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc`.
- `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-pola-tensorowe-formy-i-rachunek-Cartana.tex` — `0f909e7429893843cd07cf2b622add80a1709f3f`.
- `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-orientacja-calkowanie-i-Stokes.tex` — `4feeca669a6b94d654b70f02288a8ba2fed3502b`.
- `sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-metryki-dlugosc-i-objetosc.tex` — `26c8372baf032102f943bc718c4265622156304f`.
- `chapters/pl/differential_geometry_and_topology/12-koneksje-i-transport-rownolegly.tex` — `f48e3bf423b972633da5ea1c541e955cacf11a0c`.
- `sources/pl/dg_td_split_2026_12_16/raw/DG/DG12-12-koneksje-i-transport-rownolegly.tex` — `f48e3bf423b972633da5ea1c541e955cacf11a0c`.
- `sources/pl/differential_geometry_and_topology/12-koneksje(2).tex` — `044df18bbf359012b86bd571d5cecdad7ca65149`.
- `chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex` — `a75ae46e624483e0dc596c4b51207bfda0f510ef`.
- `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` — `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf`.
- `chapters/pl/differential_geometry_and_topology/04-grassmanniany-algebra-clifforda-i-spinory.tex` — `0610a87079855dc2ee98070e5cc27778c5e28ded`.
- `chapters/pl/differential_geometry_and_topology/11-tensor-metryczny-dlugosc-i-miara.tex` — `e7bc28c89740e9e183277abbfdd16862397def6c`.
- `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex` — `f5709468c5d9b0cf15dd436f8feacd606f147a33`.
- `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex` — `3273de577f24aadcc87866a52cd897c5c8ceb80f`.
- `chapters/pl/model_geometries/61-koneksje-niezmiennicze-na-przestrzeniach-jednorodnych.tex` — `fb255642e39f683bec6b1a9b956c86cc5952669e`.
- `chapters/pl/linear_algebra/27-grupy-pin-spin-i-spinory.tex` — `a9707a48758aed713e8fb96018e9d0701cd6ee62`.
- `chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex` — `baa937f791cd4c54ee310d1b652bb2758e280c6f`.
- `chapters/pl/ordinary_differential_equations/13-uklady-liniowe-zmienne-macierz-fundamentalna.tex` — `bc43485063b8de135531afd256493529cc077e71`.
- `chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex` — `e78c43fb1c46aacd57ba375ad313c6cede70b12d`.
- `chapters/pl/algebraic_topology/27-wariacje-struktur-hodge-a-koneksja-gaussa-manina-i-degeneracje.tex` — `9b931577beee84ab6eb86a6046718e25db339d7a`.
- `sources/pl/dg_td_split_2026_12_16/raw/DG/R27-27-chern-weil.tex` — `e4685386ab2ad555ad4c175cb2ab6d864d59296d`.
- `sources/pl/dg_td_split_2026_12_16/raw/mixed/R28-28-hodge-bochner.tex` — `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc`.
- `sources/pl/dg_td_split_2026_12_16/routing.json` — `ced308d82a86905f4fae851f816b647ac22c50cd`.
- `tools/check_math_standards.py` — `c5ad8265c6a759780b7f42447ea257a9c890bf1f`.
- `tools/check_chart_terminology.py` — `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`.
- `tools/check_lebesgue_notation.py` — `0a3ac7bb7cb32ca1eb4756c947cbed5a27401b61`.

## Następny krok

Audyt naprawczy DG-07, jeden rozdział (jeśli niezbędne dwie części), w szczególności uogólnienie koneksji i transportu, pełne istotne hipotezy, przypadek brzegu, poprawność istniejących rachunków i pięciu rysunków. Potem jeden E3/DG-01, jeden S3/R3 z DK-01 i odbiór techniczny. DG01–06 zamrożone do centralnego odbioru.
