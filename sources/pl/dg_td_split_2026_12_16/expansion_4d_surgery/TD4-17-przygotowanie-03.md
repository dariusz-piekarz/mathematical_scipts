# TD4-17 — przygotowanie, część 3 (18.12.2026)

- Właściciel: kontynuacja DG/TD, wyłączny zakres przygotowania TD4-17.
- Baza zapisu: `28ef23a022337bbbecbf1d0a1bae0ee684daef02`; poprzedni punkt wznowienia: `62112bc11d97bfc5de6d2f61b0eb25536116d812`. Delta przed zapisem dotyczy AZ1-40 i HA-06, bez konfliktu z TD4-17 i rozpoznanymi źródłami.
- Źródło nieaktywne: `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex`. Poprzedni blob `5005db88fb3e8314b006f13743378fc9ca4f8b3e`, aktualny `26b7dfc283e9b4273bd609d5a08a716e699bfcce`.
- Łącznie 2037 wierszy, 33 jednostki, 20 dowodów, 6 sekcji, 5 przykładów, 34 etykiety; delta 568 wierszy, 9 jednostek, 5 dowodów, trzy przykłady. Poprzednia treść zachowana.

## Treść delty

1. Homologia względna pary (X_D,F) z 2-uchwytów, dokładny ciąg z jawnym odwzorowaniem L, wolność H₂ i jej ranga, H₁ i χ nad dyskiem. Obramowania nie zastępują danych formy przecięcia.
2. Charakterystyka Eulera nad dowolną zamkniętą zorientowaną powierzchnią: skończony rozkład na część regularną i dyski, oddzielne potraktowanie m=0, χ brzegu i każdego bloku, addytywność Mayera–Vietorisa. Porównanie lokalnego wkładu z ilorazem cyklu.
3. Domknięcie normalne cykli zanikających w π₁(F), model nad dyskiem z van Kampena, abelianizacja bez nasycania podgrupy.
4. Domknięcie regularnym produktem nad sferą: dokładny iloraz Q przez centralną klasę meridianu, jawne homomorfizmy i własność uniwersalna; sekcja gwarantuje trywialność meridianu, normalne generowanie G wystarcza do jednospójności również bez sekcji.
5. Trzy przykłady i obliczenia homologii/grup: jeden cykl na torusie, rozdzielający cykl na powierzchni rodzaju dwa, rozwłóknienie Hopfa razy okrąg — regularny model bez sekcji i z nietrywialnym meridianem. Zależność b₂ od χ i b₁, potrzeba dodatkowej informacji o sygnaturze.

## Zależności i sprawdzenia podczas przygotowania

- 20 blobów z rozpoznania zachowanych. Nowe zależności TOP-04 (van Kampen i przyczepienie komórki), TOP-05 (Mayer–Vietoris), TOP-06 (Hurewicz w stopniu pierwszym), TOP-11 (dualność Poincarégo); DG-19 (rachunek χ) i TOP-07 (Hopf) już w rozpoznaniu. Wszystkie 24 ścieżki z blobami w expansion.json.
- 44/44 lokalnych odsyłaczy, 13/13 kwalifikowanych celów istnieje w przypiętych źródłach, brak duplikatów etykiet, zgodne nawiasy i środowiska; konsekwentna terminologia „rozwłóknienie”. Sprawdzenia konstrukcyjne nie są audytem matematycznym ani produkcyjnym resolverem.
- Wzory wyprowadzone z dotychczasowej konstrukcji i kanonicznych narzędzi TOP/DG; bez nowego przyjętego twierdzenia zewnętrznego w tej partii.

## Następny krok

TD4-17, część 4: rozwłóknienia rodzaju jeden; grupy klas odwzorowań torusa i torusa z brzegiem, E(1) z pęku kubików, E(n) przez sumę wzdłuż regularnego włókna, niezmienniki i sekcje przy jawnych hipotezach. Następnie transformacje logarytmiczne i powierzchnie Dolgacheva. Dopiero po całym rozdziale jeden audyt naprawczy, jeden E3/DG-01, jeden S3/R3 i odbiór techniczny. Bez aktywacji, formalnych statusów, CI/PDF i resolvera.
