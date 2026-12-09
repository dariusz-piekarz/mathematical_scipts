# AT-36 — pierwsza stabilizacja: rewalidacja 5–6, odczyt 7 (09.12.2026)

Baza aa95f8da64b6b39a1dc76e279915ce93e8b5a21b; blob przed zmianą 329b8d9379ad0547df604f4d44993267eed42fad. Zakres: lokalny odczyt napraw 5–6 ze stabilization-01c, pierwszy odczyt sekcji 7. Sekcje 1–6 zachowane znakowo. 12 celowanych zmian; 54/54 etykiety, 27/27 proof; statyczna kontrola domknięcia środowisk PASS. Bez CLI, CI, PDF i formalnych awansów.

## Lokalny odczyt napraw 5–6
- prop:at-mu-lazard-grading: R3/S3 PASS w lokalnym odczycie. Jawnie c_ij należą do wymaganych jednorodnych składowych, homomorfizm klasyfikujący zachowuje gradację na generatorach.
- fact:at-mu-quillen i cor:at-mu-polynomial: R3/S3 PASS w zakresie dopisanego źródła i zależności; zachowano poprzednie świadectwo Milnora ze stabilization-01c, nie deklarujemy ponownego odczytu jego PDF. Parzysty podpierścień jest właściwą przeciwdziedziną twierdzenia Quillena, pełna identyfikacja korzysta z zaniku stopni nieparzystych.
- Kontekst MU_*MU: R3/S3 PASS. Typy homomorfizmów jednostek są jawne i zgodne z AT-33.
- def:at-mu-hopf-algebroid i thm:at-mu-lazard-hopf: R3/S3 PASS w zakresie zmiany. Homomorfizmy unitalne, relacja u eta_R(a) ⊗ v = u ⊗ eta_L(a)v zapewnia dobre określenie mapy do pierścienia testowego. Zachowano wcześniejszy rachunek składania i gradacji.
- fact:at-mu-cooperation-polynomial: R3/S3 PASS. Sprawdzono Ravenela lematy 4.1.7–8, s.104, wniosek 4.1.9, s.105, i twierdzenie 4.1.11, s.106 na obrazach PDF. Dla E=MU wzór 4.1.8 jest dokładnie x_R=f(x_L). Pierwsza różnica dwóch ścisłych morfizmów aT^d nie występuje w mieszanych składnikach stopnia d (minimum d+1); porównanie współczynnika X^(d-1)Y daje da=0. MU_*MU bez torsji z prezentacji wielomianowej nad wolnym abelowym MU_*.
- thm:at-mu-hopf-identification: R3/S3 PASS lokalnie. Obydwie jednostki zachowane, zatem mapa na tensorze respektuje relacje równoważące; odwrotna para daje odwrotność. Künneth dla E=X=MU i płaskość oraz trzy mapy wstawiające jednostkę odpowiadają składaniu f23 po f12, bez zamiany konwencji. Pozostałe kroki zachowano z poprzedniego odczytu.
- Po połączeniu ze świadectwem stabilization-01c: sekcje 5–6 uzyskały pierwszy czysty odczyt. Sekcje 1–4 zachowują wcześniejsze świadectwa.

## Pierwszy odczyt sekcji 7
- Kontekst lokalizacji: R3 defekt naprawiony (źródło i konstrukcja teleskopu lokalizującego, zachowanie granic i obliczenie grup); S3 defekt naprawiony (typ strzałek i multiplikatywność). Cnossen 7.2.3–4 i 7.2.9, odczyt HTML. Lokalny odczyt po zmianie otwarty.
- lem:at-mu-formal-log: R3/S3 PASS w odczycie rekurencji i pochodnych; uzupełniono kontekst racjonalizacji i uzasadnienie injekcji, odbiór lokalny otwarty.
- def:at-mu-p-typical i prop:at-mu-p-typical-log: R3 PASS co do równoważności kryterium po racjonalizacji; doprecyzowano liczbę składników i relację zeta^q=1. Lokalny odczyt otwarty.
- fact:at-mu-hazewinkel: uzupełniono typ logarytmu i dowód naturalności wyboru przez uniwersalne prawo. R3/S3 naprawione; zewnętrzne twierdzenie Ravenel A2.1.25, s.347 oraz Rognes (3.1), s.948 potwierdzone. Nie przyjmujemy nieprawdziwej jednoznaczności wszystkich praw p-typowych w klasie ścisłego izomorfizmu. Lokalny odczyt otwarty.
- prop:at-mu-p-idempotent: R3/S3 PASS w odczycie, alpha beta = id z reprezentowalności i naturalności, beta alpha idempotent. Zależność od zmienionej typizacji do lokalnego odczytu.
- fact:at-mu-bp i tekst po fakcie: R3 defekt naprawiony (multiplikatywność przekroju beta wynika z multiplikatywności alpha i e oraz rozszczepienia; wzór na eta_R(logarytmu) sprawdza kierunek t_n); S3 doprecyzowano mapy i stopnie. Ravenel 4.1.12, 4.1.18–19, s.106,108–109 oraz A2.1.26–27, s.347–348, Rognes s.948–949, obrazy PDF odczytane. Nie wyprowadzamy realizacji widmowej z algebry i nie twierdzimy nic o E_infty. Lokalny odczyt otwarty.
- def:at-mu-n-series: R3/S3 PASS. prop:at-mu-n-series: R3 PASS, S3 poprawiono kontekst redukcji, lokalny odczyt otwarty.
- lem:at-mu-height-leading: R3 PASS (Frobenius i współczynnik e niezerowy), S3 doprecyzowano indeksy rozkładu. def:at-mu-height, prop:at-mu-height-invariant: R3/S3 PASS w odczycie, przypadek zerowego szeregu i rozszerzenie ciała zachowane; zależność od poprawionej jednostki do odbioru.
- Związek z metodami chromatycznymi: R3/S3 PASS w zakresie płaskości i ograniczeń zakresu; zależność od BP i AT-33 sprawdzona w poprzednim odczycie. Nie powtarzamy dowodu zbieżności.

Źródła faktycznie odczytane w tym kroku: Cnossen §7.2 (HTML, https://animarium.org/stable-homotopy-higher-algebra/section/localization-and-completion/localization-at-a-prime/); Ravenel Complex Cobordism (PDF s.104–106,108–109,347–348, obrazy); Rognes J. Topol. 13 s.948–949 (obrazy). Pełny przegląd pozostałych archiwów nadal otwarty, brak nowych przykładów. Zmiany: konstrukcja i źródło lokalizacji; jawna racjonalizacja i typ logarytmu; zakres sumy formalnej; uzasadnienie relacji pierwiastka jedności; typ współczynników logarytmu; naturalność wyboru przez uniwersalność; dokładne strony konstrukcji BP; multiplikatywność przekroju z idempotentu; źródło kierunku t_n; kontrola kierunku przez prawą jednostkę; kontekst redukcji; jawne indeksy rozkładu.

Pierwszy odczyt 7/7 sekcji, czysta pierwsza stabilizacja 6/7. Następnie lokalny odczyt napraw sekcji 7 i druga stabilizacja sekcji 1–2. Bez formalnego DK-01, E3 ani DG-01.
