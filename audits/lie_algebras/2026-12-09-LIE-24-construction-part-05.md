# LIE-24 — tworzenie grupy 5 i zamknięcie etapu pisania (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`, commit treści 489145eae2abe43658e2cd370f9a8b5aae874702, korekta identyfikatora odsyłacza TR-03 w commicie 1866d5338af57895c0001e6ce220c4a814b08437, aktualny blob 4b9600011a8eb479d7a04669dbaafe6dcb11d373. Grupy 1–4 zachowane bez zmian merytorycznych. Ukończono 5/5 grup.

## Nowy materiał

- Formalne szeregi potęgowe nad Z i Q, współczynnikowe działania i szereg wymiarów.
- Tożsamość iloczynowa Witta: liczenie słów i uporządkowanych iloczynów z faktoryzacji Lyndona, skończoność wkładów w każdym stopniu i stabilizacja współczynników iloczynów częściowych.
- Wzór wymiarowy Witta: formalne różniczkowanie, reguła iloczynu i odwrotności, uzasadnienie przejścia od iloczynu skończonego do nieskończonego poprzez zgodność współczynników do ustalonego stopnia, porównanie współczynników, skończone odwrócenie sumy po dzielnikach. Arytmetyka w Q, nie w K; przypadki d=0 i d=1.
- Jednorodne prezentacje: dowolny zbiór generatorów i przemienny monoid addytywny, przegrupowanie składowych według przypisanych stopni, jednorodny ideał relacji i gradacja ilorazowa, własność uniwersalna oraz zachowanie stopni. Puste zbiory generatorów i relacji. Most do LIE-25 bez wyprzedzania jego wyników.

## Właściciele i zależności

Odczytano TG-10 `chapters/pl/galois_theory/10-struktura-cial-skonczonych-i-wielomiany-nierozkladalne.tex`, blob 462033d9e6ffebe738c4367e6ad4f1e801824e26: istniejący właściciel definicji funkcji Möbiusa aa:def:mobius i lematu aa:lem:mobius-sum. Nie powtarzano dowodu lematu; zastosowano go z odsyłaczem kwalifikowanym TG-10 i rozpisano odwrócenie właściwe dla wymiarów algebr Liego. TR-03 `chapters/pl/representation_theory/03-pierscienie-niezmiennikow-grup-skonczonych.tex`, blob e5b1265c3025b297b1531df5a8dcdbb91837c40e, właściciel aa:def:invariants-hilbert w kontekście pierścienia niezmienników; odsyłacz tematyczny, bez zależności dowodowej. Identyfikatory TR-03 i TG-10 potwierdzono w entrypointach książek, etykiety w źródłach. Dodatkowo celowany odczyt TG-09, AA-09/10/11, ALG-04/16/17, AM1-01, LIE-13 i archiwum 05 nie wykazał innego właściciela potrzebnego odwrócenia Möbiusa. Wstępny odczyt niepoprawnej ścieżki AA-09 zwrócił 404; poprawną ścieżkę ustalono z katalogu i odczytano. Pełny skan historii pozostaje otwarty.

## R3/S3 i zakres odbioru

Przy pisaniu jawne typy i zakresy: K, d, n, ell_n, R[[t]], współczynniki, szeregi częściowe, funkcja Möbiusa, dzielniki dodatnie, X, M, delta, D, relacje, ideał, iloraz, homomorfizmy, składowe. Uwzględniono d=0,1, m=0, pusty iloczyn, charakterystykę dodatnią, dowolny monoid i pusty zbiór. Bez formalnego odbioru R3/S3.

Kontrola statyczna etapu pisania: 34 różne etykiety, 19 środowisk proof, 59 wystąpień ref, 34 różne cele ref, 3 kwalifikowane odsyłacze atlasref, zrównoważony stos środowisk. Kontrola identyfikatorów źródłowa, nie pełny resolver. Brak CI/PDF/P2, walidatora matematycznego, formalnego DK-01/E3/DG-01 i aktywacji; nie zmieniano rejestrów produkcyjnych ani manifestów. Pokrycie napisanego materiału 24/27, odebranego matematycznie 23/27 według planu lokalnego.

Następnie pełny audyt naprawczy pięciu grup LIE-24 z osobnym R3/S3, następnie dwie czyste stabilizacje i sceptyczny odbiór. Integracja LIE-18–23 niezależnie.
