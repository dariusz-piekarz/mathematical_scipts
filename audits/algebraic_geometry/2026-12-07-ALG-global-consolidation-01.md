# ALG — konsolidacja globalna i pierwsza partia korekt (07.12.2026)

## Podstawa i stan przed zmianami

Migawka wyjściowa dec1401660188dfc4ea382140fb359efc052b428. Odczytano AGENTS.md, aktualny plan, katalog książek, oba rejestry i wszystkie dziesięć raportów global-consistency-01–05 oraz implicit-dependencies-01–05. Katalog zawiera 11+11+3 aktywnych rozdziałów. Na tej samej migawce pobrano wszystkie 25 źródeł i porównano ich bloby z oboma rejestrami: DG-01 verified 25/25, E3 25/25, wszystkie 50 reviewed_blob zgodne. Pozycje historyczne zachowujemy; bez powtarzania audytów niezmienionego materiału.

Pierwsza kontrola jawna oraz celowana kontrola niejawna objęły 25/25 rozdziałów według raportów. W rozliczonych łańcuchach nie wykryto cykli. Nie utożsamiamy wyników poszczególnych partii z pełnym globalnym grafem: dodatkowa próba zebrania jawnych krawędzi w jednym odczycie zakończyła się błędem połączenia, a narzędzie ma limit liczby wywołań w jednej partii. Pełny graf między jednostkami, uwzględniający trzy współdzielone źródła, oraz weryfikacja historycznych zmian dowodów pozostają otwarte. Historyczne 13 par E3 (30 wystąpień) rozliczono wcześniej na poziomie deklaracji (31 porównań); nie resetujemy ich bez ustalenia wpływu zmian.

## Uzgodnieni właściciele i rozróżnienia

- ALG-04::tw:dim-trdeg — wymiar skończenie generowanej dziedziny nad nieskończonym ciałem. To kanoniczny wynik dla ALG-21, nie wzór o wymiarze orbity z ALG-20.
- ALG-04::tw:affine-cech-exact → ALG-14::ga:thm:affine-cohomology-vanishing → ga:thm:finite-acyclic-cech. Ścieżka dowodowa nie zawiera koła. ALG-04 w zastosowaniach do krzywych jawnie przyjmuje wyniki z ALG-14; tom I nie jest całkowicie samodzielny dowodowo. Nie kopiować teorii snopów z tomu II.
- ALG-14 — rachunek skręceń, generowanie i znikanie Serre'a; ALG-16 — kryteria obfitości, Proj i wielomian Hilberta. Kryterium obfitości nie jest przesłanką twierdzenia Serre'a.
- ALG-15 — normalność i przecięcie lokalizacji wysokości jeden; ALG-17 — kryterium Serre'a i lokalne kryterium acykliczności kompleksu Koszula. ALG-16 korzysta z lokalnej ściągalności kompleksu poza punktem, nie z regularności ciągu na dowolnym snopie.
- ALG-18 — elementarne deformacje, płaskość i jądro małego rozszerzenia; ALG-22 — pełny kompleks kotangensowy i klasy przeszkód; ALG-23 — reprezentowalność Quot jest jawnie przyjęta. Znaki ALG-18/23 uzgodnione już w tekście przez negację, nie zmieniać.
- ALG-19 — reprezentowalność Picarda i gładkość składowej neutralnej jako cytowane wyniki; ALG-20 — grupy gładkie, orbity i torsory. Nie utożsamiać twierdzenia o składowych grupy gładkiej z gładkością redukcji dowolnego schematu grupowego.
- ALG-20 — centralizatory i przecięcie radykałów przed reduktywnością centralizatorów, następnie teoria pierwiastków i Bruhat. Dwa odsyłacze wprzód są zapowiedziami, nie przesłankami.
- ALG-24 — konstrukcja ilorazu przez niezmienniki i wcześniejszy Proj; kryterium Hilberta–Mumforda jest późniejszym cytowanym wynikiem. Nie utożsamiać reprezentowalności Quot z reprezentowalnością funktora moduli bez dodatkowych hipotez.
- Odsyłacze ALG-09/10↔TOP-28 oraz ALG-14↔TOP-23 i ALG-09↔KAT-04 wymagają rozróżnienia strzałek informacyjnych i dowodowych; ustalenia szczegółowe zachowane w raportach. Nie wnioskować o cyklu z samego grafu rozdziałów.

## Wykonane korekty — partia A

Dokonano 33 dokładnych podstawień bloków prozy w sześciu aktywnych źródłach na zgodnych blobach. W każdym przypadku wymagano dokładnie jednego dopasowania, zachowano kolejność wszystkich etykiet i środowisk LaTeX oraz sprawdzono brak form słowa tensorowanie w zmienionym pliku. Zmiany terminologiczne nie zmieniają rachunków. W ALG-21 zmieniono jeden cel odsyłacza na zweryfikowanego właściciela, wraz z hipotezami (ciało algebraicznie domknięte jest nieskończone; algebra monoidu jest skończenie generowaną dziedziną). W ALG-24 doprecyzowano status konstrukcji w ALG-23; nie dodano twierdzenia o reprezentowalności.

| ALG | stary blob | nowy blob | podstawienia | etykiety |
|---|---|---|---:|---:|
|12|af684ec0835a528e895e07805d4a25257a7bdb53|4c9b9f130002c6e953c67ecc10573cfe143dc91c|7|34|
|16|be2c6dc74a77c5958f813b2b8f46c142f45676f7|dc14571568f68eaf7cb476fddb7463d1d2bb7f9c|7|73|
|17|99497485480622f6a5ba2af3eb9146d916bb6eb6|6def4b4e114f9f66318fe819943bca4063ad07af|2|121|
|21|a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5|a662663f7a7bdba2b60d75cf179a439001e70709|2|124|
|22|3f5a4c4fac988be73483cbc02412d5048bf4eb41|e513060d806b2b731f23e4a2ca8658f6581d613b|10|57|
|24|615c7407e5321976c1b82251fc647e16899b9c45|a882b4e434f2489d6eaab7e4a839c5bb09291572|5|43|

Skan aktualny objął także wcześniej pominięte wystąpienia wielką literą w ALG-22 i ALG-24. 452 etykiety w sześciu plikach zachowano (34+73+121+124+57+43). Kontrola nie obejmuje jeszcze kompilacji, manifestów ani niezależnego odbioru zmian. Rejestry nie zostały przepisane na nowe bloby: 25/25 odbiorów historycznych przed zmianami, 19/25 bezpośrednio zgodnych po tej partii na poziomie własnego źródła; wpływ zmian na zależności pozostałych rozdziałów nadal do rozliczenia. Nie deklarować 25/25 na końcowych blobach przed rewalidacją.

## Wspólna kolejka pozostałych prac

1. ALG-01: poprawić widoczny odsyłacz i nazwę skryptu AA-21→TG-02, sprawdzić zgodność monolitu historycznego i fixture resolvera. Zachować alias historyczny. ALG-04: wyraźnie wskazać wykaz przyjmowanych twierdzeń tomu II w tomie I, bez dublowania teorii.
2. ALG-05–10: terminologia obfity/obfitość, rzutowy, cofnięcie, silne twierdzenie Lefschetza. Skan wykazał dodatkowo „schematów projektowych” w ALG-05 (linia 47). W ALG-06 ograniczyć zapowiedź wyprowadzenia formy przecięć do porównania i własności z przyjętej konstrukcji, dodać odsyłacz do definicji obfitości ALG-16 i rachunku skręceń ALG-14 w K3. ALG-07 rozliczyć pierwsze użycie c_1, dodać dokładne uzasadnienie bardzo obfitego D+mH z kryterium ALG-16. ALG-08 wyprowadzić adjunkcję arytmetyczną z RR powierzchni i dokładnego ciągu, dodać wzór projekcji i przedłużanie funkcji z ALG-13/15. ALG-09 doprecyzować generowanie Serre'a i status GAGA/Chowa; wyprowadzić analityczny obraz c_1 przed kryterium Kodairy, bez przyjmowania rzutowości. ALG-10: jawne zanurzenie Veronese'a w zastosowaniu słabego Lefschetza, bezpośredni dowód sumy prostej z silnego Lefschetza, odsyłacze TOP-28, zgodność jąder klasy Cherna i równoważności numerycznej z relacji Hodge'a–Riemanna, porównanie klas Cherna oraz rachunek skręceń. Wszystkie szczegółowe cele odsyłaczy i uzasadnienia znajdują się w implicit-dependencies-02. Po zmianach semantycznych odbiór tylko zmienionych jednostek.
3. ALG-16: dokładne odsyłacze do ALG-14 w prezentacji stopniowanej, sekcjach dużych skręceń i lemacie generowania z regularności zero. Zachować niezależność argumentu Koszula od regularności ciągu na F.
4. ALG-19: odsyłacze do ALG-13 (wzór projekcji, płaska zmiana bazy), ALG-14 (acykliczność afiniczna i porównanie Čecha), ALG-09 (Chow/GAGA); ustalić dokładne źródło twierdzenia o wymiarze włókna generycznego. Nie zastępować cytowanego faktu o redukcji schematów grupowych wynikiem o grupach już gładkich.
5. ALG-20: ewentualnie przenieść informacyjne zapowiedzi długości słowa i domknięć Schuberta poza proof bez zmiany matematyki. ALG-22: porównawczy odsyłacz do ALG-17 z zachowaniem lokalnych/noetherowskich hipotez; ogólny przypadek regularnego ciągu pozostaje cytowany. ALG-23: odsyłacz porównawczy do kryterium płaskości nad liczbami dualnymi z ALG-18; nie usuwać dowodu, nie zmieniać znaków.
6. Resolver: statyczny odczyt ALIASY_PO_SCALENIACH.json potwierdza występowanie mapowań CAT-23/24 → KAT-23/24; nie oznacza rozliczenia wszystkich kwalifikowanych etykiet. Ustalić aktualny kanoniczny prefiks i sprawdzić wszystkie cele KAT/CAT z ALG-18/22/23, a także inne historyczne aliasy. Nie zmieniać mechanicznie identyfikatorów pullback. Weryfikacja globalnych duplikatów i trzech plików współdzielonych, pełny graf jawny + potwierdzone niejawne krawędzie, dalsza analiza 13 historycznych par E3.
7. Regeneracja manifestów zgodnie z narzędziami repozytorium (nie ręczne zgadywanie), rewalidacja zmienionego zakresu i zależności, aktualizacja planu, inwentaryzacji i obu rejestrów po odpowiednim odbiorze. CI, globalny resolver oraz wizualny odbiór wszystkich trzech PDF. Rysunki nadal odroczone zgodnie z decyzją użytkownika.

Następna partia: ALG-01/04–10, priorytetowo brakujące kroki dowodowe ALG-07–10, następnie dokładne odsyłacze pozostałych rozdziałów. Nie powtarzać zaliczonych audytów niezmienionych dowodów i przykładów.
