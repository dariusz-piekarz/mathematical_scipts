# RTPC-13–16 — skrócony audyt i przekazanie do odbioru wspólnego (16.12.2026)

Przydział RTPC-short-01-16-2026-12-16. Baza kandydata `c2d78dc35b85fd823f0df9d8f9cff358f8352f34`. Odczyt AGENTS, standardów, raportu 09–12, czterech źródeł i wskazanych zależności. Produkcyjne źródła 13–16 identyczne ze źródłami kandydata przed poprawkami (ITER6 `2a89f9b6cc57770739bff289b2150039f5e58fb0`). Procedura skrócona z decyzji użytkownika: jeden audyt naprawczy, jeden odbiór E3/DG-01 oraz jeden R3/S3, bez kolejnych stabilizacji i rozbudowy zakresu. Oceny wyłącznie lokalne; nie zastępują formalizacji rejestrów i aktualnego CI/PDF/resolvera.

## Naprawy

- RTPC-13: `chapters/pl/extended_differentiation_integration/13-daniell-stone-i-porownanie-calek.tex` — `a21e1e7a6ac527c023f35f98b730d0e67aaa07f7` → `c697f1676efaf34b86444113a3f96c5235169286`. Kontekst porządku punktowego. Typ granicy. Dziedzina miary zewnętrznej. Definicja σ-algebry Baire'a. Jawna hipoteza przestrzeni Banacha. Hipoteza przedziału. Rodzaj odsyłacza.
- RTPC-14: `chapters/pl/extended_differentiation_integration/14-wielowymiarowa-calka-kh.tex` — `f599d5b5b4d5400a56a70bc6f5e67795633a4edd` → `ef4ee981561165de7dae62494f95b4fcf7647d2c`. Dziedzina i indeksy sumy. Typ cechowania. Konkretna funkcja, nie klasa L¹. Typ granicy jednostajnej.
- RTPC-15: `chapters/pl/extended_differentiation_integration/15-calka-mawhina.tex` — `1a4e7877432c6b3c2e5b145b64fc2298b8160425` → `989273c04cbfaffad042f941b40d993f38094999`. Zakres wymiaru i orientacja. Kwantyfikatory Mα. Zakres addytywności F. Typy funkcji. Zakres indeksu. Wymiary zmiennych całkowania.
- RTPC-16: `chapters/pl/extended_differentiation_integration/16-calki-pfeffera.tex` — `8418f6e25cd5ed5ad53af8e7fa315f9a205d6cb7` → `65d19b12b9f0118b3fb3f86281426e427ab36801`. Znaczenie indeksów. Typ całki Pfα. Oddzielenie wymiaru n≥1. Typ zbiorów gęstości. Dobre określenie regularności. Jawna dziedzina R. Notacja R. Usunięcie dwuznaczności Pf z R. Spójne oznaczenie R_*. Definicja notacji R_*(ℝ^n,G). Porównanie tylko dla objętości. Jawna zależność GMT-01. Jawna zależność GMT-01. Jawna zależność GMT-05. Hipotezy wzoru na pole i dokładny właściciel. Matematyczna naprawa parametru Saksa–Henstocka. Dziedzina f w podstawieniu afinicznym. Redakcja bez zmiany treści.

Naprawa matematyczna w RTPC-16: lemat RTPC-04 ma sumę modułów ≤2η; wybór η=ε/4 daje ≤ε/2 zamiast nieuzasadnionego błędu <ε. Dla wzoru na pole sprawdzono globalną dziedzinę twierdzenia GMT-05; przedłużenie współrzędnych nie zmienia φ na U. Nie zmieniano klas całek, etykiet ani treści przykładów. Oznaczenia (R), (R_*) w części BV odróżniono od prostokątnego Pf.

## Odbiór lokalny jednostek (R3/S3, E3/DG-01)

### RTPC-13 — 41 jednostek, 24 środowisk proof

| Jednostka (wiersz) | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. Krata i krata wektorowa (17) | PASS lokalny | PASS lokalny | Porządek punktowy; wzory na min/max i części dodatnie. |
| 2. Funkcje ciągłe i wielomiany (21) | PASS lokalny | PASS lokalny | Ciągłość modułu; |x| niedyferencjowalna w 0. |
| 3. Rola warunku kraty (40) | PASS lokalny | PASS lokalny | Warunek jedynki i brak domknięcia monotonicznego. |
| 4. Funkcjonał Daniella (43) | PASS lokalny | PASS lokalny | Dodatniość, liniowość, ciągłość z góry na całej Ω. |
| 5. Pierwszy krok przedłużenia (47) | PASS lokalny | PASS lokalny | Porównanie h_k i g_n przez dodatnią resztę; także ∞. |
| 6. Oszacowanie przez przeliczalne pokrycie (54) | PASS lokalny | PASS lokalny | Reszty malejące i przeliczalny koszt. |
| 7. Miara zewnętrzna Daniella (65) | PASS lokalny | PASS lokalny | Pokrycia zerami, infimum pustej rodziny. |
| 8. Własności miary zewnętrznej (73) | PASS lokalny | PASS lokalny | Miara zewnętrzna, podaddytywność, masa I₀(1). |
| 9. Addytywność przy rozdzieleniu wartościami funkcji (81) | PASS lokalny | PASS lokalny | Obcięcie pokrycia i podział k_n; bez mnożenia. |
| 10. Mierzalność zbiorów wyznaczonych przez kratę (114) | PASS lokalny | PASS lokalny | Parzyste/nieparzyste warstwy; ogony skończonych szeregów. |
| 11. Odzyskanie masy zbioru poziomicowego (137) | PASS lokalny | PASS lokalny | Teleskopowanie obcięć do wskaźnika. |
| 12. Daniella--Stone'a: istnienie i jednoznaczność miary (147) | PASS lokalny | PASS lokalny | Dolna i górna suma progowa, jednoznaczność na układzie π; uzupełnienie. |
| 13. Otoczka mierzalna i uzupełnienie miary Daniella (190) | PASS lokalny | PASS lokalny | Otoczka z przecięcia pokryć; różnica zerowa i zupełność. |
| 14. Konieczność ciągłości porządkowej (255) | PASS lokalny | PASS lokalny | DCT dla h_n≤h_1 bez σ-skończoności. |
| 15. Gęstość początkowej kraty w przestrzeni $L^1$ (276) | PASS lokalny | PASS lokalny | σ-algebra aproksymowalnych wskaźników, proste, uzupełnienie. |
| 16. Rozszerzenie ciągłe funkcjonału Daniella (355) | PASS lokalny | PASS lokalny | Półnorma i rozszerzenie przez gęstość; norma 0/1. |
| 17. Reprezentacja Daniella dla kraty z jedynką (383) | PASS lokalny | PASS lokalny | Obcięcia i równość σ-algebr; równość μ* i gęstość. |
| 18. Zakres wersji z jedynką (479) | PASS lokalny | PASS lokalny | Masa jedynki i ograniczenie zakresu. |
| 19. Twierdzenie Daniella--Stone'a bez założenia skończoności miary (489) | PASS lokalny | PASS lokalny | Warunek Stone’a; rozdzielenie progów, reprezentacja przez Fatou, największa miara i lokalna jednoznaczność. |
| 20. Gęstość kraty bez jedynki i uzupełnienie miary (708) | PASS lokalny | PASS lokalny | Aproksymacja wskaźników skończonej miary, otoczka także przy ∞, warunek σ-skończoności. |
| 21. Rozszerzenie funkcjonału bez jedynki (795) | PASS lokalny | PASS lokalny | Norma 1 wyłącznie dla niezerowego L¹. |
| 22. Bez przeliczalnego pokrycia jednoznaczność może zawodzić (811) | PASS lokalny | PASS lokalny | Krata skończonych nośników; 0/1/∞, σ-algebra i trzy miary; licząca jednoznaczna. |
| 23. Znaczenie warunku Stone'a dla jednoznaczności (898) | PASS lokalny | PASS lokalny | Krata ae: t⁻¹δ_t daje a, nie zachowuje obcięcia. |
| 24. Zastosowanie do $C_c(X)$ (916) | PASS lokalny | PASS lokalny | Dini, odcięcia, Lindelöf, regularność i pokrycie. |
| 25. Od całki Riemanna do miary Lebesgue'a (978) | PASS lokalny | PASS lokalny | Identyczność generuje Borel; Riemann=Lebesgue. |
| 26. Dodatniość nie zastępuje ciągłości porządkowej (981) | PASS lokalny | PASS lokalny | Ciągi ogonowe; singletony 0, masa 1 — sprzeczność. |
| 27. Funkcjonał dodatni niepochodzący od miary na dziedzinie (1023) | PASS lokalny | PASS lokalny | Ewaluacja w brakującym 0, h_n↓0; infimum wewnętrzne różne od granicy. |
| 28. Jawna konstrukcja miary z funkcjonału Daniella (1040) | PASS lokalny | PASS lokalny | Masy 2⁻ⁿ sumują się do 1; nośnik zawiera 0 bez atomu. |
| 29. Trzy różne poziomy konstrukcji (1056) | PASS lokalny | PASS lokalny | Trzy warunki i różnica między wskaźnikiem a funkcją kraty. |
| 30. Ciągłość porządkowa dodatniego funkcjonału na $C_c(X)$ (1062) | PASS lokalny | PASS lokalny | Dini na nośniku; Baire vs Borel. |
| 31. Porównanie miar Daniella i Radona (1069) | PASS lokalny | PASS lokalny | Lokalna jednoznaczność na przeliczalnych sumach zwartych; poza nimi ∞. |
| 32. Dlaczego potrzebujemy rozróżnienia dziedzin miar? (1132) | PASS lokalny | PASS lokalny | D dyskretna i uzwarcenie; wyjątki przeliczalne, {∞} poza Baire. |
| 33. Gęstość funkcji o zwartym nośniku w całce Lebesgue'a (1169) | PASS lokalny | PASS lokalny | Gęstość C_c i izometria uzupełnienia; reprezentant borelowski. |
| 34. Przestrzenie $L^1$ Daniella i Radona (1218) | PASS lokalny | PASS lokalny | Wspólny iloraz, nie wspólna σ-algebra. |
| 35. Uzupełnienie w normie Daniella (1271) | PASS lokalny | PASS lokalny | Półnorma, iloraz, gęstość, pełność. |
| 36. Gęstość ograniczonych elementów kraty (1309) | PASS lokalny | PASS lokalny | Obcięcia 0≤k≤1 i skończona miara A_n; DCT. |
| 37. Aproksymacja w przestrzeniach Bochnera (1372) | PASS lokalny | PASS lokalny | Silna mierzalność; proste na A_n; norma i rozszerzenie. |
| 38. Norma operatora całkowania (1434) | PASS lokalny | PASS lokalny | Norma operatora z |h|x; przypadki zerowe. |
| 39. Znaczenie wyboru miary reprezentującej (1456) | PASS lokalny | PASS lokalny | Największa miara, σ-skończoność i L¹. |
| 40. rtpc:prop:daniell-riemann-stieltjes (1469) | PASS lokalny | PASS lokalny | Dini i identyfikacja miary RS/LS z konwencją a. |
| 41. Integrator o ograniczonym wahaniu (1509) | PASS lokalny | PASS lokalny | Jordan V=U+W, reprezentacja ze znakiem i norma. |

### RTPC-14 — 10 jednostek, 8 środowisk proof

| Jednostka (wiersz) | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. rtpc:def:multidim-gauge (7) | PASS lokalny | PASS lokalny | Podział znaczony, kula, suma objętości i typ f. |
| 2. Wielowymiarowy lemat Cousina (23) | PASS lokalny | PASS lokalny | Połówki, zwartość i diam→0. |
| 3. rtpc:def:multidim-kh (39) | PASS lokalny | PASS lokalny | Kwantyfikatory drobności, rzeczywiste wartości. |
| 4. Jednoznaczność, liniowość i kryterium Cauchy'ego (47) | PASS lokalny | PASS lokalny | Minimum cechowań, Cauchy, liniowość. |
| 5. Uzupełnianie podziału częściowego (75) | PASS lokalny | PASS lokalny | Siatka końców boków, wnętrza rozłączne. |
| 6. Lokalność i skończona addytywność (101) | PASS lokalny | PASS lokalny | Cauchy po wspólnym dopełnieniu; addytywność przez minimum. |
| 7. Wielowymiarowy lemat Saksa--Henstocka (140) | PASS lokalny | PASS lokalny | Zastąpienie komórek, budżety η i osobne znaki. |
| 8. rtpc:thm:multidim-kh-lebesgue (184) | PASS lokalny | PASS lokalny | Regularność Lebesgue’a i warstwy; błąd 5η. |
| 9. Zmiana wartości na zbiorze miary zero (242) | PASS lokalny | PASS lokalny | Różnica na zbiorze zerowym, uzupełnienie miary. |
| 10. Zbieżność jednostajna (259) | PASS lokalny | PASS lokalny | Cauchy przez jednostajną różnicę, bez ograniczoności f_k. |

### RTPC-15 — 11 jednostek, 8 środowisk proof

| Jednostka (wiersz) | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. rtpc:def:mawhin (4) | PASS lokalny | PASS lokalny | Regularność min/max; progi i kwantyfikatory. |
| 2. Konwencje regularności (22) | PASS lokalny | PASS lokalny | Normy równoważne, nierówność regⁿ≤ρ≤reg. |
| 3. Regularny lemat Cousina (50) | PASS lokalny | PASS lokalny | L_j/N_j, wspólne połówki bez zmiany regularności. |
| 4. rtpc:cor:mawhin-basic (69) | PASS lokalny | PASS lokalny | Zawieranie klas podziałów i zgodność wartości. |
| 5. Redukcja jednowymiarowa (86) | PASS lokalny | PASS lokalny | n=1: regularność 1. |
| 6. rtpc:thm:mawhin-local-saks (99) | PASS lokalny | PASS lokalny | Cauchy i uzupełnienie rodzin; addytywność, suma modułów. |
| 7. Cechowanie na zbiorze zerowym (163) | PASS lokalny | PASS lokalny | Warstwy N_j, regularność zewnętrzna, budżet ε2⁻ʲ. |
| 8. Zmiany na zbiorach zerowych i granice jednostajne (186) | PASS lokalny | PASS lokalny | Null przez KH, zbieżność jednostajna z Cauchy. |
| 9. Wzór Gaussa dla całki Mawhina (223) | PASS lokalny | PASS lokalny | Strumień stały 0, liniowy tr A|J|, reszta z reg. |
| 10. Całkowanie pochodnych cząstkowych (284) | PASS lokalny | PASS lokalny | Pole ue_j, dwa brzegi i n=1. |
| 11. Dywergencja niecałkowalna bezwzględnie (312) | PASS lokalny | PASS lokalny | u′=2t sin−2/t cos; podstawienie, szereg harmoniczny, Tonelli. |

### RTPC-16 — 45 jednostek, 37 środowisk proof

| Jednostka (wiersz) | R3 | S3 | Odczyt merytoryczny |
|---|---|---|---|
| 1. rtpc:def:pf-rect (13) | PASS lokalny | PASS lokalny | Równoległe kierunki, r_E i rodziny skończone, próg. |
| 2. przyklad (47) | PASS lokalny | PASS lokalny | Boki h,h², r_E=1, reg=h. |
| 3. rtpc:prop:pf-rect-inclusions (54) | PASS lokalny | PASS lokalny | Odwrotna inkluzja klas całkowalności, regularny Cousin. |
| 4. Kurzweila--Jarníka, 1992 (72) | PASS lokalny | PASS lokalny | wPf: przecięcie z Q; Pf: rozcięcie i algebraiczne różnice, kontrola rodzin przez SH. |
| 5. rtpc:cor:pf-gluing (266) | PASS lokalny | PASS lokalny | Sklejanie przez wspólne L i null. |
| 6. Lokalność całki prostokątnej Pf (285) | PASS lokalny | PASS lokalny | Lokalność: oszacowanie dla rodzin częściowych i wPf. |
| 7. Funkcja zbioru typu charge (352) | PASS lokalny | PASS lokalny | Charge: addytywność i lokalna kontrola; zależność modulo null. |
| 8. rtpc:prop:charge-continuity (379) | PASS lokalny | PASS lokalny | Różnice zbiorów, P nierówności i dwa limity. |
| 9. Ograniczanie funkcji typu charge (401) | PASS lokalny | PASS lokalny | Przecięcie, parametr η/(1+P(A)). |
| 10. rtpc:def:pfeffer-r (449) | PASS lokalny | PASS lokalny | Regularność z dodatnim mianownikiem, dopuszczalne cechowania; charge skupiona. |
| 11. Zgodność z całką Lebesgue'a (468) | PASS lokalny | PASS lokalny | Obcięcie L¹, oszacowanie modułów przez regularność miary. |
| 12. rtpc:thm:pfeffer-divergence (506) | PASS lokalny | PASS lokalny | Gładka aproksymacja strumienia, Dv, kontrola dP(B). |
| 13. rtpc:def:strong-regular-bv (566) | PASS lokalny | PASS lokalny | Izoperymetryczność względna i znacznik w domknięciu istotnym. |
| 14. rtpc:def:pfeffer-rstar (578) | PASS lokalny | PASS lokalny | Globalna R_* względem G; właściwy typ i lokalne przedłużenie. |
| 15. przyklad (593) | PASS lokalny | PASS lokalny | Dwie kule: minimum dodatnie, obwód względny 0. |
| 16. Malý'ego--Pfeffera, 2016 (601) | PASS lokalny | PASS lokalny | Jednoznaczność z prawie wypełnienia; R tylko dla λ_n; sklejanie i n=1 dalej. |
| 17. Gauss--Green z dopuszczalnymi osobliwościami (623) | PASS lokalny | PASS lokalny | Ciągłe v, punktowa Lipschitzowskość poza cienkim S; dowód dalej. |
| 18. Izoperymetryczność kostek (643) | PASS lokalny | PASS lokalny | Poincaré i ślad na kostce, splot wewnątrz, lsc wariacji. |
| 19. Aproksymacja kostkowa zbiorów BV (766) | PASS lokalny | PASS lokalny | Siatka i średnie, kierunkowy BV, warstwy, próg [1/4,3/4]. |
| 20. Dodatniość na kostkach (828) | PASS lokalny | PASS lokalny | Aproksymacja kostkowa i ciągłość charge. |
| 21. Geometryczne narzędzia teorii BV (841) | PASS lokalny | PASS lokalny | Pokrycia dyadyczne cienkiego zbioru; reszta warstwami, nie pojedynczymi kostkami; unikalność. |
| 22. rtpc:cor:rstar-linear-positive (1013) | PASS lokalny | PASS lokalny | Minimum cechowań; dobór θ; dodatniość na kostkach. |
| 23. Monotoniczność całki nieoznaczonej (1034) | PASS lokalny | PASS lokalny | Różnica h−f, dodatniość. |
| 24. Zmiany na cienkim zbiorze (1049) | PASS lokalny | PASS lokalny | Zerowanie cechowania na cienkim S. |
| 25. Zbiór dodatniej górnej gęstości obwodu (1071) | PASS lokalny | PASS lokalny | 5r i warstwy; n=1 atomy. |
| 26. Mała część przecięcia komórki (1096) | PASS lokalny | PASS lokalny | Gęstość 0/1, globalna izoperymetria, względny obwód mały. |
| 27. Kontrola błędów przecięcia (1148) | PASS lokalny | PASS lokalny | Grupowanie znaku, sumy obwodów i regularność Lebesgue’a. |
| 28. Kryterium lokalne i ograniczenie całki (1219) | PASS lokalny | PASS lokalny | Obie implikacje lokalizacji, dwa warianty G i rozkład na warstwy. |
| 29. Sklejanie na zbiorach BV (1291) | PASS lokalny | PASS lokalny | Lokalizacja i liniowość przedłużeń. |
| 30. Regularność przecięcia z ustalonym zbiorem BV (1314) | PASS lokalny | PASS lokalny | |A∩B|>|B|/2, dP(A∩B) kontrolowane; inkluzja R⊆R_*. |
| 31. Jednoznaczność całki $R$ (1392) | PASS lokalny | PASS lokalny | Przeniesienie unikalności R_* na R. |
| 32. Cienkość reszty przy wyczerpaniu BV (1408) | PASS lokalny | PASS lokalny | Wyczerpanie bez monotoniczności, połowa objętości kuli, 5r i P ograniczony. |
| 33. Domknięcie względem całkowania niewłaściwego (1475) | PASS lokalny | PASS lokalny | Cienka reszta, najmniejszy indeks, błędy sumowalne, ciągłość charge. |
| 34. Zbieżność całek po wyczerpaniu nie wystarcza (1543) | PASS lokalny | PASS lokalny | 1/x1: symetria 0, log k na prawej części przeczy ciągłości. |
| 35. Radialna całka warunkowo zbieżna (1582) | PASS lokalny | PASS lokalny | Strumień nω_n sin1, wewnętrzna sfera −nω_n k⁻ⁿsin(kⁿ), cos/t rozbieżne. |
| 36. Różniczkowalność względna (1652) | PASS lokalny | PASS lokalny | E_m zwarte, McShane, Rademacher, punkty gęstości 1; Gauss–Green także w zerowych warstwach bez różniczki. |
| 37. rtpc:thm:rstar-equi (1840) | PASS lokalny | PASS lokalny | Granica charge przez jednolity warunek, ε/2 i skończona rodzina. |
| 38. Zbieżność całek na ustalonym zbiorze BV (1882) | PASS lokalny | PASS lokalny | Skupienie i lokalizacja granic. |
| 39. Niezmienniczość względem zmian na zbiorze zerowym dla całki względem objętości (1908) | PASS lokalny | PASS lokalny | L¹ o ograniczonym nośniku, modyfikacja null przez liniowość. |
| 40. Składanie całek względem charge (1943) | PASS lokalny | PASS lokalny | Warstwowanie |u| i sumowalny błąd, obie implikacje. |
| 41. Geometria podziału po zmianie zmiennych (1991) | PASS lokalny | PASS lokalny | Federer, zachowanie gęstości, P i regularność przez bi-Lipschitz. |
| 42. Zmiana zmiennych Malý'ego--Pfeffera (2092) | PASS lokalny | PASS lokalny | Charge obrazowa, GMT-05, McShane, podstawienie i reguła łańcuchowa; uzupełnienie null. |
| 43. Podstawienie afiniczne (2231) | PASS lokalny | PASS lokalny | Afiniczna T odwracalna, dodatni |det T|. |
| 44. Postać Stokesa na zbiorze BV (2252) | PASS lokalny | PASS lokalny | dω=div v dx_1∧…∧dx_n, orientacja i znaki, n=1. |
| 45. rtpc:thm:rstar-one-dimensional (2296) | PASS lokalny | PASS lokalny | Silnie regularne BV w n=1 to przedziały modulo null; ciągła pierwotna i skorygowany budżet SH; zerowe znaczniki przeliczalne. |

Tekst ciągły: RTPC-13 — wzory kraty, Baire/Borel, porównanie miar, kontrprzykład p=∞, rozróżnienie integratora od funkcji podcałkowej i KH; RTPC-14 — konwencja λ_n, wzór obwodu prostopadłościanu (również n=1), przykład boków h,h² i granica ilorazu; RTPC-15 — lokalność normy/gauge, ograniczenie sklejania i jawne przywołanie kontrprzykładu literaturowego; RTPC-16 — rozdzielenie Pf/R/R_*, konwencja BV, r, cechowanie z cienkim zbiorem zer, addytywność modulo null, pojęcie obwodu względnego, jawne odwołanie do Federera i podsumowanie klas. Dodatkowe dowody poza bezpośrednio poprzedzającymi twierdzeniami (jednoznaczność, inkluzja, Gauss–Green) objęte wskazanymi jednostkami. Zewnętrznych rezultatów historycznych nie przedstawiamy jako dowiedzionych przez ten audyt.

## Zależności i kontrole statyczne

- `chapters/pl/measure_theory/02-miary-i-ich-podstawowe-wlasnosci.tex` — `7eb4751ce38e55a5cbc8f2c796fe4ca0b1b20e7c`.
- `chapters/pl/measure_theory/03-miary-zewnetrzne-i-konstrukcja-caratheodoryego.tex` — `75791ebfd0e487fded6ceb634e7ed8083f46baf7`.
- `chapters/pl/measure_theory/06-funkcje-mierzalne-i-ich-aproksymacja.tex` — `7cc4bf6e9b3bdbd04c8ec25a93e9d764ac52a696`.
- `chapters/pl/measure_theory/07-konstrukcja-calki-lebesguea.tex` — `f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6`.
- `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex` — `f3b6b0a687891c507585dabd9738ef8acad83c7b`.
- `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex` — `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`.
- `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex` — `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`.
- `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex` — `87a497048f3ffde0bffb4898d00dfe6e92eb80be`.
- `chapters/pl/geometric_measure_theory/01-twierdzenia-pokryciowe-vitaliego-i-besicovitcha.tex` — `dc0617f5844848512a5423e7b171c7326691ae9f`.
- `chapters/pl/geometric_measure_theory/05-wzor-na-pole-powierzchni-krotnosci-i-koobszar.tex` — `bf445bdd77cf1d3951cd06b8b33250650338dfb0`.
- `chapters/pl/geometric_measure_theory/06-zbiory-prostowalne-funkcje-bv-i-zbiory-o-skonczonym-obwodzie.tex` — `6f599e2d588b8eb4f5ae35d629d424528a034d63`.
- `chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex` — `ef91be981648a81befd0deae32d5295afe212572`.
- `chapters/pl/extended_differentiation_integration/10-calka-lebesguea-stieltjesa.tex` — `6343174887674c5f9660ba2de2bf6dab675b1309`.
- `chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex` — `0fd7a8e40ecd2149f495e405b1580a33b9b29aff`.

RTPC-04 i RTPC-10 są zmienione w poprzednich partiach tego samego kandydata; ich produkcyjne bloby pozostają historyczne. Pozostałe wskazane zależności mają zgodne bloby w ITER6. Wspólne uzgodnienie bazy przed CI konieczne. Lokalnie sprawdzono wszystkie jawne cele odsyłaczy (kwalifikowane oraz zwykłe, w obrębie przeczytanych źródeł); to nie jest produkcyjny resolver.

| Rozdział | Zachowane etykiety | Odsyłacze | Niezamknięte środowiska | Brak celu w przeczytanych źródłach |
|---|---:|---:|---:|---:|
| RTPC-13 | 38 | 113 | 0 | 0 |
| RTPC-14 | 11 | 8 | 0 | 0 |
| RTPC-15 | 11 | 13 | 0 | 0 |
| RTPC-16 | 44 | 94 | 0 | 0 |

Nie uruchamiano kompilacji, skanera standardów ani resolvera, nie zmieniano rejestrów. Następny etap: jeden wspólny izolowany odbiór techniczny całej delty RTPC-02–16, uzgodnienie aktualnej bazy i zależności, następnie formalizacja i scalenie po wymaganych bramkach. Globalne S oraz rozpoznanie luk rachunku różniczkowego pozostają otwarte.
