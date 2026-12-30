# DG-01–03 — izolowany odbiór techniczny (30.12.2026)

Stan: **kompilacja lokalna PASS z czterema znanymi odsyłaczami zewnętrznymi oczekującymi na centralny routing**. Nie jest to formalny odbiór produkcyjny. Materiał pozostaje nieaktywnym kandydatem; bez ponawiania zakończonych odczytów merytorycznych.

- Odczyt źródeł: `67715b044fac18278cd7251ad74e3c4e40b66d4a`; bezpośrednia baza zapisu: `adef9743ee52d7a7bbc10f3fb2659b801d7b93e4`.
- Przed zapisem ponownie porównano 33 unikatowe ścieżki wejściowe (kandydaci, plan, instrukcje, infrastruktura, źródła zależności); 32 zgodne z odczytem; plan nadrzędny uzupełniono wyłącznie o niezależny etap 92 TD4/GW-22 (sprawdzona dokładna delta, bez konfliktu).
- Aktualne bloby:
  - DG-01-rozmaitosci-gladkie.tex: `8903ab26a5e4b474c284344ea41f1a7b850bcde7`
  - DG-02-wiazki-wektorowe.tex: `d8907d0d22b035d655d53da89b276927eb9a89e0`
  - DG-03-pola-wektorowe-i-przeplywy.tex: `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc`
- Dowody lokalnych odczytów: DG-01-DK01-01/02/03.md, DG-02-DK01.md i DG-03-DK01-01/02.md oraz powiązane raporty E3/DG-01 i odczytów naprawczych. Zachowano historię.

## Kontrole

| Rozdział | Etykiety | Dowody | Przykłady | TikZ |
|---|---:|---:|---:|---:|
| DG-01 | 59 | 37 | 15 | 13 |
| DG-02 | 26 | 5 | 11 | 6 |
| DG-03 | 46 | 11 | 17 | 10 |
| Suma | 131 | 53 | 43 | 29 |

131/131 etykiet unikatowych. 180 zwykłych wystąpień odsyłaczy (176 wewnętrznych, 4 zewnętrzne), 16 kwalifikowanych wystąpień (14 różnych celów). Wszystkie 18 różnych zewnętrznych/kwalifikowanych celów znalezione w źródłach powiązanych z audytami. To kontrola źródłowa, nie rzeczywisty uruchomiony resolver. Wszystkie 21 zależności zgodne z poprzednimi dowodami na wejściu kontroli:
- `e162fba49d7936671995f4e2fd29056fbc1a926d` — chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex
- `bc3ba7305313760b748ffdee78bf08c1ce6b0532` — chapters/pl/general_topology/05-aksjomaty-oddzielania.tex
- `72777a31b545c17a1307afd6edaf63b4c7b4f283` — chapters/pl/general_topology/10-metryzowalnosc.tex
- `3a015f3893b7985b7d4fd8e1a8f83a84a692317e` — chapters/pl/general_topology/15-parazwartosc-i-podzialy-jednosci.tex
- `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` — chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex
- `fd6563b1969cfbedf9fd9d0635786e2fec6c9661` — chapters/pl/differential_geometry_and_topology/10-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex
- `d883170c31e4e15c72bbda1d25a9d29e751eeb79` — chapters/pl/category_theory/02-izomorfizmy-monomorfizmy-i-epimorfizmy.tex
- `91f9761129cc03d5553ecd130059071df873f3a0` — chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex
- `72853541e9f78dbc61faf23bf63bfabe5ce50a1c` — chapters/pl/differential_geometry_and_topology/18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex
- `8903ab26a5e4b474c284344ea41f1a7b850bcde7` — sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex
- `09ede1d6fa6c79768fb38419d2c4c4c8edf57e26` — chapters/pl/linear_algebra/25-grassmanniany.tex
- `0610a87079855dc2ee98070e5cc27778c5e28ded` — chapters/pl/differential_geometry_and_topology/04-grassmanniany-algebra-clifforda-i-spinory.tex
- `9f5402da681170296039f285a707df568d44949b` — docs/pl/AUDYT_KOMPLETNOSCI_DEFINICJI.md
- `a5b713bf7981997846b925e58993894b5f5b2400` — docs/pl/standardy_terminologiczne.md
- `c7120705c353adf4db0b6cf28383debae6574cdc` — sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex
- `085e2414a30ea7cd3b64dc63e7943c4e6b4f0efa` — sources/pl/dg_td_split_2026_12_16/dg01_03/fragment-TD-04-rozszerzanie-izotopii-i-kolnierz.tex
- `11e21d14486676e9f61a332fdf096daf7a652231` — chapters/pl/differential_geometry_and_topology/17-przeciecia-dualnosc-i-klasy-charakterystyczne.tex
- `3273de577f24aadcc87866a52cd897c5c8ceb80f` — chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex
- `185d0df723aa0fea74bfe9782bbe824f105e7e2c` — chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex
- `b92c55ce34fc378e4235b616f74763ea884bbb6b` — chapters/pl/algebraic_topology/22-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex
- `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` — chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex

### Jedyna korekta techniczna DG-02

Wiersze 904–906, zdanie w przykładzie identyfikacji wiązki tautologicznej nad RP¹ ze wstęgą Möbiusa: skrócenie „Pokażemy teraz” do „Pokażemy” oraz „skonstruowaną w Przykładzie” do „z Przykładu”. Zachowano tę samą wiązkę, izomorfizm, odsyłacz i pełne dalsze uzasadnienie. Porównanie lokalnej delty: równoważność semantyczna, żadna etykieta, formuła, hipoteza, dowód, rysunek ani odsyłacz nie został zmieniony. DG-03 korzysta z niezmienionej matematyki DG-02, nie ze zmienionego stylistycznie zdania. Dotychczasowe dowody E3/DG-01 i DK-01 pozostają ważne na tej delcie: `c7120705c353adf4db0b6cf28383debae6574cdc` → `d8907d0d22b035d655d53da89b276927eb9a89e0`. Nie przypisujemy historycznym raportom nowego blobu bez tego zapisu.

## Izolowany skład

Preambuła i początek/koniec dokumentu z aktywnego mastera `032f7312468b17391d7219f6505833eb9cdaa47d`; w lokalnej kopii zastąpiono listę rozdziałów wyłącznie trzema kandydatami. Plik kodu `272631f441b09f5b53048026970490ebcef0d39d`. Lokalna instalacja TeX wymagała inicjalizacji izolowanego formatu pdflatex i map fontów Latin Modern/AMS oraz lokalnych ścieżek TEXMF; nie zmieniono infrastruktury repozytorium. Polecenie: `latexmk -pdf -g -interaction=nonstopmode -halt-on-error -file-line-error candidate.tex`. Wynik końcowy: kod 0, jeden przebieg po korekcie (pierwszy pełny skład: dwa przebiegi; brak zmiany aux), 115 stron, 1 142 286 bajtów, SHA-256 `b6f118110ed6a827308f9678893d1481d3491f06bdac1d5eec82878f0aa2b343`. Zero overfull hbox (wcześniej 18,81651 pt DG-02 na str. 65; sprawdzono ją wzrokowo po poprawce), cztery underfull hbox, dwa ostrzeżenia rozmieszczenia float h→ht. Automatyczna kontrola wszystkich 115 stron: bez pustych stron, U+FFFD, tekstu i wektorów poza fizyczną stroną. Nie przeprowadzano pełnego wzrokowego odbioru każdej strony. Lokalny `tools/check_math_standards.py --self-test` PASS; `context_scan` wszystkich trzech kandydatów: zero wskazań. Nie jest to globalna bramka standardów. PDF był wyłącznie plikiem roboczym do testu.

## Przekazanie centralne

| Etykieta zwykła nierozwiązana w izolacji | Cel docelowy | Strona |
|---|---|---:|
| `sec:kolnierz-15` | TD-04 | 12 |
| `sec:uchwyt-morse-17` | TD-06 | 12 |
| `thm:poincare-hopf-16` | AT-11 (kanoniczny; dawny DG17 również posiada etykietę) | 84 |
| `thm:holonomia-lokalny-produkt` | DG-11 (dawny DG14) | 90 |

Ponadto źródłowo potwierdzono wszystkie kwalifikowane cele:
- `GT-04::def:topog-przestrzen-ilorazowa` — chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex
- `GT-04::thm:topog-iloraz-uniwersalnosc` — chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex
- `GT-05::prop:topog-regularnosc-zwezanie` — chapters/pl/general_topology/05-aksjomaty-oddzielania.tex
- `GT-10::thm:topog-urysohn-metryzowalnosc` — chapters/pl/general_topology/10-metryzowalnosc.tex
- `GT-15::thm:topog-parazwartosc-stone` — chapters/pl/general_topology/15-parazwartosc-i-podzialy-jednosci.tex
- `AM2-21::ma2:thm:inverse-function` — chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex
- `DG-10::thm:orientacja-atlas-forma` — chapters/pl/differential_geometry_and_topology/10-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex
- `DG-10::sec:formy-orientacja` — chapters/pl/differential_geometry_and_topology/10-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex
- `KAT-02::cat:ex:smooth-bijection-not-diffeo` — chapters/pl/category_theory/02-izomorfizmy-monomorfizmy-i-epimorfizmy.tex
- `LA-25::sec:lin29-grass-atlas` — chapters/pl/linear_algebra/25-grassmanniany.tex
- `LA-25::prop:lin29-grass-wiazki` — chapters/pl/linear_algebra/25-grassmanniany.tex
- `LA-25::prz:lin29-grass-rp1-mapy` — chapters/pl/linear_algebra/25-grassmanniany.tex
- `LA-25::thm:lin29-grass-styczna` — chapters/pl/linear_algebra/25-grassmanniany.tex
- `AA-57::aa:def:lie-algebra` — chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex
Alias AA-57 → LIE-02 dla `aa:def:lie-algebra` istnieje w aktualnej konfiguracji. Dwa cele DG-10 orientacji wymagają utrzymania ciągłości przy migracji do DG-05. Należy atomowo ujednoznacznić etykiety, dokonać migracji istniejących fragmentów ze starych aktywnych DG01/DG02/DG04/DG16 i sprawdzić kanoniczne cele AT/TD/LA, bez pozostawiania duplikatów. Depozyt TD-04 nie jest aktywacją ani przejęciem odpowiedzialności za TD.

Centralny koordynator: uzgodnienie mapy i aktywacja na przypiętym kandydacie, rzeczywisty resolver/indeks i bramka regresji zakresowej, wymagany CI/PDF docelowych wejść, aktualizacja rejestrów i formalne statusy na podstawie zachowanych dowodów. Do tego czasu formalny PASS i produkcyjna aktywacja pozostają otwarte. Nie wykonywano globalnego CI dla starych, aktywnych rozdziałów w zastępstwie badanych kandydatów. DG4/TD4, TD, TG3 i wspólne rejestry nietknięte.

Następny lokalny zakres (po potwierdzeniu przydziału i źródeł): DG-04–05 z istniejącego materiału; nie otwiera ponownie DG-01–03. Pakiet DG-01–03 przekazany centralnie do odbioru produkcyjnego; pozostawić jego wejścia niezmienione do rozliczenia bramek.
