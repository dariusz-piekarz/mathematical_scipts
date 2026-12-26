# ALG — celowany odczyt naprawczy ALG-04,06–10 (07.12.2026)

Migawka wejściowa e361e68259d7ab857c9725141a58c5170101608b. Poprzedni raport revalidation-01 rozlicza wszystkie 92 bloki diff; niniejszy odczyt dotyczy pełnego kontekstu istotnych zmian w pierwszej partii. Nie jest ponowieniem E3/DG-01 całych rozdziałów.

## Zakres i przesłanki

- ALG-04, w. 2900–2990: uwaga o kohomologii snopów i przejście do pokrycia krzywej. Rozliczono treść pięciu deklaracji ALG-14: ga:thm:affine-cohomology-vanishing, ga:cor:separated-affine-cech, ga:thm:flasque-acyclic, ga:cor:serre-projective-scheme (nad noetherowską bazą; w zastosowaniu ciało) oraz ga:thm:serre-duality-cited (właściwy gładki schemat o stałym wymiarze, snop lokalnie wolny skończonego rzędu). Nie wprowadzono odwrotnej przesłanki dowodowej.
- ALG-06, w. 200–267, 575–605, 700–790, 792–835, 910–956, 970–1010: forma przecięć jest jawnie cytowana, ALG-07 jedynie ją porównuje z iloczynem Chowa. Kryterium obfitości zgodne z ALG-16; rachunek K3 używa znikania H^1(O) i H^2(O(-4)) na P³ z ALG-14, a H^0(O_S)=C daje spójność. W uwadze o położeniu ogólnym wykryto błąd zakresu: przy czterech lub większej liczbie współliniowych punktów transformata ścisła ma więcej składników wyjątkowych. Poprawiono na zbiór I wszystkich punktów na prostej; kwadrat 1-|I|≤-2 i przecięcie z -K równe 3-|I|≤0. Dla |I|=3 odzyskujemy poprzedni rachunek.
- ALG-07, w. 250–313, 505–580, 870–929, 975–1010: st:ga7-divisor-degree nie korzysta z pierwszej klasy Cherna przed definicją. Wzór na stopień na normalizacji jest punktem (iii) przyjętego twierdzenia ALG-06. W tw:ga7-rr-surfaces wykorzystano spójność i gładkość powierzchni oraz char. 0 i algebraiczną domkniętość ciała; warunki 2 i 3 kryterium obfitości ALG-16 i lemat o iloczynie z globalnie generowaną wiązką rzeczywiście dają bardzo obfite mH i D+mH. Bertini i niezmienniczość Q po dodaniu/odjęciu gładkiej krzywej kończą dowód. Terminologia w pozostałych zmianach nie wpływa na argument.
- ALG-08, w. 580–650, 720–787: arytmetyczna adjunkcja z RR dla -C daje p_a(C)=0 przy dwóch ujemnych przecięciach; suma nieujemnych defektów i rodzaju normalizacji znika. W plurigenera warunki normalności i lokalnej noetherowskości spełnione, punkt ma kowymiar dwa, a wzór projekcji z ALG-13 dotyczy snopa odwracalnego; m≥1 zapewnia inkluzję sekcji regularnych. Sprawdzono deklaracje ga:cor:normal-regularity-orders i ga:thm:qc-projection. Bez koniecznej korekty.
- ALG-09, w. 350–480, 684–805: GAGA dotyczy schematu właściwego nad C; równoważność kategorii odzwierciedla monomorfizmy. W dowodzie Chowa uściślono przejście od generowania I(d) do jednorodnych równań: jedna dostatecznie duża wartość d wystarcza, surjekcja O(-d)^r→I po złożeniu z inkluzją ma obraz I. Usunięto mylący warunek o różnych stopniach. Projekcja grafu jest właściwa; w kryterium Kodairy analityczna klasa (1,1) daje wiązkę przez ciąg wykładniczy, również przy torsji klasy całkowitej. Zmiana kwadratu normy przez e^{-u} ma właściwy znak. Poprawiono również pojedyncze „nieprojektowe” na „nierzutowe”.
- ALG-10, w. 219–280, 285–351, 470–580, 606–679, 730–774: sprawdzono pełną treść wspólnego modułu shared/pl/slabe_twierdzenie_lefschetza.tex. Dla Veronese'a n=3, d≥1, przekrój jest niepusty i gładki, stąd izomorfizm π_1 i spójność. Rozkład Lefschetza w stopniach 0,1 oraz 2≤k≤n wynika z izomorfizmu L^{n-k+2}; odsyłacze TOP-28 są porównawcze, ich istnienie rozliczono wcześniej, nie odczytano ponownie pełnych dowodów TOP. W rachunku liczby Picarda jawnie wybrano formę Kählerowską reprezentującą c_1(H), aby pierwotność i znak relacji Hodge'a–Riemanna odnosiły się do tej samej klasy. W rachunku p_g dodano znikanie H^0(P³,O(-4)), aby nie tylko surjektywność, ale też iniektywność restrykcji uzasadniała wymiar. Wzory i wyniki przykładów niezmienione.

## Zapisy źródłowe

| ALG | stary blob | nowy blob | podstawienia |
|---|---|---|---:|
|06|215f17ad2c6539d97fcbe3b325dc3b7c27dc4317|559b2657062a3114bab9407e9d75cbf209070f80|1|
|09|7b2528bb14f5f3323b11ec15cc3d6b3400b56530|b717a94b290a872499fe7346a832afce6231b5be|2|
|10|cb117df265f6fb4220d9d243ee8e692b08ec3fbf|824460231e23e2a3941c93d37a90a688ab6859db|2|

Każde podstawienie dopasowano dokładnie raz na zgodnym blobie. Sekwencja etykiet i środowisk begin/end identyczna w każdym z trzech plików. Nie dodano nowych etykiet, przykładów ani odsyłaczy. Nie przeliczano wcześniej odebranych rachunków przykładów bez uzasadnionej potrzeby; uwaga ALG-06 ma zmieniony rachunek, który wymaga czystego odczytu 1+1 w zakresie przykładowym. Pozostałe źródła tej partii bez zmian.

## Status

Celowany odczyt naprawczy pierwszej partii: 6/6 rozdziałów (04,06–10). Odczyt nie jest pełnym czystym odbiorem 2+1; dla ALG-06/09/10 konieczne lokalne czyste odczyty po nowych korektach. Dla ALG-04/07/08 należy rozliczyć pełne pokrycie zmienionych jednostek i niezależny odbiór istotnych zmian. Następna partia odczytu naprawczego: ALG-16/19/21–24 (6 rozdziałów); następnie tylko wymagane lokalne stabilizacje i sceptyczny odbiór. Rejestry, manifesty, resolver i CI/PDF otwarte. Nie nadawano formalnych statusów ani nie powtarzano audytów niezmienionego materiału.
