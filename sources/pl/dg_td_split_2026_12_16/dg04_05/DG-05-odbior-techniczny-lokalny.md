# DG-05 — izolowany odbiór techniczny i przekazanie centralne (01.01.2027)

## Zakres i identyfikacja

- Kandydat: `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-orientacja-calkowanie-i-Stokes.tex`.
- Przed odbiorem: `9c9a41142e20da7c6c9ad1193e8287a0a922244e` (commit `23bdc79a6842364c2bbb0212d5cfe948253b4100`); po naprawach wyłącznie składu: `4feeca669a6b94d654b70f02288a8ba2fed3502b`.
- Pierwotny odczyt i wykonanie odbioru na `23bdc79a6842364c2bbb0212d5cfe948253b4100`; po przerwanym zapisie wznowiono na `49240aac2c422b8b53a1b909515f96ac51c1c103`. Ponownie sprawdzono dokładne wejścia i odzyskany lokalny artefakt, nie powtórzono zgodnego odbioru. Podstawa zapisu po równoległym commicie AZ2-08: `fdbbec40aaf0bb3c2c1cb6d85691fb09c765a09b`; delta rozłączna z wejściami i plikami zapisu.
- [Złożenie](DG-05-zlozenie.md), [audyt naprawczy](DG-05-audyt-naprawczy.md), [E3/DG-01](DG-05-E3-DG01.md), [S3/R3 z DK-01](DG-05-DK01.md) zachowane jako świadectwa dokładnych wcześniejszych blobów. Wyłącznie kontrola techniczna i semantyczna niezmienności delty. Nie powtarzano audytów i rachunków, nie dodano przykładów ani nowych rysunków.
- DG-05 merytorycznie zakończony, izolowana technika PASS, zamrożony do centralnego odbioru produkcyjnego. DG01–04 dalej zamrożone. Rejestry formalne, aktywacja i docelowy CI/PDF niezmienione.

## Przypięte wejścia i rewalidacja zapisu

14/14 zależności DG05 i 2/2 wejścia składu zgodne na aktualnym commicie; także dokładny blob poprzedniego kandydata. Kontekst DG01–04, master, listingi, skanery i oba bloby DG05 zweryfikowano przez git hash-object lokalnych plików. Stosowne standardy DG-01, terminologii, CI, E3, DK-01 i pilotażu mają te same bloby; AGENTS.md zmienił jedynie nazewnictwo twierdzeń Weierstrassa (bez wpływu na DG05). W aktualnych rejestrach wszystkie 14 wpisów statusu i reviewed_blob wykorzystanych w poprzednim audycie są zgodne. Pliki planu lokalnego, routingu, README i raportu DK-01 zachowują bloby ostatniego commita DG05. Nie nadpisano zmian innych właścicieli.

- `chapters/pl/differential_geometry_and_topology/10-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` — `fd6563b1969cfbedf9fd9d0635786e2fec6c9661` (zgodny).
- `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` — `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` (zgodny).
- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex` — `8903ab26a5e4b474c284344ea41f1a7b850bcde7` (zgodny).
- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex` — `d8907d0d22b035d655d53da89b276927eb9a89e0` (zgodny).
- `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-pola-wektorowe-i-przeplywy.tex` — `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc` (zgodny).
- `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-pola-tensorowe-formy-i-rachunek-Cartana.tex` — `0f909e7429893843cd07cf2b622add80a1709f3f` (zgodny).
- `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex` — `18657333469cfc952e6b459c653db0bad836dc40` (zgodny).
- `chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex` — `2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb` (zgodny).
- `chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex` — `4bd914b69646540025f615a7a507445972eec063` (zgodny).
- `chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex` — `b4a344846faff198e5c6bf3636086e4601277636` (zgodny).
- `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` — `273a00c2d55f5e4bb2add3e9728d9d5504e62d1b` (zgodny).
- `chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex` — `b645220893a2a20606088ddcd34ee6b87adeaf4b` (zgodny).
- `chapters/pl/mathematical_analysis_ii/34-miara-hausdorffa-i-calkowanie.tex` — `0c3369d2e2e5a9797a746060590e6e5cd036b0cf` (zgodny).
- `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex` — `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` (zgodny).
- `books/pl/differential_geometry_and_topology.tex` — `032f7312468b17391d7219f6505833eb9cdaa47d` (zgodny).
- `latex/pl/code-listings.tex` — `272631f441b09f5b53048026970490ebcef0d39d` (zgodny).
- `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-orientacja-calkowanie-i-Stokes.tex` — `9c9a41142e20da7c6c9ad1193e8287a0a922244e` (zgodny).

## Kontrola odsyłaczy i standardów

- 198 unikatowych etykiet DG01–05, 0 duplikatów. Wszystkie 24/24 etykiety DG05 obecne w aux, 42/42 zwykłych wystąpień rozliczone w aux.
- 12/12 kwalifikowanych wystąpień, 11/11 różnych celów rozliczone źródłowo w właściwych rozdziałach, bez faktycznego resolvera aplikacji (lokalny `atlasref` drukuje drugi argument).
- Self-testy standardów matematycznych i terminologii map PASS. Skan kontekstowy oraz terminologii wszystkich pięciu plików: 0 naruszeń. W DG05 nie ma listingów; globalnego checku listingów nie uruchamiano bez pełnego checkoutu.
- Porównanie poprzedniego i końcowego bloba: wszystkie etykiety, odsyłacze (z wielokrotnością i kolejnością), tokeny matematyczne w trybie inline, indeksy i trzy rysunki merytorycznie niezmienione.

| Cel kwalifikowany | Wystąpienia | Źródło fizyczne |
|---|---:|---|
| `AM2-21::ma2:thm:inverse-function` | 1 | `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex` |
| `AM2-30::ma2:thm:multiple-change` | 1 | `chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex` |
| `AM2-40::ma2:thm:general-stokes` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `AM1-30::ma1:thm:newton-leibniz` | 2 | `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex` |
| `AM2-30::ma2:thm:multiple-fubini` | 1 | `chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex` |
| `AM2-40::ma2:ex:stokes-fundamental` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `AM2-40::ma2:thm:green-circulation` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `AM2-40::ma2:thm:classical-stokes` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `AM2-40::ma2:thm:gauss-divergence` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `AT-09::def:de-rham-cohomology` | 1 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` |
| `AT-09::cor:de-rham-homotopia` | 1 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` |

## Naprawy składu i rewalidacja techniczna

- Linie 1158–1159: przestawienie słów w zdaniu o znaku orientacji brzegu; bez zmiany matematyki, etykiety, formuł i zakresu; usunięto 20.94624pt overfull.
- Linie 428–434: przesunięcie etykiet v styczny i p względem grotu i konturu dysku, bez zmiany strzałek i podpisu.
- Linie 1378–1378: przesunięcie etykiety n_wew do wnętrza otworu, bez zmiany wektora lub podpisu.

Sprawdzono diff: jedna korekta kolejności słów (ten sam znak i odsyłacz), trzy zmiany pozycji etykiet TikZ (wektory, groty, orientacje, podpisy i kotwice bez zmian). Wynik: niezmienność merytoryczna potwierdzona; zachowano wcześniejszy E3/DG-01 i DK-01 bez nowego audytu.

## PDF — izolowany skład z DG01–04

Użyto kanonicznego preambułowego wzorca `books/pl/differential_geometry_and_topology.tex`, pozostawiono listingi i zastąpiono listę wejść pięcioma dokładnymi kandydatami. Lokalny plik główny SHA-256 `d0e8381a61d21a4df0db6e5aee1f1211209bde76dd878b33de51d994eb471851`. TeX Live 2025/dev Debian; obejście lokalnego braku bazy plików TeX przez jawne ścieżki TEXMF, istniejący format i mapę fontów; bez zmian repozytoryjnej konfiguracji.

- Końcowy czysty skład: `latexmk -pdf -g -interaction=nonstopmode -halt-on-error -file-line-error candidate.tex`, 2 przebiegi, kod 0.
- 150 stron z kontekstem, DG05 strony **135–150 (16 stron)**. PDF 1364499 bajtów, SHA-256 `ea53a8525ee694ea35f1e41f28fad1cd96dad515b4a059bc0c317f1311eb3507` (lokalny artefakt testowy, nie produkcyjny PDF); po wznowieniu dokładny hash odzyskanego pliku potwierdzony.
- Końcowy log: **0 overfull w całym składzie, 0 underfull DG05**, 5 znanych underfull i 2 ostrzeżenia float w kontekście DG01–04. Cztery wcześniej znane odsyłacze w izolowanym kontekście (log: strony 12, 12, 84, 90; ekstrakcja PDF ostatni na 91):
  - `sec:kolnierz-15` → TD-04.
  - `sec:uchwyt-morse-17` → TD-06.
  - `thm:poincare-hopf-16` → AT-11.
  - `thm:holonomia-lokalny-produkt` → DG-11.
  Brak nowych nierozwiązanych odsyłaczy DG05.
- Automatycznie: wszystkie 150 stron sprawdzone pod kątem pustych stron, tekstu poza stroną i znaków nierozwiązanych odsyłaczy; tylko znane cztery znaki zapytania w kontekście. 0 anomalii DG05.
- Wzrokowo: 16/16 stron DG05 w arkuszach kontrolnych, 3/3 rysunki na stronach 139, 145 i 149 w powiększeniu 1,7×. Po ostatniej poprawce rysunków wszystkie strony DG05 porównano pikselowo z poprzednim składem: zmieniły się tylko 139 i 149; obie obejrzano ponownie w powiększeniu. Bez kolizji etykiet, obcięć i przepełnień.

## Przekazanie centralne — routing

19/19 starych jednostek DG10-u13–u31 rozliczone: 15 fizycznie w DG05, 4 wyniki klasyczne kanonicznie w AM2-40. Zachować fizyczne etykiety DG05, nie powielać klasycznych twierdzeń ani pełniejszego AT09. Cztery aliasy historyczne do aktywacji centralnej:

| Dawna etykieta DG10 | Cel |
|---|---|
| `cor:stokes-ftc` | `AM2-40::ma2:ex:stokes-fundamental` |
| `cor:stokes-green` | `AM2-40::ma2:thm:green-circulation` |
| `cor:stokes-curl` | `AM2-40::ma2:thm:classical-stokes` |
| `cor:stokes-gauss` | `AM2-40::ma2:thm:gauss-divergence` |

- W zamrożonym DG01 pozostają 3 wystąpienia kwalifikowanych odsyłaczy `DG-10::thm:orientacja-atlas-forma`, `DG-10::sec:formy-orientacja`. Centralny resolver powinien zachować aliasy do równych fizycznych etykiet DG05; nie zmieniamy DG01.
- AT09 linia 3212 (na przypiętym blobie) używa `cor:stokes-green` w kontekście Fubiniego i części miary zero. Przy integracji uzgodnić to z właścicielem AT09 jako odsyłacz do `AM2-30::ma2:thm:multiple-fubini`, nie automatycznie do twierdzenia Greena; nie zmieniamy AT09.
- Dawna etykieta rozdziału `ch:formy-de-rham` wymaga centralnego rozdzielenia DG04/DG05/AT09. Kohomologia i dowód de Rhama kanonicznie AT09.
- Otwarte centralnie: formalne E3, DG-01, DK-01; docelowy routing, rzeczywisty resolver, bramka regresji, docelowy CI/PDF, rejestry i aktywacja. Właściciel DG nie ponawia odebranych zakresów wyłącznie z powodu ruchu HEAD.

## Następny etap

DG-06 — metryki, długość i miara na rozmaitościach (stary DG11), złożenie po porównaniu istniejącej pełniejszej treści w innych skryptach. DG01–05 pozostają zamrożone, z przekazaniem centralnym.
