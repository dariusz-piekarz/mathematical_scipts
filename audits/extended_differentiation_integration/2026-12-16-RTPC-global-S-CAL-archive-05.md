# RTPC global S — etap 5: rozliczenie archiwum CAL (16.12.2026)

Baza: `b5d528f814ca4cbf7752d6ec8752965529f15379` (ITER6). Kontynuacja [etapu 4](2026-12-16-RTPC-global-S-owner-interface-04.md). Tryb skrócony zgodnie z AGENTS.md; bez ponawiania odebranych R3/S3, E3/DG-01, PDF ani resolvera. Zmiana wyłącznie dokumentacyjna.

## 1. Źródła i rzeczywiści właściciele

Odczytano wszystkie 17 historycznych plików `chapters/pl/integration_theory` z rodzica commitu usuwającego źródła CAL: `c8b4bbb8fc50964502939cdfbc66ca2c4ec07766` (usunięcie: `eaf97e548cf05904625972b0bc7b041160531597`). CAL-12–14 były już wtedy skrótami z odsyłaczami; pełną treść odzyskano odpowiednio z rodziców commitów wycofujących ich ciała: `81c646cdc6d6648693bf569492a33a4a21254893`, `cb49d4d3dd91b92f50baee43cf4d416b7032cef9`, `5b49685d89e2444baadaedbb1193de9a3034217d`. Porównanie z historycznym raportem wycofania z 27.11 oraz rzeczywistymi aktywnymi plikami RTPC-01–29 i wskazanych właścicieli AM1/ME/GMT/FA, nie z dawną numeracją.

| Rozdział archiwalny | Odnalezione etykiety | Bieżące fizyczne źródła (liczba etykiet) | Blob archiwalny |
|---|---:|---|---|
| CAL-01 | 10/10 | AM1-30 (9), AM1-20 (1) | `bbd4f9b5828eb81ccf1c4c23fc037a3dfcb8c4a3` |
| CAL-02 | 16/16 | AM1-30 (14), ME-08 (1), AM1-36 (1) | `63388a21e4c53d454d080dac73ec78fc43862da7` |
| CAL-03 | 18/18 | RTPC-09 (16), RTPC-03 (2) | `19eae5615ff18a3416fcff55b72f03ecb6ca0d36` |
| CAL-04 | 43/43 | RTPC-04 (29), RTPC-12 (14) | `a795e1e1f774ccd66004677a953da2ed02043931` |
| CAL-05 | 9/9 | RTPC-07 (9) | `b0786afdf955279dc0cda6ecaa0b46020eb3f71a` |
| CAL-06 | 41/41 | RTPC-11 (41) | `638a35508e628fbb6871cbaf52bd2d438beab57a` |
| CAL-07 | 15/15 | RTPC-05 (13), RTPC-03 (2) | `2b3921a085052b346565863eaa5dc880f445e51d` |
| CAL-08 | 32/32 | RTPC-03 (3), RTPC-06 (27), RTPC-05 (2) | `b1820e73e765b7a545180dfc3d75858e49fdb42d` |
| CAL-09 | 28/28 | RTPC-01 (4), RTPC-08 (18), RTPC-03 (2), RTPC-06 (1), RTPC-12 (3) | `674c2fb220817cb87b6ac3169a5e72bbb0c49b18` |
| CAL-10 | 40/40 | AM1-36 (1), ME-04 (1), ME-16 (1), RTPC-11 (3), ME-17 (6), ME-02 (1), ME-18 (3), GMT-02 (2), GMT-03 (22) | `7db8ccbe3dc2c2876d5788e0f4f33c3b9fc53ee4` |
| CAL-11 | 18/18 | ME-07 (1), ME-08 (17) | `6cbcad5f48ece55bc13babe4be153922b3690eef` |
| CAL-12 | 23/23 | RTPC-13 (23) | `2d2461bdf49c4cc9ff09d375034a156158bceb68` |
| CAL-13 | 44/44 | ME-20 (17), ME-21 (23), FA-12 (1), RTPC-13 (3) | `1e6bf8566c7921a2c528f7265ed3d01b7169adc6` |
| CAL-14 | 37/37 | ME-23 (37) | `dfc217fcb1029832a16b08400bf3093bc55a6698` |
| Razem | 374/374 | RTPC 215, AM1 26, ME 108, GMT 24, FA 1 | |

W tych zweryfikowanych źródłach istnieje dokładnie jeden fizyczny cel każdej z 374 różnych etykiet (zero braków i powtórzeń w badanym zbiorze). Nie jest to ponowny produkcyjny resolver ani dowód równoważności każdej treści. Nie przywracać starej numeracji ME-25/26/32 ani AM1-38–43: etykiety są dziś własnością m.in. GMT i RTPC. CAL-01: początkowo brakujący cel `ma1:ex:thomae` rzeczywiście istnieje w AM1-20, nie AM1-19 (blob `2839b704e2d8d2138ff56fd04b32c1c19b8597c7`).

## 2. Kontrola jakościowa wybranych treści bez etykiet i przepisanych argumentów

Przesiew pięciowyrazowymi ciągami po usunięciu składni TeX i komentarzy, dla akapitów od 35 słów, wskazał fragmenty o niskiej podobności tekstowej. Nie traktować podobieństwa jako matematycznego dowodu migracji. Następnie odczytano konkretne odpowiedniki istotne dla RTPC:

- CAL-00: RTPC-04, w. 16–56, zawiera rozróżnienie L^1 od konkretnych funkcji, warunki rzeczywiste/zespolone, skończoność wartości, dopuszczenie +∞ w teorii Lebesgue'a, definicję pierwotnej KH, słownictwo i podział znaczony. Funkcja Dirichleta jako przykład różnicy klas jest w RTPC-05, w. 289 i RTPC-12, w. 410–418; nie tworzyć odrębnego rozdziału konwencji.
- CAL-04: nieetykietowany przykład wspólnego skoku H=chi_[c,b] i całki z H względem H znajduje się w RTPC-11, w. 230–234, wraz z cechowaniem i porównaniem RS; poprawki skokowe mają odrębne twierdzenia. Dowód granic porządkowych nie został utracony, lecz sprowadzony w RTPC-12, w. 309–345, do przypadku KS z integratorem identycznościowym, a następnie do AC i wahania różnicy pierwotnych. Przykłady konieczności założeń w. 349–357.
- CAL-06: definicja regulowania i dowód kryterium jednostajnej aproksymacji funkcjami schodkowymi w RTPC-11, w. 19–24 i 137–158 (w tym niezależność wartości w węzłach).
- CAL-07: przykłady właściwych inkluzji w RTPC-05, w. 289, RTPC-08, okolice w. 760 (rodzina potęgowa, w szczególności wykładnik 1/2), RTPC-12, w. 410–425; bezpośrednia inkluzja Riemann–McShane i argument o wolnych znacznikach w RTPC-05, w. 33–42 i 161. Nie dublować.
- CAL-08: rozcięcie przedziału na część o końcach w E i odcinki przy lukach znajduje się w RTPC-06, w. 133–145 (przedłużenie AC) oraz w. 254–265 (wzmocniony argument kontroli oscylacji). Przepisany dowód nie wymaga odtwarzania starej kolejności.
- CAL-12: konstrukcja miary, jedynka, ciągłość porządkowa oraz rozwinięcie funkcjonału przez półnormę Daniella w RTPC-13, w. 43–65, 147–175 oraz 355–376. Wszystkie 23 etykiety mają fizyczny cel w RTPC-13.
- CAL-15: ostatnie źródło przed wycofaniem (blob `4602911a7a07cb3ae2fe29e21050c97c2a471f5b`) było wyłącznie zapowiedzią, bez matematycznych jednostek do migracji. Dzisiejszy RTPC-15 jest już samodzielnym aktywnym rozdziałem; w. 354–365 wyraźnie zachowują ideę kontroli stosunku brzegu do objętości i ograniczenie zakresu wyniku. Nie otwierać ponownie prac nad tym tematem z powodu historycznej zapowiedzi.
- CAL-16: pięć pozycji bibliograficznych (Saks, Gordon, Fonda, Tvrdý, Kubota) fizycznie obecnych w RTPC-12, w. 498–507; wskazania właścicieli Riesza–Markowa–Kakutaniego, Haara i Daniella–Stone'a są zaktualizowane w w. 508–515. Dawny status dowodów pozostaje świadectwem historycznym.

Wniosek tej partii: nie znaleziono konieczności duplikowania ani reaktywacji materiału CAL w RTPC w sprawdzonych interfejsach. Licznik etykiet CAL zamknięty. Przesiew nie jest pełnym dowodem równoważności wszystkich nieetykietowanych akapitów CAL-01–14, zwłaszcza w skryptach innych właścicieli; rozliczenie tych pozostałych kandydatów nie oznacza obowiązku ponawiania audytu całej matematyki.

## 3. Otwarte

- Globalne S nadal otwarte: graf zależności niejawnych (odróżnić zależności dowodowe od odsyłaczy i relacji tematycznych), pozostałe archiwalne źródła AM2/FA i rozstrzygnięcie wskazanych w etapie 4 kandydatów dotyczących całek Riemanna i rachunku w przestrzeniach Banacha.
- Dotychczasowe świadectwa techniczne 29/29 pozostają bez ponawiania: niniejsza zmiana nie dotyka plików TeX, manifestów ani resolvera. Nie nadano globalnego S PASS i nie zmieniono rejestrów.
