# RTPC-09–12 — skrócony audyt i przekazanie do odbioru wspólnego (16.12.2026)

Przydział RTPC-short-01-16-2026-12-16. Baza kandydata 8e2723662c6517014d28032add468d7757aca0e5. Aktualne źródła produkcyjne 09–12 identyczne z kandydatem przed zapisem. Odczyt AGENTS i wskazanych standardów, punktu wznowienia 05–08 oraz niezbędnych źródeł. Skrócona procedura: jeden audyt naprawczy, jeden E3/DG-01, jeden R3/S3, bez powtarzania odebranych rachunków i bez nowych przykładów. Odbiory poniżej lokalne, formalne E3/DG-01 wymagają wspólnego CI/PDF i resolvera.

## Naprawy

- RTPC-09: `chapters/pl/extended_differentiation_integration/09-calka-riemanna-stieltjesa.tex` — `04979f7597755faf3b7a498e9a71d86c040c9f86` → `33943d9b27c9935d8aaee6d368a11a0390b95c5c`. Jawny podział P i D(f), typy parametrów i ciągów, warunek skoku, zapis RS w podstawieniu i definicja skoku jednostronnego.

- RTPC-10: `chapters/pl/extended_differentiation_integration/10-calka-lebesguea-stieltjesa.tex` — `6a2152541a224046b85a11986d38876408edacd7` → `6343174887674c5f9660ba2de2bf6dab675b1309`. Kontekst RTPC-04, rozróżnienie L¹ i konkretnej funkcji, jawne typy, majoranta co do modułu, definicja δ_c i miary obrazowej, uzasadnienie λ_1-mierzalności iloczynu fh z reprezentanta dla |μ_g|.

- RTPC-11: `chapters/pl/extended_differentiation_integration/11-calka-kurzweila-stieltjesa.tex` — `033bdc2e4f1d4d6936d24a9a4348c540cba36b8d` → `65dbb642a3b402bea93c00fee79c92317cfff848`. Jawne dziedziny funkcji i ciągów, lokalne hipotezy istnienia skoku, znak i indeksy, zapis zmiennej całkowania pierwotnej, oznaczenie wahania, miara z gęstością, zakres przykładu skokowego, rozróżnienie konkretnej funkcji od L¹.

- RTPC-12: `chapters/pl/extended_differentiation_integration/12-rachunek-calek-cechowanych.tex` — `218c51c870abe57ae8b2873c7d6cb8e5ee979509` → `09fa84502ab33ba7ad97a7b6a9e21c7e4f0370bf`. Poprawione oznaczenie ostatniej całki w twierdzeniu o mnożnikach (RS, nie KS opisywana jako RS); jawna klasa [f], typy ciągów oraz właściwe odsyłacze do reprezentacji AC w RTPC-03 zamiast kryterium pierwotnej KH w RTPC-05.

## Odbiór lokalny R3/S3 i E3/DG-01

Kontrolowane jednostki środowiskowe, dowody i argumenty w przykładach. Ogólne konwencje rzeczywistych funkcji skończonych na przedziale zwartym, λ₁, wahania, cechowań i podziałów wynikają z przywołanych RTPC-03/04. Oceny R3 i S3 osobno; PASS lokalny odnosi się do poprawionych źródeł. Nie oznacza formalnego odbioru technicznego.

### RTPC-09 — 24 jednostek, 11 dowodów

| Jednostka | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. definicja | PASS | PASS | Podział i znaczniki, średnica, istnienie i jednoznaczność; singleton. |
| 2. Rozszerzenie | PASS | PASS | Rozdrobnienia vs wszystkie drobne podziały, warunek wspólnego skoku. |
| 3. Narzędzia | PASS | PASS | Wahanie, wspólne rozdrobnienie, zwartość i liczba Lebesgue’a, D_r skończony, części, Lagrange, liniowość. |
| 4. Lokalność i warunek sklejania | PASS | PASS | Dopełnianie sum, Cauchy; w rozcięciu jedna ciągła funkcja ogranicza błąd. |
| 5. Brak sklejania przy wspólnym skoku | PASS | PASS | Obie całki lokalne 0, komórka przecinająca c daje 0 lub 1. |
| 6. Kryterium oscylacyjne | PASS | PASS | Równoważność oscylacji i Cauchy’ego, regularność i węzły nieatomowe, osobno atom b; DCT na uzupełnieniu. |
| 7. Atomy i końce przedziału | PASS | PASS | Konwencja lewego końca, ciągłość względna w atomie. |
| 8. Część ciągła i atomy | PASS | PASS | 1/3+1/18+4/9=5/6; funkcja podłogi i skończone atomy. |
| 9. Wspólny skok | PASS | PASS | Wspólny skok: znaczniki po obu stronach, KS 1. |
| 10. Dlaczego nie wystarczy wybrać jednego podziału | PASS | PASS | Podział zawierający c: sumy Darboux 0; inne podziały przeczą RS. |
| 11. Wpływ funkcji całkującej na całkowalność | PASS | PASS | Dirichlet poza atomem całkowalny RS z wartością 0, przeciwny przykład. |
| 12. Jeden skok w zwykłej całce Stieltjesa | PASS | PASS | Komórka o u<c≤v, znaczniki dowolnie bliskie c, wariant b, stała w a. |
| 13. Skończona liczba atomów | PASS | PASS | Skończona suma atomów i ciągła część, liniowość. |
| 14. Oszacowanie błędu sumy Stieltjesa | PASS | PASS | Rozdrobnienie, moduł ciągłości i addytywność wahania. |
| 15. Skończona kwadratura ze znanym błędem | PASS | PASS | e−1+2√e; wahanie 3 i błąd 3eh. |
| 16. Zbieżność jednostajna funkcji podcałkowych | PASS | PASS | Różnice jednostajnie małe, ciąg Cauchy’ego całek; bez ograniczoności samych f_n. |
| 17. Zbieżność funkcji całkujących w półnormie wariacyjnej | PASS | PASS | Różnica w półnormie wahania, Cauchy, wspólna granica. |
| 18. Zbieżność zmajoryzowana nie zachowuje całkowalności Riemanna--Stieltjesa | PASS | PASS | Rosnące skończone wskaźniki wymiernych, integral 0, granica Dirichleta. |
| 19. Zmiana parametryzacji | PASS | PASS | Obrazy komórek, usunięcie powtórzeń, odwrotność i znak. |
| 20. Podstawienie względem funkcji całkującej | PASS | PASS | Pierwotna G ma BV; oszacowanie różnicy sum przez moduł ciągłości g. |
| 21. Klasyczne podstawienie | PASS | PASS | RS identyczność i C¹, odwrócone granice. |
| 22. Podstawienie z atomem i zmianą znaku | PASS | PASS | G=x²/2−χ, całka −1/6 z obu wzorów. |
| 23. Parametryzacja malejąca | PASS | PASS | Odbicie i całka −1/3. |
| 24. Zgodność trzech konwencji | PASS | PASS | Trzy konwencje: RS wymaga ciągłości w atomie, KS/LS wartość w punkcie. |

### RTPC-10 — 11 jednostek, 7 dowodów

| Jednostka | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. Całka Lebesgue'a--Stieltjesa | PASS | PASS | Mierzalność uzupełniona i całkowalność modułu, nieujemna rozszerzona, singleton. |
| 2. Wkład skoku | PASS | PASS | Malejące przedziały (s_n,c], masa atomu oraz wartość funkcji prostej. |
| 3. twierdzenie | PASS | PASS | Rozkład Jordana BV, ciągłość prawostronna V, identyczność miar przez masy i układ π. |
| 4. Kryterium dla integratora ze znakiem | PASS | PASS | Signed RS: supremum różnic sum, rozłączne zwarte części Hahna, różnica τ−\|ν\| kontrolowana przez η, kryterium dodatnie. |
| 5. twierdzenie | PASS | PASS | Radon–Nikodym, atomy przeliczalne, bezatomowość miary osobliwej, rozłączne nośniki; jawna mierzalność fh. |
| 6. twierdzenie | PASS | PASS | Fubini na dwóch trójkątach, wspólne skoki i zbieżność poprawki. |
| 7. Zmiana parametryzacji | PASS | PASS | Homeomorfizm, miary obrazowe i wahanie, uzupełnienia, całka przez funkcje proste. |
| 8. Podstawienie względem funkcji całkującej | PASS | PASS | Podstawienie z identycznością na [g(a),g(b)]. |
| 9. Skok a podstawienie | PASS | PASS | Skok: 1 vs 1/2. |
| 10. Atom odróżnia Riemanna--Stieltjesa od Lebesgue'a--Stieltjesa | PASS | PASS | Atom: LS/KS=1, RS nie istnieje. |
| 11. KS może wykraczać poza całkę miarową | PASS | PASS | g=t, funkcja oscylacyjna p=q=1 poza L¹. |

### RTPC-11 — 70 jednostek, 42 dowodów

| Jednostka | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. Całka Kurzweila--Stieltjesa | PASS | PASS | Definicja KS, skończone wartości, Cousin, singleton. |
| 2. Wahanie a regulowanie | PASS | PASS | BV→regulowanie z rozkładu Jordana. |
| 3. Kryterium Cauchy'ego, liniowość i zgodność | PASS | PASS | Cauchy, liniowość obu argumentów, zgodność RS przez stałe cechowanie. |
| 4. Lokalność i addytywność | PASS | PASS | Cauchy na podprzedziale, dopełnianie i sklejenie w c przez znacznik c. |
| 5. Saksa--Henstocka dla całki KS | PASS | PASS | Saksa–Henstocka: dopełnienie luk i osobne znaki błędów. |
| 6. Charakteryzacja funkcji regulowanych | PASS | PASS | Regulowane↔schodkowe: jednostronny Cauchy, wstawianie znaczników, mierzalność. |
| 7. Oszacowanie przez wahanie | PASS | PASS | Oszacowanie sum i całki przez V, dowolność błędu. |
| 8. Punktowy wzór wykonawczy | PASS | PASS | Punkt: wymuszenie c, lewy/prawy skok i teleskopowanie. |
| 9. Funkcje charakterystyczne przedziałów | PASS | PASS | Cztery rodzaje przedziałów: wewnętrzny blok, dodanie mas końców. |
| 10. Całkowanie względem funkcji schodkowej | PASS | PASS | Rozkład schodkowy na skoki, wymuszenie znacznika c. |
| 11. Wspólny skok i nieistnienie zwykłej całki Stieltjesa | PASS | PASS | H wspólny skok, KS 1 lub 0 przy różnej wartości w punkcie. |
| 12. Punktowy impuls integratora | PASS | PASS | Punktowy impuls: dwa przeciwne skoki, całka 0. |
| 13. Funkcja regulowana i całkująca o wahaniu ograniczonym | PASS | PASS | Regulowana f i BV g: schodkowe aproksymacje i szacunek Cauchy’ego. |
| 14. Nierówność sumowania przez części | PASS | PASS | Sumowanie przez części, uporządkowanie znaczników, wahanie f. |
| 15. Całkująca regulowana i funkcja podcałkowa o wahaniu ograniczonym | PASS | PASS | BV f i regulowana g: schodkowe aproksymacje g, ciągłość w normie sup. |
| 16. Właściwa dziedzina obu twierdzeń | PASS | PASS | Rozróżnienie dwóch zakresów, brak warunku wspólnych skoków. |
| 17. Konstruktywny rozkład funkcji o wahaniu ograniczonym | PASS | PASS | Sumowalność skoków, jednostajne szeregi, ciągła reszta, oszacowanie ogona. |
| 18. Miara kanonicznie związana z funkcją $\BV$ | PASS | PASS | Kanoniczna μ_g: G, normalizacja w a,b, Jordan, atomy, funkcje schodkowe i granica. |
| 19. Konwencja na końcach i równość prawie wszędzie | PASS | PASS | Prawostronna konwencja, μ_V=\|μ_g\|; inne wartości punktowe wymagają ostrożności. |
| 20. Całkowalność względem miary integratora niemalejącego | PASS | PASS | Miary komórek ν_i dzielą atomy, pokrycia warstw, budżety regularności i całki. |
| 21. Dostateczny warunek miarowy dla integratora o ograniczonym wahaniu | PASS | PASS | μ_V dominuje μ_U,μ_W,\|μ_g\| także na uzupełnieniach, liniowość. |
| 22. Integratory skupione w pojedynczych punktach | PASS | PASS | Impulsy punktowe: warstwy \|f\|, skończone C_k, sumowanie różnic węzłów i znaczników. |
| 23. Kryterium miarowe z kontrolą punktowych odchyleń | PASS | PASS | Normalizacja wewnętrzna h, μ_h=μ_g, r=g−h, obie części Jordana, warunek punktowy. |
| 24. Sama całkowalność względem $\|\mu_g\|$ nie wystarcza | PASS | PASS | c_n=2⁻ⁿ, g(c_n)=2⁻ⁿ, f(c_n)=2ⁿ: μ_g=0, skoki pierwotnej 1 przeczą regulowaniu. |
| 25. Porównanie dwóch kryteriów miarowych | PASS | PASS | μ_V≤\|μ_g\|+2∑\|r(c)\|δ_c, dominacja na uzupełnieniach i atomy. |
| 26. Dokładna różnica między miarą wahania i wahaniem miary | PASS | PASS | Dokładny defekt: skoki V jako moduły skoków g, nieujemne masy i rozkład miary, uzupełnienia. |
| 27. Nadmiar wahania w pojedynczym punkcie | PASS | PASS | Wartości 0,3,1: μ_g=δ_c, μ_V=5δ_c, defekt 4δ_c. |
| 28. Punktowe odchylenia z jednym punktem skupienia | PASS | PASS | Izolowane impulsy z jednym skupieniem: konieczność z pierwotnej, znacznik a i kontrola ostatniego węzła jej komórki. |
| 29. Impulsy z przeliczalnym zbiorem skupienia | PASS | PASS | Przeliczalny zbiór skupienia: skończone poziomy, regulowanie, cechowanie z_j z sumowalnym budżetem, max 4 wkłady. |
| 30. Bezwzględna sumowalność punktowych odchyleń nie jest konieczna | PASS | PASS | Iloczyn 1/n→0 lecz szereg harmoniczny rozbieżny, kryterium miarowe niedostatecznie konieczne. |
| 31. Kryterium bezwzględnej całkowalności KS dla integratora niemalejącego | PASS | PASS | Nieujemna f, obcięcia, monotoniczność, zbiór μ_g-zerowy; MCT. |
| 32. Twierdzenia graniczne KS z majorantami KS | PASS | PASS | KS majoranty: odejmowanie f_1 lub p, nieujemne różnice i MCT/DCT. |
| 33. Twierdzenia graniczne w klasie miarowej KS | PASS | PASS | Miara μ_V dominuje \|μ_g\|, DCT; dla niemalejącego MCT po odjęciu f_1. |
| 34. Wzór: część bezwzględnie ciągła, osobliwa i skoki | PASS | PASS | Rozkład Lebesgue’a i atomy, z AC miara g′λ_1. |
| 35. Wzór dla funkcji bezwzględnie ciągłej z impulsami | PASS | PASS | AC h i skończenie wiele impulsów, h′ w L¹, C¹ daje Riemann. |
| 36. Skończona liczba impulsów: pełny rachunek | PASS | PASS | 1/3+1/3−8/9=−2/9, skok prawostronny. |
| 37. Dwa atomy na końcach przedziału | PASS | PASS | Atomy 1,2 na końcach, wartość 5. |
| 38. Nieskończenie wiele impulsów i oszacowanie ogona | PASS | PASS | Impulsy 2⁻ⁿ, moment geometryczny 2/3, reszta 2⁻ᴺ. |
| 39. Miara Cantora: brak wzoru $g'\,\mathrm dx$ | PASS | PASS | Cantor: momenty 1/2 i 3/8 z ME-17, osobliwość. |
| 40. Wzór całkowania przez części | PASS | PASS | IBP: tożsamość w skoku, końce, schodkowe, dwa przejścia jednostajne i bezwzględna zbieżność. |
| 41. Klasyczna postać i wzór dla funkcji bezwzględnie ciągłej | PASS | PASS | AC f, regulowana g: brak korekty, reprezentacja f′λ_1, całkowalność gf′. |
| 42. Rachunek bez znajomości pochodnej funkcji całkującej | PASS | PASS | f=t², g dowolnie regulowana, g(1)−2∫tg. |
| 43. Całkująca o nieskończonym wahaniu | PASS | PASS | t sin(1/t²): nieskończone wahanie, podstawienie u, całka ogona bezwzględna. |
| 44. Dlaczego potrzebujemy wyrazu korekcyjnego | PASS | PASS | Korekta dla H i K: 2 i 0, jawny punkt wewnętrzny. |
| 45. Skoki funkcji pierwotnej KS | PASS | PASS | Pierwotna: pojedyncza komórka z lematu SH, skoki jednostronne, BV przy ograniczonej f. |
| 46. Lokalna reprezentacja miarowa i dokładne wahanie funkcji pierwotnej KS | PASS | PASS | Lokalna μ_g na wnętrzu i podzielone atomy, μ_F=fμ_g, dokładne wahanie przez defekt. |
| 47. Podprzedziały rozdzielają znoszące się skoki | PASS | PASS | Impuls: całki lokalne +1 i −1, F=g, wahanie 2. |
| 48. Podstawienie w przedziale | PASS | PASS | Homeomorfizm, przeniesienie cechowań, malejący znak. |
| 49. Podstawienie całki nieoznaczonej | PASS | PASS | Łańcuch: grupowanie \|h\| w warstwy i ważone błędy SH. |
| 50. Oszacowanie błędu zwykłych sum | PASS | PASS | Kwadratura, stała na komórce i moduł ciągłości; Lipschitz/Hölder. |
| 51. Czego nie daje sama średnica podziału | PASS | PASS | Mała średnica bez ciągłości nie kontroluje znacznika, wspólny skok. |
| 52. Przedziałowe oszacowanie dla kwadratury | PASS | PASS | sin, g rosnąca o przyroście 3, błąd 0.003. |
| 53. Zbieżność jednostajna przy integratorze $\BV$ | PASS | PASS | Jednostajna f_n, V(g) i ciąg Cauchy’ego całek, także f_n nieograniczone. |
| 54. Zbieżność integratorów KS | PASS | PASS | Zmiana integratora w wariacji lub sup przy BV f; bez regulowania, różnice ograniczone. |
| 55. Wspólne cechowanie i zbieżność punktowa | PASS | PASS | Wspólne cechowanie: ustalony skończony podział, Cauchy całek, przejście do granicy. |
| 56. Jednostajna zbieżność pierwotnych KS | PASS | PASS | Pierwotne: lokalny SH, skończone podpokrycie i ograniczoność g. |
| 57. Zbieżność prawie wszędzie nie kontroluje atomów | PASS | PASS | Zbieżność λ_1-p.w. nie kontroluje atomu, ciąg stały wskaźnika. |
| 58. Nie każda całka KS jest całką Lebesgue'a--Stieltjesa | PASS | PASS | KH przy g=t, p=q=1 poza L¹, brak miarowej reprezentacji. |
| 59. Schemat wyboru wzoru do obliczenia | PASS | PASS | Dobór wzoru według regulowania, BV, AC i dominacji miarowej. |
| 60. Reprezentacja całki KS przez miarę przy prawostronnej ciągłości | PASS | PASS | Prawostronna α: kanoniczna miara bez atomu a, uzupełnienie, warunki LS. |
| 61. Normalizacja prawostronna i atom na lewym końcu | PASS | PASS | Normalizacja ĝ: wariacja kontrolowana przez przesunięcie podziału, μ_g różni się atomem a, warunek miarowy. |
| 62. Dokładna utrata wahania przy normalizacji | PASS | PASS | Utrata wahania = atom a + sumy defektów, kryterium równości. |
| 63. uwaga | PASS | PASS | Uwaga: normalizacja może usuwać przeszkodę całkowalności, \|μ_g\| nie wystarcza. |
| 64. Skok prawostronny i wartość w punkcie | PASS | PASS | Prawostronny skok, po normalizacji lewostronny, wartość f(c) zachowana. |
| 65. Dwa skoki przeciwnego znaku w jednym punkcie | PASS | PASS | Skoki +1 i −1, całka 0; brak monotoniczności. |
| 66. Dwa różne końce przedziału | PASS | PASS | Dwa różne końce i dwie różne konwencje atomów. |
| 67. Wartość w punkcie a wahanie miary | PASS | PASS | Punktowy impuls: wahanie 2, μ_g=0, normalizacja zero. |
| 68. Momenty miary Cantora a całki Stieltjesa | PASS | PASS | Momenty Cantora i IBP ∫C dC=1/2; zgodność trzech całek. |
| 69. Ta sama funkcja, różne miary | PASS | PASS | χ_K: Riemann 0, LS/KS 1, RS z C nie istnieje. |
| 70. Zgodność trzech konwencji | PASS | PASS | Porównanie RS/LS/KS i swoboda wartości w atomie. |

### RTPC-12 — 18 jednostek, 11 dowodów

| Jednostka | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. Mnożniki o ograniczonym wahaniu | PASS | PASS | Mnożnik BV: KS chain i IBP bez korekt przez ciągłość F; zgodność RS w formule końcowej. |
| 2. Ograniczenia całki KH | PASS | PASS | KH nie krata i nie algebra: brak górnego ograniczenia ±f oraz kwadrat x⁻¹/²; afiniczne przeniesienie. |
| 3. Podstawienie przez dyfeomorfizm klasy $C^1$ | PASS | PASS | C¹ dyfeomorfizm: ACG* pokrycie, obrazy oscylacji, bi-Lipschitz i zbiór wyjątkowy; orientacja. |
| 4. Zakres twierdzenia | PASS | PASS | Zakres: warunek niezerowej pochodnej dla kontroli przeciwobrazu N. |
| 5. Całkowanie przez części z mnożnikiem bezwzględnie ciągłym | PASS | PASS | AC mnożnik: BV i reprezentacja przyrostów z RTPC-03, oszacowanie sum przez moduł F. |
| 6. Mnożnik i całka niewłaściwa | PASS | PASS | p=q=1, g=x, iloczyn ograniczony; wzór IBP. |
| 7. Uzupełnienie w normie Alexiewicza | PASS | PASS | Alexiewicz: izometria ilorazu, gęste interpolanty liniowe, Cantor nie w obrazie, Banach C_0. |
| 8. Ograniczoność operatora mnożenia w normie Alexiewicza | PASS | PASS | M_g dobrze określony, oszacowanie RS, rozszerzenie z gęstej klasy. |
| 9. Norma Alexiewicza a norma $L^1$ | PASS | PASS | Sin 2πnx: sup pierwotnej 1/(πn), L¹ 2/π. |
| 10. Zbieżność zmajoryzowana w sensie Lebesgue'a | PASS | PASS | DCT: wspólny zbiór wyjątkowy, całkowalność z majoranty, zgodność KH. |
| 11. Dlaczego sama zbieżność punktowa nie wystarcza | PASS | PASS | nχ_(0,1/n]: granica punktowa 0, całka 1, brak majoranty. |
| 12. Jednostajna zbieżność | PASS | PASS | Jednostajna: KS dla g=x, bez ograniczoności f_n. |
| 13. Jednostajna całkowalność względem cechowania | PASS | PASS | Wspólne cechowanie, KS z g=x i jednostajne pierwotne. |
| 14. Twierdzenia graniczne dla KH | PASS | PASS | Graniczne KH: miara g=x, KS majoranty, różnica w L¹, dokładne wahanie z AC, malejąca przez znak. |
| 15. Konieczność założeń | PASS | PASS | min(n,1/x), całka 1+log n; progi. |
| 16. Hierarchia całek względem długości | PASS | PASS | Hierarchia: zależności RTPC-04–08, trzy świadectwa ścisłości, przeniesienie afiniczne. |
| 17. Jednostajna granica w szerokim sensie Denjoya | PASS | PASS | Jednostajna szeroka Denjoya: mierzalna ograniczona różnica L¹, AC pierwotna i lokalność, wahanie. |
| 18. Jak czytać hierarchię | PASS | PASS | Nie mieszać hierarchii długości ze Stieltjesem; wskazanie rzeczywistych warunków miarowych. |

### Istotne dodatkowe partie tekstu ciągłego
| Zakres | R3 | S3 | Kontrola |
|---|---|---|---|
| 09: lokalna oscylacja i D_r, D(f) | PASS | PASS | Typ f i x, względne otoczenia, domkniętość D_r, borelowskość D(f). |
| 10: miara dodatnia i konwencja końców | PASS | PASS | Przedłużenie stałe, atom a=0, rozróżnienie od ograniczenia wcześniejszej miary, MCT/DCT. |
| 10: uzupełnienie miary ze znakiem i porównanie klas | PASS | PASS | Dominacja przez wahanie, całkowanie części Jordana, majoranta modułu, ograniczone RS, odsyłacz do KS. |
| 10: uwaga o kompensacji | PASS | PASS | Rozdzielone normalizowane oraz punktowe odchylenia. |
| 11: definicje regulowania i funkcji schodkowej, skoków | PASS | PASS | Granice jednostronne w dopuszczalnych punktach, singleton, wartości w węzłach. |
| 11: redukcja kryterium impulsów i zapowiedź KH | PASS | PASS | D={a}∪{c_n}, skończone poziomy, wniosek o jednostajnych pierwotnych. |
| 12: konwencje i literatura | PASS | PASS | Oznaczenia całek, orientacja, odsyłacze tematyczne do ME i RTPC-13. |

## Zależności i technika
Sekwencja etykiet niezmieniona: 17/17, 9/9, 49/49, 20/20. Środowiska zbilansowane, heurystyczna kontrola różniczek w blokach matematycznych: zero kandydatów. Wszystkie jawne etykiety odnaleziono w odczytanych źródłach. Odesłania w przód wymagające odróżnienia: RTPC-09 → RTPC-10 to zapowiedź kryterium ze znakiem; RTPC-10 → RTPC-11 to porównanie klas i zastosowanie twierdzeń KS, które korzystają z wcześniejszej konstrukcji miary, nie z dowodu porównania; RTPC-11 → RTPC-12 to odwołanie do wcześniejszego twierdzenia RTPC-04 o wspólnym cechowaniu, a także późniejsze zastosowania. Wewnątrz 11 przykład kontrprzykładu punktowych impulsów i kryterium impulsów używają późniejszego, niezależnego dowodu skoków pierwotnej z SH. Nie znaleziono cyklu dowodowego w rozpatrywanym zakresie. Nie uruchomiono produkcyjnego resolvera ani kompilacji, nie oznaczono ich jako PASS. Zapisane bloby odczytane zgodnie z propozycją.

Bloby zależności:
- `chapters/pl/extended_differentiation_integration/09-calka-riemanna-stieltjesa.tex`: `33943d9b27c9935d8aaee6d368a11a0390b95c5c`
- `chapters/pl/extended_differentiation_integration/10-calka-lebesguea-stieltjesa.tex`: `6343174887674c5f9660ba2de2bf6dab675b1309`
- `chapters/pl/extended_differentiation_integration/11-calka-kurzweila-stieltjesa.tex`: `65dbb642a3b402bea93c00fee79c92317cfff848`
- `chapters/pl/extended_differentiation_integration/12-rachunek-calek-cechowanych.tex`: `09fa84502ab33ba7ad97a7b6a9e21c7e4f0370bf`
- `chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex`: `0290f3f5869c016a050375b8bacdf0b34ce5da17`
- `chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex`: `ef91be981648a81befd0deae32d5295afe212572`
- `chapters/pl/extended_differentiation_integration/05-calka-mcshane-a-i-przestrzenie-bv-ac.tex`: `b843625cd4b5f5b735ed1d266350ee0e77725531`
- `chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex`: `4610a57dbf00d0a290d5bac41ec040ea56afb5dd`
- `chapters/pl/extended_differentiation_integration/07-calka-perrona.tex`: `bc9003483fe4e10124ce7ce6d7caa9cd6e7de838`
- `chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex`: `00fde330c5a2d3576fb07e6c570538ad2c41f43d`
- `chapters/pl/extended_differentiation_integration/13-daniell-stone-i-porownanie-calek.tex`: `a21e1e7a6ac527c023f35f98b730d0e67aaa07f7`
- `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex`: `5909ede35bd1d0a5aede12c5c994003fd69d88a2`
- `chapters/pl/measure_theory/07-konstrukcja-calki-lebesguea.tex`: `f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6`
- `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b`
- `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex`: `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4`
- `chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex`: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`
- `chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex`: `055bac887817f29c183970646777a497e22271d9`
- `chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex`: `e009b08a5d480c55402cbf29d717e9c74805d26a`
- `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`
- `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex`: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`
- `chapters/pl/measure_theory/23-miara-haara-na-grupach-lokalnie-zwartych.tex`: `f83ad003be4d8b242756024dbeb59d978f9173a1`
- `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex`: `18657333469cfc952e6b459c653db0bad836dc40`
- `chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex`: `3cc5e673bc5ea8f56ccdfecd205765d024695342`
- `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex`: `1054d3936c5cb3977bf7075087c242ea97add9e7`

## Stan i następny krok
09–12 odebrane lokalnie; 02–12 oczekują na wspólne izolowane CI/PDF i resolver, po jednorazowym skróconym audycie 13–16. Bez odrębnego PR, bez nadawania formalnych statusów ani scalenia ITER6. Po wspólnym odbiorze formalizacja, scalenie, globalne S i rozpoznawanie luk rachunku Banacha. RTPC-01 już formalnie odebrany; bez ponawiania 01–12.
