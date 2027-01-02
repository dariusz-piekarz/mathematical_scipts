# AZ2-07 — przygotowanie materiałowe (31.12.2026)

- Właściciel: AZ2-owner, wyłączny przydział treści AZ2-07. Szkic `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex`; przyszła ścieżka aktywna `chapters/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex`, nie została utworzona.
- Baza rozpoznania `70734567d7c6ca9f830f527cf715673ee0c59fda`, rodzic zapisu `aaaae9b528956397f7a8fcaf4a399953d3b42faf`.
- Źródło: `0d75be5dfc9f26774df1532c10af8050bb56efeb` (1240 wierszy). Etap przygotowawczy, bez formalnego awansu statusów.

## Rozpoznanie i granice zakresu

Przejrzano aktywny katalog, drzewa archive (48 wpisów), sources (885), drafts (351) na bazie rozpoznania oraz wskazane w planie rozdziały AT-09/26/29, AZ1-19/20, PDE-09/10/11/15/18, DG-10/11/14. Sprawdzono aktualną mapę podziału DG/TD. Ogólnowymiarowy Hodge należy do planowanego DG-15 (R28); obie kopie archiwalne R28 (sources/pl/dg_td_split_2026_12_16/raw/mixed/R28-28-hodge-bochner.tex i sources/pl/differential_geometry_review_2026_12_16/tex/rozdzialy/28-hodge-bochner.tex) mają wspólny blob `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc`. R28 thm:hodge-analytic-input przyjmuje alternatywę eliptyczną jako zewnętrzny wynik dla laplasjanu de Rhama; nie dowodzi kontraktu dla operatora Dolbeaulta na dowolnej holomorficznej wiązce liniowej. Nie przejmujemy materiału ogólnowymiarowego DG, Bochnera, Diraca i zastosowań 4D. AT-26 thm:kahler-hodge-xiv (`d7059bf199e2bb5bced28e132ea949f5a1e2d832`) przyjmuje analityczną teorię Hodge'a/Dolbeaulta; AT-29 (`ac0921177ecef4226a4d743050a5bea0c6f80c8c`) dotyczy topologii odmian projektowych. Nie używamy tych wyników jako dowodu eliptycznego. PDE-18 thm:pde18-compact (`8fd785809bcef8aa17d870f1ea2c612b15e2547a`) dotyczy problemu na obszarze euklidesowym z odpowiednią dziedziną operatora, więc nie przenosimy go bez uzasadnienia na zamkniętą powierzchnię. Wykorzystujemy wyłącznie potrzebne lokalne kontrakty PDE, dowodząc przejścia przez skończony podział jedności i regularność w mapach. Nie zakładamy algebraiczności, RR, dualności Serre'a ani identyfikacji kohomologii snopowej.

## Przygotowane sekcje
1. Metryki zgodne ze strukturą zespoloną, gwiazda Hodge'a, lokalne znaki i skalowanie konforemne.
2. Sprzężenie i energia, Sobolew dla wiązek, Rellich, Poincaré z warunkiem średniej zero, Poisson (Lax–Milgram i rzeczywisty bootstrap z przypadkiem krytycznym d=p=2 i przejściem do p=4).
3. Rozkład rzeczywistych form stopnia pierwszego, harmoniczny przedstawiciel, `g=dim_C H^0(X,K_X)` (bez RR).
4. Dolbeault dla wiązki liniowej, gładka metryka hermitowska, formalne sprzężenie i symbol główny.
5. Oszacowanie H1, regularność ze słabego L2, domknięty obraz, skończoność jądra i kowymiaru, alternatywa Fredholma, rozkład gładki, rozwiązywalność laplasjanu Dolbeaulta, harmoniczne przedstawiciele ilorazu.

Nie dodano opcjonalnych przykładów, nowych tematów ani ilustracji. Rachunek trywialnej wiązki kontroluje konieczną zgodność znaków i czynnika 1/2.

## Bezpośrednie zależności na rodzicu
| ID | Ścieżka | Blob | Odbiór |
|---|---|---|---|
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | szkic AZ2, zakończony merytorycznie, centralny odbiór otwarty |
| AZ2-05 | `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` | szkic AZ2, zakończony merytorycznie, centralny odbiór otwarty |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` | DG-01 verified, E3 zgodne blobowo |
| AZ1-19 | `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex` | `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` | DG-01 verified, E3 zgodne blobowo |
| PDE-09 | `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex` | `0fb2754a2a64fb4d228723b5bdc815123e985af9` | DG-01 verified, E3 zgodne blobowo |
| PDE-10 | `chapters/pl/partial_differential_equations/10-zanurzenia-i-zwartosc-sobolewa.tex` | `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` | DG-01 verified, E3 zgodne blobowo |
| PDE-11 | `chapters/pl/partial_differential_equations/11-metody-wariacyjne-i-twierdzenie-laxa-milgrama.tex` | `01f8fd1a5bbd18375fb399d50c3dbf0692009bf8` | DG-01 verified, E3 zgodne blobowo |
| PDE-15 | `chapters/pl/partial_differential_equations/15-regularnosc-sobolewa-rozwiazan-eliptycznych.tex` | `a6c756e96986936c2b1ad8071a3bba96c4f778ac` | DG-01 verified, E3 zgodne blobowo |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` | szkic AZ2, zakończony merytorycznie, centralny odbiór otwarty |
AZ2-06 (bez bezpośredniego nowego odsyłacza, warunek ciągłości materiału): `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6`; definicja wiązki holomorficznej bezpośrednio pochodzi z AZ2-05. Pozostałe źródła AZ2 niezmienione.

## Tanie kontrole przygotowania
- 5 sekcji, 4 definicje, 4 stwierdzenia, 3 lematy, 5 twierdzeń, 2 wnioski, 14 dowodów. 0 nowych środowisk przykładów. Liczniki nie są dowodem odbioru.
- 24 unikalne etykiety, 24/24 wystąpień lokalnych, 29/29 kwalifikowanych, 25 odrębnych celów sprawdzonych statycznie w 9 źródłach na rodzicu.
- Parser lexical-0.2 (scan szkicu, nie ekstrakcja z aktywnego katalogu): 71 segmentów, 47281/47281 znaków pokrytych, 0 diagnostyk, self-test 21/21. Terminologia i mapy: 0 naruszeń; standardy matematyczne: 0 kandydatów po dopisaniu dziedzin całek. Nie jest to dowód semantycznego pokrycia.
- W porównaniu od bazy rozpoznania do rodzica 20 równoległych commitów (ANI1/ANI2/DG/TD); plan AZ2 oraz wskazane źródła niezmienione; zachowujemy zmiany innych właścicieli. Zmiany wspólnego parsera/katalogów ANI sprawdzono na poziomie zakresu, wykorzystany prefiks PDE/TOP potwierdzony w bieżącym parserze. Katalog i rejestry ponownie odczytano na rodzicu, nie nadpisujemy ich.

## Stan i następny krok
Przygotowanie kompletne w zaplanowanym zakresie; nie przeprowadzono jeszcze audytu naprawczego, E3/DG-01 ani DK-01. CI, finalny resolver i PDF nie uruchamiane na tym etapie, brak aktywacji i zmian AZ2-01–06. Otwarta bramka centralna routingu AZ2 pozostaje udokumentowana w odbiorze AZ2-06. Nie rozszerzać zakresu do AZ2-08 przed wykonaniem lokalnych odbiorów AZ2-07.

**Następnie:** jeden audyt naprawczy całego AZ2-07 na blobie `0d75be5dfc9f26774df1532c10af8050bb56efeb`, w szczególności regularność słaba, oszacowania i kontrakty sprzężeń, rozkłady oraz wymiar rodzaju.
