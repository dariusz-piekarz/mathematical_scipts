# RTPC-02–04 — skrócony audyt i przekazanie do wspólnego odbioru (16.12.2026)

Baza produkcyjna 73e928ede77e86017a65f3ac79f46e65ea6caa2b; przydział RTPC-short-01-16-2026-12-16, bieżąca partia 02–04. AGENTS, standardy DG-01/E3/DK-01, matematyczne CI, plan globalny, rejestry i historyczne raporty odczytane; procedura skrócona zgodnie z decyzją użytkownika z 15.12: audyt naprawczy, jeden odbiór E3/DG-01, jeden R3/S3. Dotyczy istniejącego materiału; nie dopisywano nowych wyników ani przykładów, nie odtwarzano fikcyjnych stabilizacji. Historyczny audyt MA1 — final_control_07_kh_mcshane.md i kontrola migracyjna 2026-12-04-spojnosc-01-08.md stanowią dowody pomocnicze, nie samodzielny PASS na nowych blobach. Brak lokalnego checkoutu repozytorium: odczyt przez przypięte bloby i kontrola statyczna równoważna sprawdzeniu sekcji, nie produkcyjny CLI.

## Audyt naprawczy
### RTPC-02
`chapters/pl/extended_differentiation_integration/02-rozniczkowanie-a-teoria-miary.tex`: `5bcae09bb49b6c55e7aed0d36e53b965bc248471` → `51595165475d39d5a2afc25369abdfaa18edacc3`.
- jawne rozróżnienie klasy L1 i konkretnej funkcji
- typ F, zakres przyrostów
- typ g i konwencja kul
- jawne przypomnienie miary n-wymiarowej

### RTPC-03
`chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex`: `8e17a40b15e2d5a461a8f089388c51553dfbc8e2` → `0290f3f5869c016a050375b8bacdf0b34ce5da17`.
- jawny kontekst końców i dziedzina oscylacji
- typ miary przed użyciem i jawny zakres kwantyfikatora
- uzasadnienie skończoności i dokładnej dystrybuanty
- zgodność oznaczenia właściciela z odsyłaczem
- konwencja pochodnej przed użyciem w normie
- jawny zakres E_n

### RTPC-04
`chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex`: `9341c0b1629f30630e736782dd10edd5a5bb6bdc` → `ef91be981648a81befd0deae32d5295afe212572`.
- aktualni właściciele po migracji
- typ i indeksy podziału przed użyciem średnicy
- typ w twierdzeniu Cauchy'ego
- rachunek pochodnej na brzegu i konwencja jednostronna
- typ parametru obcięcia
- jawna dziedzina i dodatniość L przy rodzinie pustej
- dziedzina f i typ ciągu
- dokładny odsyłacz do kryterium Lebesgue'a
- uzasadnienie wartości log 2 bez przesłanki spoza rozdziału
- dodatni błąd i dziedzina F w lemacie Saksa–Henstocka
- jawne wskazanie właściciela AM1-30 przy historycznej etykiecie

## DG-01/E3: odbiór dowodów, tekstu ciągłego i przykładów; R3/S3: kompletność

### RTPC-02 — trzy sekcje
| Jednostka | R3 | S3 | DG-01/E3 — uzasadnienie / sprawdzenie danych |
|---|---|---|---|
| §2.1: różniczkowanie pierwotnej Lebesgue’a | PASS | PASS | Punkt Lebesgue’a i przyrost h obu znaków; przedział symetryczny zawiera przedział przyrostu; współczynnik 2. Klasa L1 i konkretny reprezentant, a,b, F:[a,b]→R, λ1, h lokalny. |
| §2.1: bezwzględna ciągłość | PASS | PASS | Rozłączne przedziały z pomijalnymi końcami, obcięcie |f|, całka z ogona <ε/2, M dodatnie. Skończona rodzina, suma długości i próg ε/(2M) związane. |
| §2.2: pochodna miary | PASS | PASS | Dodatnie miary Radona, rozkład względem μ, mianownik dodatni w nośniku; g nie obejmuje części osobliwej. Wymiar, g, ν_s, kula otwarta, miara wyjątkowa. |
| §2.2: Dirac | PASS | PASS | x≠0: r<|x|, iloraz 1; x=0: (2r+1)/(2r)→∞; pojedynczy punkt λ1-zerowy; atom nieodtwarzany. μ, ν, δ0 i zakres r; znaczenie λ1-p.w. |
| §2.3: Rademacher | PASS | PASS | Źródło GMT-05 ma dokładnie lokalną Lipschitzowskość i otwartą dziedzinę; nie utożsamia z pochodnymi osiowymi. n,m≥1, U⊂R^n, typ f, λ_n i sens Frécheta. |
4 jednostki teoretyczne w tekście ciągłym (dwa samodzielne uzasadnienia, dwa zastosowania), jeden przykład. Nie udawano, że brak środowisk proof oznacza brak argumentacji.

### RTPC-03 — cztery sekcje
| Jednostka | R3 | S3 | DG-01/E3 — uzasadnienie / sprawdzenie danych |
|---|---|---|---|
| ma1:kh:lem:variation-additivity / it:lem:rs-variation | PASS | PASS | Rozcięcie podziału, oba supremum, przypadek singletonu, monotoniczność Jordanowska. BV punktowo, a≤u≤c≤v≤b; V i przyrosty. |
| ma1:kh:lem:integral-ac / it:lem:integral-absolute-continuity | PASS | PASS | ME-17 cor:uniform-abs-cont-int-17 stosuje się bez skończoności μ. (X,F,μ), dodatnia miara, argument A i próg. |
| rtpc:thm:ac-lebesgue | PASS | PASS | Obie implikacje, a=b, BV z AC, V jest AC z aproksymacji wahań, G± niemalejące i AC, stałe przedłużenia; dystrybuanty i skończoność miar, GMT-02, RN na borelowskiej σ-algebrze; FTC. Typ f i F, a≤b, dokładna dystrybuanta, reprezentanci skończeni, g± i λ1. |
| ma1:thm:bv-banach | PASS | PASS | Norma, równoważność, granica punktowa i jednostajna, przejście dla skończonego podziału przed supremum; świadki H_s, odległość 2 i rozłączne kule. a<b, punktowe funkcje, nie klasy p.w., norma supremum, s<t. |
| ma1:thm:ac-banach-separable | PASS | PASS | Bijeckja z R×L1, niezależność reprezentanta, aproksymacja wymiernymi schodkowymi z regularności, oba oszacowania wahania, domknięcie i właściwość. Pochodna uzupełniona na zbiorze zerowym, norma sumy, jawne klasy, FA-12 i ME-14. |
| Uwaga Sobolewa | PASS | PASS | PDE-09 ma właściwe p i skończone końce; ciągły reprezentant jedyny, obie nierówności norm z całkowania; nie utożsamia BV dystrybucyjnego. p∈[1,∞], L=b-a>0, klasy kontra funkcje. |
| rtpc:def:acg | PASS | PASS | AC(E) z końcami w E, ACG z przeliczalnym pokryciem domkniętym. F ciągła, E⊂[a,b], rodzina i kwantyfikatory. |
| it:def:acgstar | PASS | PASS | Oscylacja silniejsza na podzbiorze; AC*=AC na całym przedziale przez osiąganie ekstremów i rozłączne wnętrza. Oznaczenia AC*, ACG*, osc zdefiniowana przed użyciem. |
| it:thm:acstar-closure-algebra | PASS | PASS | Parzyste grupy zapewniają odstęp; przybliżenia końców, oszacowanie oscylacji przez moduł ciągłości; wspólne pokrycie, iloczyn i składanie także L=0. Końce w domknięciu, skończona rodzina, normy sup, typy F,G i funkcji Lipschitzowskiej. |
| ma1:kh:thm:acg-algebra / it:thm:acg-closure-algebra | PASS | PASS | Dwa kierunki domknięcia, parzyste grupy, przyrosty, działania i stałe; składanie dla L=0 osobno. Wspólne przeliczalne pokrycie, liniowe skalary, próg długości. |
| it:thm:differentiable-acgstar | PASS | PASS | E_n pokrywa wnętrze, końce singletony; domkniętość z granicy, osc≤2n(v−u). E_n⊂[a,b], x,y jawne, n dodatni całkowity. |
| rtpc:cor:acg-inclusions | PASS | PASS | AC na jednym domkniętym zbiorze; oscylacja dominuje moduł przyrostu; nie odwracamy inkluzji. Wspólna dziedzina i ciągłość, brak nieuprawnionej ścisłości. |
12 jednostek teorii, 9 dowodów; brak samodzielnych przykładów. Rachunki H_s, przybliżenie funkcją schodkową i reprezentacja AC są częścią dowodów, nie nowymi przykładami.

### RTPC-04 — cztery sekcje
| Jednostka | R3 | S3 | DG-01/E3 — uzasadnienie / sprawdzenie danych |
|---|---|---|---|
| ma1:kh:def:kh-gauge / it:def:kh-gauge | PASS | PASS | Cechowanie dodatnie, podział pełny/częściowy, konwencja singletonu. Porządek x_i, m, znaczniki, S(f,P), otwarte otoczenia. |
| ma1:kh:lem:kh-cousin / it:lem:kh-cousin | PASS | PASS | Bisekcja, zstępujące odcinki, wspólny punkt i δ(t)>0. a<b, podział znaczący i zakres δ. |
| ma1:kh:def:kh-integral / it:def:kh-integral | PASS | PASS | ∀ε istnieje δ, wszystkie δ-drobne podziały. f:[a,b]→R, I rzeczywisty wynik. |
| ma1:kh:prop:kh-unique / it:prop:kh-unique | PASS | PASS | Minimum dwóch cechowań, Cousin, trójkąt. I,J oraz błąd. |
| ma1:kh:thm:kh-cauchy / it:thm:kh-cauchy | PASS | PASS | Oba kierunki, minima kolejnych cechowań, granica w R i dowolny podział. Jawny typ f, indeksy n,m. |
| ma1:kh:thm:kh-locality / it:thm:kh-locality | PASS | PASS | Liniowość i porządek; podział uzupełniający dla każdego podprzedziału; sklejanie i rozcięcie przy znaczniku c. Skalary rzeczywiste, a<c<b, wspólne znaczniki i konwencja przedziału jednopunktowego. |
| Stwierdzenie Riemann⊂KH | PASS | PASS | AM1-30: wszystkie drobne sumy Riemanna, cechowanie stałe δ0/2. Rozróżnione typy całek, średnica i właściciel. |
| ma1:kh:ex:dirichlet | PASS | PASS | Każdy wymierny znacznik grupowany, łączna długość ≤2δ(q_k); szereg geometryczny daje 0. Enumeracja, funkcja charakterystyczna i cechowanie. |
| ma1:kh:lem:kh-null-modification / it:lem:kh-null-modification | PASS | PASS | Rozbicie amplitud, otwarte pokrycia zerowych N_k, suma błędów; obie implikacje dla modyfikacji. Skończone wartości, k≥1, miara zewnętrzna/zupełność dla podzbiorów zerowych. |
| ma1:kh:ex:all-derivatives | PASS | PASS | Oszacowanie liniowej reszty, dwa przypadki brzegowe z ciągłości, teleskopowanie. F ciągła, pochodna we wnętrzu, skończone wartości f na końcach. |
| ma1:kh:ex:conditional-derivative | PASS | PASS | Przyrost w 0 i reguły rachunku; całka KH −1, podstawienie u=π/x², półokresy i harmoniczny dolny próg. 0<c<1, prawostronna w 0, lewostronna w 1, jawne miary całek. |
| ma1:kh:lem:kh-saks-henstock (4 etykiety) | PASS | PASS | Wypełnienie luk, lokalne błędy arbitrary η, podrodziny dodatnie/ujemne → 2ε. δ, ε>0, F na [a,b], rozłączne wnętrza, przedziały jednopunktowe pominięte. |
| ma1:kh:lem:fivefold-cover | PASS | PASS | Klasy dyadyczne, Zorn, wstrzyknięcie do Q, zachodzące wnętrza i oszacowanie środka. Rodzina przedziałów na R, L>0, interpretacja 5J; pusta rodzina. |
| ma1:kh:thm:kh-primitive-derivative / it:thm:kh-primitive-derivative | PASS | PASS | Ciągłość z jednej komórki; pięciokrotne pokrycie i SH na skończonych podrodzinach daje zewn. miarę 0; oba znaki h; mierzalność z Dini i zupełności. Błędy r=1/n, zbiór niemeasurable przed oszacowaniem, końce wyłączone. |
| Uwaga o sumach częściowych | PASS | PASS | Znoszenie znaków i oddzielne ograniczenie podrodzin, bez utożsamiania modułu sumy z sumą modułów. Jawne dwa rodzaje oszacowań. |
| rtpc:thm:kh-equiintegrable | PASS | PASS | Ustalony podział skończony, Cauchy I_n, granica sum, SH na podprzedziale; punktowa ograniczoność M_t, skończone podpokrycie → jednostajność. f_n i f o skończonych wartościach, n≥1, jedno wspólne δ, promienie zależne od t. |
| rtpc:cor:kh-uniform | PASS | PASS | Jednostajny Cauchy daje ograniczone różnice, kontrolę całki przez normę, minimum skończone i wspólne cechowanie; poprzednie n mogą mieć ∞ po prawej. Nie zakłada ograniczoności składników; supremum po x i h. |
| Tekst: nχ_(0,1/n) | PASS | PASS | Punktowa granica 0 również w 0, całki Riemanna 1; zaprzeczenie wspólnego cechowania. n dodatni, przedział (0,1/n) i dziedzina [0,1]. |
| ma1:kh:thm:kh-hake / it:thm:kh-hake | PASS | PASS | Konieczność z ciągłości; odzyskanie F z granicy i całki ogona, warstwowe δ i budżet SH, znacznik a, rozcinanie i teleskopowanie. a<b, c_n maleją do a, J_n, punkt b, f(a) dowolne skończone. |
| Przykład szeregi | PASS | PASS | Całki po I_n i uciętych warstwach, oba kierunki Hake, |f|, kryterium Riemann ME-08, suma alternująca przez skończoną geometryczną i resztę. a_n∈R, f:[0,1]→R, n≥1, c∈I_n, przedziały półotwarte. |
| Przykład 1/x | PASS | PASS | Rozbieżny log na [c,1]; wartość główna symetryczna nie implikuje lokalnej KH. Dziedziny, c>0, skończona wartość w 0. |
| ma1:kh:tw:hk-oscylacyjne / tw:hk-oscylacyjne | PASS | PASS | Podstawienie, β, integracja przez części dla β<0, półokresy dla β≥0, moduł dla β<-1 i rozbieżność pozostałych. p∈R, q>0, x∈(0,1], ε>0, postać całek Riemanna i Lebesgue'a. |
| Przykład x^{-2}sin(x^{-2}) | PASS | PASS | p=q=2: 1≤p<q+1; podstawienie daje 1/2 całki z t^{-1/2}sin t. Funkcja z konwencją f(0)=0, zakres T→∞. |
16 jednostek teorii (w tym uwaga), 13 dowodów, 6 przykładów środowiskowych i 1 kontrprzykład w tekście ciągłym. Rysunek cechowania: znaczniki w odpowiednich komórkach, promienie symetryczne obejmują całe komórki; brak modyfikacji grafiki. Ponownie obejrzeć aktualny PDF. Bez tworzenia nowych przykładów.

## Statyczna kontrola i zależności
Odczyt wszystkich trzech zapisanych blobów zgodny bajtowo z propozycją. Sekwencje etykiet zachowane (RTPC-2: 2/2, RTPC-3: 15/15, RTPC-4: 32/32), środowiska begin/end zbilansowane. Lokalny test heurystyczny różniczek w blokach matematycznych (reguła test_rtpc_integral_notation.py) nie wykazał braków na trzech zmienionych źródłach; nie jest to pełny przebieg testów repozytorium. Nowy jawny odsyłacz ME-08::thm:riemann-criterion potwierdzony w źródle. Pozostałe etykiety i historyczne odsyłacze zachowane. RTPC-02 → RTPC-03 i RTPC-04 to zapowiedzi, nie cykl dowodowy; RTPC-03 faktycznie używa wyniku RTPC-02. 
### RTPC-2
- chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex: 16e4c983e4f6ecf1f1ce92730d8e907e961d178e
- chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex: 3cc5e673bc5ea8f56ccdfecd205765d024695342
- chapters/pl/geometric_measure_theory/05-wzor-na-pole-powierzchni-krotnosci-i-koobszar.tex: bf445bdd77cf1d3951cd06b8b33250650338dfb0
- chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex: 0290f3f5869c016a050375b8bacdf0b34ce5da17
- chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex: ef91be981648a81befd0deae32d5295afe212572
- chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex: 3d30a3f4e98962fb85c78245c078327b4952cc22
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
### RTPC-3
- chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex: 16e4c983e4f6ecf1f1ce92730d8e907e961d178e
- chapters/pl/extended_differentiation_integration/02-rozniczkowanie-a-teoria-miary.tex: 51595165475d39d5a2afc25369abdfaa18edacc3
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
- chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex: c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5
- chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex: 055bac887817f29c183970646777a497e22271d9
- chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex: e009b08a5d480c55402cbf29d717e9c74805d26a
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex: 3cc5e673bc5ea8f56ccdfecd205765d024695342
- chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex: 30091fad12a19e8bc03c3067f84f30c847e43dfe
### RTPC-4
- chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex: 16e4c983e4f6ecf1f1ce92730d8e907e961d178e
- chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex: 0290f3f5869c016a050375b8bacdf0b34ce5da17
- chapters/pl/mathematical_analysis_i/29-funkcje-pierwotne.tex: c690b2584807b5334879c991ad420415ebd14230
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b

## Stan i następny krok
Merytoryczny audyt skrócony partii 02–04 zakończony, rejestry formalne E3/DG-01 i CI/PDF pozostają otwarte. Nie przypisujemy nowym blobom poprzedniego CI/PDF 49635114186. Jeden wspólny izolowany odbiór RTPC i rzeczywistych producentów AUX AM1/FA/ME oraz resolver po przygotowaniu partii 01–16; nie kompilować niezwiązanych skryptów ani nie powtarzać zaakceptowanej matematyki. Formalny odbiór RTPC-01 wykonano osobno na niezmienionym blobie w 73e928ede77e86017a65f3ac79f46e65ea6caa2b. Globalne S nadal otwarte. Znany defekt znaku w RTPC-07 (dodatnie zamiast niedodatnie) pozostaje do realizacji w tej partii następnej. Następnie RTPC-05–08 w skróconym trybie na tej samej gałęzi kandydata, bez powtarzania 02–04; właściciel partii 02–04 zwalnia zakres merytoryczny, nie scalamy przed odbiorem technicznym.
