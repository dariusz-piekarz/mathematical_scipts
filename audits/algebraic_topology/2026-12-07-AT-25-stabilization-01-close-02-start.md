# AT-25 — domknięcie pierwszej stabilizacji i początek drugiej (2026-12-07)

Źródło: chapters/pl/algebraic_topology/25-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex; blob przed ee7f58a97019b0bf1544feb57f2d3e4ef1bd8485, po 355e167f8bfbe3cbd34e5caff54e81214855362e. Podstawa: 999c1fd2870c250872cde9291526dc35e65c1262. Odczytano AGENTS, obowiązujące standardy DG-01, E, terminologii, CI, odpowiednie wpisy planu globalnego, inwentaryzacji i rejestrów. Odrębny lokalny plan AT nieodnaleziony. Po równoległych zmianach katalogu rekord AT-25 wyszukano po ścieżce. Porównano bloby KAT-24 9cde627131db132316eaf3b358343638bbdfbed8, KAT-25 b6833370d6c9516933fcb97d2fc9dd79b0f3cfd8, DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d, AT-11 739627de81c28127018f6d79883524c405fc19b5, AT-23 a0b8fab593b99ad688428c7a9cbe187a4a88cbbb, AT-24 50091c60c3a259936128d6bc1036b5f267a73b31, AT-26 a69f1759f95c66d7ef9f01dc556517faf19c0649, AT-27 26e7ed09e420ab3e9f901fb22594142f2e10455a i archiwalny monolit 16aec93ec6786de10d559621e77489b2c71d25fa; zgodne z wcześniejszymi raportami. Nie otwierano ich ponownego audytu.

## Domknięcie pierwszej stabilizacji
- 8 PASS: wybór kuli i parametru, definicja cykli pobliskich z nakryciem, specjalizacja z jednostki sprzężenia, funktorialny stożek, dokładność kiełka, zanik w stopniach ujemnych, iloraz przez stałą w stopniu 0. Uściślenie normy w C² zgodne z dwiema współrzędnymi o module sqrt(t), opis projekcji nie utożsamia jej z pełnym włóknem.
- 9 PASS: dyfeomorfizm kwadryki z T*S^n przez odwrotne gładkie wzory; warunek normy dla lokalnego włókna, retrakcja zachowująca promień, przemienność z antypodą i konwencja odwrotnego cofnięcia na kohomologii. Rozróżnienie lokalnego działania i potęgi po zmianie parametru.
- 10 PASS: identyfikacja ze skręceniem Dehna pozostaje wynikiem zewnętrznym. Model z funkcją odcięcia, pełny obrót przy brzegu wewnętrznym, zerowy przy zewnętrznym, różnica zmian kąta -2π dla łuku radialnego i znak I(δ,γ)=-1 według AT-11. Przeciwne przejście odwraca oba znaki, sumowanie daje wzór; odwrócenie orientacji δ nie zmienia działania, klasa zerowa daje identyczność.

## Przykłady
- z^m=t PASS: zakres m≥2 i |t|<δ^m, ustalenie argumentu, klasy punktów, rozszerzenie współczynników do C przed widmem, rozróżnienie zredukowanej homologii i kohomologii; wyjaśnienia wyznacznika i kojądra oraz quasi-unipotencji wystarczające na podstawie repair-02.
- Algorytm PASS: dziedzina m, r, θ, znaczenie radius, zgodność indeksowania z dodatnią pętlą. Listing identyczny z wersją testowaną w repair-02. Nie ponawiano rachunków ani testu.
Wszystkie dziewięć przykładów ma czyste odczyty udokumentowane w czterech raportach. Sceptyczny odbiór odrębny, niezaliczony.

## Druga stabilizacja
- 1 PASS: motywacja zgodna z poprzednim rozdziałem, kolejność i współczynniki.
- 2 korekta terminologiczno-uzasadnieniowa: z dokładnego fragmentu 0→H^i(A)→H^i(B)→0 wynika mono i epi, a więc izomorfizm w kategorii abelowej. Zastąpiono język różnowartościowości i surjektywności charakterystyką kategorialną, zgodną z cat:thm:cone-les. Macierz stożka, przesunięcia, morfizm łączący i zakres lokalizacji bez innych poprawek. Zachowano pierwszy odczyt, ponieważ jawnie zapisano tę samą implikację, bez zmiany hipotez, konstrukcji, znaku i konkluzji; drugi odczyt pozostaje otwarty do czystego potwierdzenia.
- 3 PASS: bijekcja Hom do K-iniektywnych modeli, jednoznaczność reprezentantów w kategorii homotopii i zachowanie homotopii przez funktory addytywne; dla ograniczenia z dołu odsyłacz do właściwego twierdzenia. W Lerayu dokładność odwrotnego obrazu, zachowanie iniektywnych przez prawy sprzężony i zbieżność pierwszej ćwiartki. Trójkąt obcięć zgodny z KAT-25.

## Kontrole i stan
Jedyna zmieniona sekcja 2; 17/17 etykiet, 9/9 przykładów, listing i TikZ niezmienione; bilans środowisk poprawny. Osiem celów KAT-25, etykieta AT-11 i rozdział AT-24 istnieją pojedynczo w źródłach na zgodnych blobach. Bez nowych przykładów i rysunków. Pełny resolver, bibliografia, porównanie archiwalne, CI, PDF i odbiór HTML otwarte. Formalne E3 i DG-01 niezaliczone. Rejestr E zachowuje E0 do odrębnego pełnego odbioru.

Stan: naprawczy 12/12; pierwsza stabilizacja teorii 12/12; druga 2/12 (1,3), sceptyczna 0/12. Naprawczy i czysty przykładów 9/9, sceptyczny 0/9. Następnie drugi czysty odczyt sekcji 2 oraz druga stabilizacja 4–8.
