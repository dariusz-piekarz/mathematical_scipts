# ALG — globalny audyt spójności, partia 05 (07.12.2026)

Zakres ALG-21–24, migawka 274304eabf6ab172d4ecad69ef6e89af136b20b4. Bez ponawiania E3 i DG-01.

| ALG | Etykiety | Zwykłe ref | atlasref | proof | Ref w proof |
|---|---:|---:|---:|---:|---:|
|21|124|212|93|67|216|
|22|57|45|24|29|41|
|23|30|20|18|13|17|
|24|43|30|16|17|29|
|Razem|254|307|151|126|303|

Skan czterech pełnych źródeł (ALG-21: 27 sekcji). Wszystkie 307 zwykłych ref mają lokalne cele; 151 kwalifikowanych wystąpień wskazuje 100 różnych zapisów celów: 83 w ALG i 17 w AA/KAT. Wszystkie etykiety odnaleziono w odpowiednich źródłach. Kwalifikatory KAT/CAT wymagają sprawdzenia aliasów w resolverze. Brak duplikatów etykiet w zbiorze odczytanych źródeł ALG-01,03,04,06,11–18,20–24, brak lokalnych odsyłaczy wprzód w proof w tej partii. Pomocniczy graf rozpoznanych jawnych zależności w proof ALG-21–24 ma 89 wierzchołków źródłowych, brak cykli i samoodwołań. Nie jest to pełny graf niejawny ani wynik uruchomienia resolvera.

## Integracja

- ALG-21: kraty i charaktery torów korzystają z ALG-20; konstrukcja wachlarzy z ALG-11,12,16; normalność, dywizory i grupa Picarda z ALG-15; gładkość z ALG-12,17; obfitość i rzutowość z ALG-16. Cele wszystkich odsyłaczy w tych łańcuchach istnieją. AA-11,17 dostarczają wcześniejsze wyniki algebraiczne.
- ALG-22: deformacje pierwszego i wyższych rzędów, regularne zanurzenia i podnoszenie korzystają z ALG-18; różniczki Kählera z ALG-04, a kompleksy, rezolucje, funktory pochodne i zbiory symplicjalne z KAT-09,24,25,33. Wszystkie etykiety docelowe potwierdzone. Rozróżnienie dowodów lokalnych i przyjętych wyników ogólnych wymaga dalszej kontroli niejawnej.
- ALG-23: reprezentowalność funktorów (KAT-09), koherencja i obrazy odwrotne (ALG-13), płaskość i stałość wielomianu Hilberta (ALG-18), obfitość i kohomologia (ALG-14,16), przestrzenie styczne (ALG-18). Brak jawnego odsyłacza do ALG-22; nie utożsamiać tego z brakiem wszelkich niejawnych zależności.
- ALG-24: działania, reprezentacje, orbity i reduktywność korzystają z ALG-20; pierścienie sekcji i podpierścienie Veronese'a z ALG-16; powiązanie z przestrzeniami moduli odsyła do ALG-23. Brak powrotnych odsyłaczy z odczytanych wcześniejszych źródeł ALG oraz AA/KAT do ALG-21–24.
- Jawne zależności w obrębie tej partii biegną do wcześniejszych numerów (ALG-24→23). Nie wykryto cykli w zbadanym zakresie.

## Kolejka zbiorcza

- ALG-21: dwa wystąpienia pullback/pullbacków w prozie (linie 2935–2936), zastąpić opisem cofnięcia charakterów.
- ALG-22: dziewięć wystąpień form tensorowanie/tensorowaniu/tensorowania (linie 336,771,819,964,1076,1133,1185,1226,1447), zastąpić opisem iloczynu tensorowego.
- ALG-24: trzy wystąpienia tych form (linie 656,1402,1417).
- ALG-22/23: zweryfikować kwalifikatory KAT-09/24/25/33 w resolverze razem z ALG-18; zachować etykiety techniczne. ALG-23: pullback w identyfikatorach odsyłaczy zachować.
- Zachować wszystkie zadania z partii 01–04; nie zmieniano TeX.

Pierwsza kontrola statyczna i jawnych zależności: 25/25 w pięciu partiach, na ich odnotowanych migawkach. E3/DG-01 pozostają 25/25 według dotychczasowych odbiorów. Następny etap: uzgodnienie aktualnych blobów wszystkich 25 rozdziałów, pełniejsza kontrola zależności niejawnych i wspólnego grafu (także pliki włączane oraz odsyłacze między skryptami), wykonanie kolejki poprawek, resolver, CI, trzy PDF i rewalidacja zmienionych fragmentów. Nie powtarzać zaliczonych audytów niezmienionego materiału.
