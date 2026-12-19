# Rozdział 18 — pierwsza stabilizacja i czysty odczyt przykładów (08.12.2026)

Odrębny odczyt po audycie naprawczym. Źródło: `drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex`, blob 345bb948899fe7f5afeb6530775abd174b14824d, ostatnia korekta TeX b862c3a6b235669928083c6e9316893e6538e289. Raport naprawczy: `audits/lie_algebras/2026-12-08-LIE-18-repair-review.md` (blob 6b6d3ed4f2d3f538b7c0cfd3461a3ac8d658c8de). Wszystkie osiem zapisanych bezpośrednich zależności ma zgodne bloby. Nie zmieniono TeX-u.

## Pokrycie teorii

| Zakres źródła | Jednostki i wynik |
|---|---|
| 7–60 | Definicja U(g) wraz z właściwością ideału: projekcja na stopień zero jest multiplikatywna dzięki nieujemnym stopniom, nie zeruje jedynki. lie:thm:enveloping-universal — sprawdzono K-liniowość, relacje ideału, indukcję homomorfizmu przez iloraz i jednoznaczność z surjektywności. lie:cor:enveloping-modules — zgodność ustalonej struktury K-liniowej, działanie jedynki, centralność skalarów, odwracalność odpowiedniości i zgodność homomorfizmów. PASS. |
| 62–136 | lie:thm:pbw — funkcjonały współrzędnościowe działają również dla nieskończonej bazy, ponieważ każdy wektor ma skończony nośnik. Miernik (długość, inwersje) maleje dla każdego składnika redukcji. W przypadku dwóch rozłącznych par ich zastąpienia dają ten sam rozwinięty iloczyn; wspólna pozycja wymusza trzy różne indeksy w kolejności malejącej. Porównanie dwóch dróg redukcji jest wykonywane na słowach krótszych, zatem użycie hipotezy indukcyjnej nie jest cykliczne. Różnica odpowiada minus sumie Jacobiego; równe indeksy obsługuje warunek [x,x]=0, bez dzielenia przez dwa. N zeruje dwustronny ideał, a na słowach uporządkowanych działa identycznościowo. lie:cor:pbw-embedding — niezależność jednomianów długości jeden; g=0 poprawnie daje K. PASS. |
| 138–166 | lie:def:pbw-filtration — rosnąca i wyczerpująca filtracja, stopień iloczynu, zmiana reprezentantów w obu zmiennych, także p=q=0. Łączność na klasach jednorodnych i przedłużenie dwuliniowe. lie:thm:pbw-associated-graded — komutator obniża stopień; mapa z S(g) zachowuje stopnie. W skończonym nośniku rzutu do S(V0) można użyć skończenie wymiarowego wyniku AL-11, więc dowód nie zakłada skończoności wymiaru g. Bijekcja baz w każdej składowej, w tym zerowej. PASS. |
| 194–249 | Zanurzenie U(h) i wolność jako prawego modułu: zgodny porządek baz, jednoznaczność współrzędnych i działanie przez mnożenie z prawej. lie:def:induced-module — poprawne strony iloczynu tensorowego, zbilansowanie przez łączność, zgodność działania K. lie:thm:induced-pbw — dwie mapy liniowe na rodzinach o skończonym nośniku i tensorach prostych, sprawdzono obydwa złożenia i injektywność włączenia. lie:thm:induced-universal — ograniczenie jest h-liniowe, odwrotne przedłużenie dobrze określone dzięki zbilansowaniu, zgodne z U(g); jednoznaczność na generatorach. Dla h=g baza dopełnienia daje tylko słowo puste; dla h=0 i M=0 formuły także pozostają sensowne. PASS. |
| 251–296 | Działanie b⁺ na K_lambda dobrze określone dzięki sumie prostej, nawias znika na module. lie:thm:verma-induced — baza U(n⁻) daje niezerowy generator; sprawdzono hipotezy rozkładu trójkątnego i twierdzenia o module Verma z 12; h_i rozpinają h, e_i generują n⁺, więc odwrotna mapa jest b⁺-liniowa na generatorze. Złożenia zachowują generatory i są identycznościami. lie:cor:verma-pbw-weights — PBW, jednowymiarowość przestrzeni korzeniowych, działanie h na kolejnych czynnikach. Argument końcowy o krotnościach porównuje współczynniki różnych wag; skończona wysokość ogranicza sumę wykładników. Funkcja partycji Kostanta stosowana wyłącznie w swojej dziedzinie. Dowód równoważności zależy od 12, nie odwrotnie. PASS. |

Odczyt wszystkich dziewięciu jawnych dowodów i argumentów poza środowiskiem proof w sekcjach 1–3, 5–6; sekcja 4 objęta poniższym odczytem. Nie stwierdzono potrzeby korekty matematycznej, notacyjnej ani językowej w tym odczycie.

## Czysty odczyt przykładów (1/1)

- lie:ex:pbw-abelian (172–175): określono dane, cel, zgodność ideałów, istnienie i multiplikatywność mapy wielomianów, bijekcję baz; przypadek zerowy wskazany. PASS.
- lie:ex:pbw-heisenberg (177–192): wykorzystano zweryfikowane rachunki z raportu naprawczego (bez ponownego przeliczania). Źródło i bezpośrednie zależności niezmienione. Sprawdzono wystarczalność zapisu kroków: jawne relacje komutacyjne, wybór porządku, dwa przejścia rachunkowe, uzasadnienie komutowania z, stopnie filtracji i interpretacja wyniku oraz nieprzemienność. Hipoteza charakterystyki zero zgodna z przywołanym przykładem w 02. PASS.

Przykłady 2/2 w czystym odczycie. Sceptyczny odbiór odrębny pozostaje otwarty. Nie wykonano ponownego rachunku ani nie nadano formalnego E3.

## Statyczna kontrola

6 sekcji, 9 dowodów, 2 jawne przykłady, 15 etykiet, 25/25 różnych celów odsyłaczy znalezionych, 0 lokalnych duplikatów, 0 błędów zagnieżdżenia środowisk. Kontrola nie zastępuje walidatora repozytorium i kompilacji.

## Zależności

- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 98ad29e456a50565615d318245de4735151ca760
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b65d87c07483a37724a0d43bec925a797496cb0f
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb
- `chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex`: c9685c4eb2db414904ff47174ca616fe0172ea20
- `chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex`: 02c558c6f468eb4b15291f7868cfd64b7b8b5bed
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f
- `chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex`: ff1ca39cbd4b715c610635abe9ed8768206656d4
- `chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex`: be03b5ffdaef6e8833da46e147799df82b0c322c

## Następny krok

Pierwsza stabilizacja teorii 1/2, czysty odczyt przykładów 1/1. Druga stabilizacja teorii, sceptyczne odbiory teorii i przykładów oraz integracja i techniczny odbiór (w tym importy AL/AA, CI, PDF) nadal otwarte. Nie nadano formalnego DG-01 ani E3. Aktywne rozdziały 01–17 i rejestry formalne niezmienione. Następna partia: druga stabilizacja teorii; odrębny sceptyczny odbiór przykładów może nastąpić wraz z nią, bez powtarzania rachunków.
