# AT-22 — odbiór techniczny i formalny E3/DG-01 (2026-12-07)

Źródło: chapters/pl/algebraic_topology/22-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex, blob 3c55da6df36a944563cca8e8e77038bf7100930b. Stan gałęzi sprawdzony na 32974119c1c1acd7a31e9b683961d1b5f85e1a69. Wszystkie zależności zgodne z udokumentowanymi odczytami:
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex: 2370b297ad4a2e0351d371fddbe26125bbf408d0
- chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex: 40218103c524744bd32c689e0683157b5c946efe
- chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex: 9e698f0e829b11a97293b3936d0edff6d6e166d7
- chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex: 739627de81c28127018f6d79883524c405fc19b5
- chapters/pl/algebraic_topology/23-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex: 95b80c92f86eac68bd56c275e558904f7515cb4e (tematyczny)
- chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex: 05d1387d7a72b8376d9bed945b36e469bd276824

## Dowody merytoryczne
Wykorzystano udokumentowane pokrycie sekcji 1–8 z raportów scoped-stabilization-01, stabilization-02 i skeptical-repair-01 (2026-12-06) oraz dwa czyste odczyty i sceptyczne potwierdzenie poprawionego kroku 4: skeptical-repair-stabilization-01, skeptical-repair-stabilization-02, skeptical-repair-confirmation-01. Odczyty lokalne nie są nowymi pełnymi odczytami całego rozdziału; pozostały zakres zachowany na podstawie porównań z raportów. Raport technical-repair-01 z 2026-12-07 dokumentuje równoważność blobów 98577173395ca0b5fba95e0446eeabc497496173 i 3c55da6df36a944563cca8e8e77038bf7100930b po pojedynczej korekcie językowej. Nie zerowano stabilizacji. Inwentaryzacja obecnego źródła: 6 środowisk proof, 10 środowisk przyklad, 2 listingi, 14 etykiet; rachunki w tekście i przypadki brzegowe objęte wcześniejszymi odczytami. Nie powtarzano stabilnych audytów.

## Odbiór techniczny
- CI 47767827127, commit 802cb4c7954c1083e3a24b4c04d66b901096c175: oba zadania success. Log job 146457004695 potwierdza 16/16 regresji, zgodność stylu listingów, 31 klatek AT-21, 41 klatek FloatSlider AT-22 (nośnik, znak, całka, plateau i wartości skrajne) oraz 8 klatek IntSlider AT-22 (orientacja i kolory brzegu, liczba krawędzi wewnętrznych). Uruchomiono rzeczywiste listingi z ipywidgets i Matplotlib Agg; nie jest to test przeglądarkowy.
- Job 146457004993: potrójna kompilacja, stabilne odsyłacze i brak overfull boxes, artefakt 16037650742. Bramka notacji i terminologii 47767827108 PASS.
- Wizualny odbiór 17 stron AT-22 (356–372) udokumentowany w technical-repair-02, artefakt 16014792669, commit 7a7c4ecd3d714315eff83aaa3376680a22026099. Porównania GitHub 7a7c4ec -> 802cb4c -> 3297411: brak zmian źródeł i wejść kompilacji AT; różnice workflow dotyczyły wyłącznie listingów. Pozostałe zmiany to raporty, rejestry i plany innych skryptów. Utrzymano wcześniejsze oględziny, nie deklaruje się nowych oględzin nowego artefaktu.

## Rozliczenie bramek globalnych
Ponownie sprawdzono logi wcześniejszych przebiegów: globalny AT 47714440037 (job 146287321465) 198 błędów i 6 ostrzeżeń, brak wskazań AT-22; cross-volume 47714439512 (job 146287319636) jedna asercja metryki nakładania 0.249 > 0.4 niezaliczona, kompilacja AG PASS. Aplikacja 47714439421 (joby 146287319666 i 146287320003) 32 niepowodzenia na każdym systemie, brak FAIL/ERROR w module test_topology_chapters_21_22; osobny reader UI niezaliczony. Nie uznano tych przebiegów za PASS, nie zmieniono progów ani testów. W nowym przebiegu właściwym AT-21–22 oba zadania PASS. Tak jak dla AT-21 (raport technical-acceptance z 2026-12-06), lokalne zaliczenie nie stanowi globalnego odbioru AT ani aplikacji; usterki pozostają dla właściwych zakresów i globalnej bramki. 

## Decyzja
E3 i DG-01 lokalnie dla AT-22 na wskazanym blobie. Zaktualizowano trzy rejestry z istniejącymi dowodami. Nie zmieniano źródeł, listingów, przykładów ani rysunków. Globalny odbiór AT pozostaje otwarty. Następny zakres: AT-23, kohomologia snopów z nośnikami i podstawy dualności Verdiera.
