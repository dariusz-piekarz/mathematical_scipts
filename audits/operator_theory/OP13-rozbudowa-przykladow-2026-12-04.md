# OP13 — rozbudowa przykładów i cross-check migracji, 04.12.2026

Commit źródłowy 36b4daf216f6f79b46e2d544b5986711203c4c1e, blob cdf88b56535c03b14db20fa66ee345f38bc08111.

Porównano zakres AF31 (archiwum 59d3d68e2df12d1dca10f266df37b121f5422c16) i część ciągłego rachunku AF32 (a58dbeb8cadcb280b14414c6e6d7fcd35a175baa). Charaktery, Gelfand–Mazur, widmo przez charaktery, C*, norma normalnego elementu, Stone–Weierstrass, przemienne Gelfand–Naimark oraz przykład algebry splotowej zachowane; osiem aliasów AF31. W zakresie AF32 zachowano zgodność widma z podalgebrą C*, ciągły rachunek funkcyjny i zgodność z Dunfordem; dwa aliasy do OP13. Miary spektralne, rachunek borelowski i dalszy materiał AF32 wymagają odbioru OP14 i kontroli odpowiednich celów OP02/03.

Usunięto powtórzenie dowodu zespolonego Stone'a–Weierstrassa przez odsyłacz do istniejącego twierdzenia AM2-12::ma2:thm:approx-stone-complex o identycznych hipotezach; pozostawiono etykietę lem:op13-stone-weierstrass, wypowiedź i alias historyczny. Przykład charakterów algebry splotowej przeniesiono przed sekcję C* bez zmiany jego etykiety, ponieważ ilustruje teorię charakterów ogólnych algebr Banacha. W tekście użyto terminu przestrzeń sprzężona zamiast dualna, zgodnie z AF09.

Nowy przykład E3 na L²[0,1] ⊕ C: T=M_t ⊕ 2, widmo [0,1] ∪ {2}; jawny homomorfizm mnożnikowy, dowód izometrii przez znormalizowane funkcje charakterystyczne zbiorów dodatniej miary i wektor drugiego składnika, identyfikacja z rachunkiem ciągłym przez jednoznaczność. Funkcja |t-1/2| na odcinku i 0 w 2 nie ma holomorficznego przedłużenia z powodu różnicy pochodnych jednostronnych; norma 1/2, widmo [0,1/2], dodatniość. Rzut odpowiadający {2} jest ortogonalny i równy rzutowi Riesza; nieciągła charakterystyka [0,1/2] motywuje OP14. Nie rozszerzano zakresu o nowe działy.

Kontrola statyczna: 578 wierszy, 15 unikalnych etykiet, 25 ref i 5 atlasref, brakujące cele: 0. Bilans środowisk poprawny. Nie uruchomiono lokalnej kompilacji, nie odebrano CI/PDF tej rewizji. Licznik czystych stabilizacji 0/2. Zależności CA pozostają otwarte. Pełny odbiór AF31/32 wymaga odrębnego sprawdzenia bramek i wszystkich celów migracyjnych.
