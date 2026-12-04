# AM2-04–06 — bezpośredni pełny audyt przykładów E (04.12.2026)

Na podstawie nowej decyzji użytkownika: jeden pełny krytyczny odbiór przykładów już spełniających E3, bez powtarzania stabilizacji. Ocena merytoryczna nie zastępuje technicznego E3 ani ogólnego audytu dowodów. Przejrzano jawne przykłady, konstrukcje przykładowe w uwagach, objaśnienia, rysunki źródłowe i hipotezy stosowanych wyników. Nie dodano ani nie zmieniono przykładów.

## AM2-04 — 89ebb85ee2412b17b88a2ced4891120d961584aa

Pięć przykładów formalnych:
- Iloczyn geometryczny: każdy składnik ma potęgę q^n; także q=0 przy q^0=1. Oba szeregi są bezwzględnie zbieżne, suma wynosi (1-q)^(-2), dla q=1/2 daje 4.
- Mertens: pierwszy szereg bezwzględnie zbieżny, drugi naprzemienny; c_n=b_n+c_(n-1)/2. Gdyby szereg c był bezwzględnie zbieżny, z nierówności dla b_n wynikałaby bezwzględna zbieżność szeregu harmonicznego naprzemiennego, sprzeczność.
- Rozbieżny iloczyn dwóch szeregów warunkowo zbieżnych: wszystkie składniki c_n mają ten sam znak, mianownik nie przekracza n+1, zatem |c_n|≥1, również dla n=0.
- Zbieżny iloczyn warunkowy: rozkład na ułamki daje 2H_(n+1)/(n+2), poprawne przesunięcie indeksu. Monotoniczność H_m/(m+1) wynika z H_m≥1, oszacowanie ogona daje granicę 0. Leibniz i Abel dają S², dolna granica 2/(n+2) wyklucza zbieżność bezwzględną.
- Macierze: oszacowanie normy operatorowej, ciągłość dwuliniowa i hipotezy Mertensa są prawidłowe; E12E21=E11, E21E12=E22, więc kolejność mnożenia ma znaczenie.

Uwaga o wyliczeniu par: dowolna bijekcja obejmuje skończony początek par (0,k), a ich moduły mają nieograniczone sumy. Wstępne przeindeksowanie i geometryczny rysunek trójkąta/kwadratu dla N=4 poprawnie rozróżniają oba zbiory indeksów. Rozwinięcia dwuliniowe zachowują kolejność argumentów.

## AM2-05 — b04ed7020e3e6901df04d041e317a76e40529725

Siedem przykładów formalnych:
- Trzy iloczyny teleskopowe: dla N=2 oraz ogólnego N poprawne wyniki 1/N, (N+1)/2, (N+1)/(2N). Tylko ostatni ma niezerową skończoną granicę.
- Ogon iloczynu 1+2^(-n): wszystkie czynniki niezerowe, s_N=2^(-N)<1 dla N≥1, oszacowanie 1/(2^N-1) i 1/1023<1/1000.
- Pary 1+1/k, k/(k+1): parzyste iloczyny 1, nieparzyste 1+1/k; suma odchyleń 1, lecz szereg modułów rozbieżny.
- Przestawienie dwóch czynników dodatniego odchylenia na jeden ujemny: indeksy pokrywają wszystkie dodatnie całkowite; Q_(3m)=(2m+1)/(m+1), dwa pozostałe podciągi mają tę samą granicę 2.
- Pary ±1/sqrt(k+1): wszystkie czynniki dodatnie, sumy częściowe szeregu dążą do 0, iloczyny parzyste 1/(m+1), nieparzyste (1+1/sqrt(m+1))/m dążą do 0.
- Pary 1+t_k, 1/(1+t_k): iloczyn zbiega do 1, odchylenia pary mają sumę t_k²/(1+t_k)≥1/(2k), więc cały ciąg sum częściowych dąży do +∞.
- Naprzemienne odchylenia 1/(n+1): wszystkie czynniki dodatnie, Leibniz i zbieżność sumy kwadratów spełniają hipotezy kryterium, harmoniczny szereg modułów wyklucza bezwzględną zbieżność.

Uwaga z a_n=-2 prawidłowo rozróżnia zbieżność iloczynu modułów i iloczynu pierwotnego. Zastosowania nie wymagają dodatkowych przykładów; definicja zbieżności do niezerowej granicy jest stosowana konsekwentnie.

## AM2-06 — e4d1eddf4d9c821d477b7002209b0b5fe44c806b

Trzy przykłady formalne:
- Dwie przekątne: suma każdego wiersza 0, kolumny pierwszej 1 i pozostałych 0. R_mn=min(m,n)-min(m,n-1), stąd 1 dla n≤m i 0 dla n>m. Ciągi kwadratów oraz prostokątów o jeden szerszych dają różne granice, a suma modułów jest nieograniczona. Rysunek kwadratu 4×4 i prostokąta 4×5 odpowiada obu wynikom.
- Dwa wiersze z naprzemiennymi znakami: sumy prostokątne zerowe dla m≥2, ale każdy z dwóch szeregów wierszy rozbieżny. Granica Pringsheima nie implikuje istnienia sum iterowanych.
- Bloki 2×2: pełny wiersz lub kolumna bloku ma sumę 0, jedyny niezerowy przypadek to m=n=2k-1, wtedy R_mn=1/k. Oszacowanie 2/(N+1) daje granicę 0. Sumy modułów po pełnych blokach są 4 razy sumami harmonicznymi; w R bezwzględna sumowalność jest konieczna.

Uwagi: rodzina w c00 i rodzina e_n/n w l² wykorzystują sprawdzone przykłady AM2-02–03. Kontrprzykład odwrócenia twierdzenia o grupowaniu: dowolny skończony próg pomija pewien dodatni indeks, którego pojedynczy wyraz ma normę 1; niespełniony warunek ogonów dla ε=1/2. Sprawdzono oznaczenia Tonellego i Fubiniego w ME-12. Wystarczające pokrycie rozróżnień, bez potrzeby kolejnych przykładów.

## Wynik

Wszystkie 15 formalnych przykładów oraz wskazane nieoznaczone konstrukcje spełniają kryteria E3 od strony merytorycznej. Nie ma usterek wymagających zmian ani bezwzględnej potrzeby dodawania przykładów. Rysunki sprawdzone na poziomie źródła, nie na finalnym PDF. Odbiór techniczny CI i PDF pozostaje otwarty.

## Zależności

AM2-04:
- chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex: 07e35f796d660d38b6c9ef649e59db936cbc53cb
- chapters/pl/mathematical_analysis_ii/02-szeregi-w-przestrzeniach-banacha.tex: 6dd441091f169d0a96ffa7237ef4f3e580a1b808
- chapters/pl/mathematical_analysis_ii/03-zbieznosc-bezwzgledna-warunkowa-i-bezwarunkowa.tex: 60fd9ab5505de4acd282339162a7d667c006c661
- chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex: be60dab9dcee873b96a9b8927abfc8a216c0618a

AM2-05:
- chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex: 07e35f796d660d38b6c9ef649e59db936cbc53cb
- chapters/pl/mathematical_analysis_ii/02-szeregi-w-przestrzeniach-banacha.tex: 6dd441091f169d0a96ffa7237ef4f3e580a1b808
- chapters/pl/mathematical_analysis_ii/03-zbieznosc-bezwzgledna-warunkowa-i-bezwarunkowa.tex: 60fd9ab5505de4acd282339162a7d667c006c661
- chapters/pl/mathematical_analysis_i/18-funkcje-elementarne.tex: 678f9a6b8c8852ee2497eec69d1f8271056fe2f9

AM2-06:
- chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex: 07e35f796d660d38b6c9ef649e59db936cbc53cb
- chapters/pl/mathematical_analysis_ii/02-szeregi-w-przestrzeniach-banacha.tex: 6dd441091f169d0a96ffa7237ef4f3e580a1b808
- chapters/pl/mathematical_analysis_ii/03-zbieznosc-bezwzgledna-warunkowa-i-bezwarunkowa.tex: 60fd9ab5505de4acd282339162a7d667c006c661
- chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex: be60dab9dcee873b96a9b8927abfc8a216c0618a
- chapters/pl/mathematical_analysis_ii/04-iloczyny-cauchyego.tex: 89ebb85ee2412b17b88a2ced4891120d961584aa
- chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex: f19810777ce1c0780a1ccb53636b76199a9ffa0f
