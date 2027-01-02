# AM1 — jawny graf zależności i interfejsy (11.12.2026)

Właściciel AM1-DK01-R3S3-2026-12-09. Migawka odczytu d0aecc279335a76992faa297ed036692dffd1de3; migawka zapisu 9d30c545258188339909bac8307fb74562778b66. Zgodność zakresu sprawdzona przed zapisem. Podstawa: raporty 01–04, AGENTS.md §5.1 i §7. Bez ponawiania odebranych E3/DG-01.

## Skan wszystkich źródeł

Trzy odczyty 37/37 plików z przypiętego commitu. Usunięto komentarze i rozpoznane środowiska verbatim/listing/minted. Skan makr ref, eqref, autoref, pageref, nameref, cref, Cref, atlasref oraz etykiet i środowisk proof. Nie uruchomiono TeX ani produkcyjnego ekstraktora jednostek.

| Zakres | Etykiety | Odsyłacze | Środowiska proof | Odsyłacze w proof |
|---|---:|---:|---:|---:|
| 01–12 | 265 | 295 | 159 | 176 |
| 13–24 | 259 | 418 | 148 | 230 |
| 25–37 | 276 | 507 | 145 | 289 |
| Razem | 800 | 1220 | 452 | 695 |

Wyniki zgodne z raportem 02 (1197 zwykłych + 23 kwalifikowane). Wewnątrz partii bez duplikatów etykiet, porównanie celów między partiami i rozpoznane importy RTPC. Z odczytanych map wewnętrznych i zewnętrznych zestawiono 157 unikatowych krawędzi między rozdziałami AM1, kierunek używający -> wykorzystywany. Silnie spójna składowa rozmiaru 24: 06,07,08,09,10,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,36. Nie jest to cykl dowodowy; graf obejmuje wszystkie rodzaje odsyłaczy i nie reprezentuje pełnego grafu jednostek.

Osiem krawędzi wyprzedzających:
- 06 -> 18,26: w.236 zapowiedź wersji Bernoulliego dla wykładnika rzeczywistego; w.248 samodzielny przykład metryki supremum, zapowiedź teorii.
- 09 -> 19: w.549 jawna zapowiedź logarytmicznej wersji Bertranda, dowody nie używają logarytmu.
- 18 -> 21,22,30: w.895 przykład Bernsteinowski nie używa pojęcia pochodnej; w.906–910 zapowiedzi wyników o różniczkowaniu i całkowaniu wyraz po wyrazie, jawnie niewykorzystywanych w rozdziale.
- 23 -> 30: w.457–458, ma1:thm:ck-initial-data-isomorphism używa ma1:thm:riemann-fundamental do iterowanego całkowania funkcji ciągłych. Odczyt twierdzenia AM1-30 od w.325: dowód z addytywności, oszacowania, liniowości i ciągłości f, bez użycia izomorfizmu danych początkowych.
- 30 -> 36: w.229 zapowiedź związku Jordana i Lebesgue'a.
W samym AM1-35 w.648 odsyłacz do ma1:thm:ei-ci-euler-constant jest po zdaniu kończącym dowód ma1:thm:si-ci-asymptotics; oszacowanie x^2/4 i istnienie c_0 nie korzystają z identyfikacji stałej. W pozostałych rozpoznanych odsyłaczach w proof wewnętrzne cele są wcześniejsze. Nie utożsamiać kolejności wystąpień etykiet z formalnym grafem logicznym: własne etykiety, odsyłacze wewnątrz argumentu, definicje i zależności bez makra ref wymagają odrębnej klasyfikacji. Nie stwierdzono cyklu dowodowego w zbadanych krawędziach wyprzedzających; nie nadano pełnego S.

## Interfejsy miarowe

- ME-08 (f3b6b0a687891c507585dabd9738ef8acad83c7b), thm:riemann-to-lebesgue używa kryterium Darboux z AM1-30, a nie późniejszego przykładu niezupełności normy całkowej AM1-30. Historyczny alias AM1-29::ma1:thm:darboux-criterion -> AM1-30::ma1:thm:darboux-criterion sprawdzony w qualified_label_aliases. Zbieżność monotoniczna prawie wszędzie (thm:mct-ae) oparta na wersji punktowej i niezmienniczości całki po zmianie na zbiorze zerowym. AM1-30 w.693,708 używa tych wyników w końcowej części rozdziału, nie w dowodzie kryterium Darboux.
- GMT-02 (3cc5e673bc5ea8f56ccdfecd205765d024695342), thm:FTC-lebesgue-25 -> RTPC-02::rtpc:sec:lebesgue-primitive -> GMT-02::thm:lebesgue-diff-25. Ostatnie twierdzenie (w.118) opiera się na nierówności słabego typu, aproksymacji przez funkcje ciągłe o zwartym nośniku i lokalizacji, nie na twierdzeniu FTC.
- RTPC-02 (5bcae09bb49b6c55e7aed0d36e53b965bc248471) dowodzi F'=f p.w. przez punkty Lebesgue'a i bezwzględną ciągłość przez małość całki modułu. Zapowiedź odwrotnego kierunku RTPC-03 nie jest przesłanką.
- RTPC-03 (8e17a40b15e2d5a461a8f089388c51553dfbc8e2), rtpc:thm:ac-lebesgue (w.41): rozkład przez wahanie, konstrukcja miar Stieltjesa ME-04, GMT-02::thm:cdf-derivative-25, RN ME-18, FTC GMT-02. W GMT-02::thm:cdf-derivative-25 (w.356) kierunek AC -> absolutna ciągłość miary dowiedziony pokryciem zbiorów zerowych otwartymi przedziałami, wyraźnie bez twierdzenia o całkowaniu pochodnej dowolnej funkcji AC. Nie ma krawędzi zwrotnej do kryterium RTPC-03. AM1-36 w.433 stosuje te kanoniczne wyniki do rzeczywistych funkcji na przedziale; końce mają miarę zero.
- ME-13 (29a2ddd208d01b7a28d6fb8083b9cc0426d092c4), thm:change-variables-13 w.231: hipoteza C^1 dyfeomorfizmu na otwartych zbiorach oraz wzór dla nieujemnych mierzalnych funkcji. AM1-36 w.448 stosuje d=1, jakobian |phi'|, do modułu dla równoważności całkowalności, a następnie do części dodatniej i ujemnej. Sprawdzono interfejs i główne wejścia dowodu, nie ponawiano pełnego audytu ME-13.

Pozostałe 17 kwalifikowanych celów i 4 importy rozliczone w raporcie 02; AA-11/19 i LST-25/28 zgodnie z raportami 02–03. Nie deklaruje się pełnego grafu wszystkich niejawnych zastosowań w całej bibliotece ani ponownego odczytu 452 dowodów.

## CI i następny krok

Run 48737906567, job 149822743181, HEAD d0aecc279335a76992faa297ed036692dffd1de3: 119 nierozstrzygniętych z 284 kandydatów, zero REVIEW/ERROR dotyczących aktywnych źródeł AM1. Potwierdzenie 26 indywidualnych rozstrzygnięć. Cały globalny workflow FAIL. AM1 validation 48737918067 skipped. Formalne S/CI/PDF 0/37, E3/DG-01 historyczne 37/37. Nie zmieniano źródeł ani rejestrów audytowych.

Następnie: domknąć klasyfikację istotnych niejawnych zależności i pozostałe interfejsy definicyjne na podstawie wcześniejszych dowodów, uruchomić repozytoryjne walidatory rejestrów, CLI/listingi oraz właściwe końcowe CI AM1/PDF i potwierdzić produkcyjny resolver na zgodnych wejściach. Nie powtarzać odebranych audytów.
