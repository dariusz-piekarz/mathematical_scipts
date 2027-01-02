# AP-22 — atomowy kandydat migracyjny 08

Data: 2026-12-15. Baza: 1b89912444fdd1c5997199eb61a7e712797232fb (gałąź nieaktywnego szkicu); stos AP-21 pozostaje przodkiem. Kandydat lokalny na osobnej gałęzi, nie ITER6.

## Skan importerów
Dedykowany przebieg bez kompilacji: 49500571165, commit workflow 10c75384e99ba7bddbcbfd2e90ce2250526c62b0. Oba zadania SUCCESS:
- stacked, job 152389669771, przypięty 4716aacca70449408d4632d97f7c71055522620e, 795 ścieżek katalogu, 8 trafień, artefakt 16858074925.
- iter6, job 152389669384, odczytana rewizja 11ed5933a0c96a173c4ce2bdfa9c2803e909cc64, 791 ścieżek katalogu, 8 trafień, artefakt 16859174344.
W obu: dwa miejsca definicji, dwa lokalne odsyłacze ALG-04, czterej importerzy (ALG-14, ALG-18, ALG-22, KAT-09). Wszystkie literalne kwalifikatory importerów pozostawiono do obsługi przez dwa aliasy; podgląd grafu rozszerzono o KAT-09 w 1b89912444fdd1c5997199eb61a7e712797232fb. Skan aktywnych źródeł domknięty na tych rewizjach; nie jest to potwierdzenie późniejszej rewizji ITER6 ani rozliczenie wszystkich trafień metadanych. Pełne listy w artefaktach, których ZIP nie odczytano. W logach podano liczności poza katalogiem według katalogów głównych.

## Zestaw atomowy
AP-22 identyczny ze szkicem 9056bcfa587175f75a1a0d3e67db81a580462ee6, 26 etykiet. ALG-04 f3c5fd51239a553f7180222746a529942f505b7a → e21bc360346f01fa53ff216487b6ef694849feb3; ALG-12 062c3dbd9d5aa77598a51b8d9a123de907a1f272 → ea04fef376dbf5aa730c703995602621f418a7de. Archiwa mają dokładne bloby donorów. Dwie przeniesione etykiety, 83 i 33 pozostające etykiety; 55 zachowanych przykładów, 54 niezmienione i jeden przekierowany odsyłacz. Zachowane geometryczne tezy i nawigacja ALG-12.

Master, katalog AP 22/22, trzy manifesty, trzy pliki testowe (16 nowych trójek grafu), dwa bezpośrednie aliasy oraz cztery rejestry zawarto w jednym drzewie kandydata. Podglądy zachowane dla śledzenia pochodzenia. Nie zmieniano KAT-09 ani importerów. Formalne świadectwa zakresowe: 2+1 na aktualnym szkicu, 18 jednostek, 12 nowych środowisk proof i dwa przykłady; pięć historycznych bloków donorów tożsamych z blokami na reviewed_blob (raport 06). Nie powtarzano matematyki. Nie nadawano E3 ani verified DG-01; rejestry dopuszczają takie statusy dopiero z aktualnym CI/PDF i wymaganym niezależnym odbiorem. E2, M in_progress, techniczne bramki otwarte, historyczne świadectwa donorów zachowane; pozostaje rewalidacja kontekstu zmienionych jednostek.

Do odbioru: testy migracyjne i dokładny graf, trzy manifesty, centralny resolver/provenance, klasyfikacja metadanych skanu, CI/PDF AP i ALG-I/II oraz wpływ na ALG-III/KAT; rozliczyć istniejące przebiegi wcześniejszego stosu, nie dublować kompilacji. ITER6 bez zmian; brak podstaw do scalenia przed centralnym odbiorem.
