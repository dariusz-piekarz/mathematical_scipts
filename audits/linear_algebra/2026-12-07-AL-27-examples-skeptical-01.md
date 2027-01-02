# AL-27 — sceptyczny odbiór przykładów (1+1)

07.12.2026. Źródło: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob ab83e16ad544f2b8a1919ad5ec77c7f95456f139. Migawka 6bfa7cb7186532681f37e55f7c94b467b160a68f. Pierwszy czysty odczyt: 2026-12-07-AL-27-examples-stabilization-01.md. Zgodnie z decyzją użytkownika i aktualnym AGENTS.md nie wymagamy drugiej stabilizacji przykładów; teoria zachowuje 2+1.

## Próby podważenia wyników
- ex:lin-spectral-gershgorin: kontrola możliwego pomylenia wierszy z kolumnami, środki i promienie (2,1,1)/(1,3,0), promień zero oznacza singleton. Odległość sqrt(17)>3+1 wyklucza nawet styczność kół; przecięcie nie pomija żadnego punktu wspólnego. C nie jest trójkątna; rozwinięcie względem trzeciej kolumny mimo to poprawne. Dokładne widmo 5,1+i±sqrt(2). Nie użyto silniejszego twierdzenia o liczbie wartości własnych.
- ex:lin-spectral-hermitian: sprawdzono porządek wartości własnych przy ujemnej wartości, oba wymiary w minimaksie, niezerowy mianownik. D ma rząd jeden i jest dodatnio półokreślona, A i D nie komutują. Przedziały Weyla obejmują wartości (5±sqrt(5))/2 oraz -1. Kompresja jest rzutem A na M, nie ograniczeniem do podprzestrzeni niezmienniczej. Dla m=2,n=3 dolne indeksy w przeplataniu to 2,3. Ekstrema Ky Fana 4,0 i pośrednia wartość 1 uwzględniają ujemną wartość własną.
- ex:lin-spectral-rectangular: sprawdzono definicję AL-15 (p=min(m,n)), odróżniono wartości własne macierzy Grama od listy wartości osobliwych. Zerowa wartość osobliwa rzeczywiście realizowana na dwuwymiarowym jądrze A. Suma może zwiększyć rząd; obie dodatnie wartości 2±sqrt(2) i dodatkowe zero Grama poprawne. Iloczyn AB* jest dopuszczalny i ma wartości 2sqrt(2),0; żadna z par indeksów nie przekracza zakresu, dla dwóch par prawa strona wynosi zero. Ślad A*B jest 2, a nie 4; rozróżniono ścisłość nierówności i ostrość oszacowania.

Wszystkie trzy jednostki czyste; brak koniecznych poprawek. Wcześniej odebrany rachunek osiągalności na końcu sekcji 7 zachowany. 10/10 zgodnych zależności E3/DG-01; 41/41 jednoznacznych celów odsyłaczy (11/11 używanych w przykładach). TeX bez zmian. Faktycznie uruchomiono lokalnie 28 asercji SymPy (ortonormalność, widma, kompresja, ślady, promienie, rzędy, macierze Grama, nierówności): 28/28 PASS.

## Weryfikacja selektora kolejki
Kopia scripts/example_audit_queue.mjs ma identyczny git blob 1e5c2a0078e2a7856fbc23098b147c5b76f7767c (git hash-object). Node.js v22.16.0: 17/17 asercji na syntetycznych rekordach: pierwszy odczyt, przejście po jednym odczycie do sceptycznego, 1+1 do odbioru technicznego, zachowanie starej ścieżki 2+1 i E3, direct_e3, zmieniony blob i zależności, duplikaty review_id i raportu, nieczysty lub niewłaściwie uporządkowany odczyt, blokada PDF. Nie uruchomiono pełnej kolejki na checkoutcie repozytorium ani pełnego CI.

## Stan
Teoria 7/7 sekcji, 10/10 dowodów 2+1. Przykłady 3/3 po 1+1. Odbiór merytoryczny zakończony dla szkicu. Integracja pozostaje otwarta: pozostała inwentaryzacja poza 110 wcześniej sprawdzonymi plikami, katalog, manifest, wpisy E0/DG-01, resolver, CI i PDF. Nie nadano formalnych statusów.
