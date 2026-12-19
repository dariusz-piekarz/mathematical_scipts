# TD4-16 — jeden audyt naprawczy

17.12.2026 • właściciel: kontynuacja DG/TD, wyłączny zakres TD4-16.
Baza odbioru: `31bc06ba0af58100b6069c300811f760d07cd22c`. Źródło: `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex`.
Blob przed: `29c44cb524a19a6172dc69cff2ebbabaa7fc722f`; po: `494ebcee8f550bf59d95b5feca4b8602ce520b31`.
Rozpoznanie z etapu 16 aktualne: potwierdzono identyczność wszystkich 16 wcześniej przypiętych źródeł, w tym TD4-15. Odczytano AGENTS.md i wymagane standardy, plan globalny/lokalny, inwentaryzację i rejestry kanoniczne; TD4-16 nie figuruje w aktywnych rejestrach. Tryb ręcznego odbioru właścicielskiego dla nieaktywnego szkicu; nie tworzymy wpisu pilotażu ani nie nadajemy formalnych statusów.

## Pokrycie i naprawy

Jedna runda naprawcza całej treści: 6 sekcji, 20 jednostek, 15 dowodów, tekst ciągły (orientacje, σ, skręcenia, ograniczenia i modele). Tabela identyfikuje konkretny odczyt i powstałe korekty, nie jest formalnym E3, DG-01 ani DK-01. Zachowano wszystkie 21 etykiet w tej samej kolejności, bez dodawania nowych jednostek lub przykładów. Najważniejsze naprawy: definicja i typ gładki Luttingera, niezależność wyboru reprezentanta w klasie izotopii, precyzyjne wejście McCarthy'ego–Wolfsona i warunki zgodności w modelu normalnym; uzupełnienia argumentów z homologii całkowitej i orientacji.

| Jednostka | Wynik odczytu naprawczego / korekta |
|---|---|
| `lem:td4-sum-euler-classification` | Ramy nad grafem, stopień funkcji przejścia, indeks zer i naturalność. Uzupełniono przedłużenie przekroju, względną perturbację, sumowanie indeksów i jawny izomorfizm przez przedłużony logarytm ba⁻¹. |
| `prop:td4-sum-opposite-euler` | Przeciwny znak klasy Eulera iff izomorfizm odwracający orientację; ewaluacja izomorficzna i polarna korekta A. Konkluzja zachowana. |
| `def:td4-surface-sum` | Parametry f,A, izometria odwracająca orientację, iloraz sumy rozłącznej i kołnierze, orientacje brzegowe. Rozdzielono klasę fundamentalną od jej obrazu; dopisano precyzyjny iloraz i dowód spójności dopełnień. |
| `prop:td4-sum-gluing-twist` | Trivialność e=0 przez klasyfikację; izotopia przedłużona na kołnierz; klasyfikacja h przez H¹. Dopisano uzgodnienie szkieletu i homotopię rel brzeg komórki; brak twierdzenia o konieczności izotopii dla dyfeomorfizmu sum. |
| `thm:td4-sum-pi1` | Otwarte kołnierze, van Kampen, własność uniwersalna; iloraz normalny bez injektywności grup brzegu. Skorygowano terminologię multiplikatywną. |
| `prop:td4-sum-meridian` | Lokalnie trywialna wiązka okręgowa jako fibracja Serre'a; końcowy ciąg dokładny, także możliwy meridian skończonego rzędu. Dodano TOP-07. G₁=1 zabija całą grupę brzegu drugiej części, więc iloraz π₁(X₂). |
| `thm:td4-sum-mv` | Znaki dₖ, dokładność, stopnie 0 i 1, przypadek k=0 oraz niekanoniczne rozszczepienie w stopniu 2 przy trywialnych wiązkach. Bez zmiany. |
| `prop:td4-sum-normal-signature` | Thom z normalizacją, jawny obraz zapomnienia względności; dla e=0 forma zerowa na obrazie, dla e≠0 jednowymiarowa macierz [e]. Bez zmiany wzoru. |
| `thm:td4-sum-chi-sigma` | χB=0 dla zamkniętego 3D; χN=χΣ; addytywność Nowikowa bez naroży i znoszenie się sign(e₁)+sign(e₂). Bez poprawki konkluzji. |
| `cor:td4-sum-betti` | Podstawiono χ=2−2b₁+b₂ w trzech przestrzeniach; stała 4g−2 prawidłowa, b₂± z niezdegenerowania. Bez zmiany. |
| `lem:td4-rim-complement` | Całkowite współczynniki, Künneth bez Tor, jawne kołnierzowe wycięcie, długi ciąg pary, PL i naturalność iloczynu kapowego; wyraźnie wskazano mapę brzegu i jej złożenie z j*. Znak nie wpływa na jądro. |
| `thm:td4-rim-group` | Sklejenie działa na torusach −f*, również przy skręceniu. Nietorsyjność daje ker j* w składniku torusowym; rozpisano faktoryzację przez krzywą. MV wyznacza jądro K₁+f*⁻¹K₂ (w zapisie homologii); dualność przenosi na iloraz obrazów kohomologii. Nie rozszerzono na e≠0 lub klasy torsyjne. |
| `ex:td4-sum-product` | Uzasadniono rangi czynników Künnetha i surjektywność ι* przez rzut; rachunek zweryfikowany od podstaw niżej. |
| `thm:td4-symplectic-sum` | Forma normalna: kompatybilny J i metryka z ω, konstrukcja koneksji, przedłużenie sα przez zero, relatywne twierdzenie Mosera z dokładnym źródłem. Krzywizna schodzi na bazę. Szyjka t=±sᵢ i warunek 2ε max|q|<1; wniosek dotyczy otoczeń zgodnych z modelem, nie dowolnego gluing. |
| `cor:td4-sum-areas` | Dodatnie skalowanie, dyfeomorfizm baz z klasyfikacji, stała klasa interpolacji form na zwartej powierzchni. Wskazano wynik Mosera. Bez rozszerzenia konkluzji. |
| `thm:td4-mw-gluing` | Zgodność jąder i orbit, współorientacja z ω(V,n), doprecyzowano strony i skalowanie cω₁, ω₂. Weryfikacja Thm 4.2 i dowodu ze źródła: identyfikacja szwu ma uzgadniać zredukowane formy, nie dowolnie zadana mapa. |
| `def:td4-luttinger` | Wcześniej zdefiniowano N, D, t, orientację normalną i obramowanie. Jawna mapa liniowa (x₁+kt,x₂,t), odwrotność i izotopijni reprezentanci, kierunek mapy od wklejanej do starej części. Wcześniejsza definicja jedynie przez H₁ nie uzasadniała jednoznacznego typu; usunięto tę lukę. |
| `thm:td4-luttinger-symplectic` | Weinstein z dokładnym źródłem i izomorfizm normalnej przez parowanie. Gładkość Φ przy y₂=r/2 dzięki |y₁|>r/2, pullback obu składników formy, stopień +k (górny odcinek od lewej do prawej), izotopia przez podniesienie różnicy. Uzupełniono przedłużenie izotopii na kołnierz i transport formy na zdefiniowany Xₖ. |
| `cor:td4-luttinger-invariants` | Spójność W, punkty bazowe, komutujące pętle i normalne domknięcie jednej relacji. Odwołanie do TD4-15 dla π₁ i χ/σ jest zgodne z aktualnym blobem. Brak wniosku o formie przecięcia lub niezmiennikach cechowania. |
| `ex:td4-luttinger-t4` | Uzupełniono H₁ dopełnienia, obraz meridianu, iloraz i uzasadnienie σ(T⁴)=0 przez dyfeomorfizm odwracający orientację. Rachunek zweryfikowany od podstaw niżej. |

### Przykłady — odczyt arytmetyczny (już wykonany)

- Produkt: dla H= h₁+h₂, Z=Σ_g×Σ_H z jawnego sklejenia, b₁=2g+2H, b₂=2+4gH z Künnetha, χ=2−2b₁+b₂=4−4g−4H+4gH=(2−2g)(2−2H). Ogólny wzór χ(X₁)+χ(X₂)−2χ(Σ_g) daje to samo. Dla g=0 lub H=0 składnik mieszany jest zerowy, b₂=2. Sygnatura zero (orientację odwraca dyfeomorfizm drugiego czynnika). R(Z)=0, bo rzut na pierwszą powierzchnię daje prawą odwrotność do ι*; klasy powierzchni nietorsyjne. Nie dodano nowych przykładów.
- T⁴: H₁(W)=ℤ⁴ z produktowych czynników, meridian jest komutatorem z dokładnością do znaku, γ⁺ pierwszy generator. Macierz relacji to wiersz (k,0,0,0): dla k=0 iloraz ℤ⁴, dla k≠0 ℤ³⊕ℤ/|k|, także dla |k|=1 brak torsji. χ(T⁴)=0, σ(T⁴)=0 dzięki odwróceniu jednej współrzędnej; oba niezmienniki zachowane. Dla k=0 b₂=2·4−2=6, b₂±=3; dla k≠0 b₂=2·3−2=4, b₂±=2. Ujemne k zmienia znak relacji bez zmiany ilorazu. Dalszy E3 sprawdza poprawność argumentacji i adekwatność hipotez, bez ponawiania tych rachunków, chyba że powstanie istotna delta.

### Źródła zewnętrzne i granice

Zweryfikowano [McCarthy–Wolfson, Thm 4.2 i §4](https://users.math.msu.edu/users/mccarthy/publications/orb3.pdf): strony rozróżnia znak ω(V,n), po dodatnim przeskalowaniu jednej formy uzgadnia się formy na ilorazie przez działanie S¹. [Cannas da Silva, Lectures on Symplectic Geometry](https://www.math.ist.utl.pt/~acannas/Books/lsg.pdf), Thm 7.4 (zgodność na całych przestrzeniach stycznych wzdłuż zwartej podrozmaitości), wykład 7 i Thm 9.3 (lagranżowskie otoczenie); dodano źródło do tekstu. Nie przedstawiamy tych wyników jako dowiedzionych w rozdziale. Pozostałe źródła Gompf, Ionel–Parker, Hamilton, Auroux–Donaldson–Katzarkov i Wall zachowane z etapu przygotowania. Zachowano zakres: brak pełnej formuły formy przecięcia w przypadku torsyjnym, brak formuł GW lub SW oraz brak twierdzenia o dowolnych sklejeniach symplektycznych; docelowe aktywne odsyłacze do geometrii symplektycznej rozliczymy przy jej rozbudowie.

## Kontrola mechaniczna i zależności

1469 wierszy, 20 jednostek, 15 środowisk proof, 21 etykiet (identyczna kolejność); 15/15 lokalnych ref; 17 atlasref do 14 różnych celów. Wszystkie cele znaleziono w przypiętych źródłach; 2 cele TD4-15 pozostają robocze do atomowej aktywacji. Zbilansowano środowiska i nawiasy klamrowe, brak zdublowanych etykiet. To kontrola statyczna, nie produkcyjny resolver. Dodano dwie jawne zależności DG15 i TOP07, same źródła bez zmian. Kanoniczny rejestr: AT04/05/07/08/11 — CI pass na wpisach właściciela, DG15/16 — brak nowego potwierdzenia CI w sprawdzonym wpisie; nie nadano ani nie zmieniono statusów właścicieli.

| Cel | Ścieżka : wiersz | Blob |
|---|---|---|
| `TOP-11::thm:euler-thom-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`:4202 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `TOP-11::cor:samoprzeciecie-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`:4723 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `DG-16::thm:otoczenie-tubularne` | `chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex`:917 | `91f9761129cc03d5553ecd130059071df873f3a0` |
| `DG-15::cor:transwersalnosc-wzgledna` | `chapters/pl/differential_geometry_and_topology/15-twierdzenie-sarda-i-transwersalnosc.tex`:904 | `cbcc2adeaaa46e817c2ece8f83e8146224d1e677` |
| `TOP-11::thm:euler-zeros-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`:4589 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `TOP-04::thm:van-kampen` | `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`:920 | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| `TOP-07::thm:fib-les-v4` | `chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex`:276 | `219564f485aa8370427054f4be40b0207358a199` |
| `TD4-15::thm:td4-torus-pi1` | `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`:174 | `aed90f83dfb718f807ef12c991e8924746fd3394` |
| `TOP-05::thm:mv-przestrzenie` | `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex`:784 | `48b0cbe63af983517b750df1fcc5d74f3963be95` |
| `TD4-15::prop:td4-torus-chi-sigma` | `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`:256 | `aed90f83dfb718f807ef12c991e8924746fd3394` |
| `TOP-08::thm:kunneth-v4` | `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex`:1782 | `b804bb787655339604ffc691a851e3fb10d7ae54` |
| `TOP-05::thm:les-pary` | `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex`:530 | `48b0cbe63af983517b750df1fcc5d74f3963be95` |
| `TOP-11::thm:poincare-dualnosc-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`:820 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `TOP-11::eq:kapowy-brzeg-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`:374 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |

Nie aktywowano tomu, nie uruchomiono CI/PDF, nie zmodyfikowano rejestrów i katalogów. Formalne bramki pozostają otwarte. Następnie jeden wspólny E3/DG-01 (osobne rozliczenie pokrycia obu), potem jeden S3/R3, technika i wspólny odbiór.
