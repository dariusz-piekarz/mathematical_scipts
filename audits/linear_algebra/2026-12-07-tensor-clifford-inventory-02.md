# AL-10 — inwentaryzacja 02 i przygotowanie uzupełnień (07.12.2026)

Kontynuacja raportu 01. Celowany odczyt AL-06,07,08,10,11,12,14,15,26,27, AA-06,15,16,18 oraz ponowna kontrola DG-03 i archiwalnego DG-04 (16 źródeł, w tym ponowne odczyty). Kontrolowano nazwy i odpowiednie miejsca; nie jest to globalny audyt wszystkich dowodów. AL-10 nadal 91f14ea934623c83a80989c2553ced96b55fa759.

- AL-06/07: właściciele ogólnych wyznaczników i śladu, bez wykrytego odrębnego wzoru Kroneckera. AL-10: już istnieje dowód odwrotności odwzorowania tensorowego, mnożenia i transpozycji; nowe są zebrane wnioski macierzowe o śladzie, wyznaczniku i odwracalności. Bez powtórzenia ogólnego dowodu.
- AL-08/12/14/26/27: brak trafień nazw wektoryzacji, śladu częściowego i właściwego rozkładu Schmidta. AL-11: model wielomianowy i symetryzatory pozostają właścicielami według raportu 01; kontrola jawnego rozkładu drugiej potęgi jeszcze otwarta.
- AL-15: SVD pozostaje właścicielem; trafienia Grama–Schmidta nie są rozkładem Schmidta.
- AA-16: sekcja modułów prostych i półprostych (blob c0ccd6903a604d28fa98c2e536dae5643c2561ef); przy realnych modułach Clifforda korzystać z ogólnej teorii, nie duplikować jej. AA-06/15/18: nie znaleziono klasyfikacji Clifforda w celowanym wyszukiwaniu. Kontrola właścicieli kwaternionów i pełnych algebr macierzowych pozostaje otwarta przed AL-23.
- DG-03 i archiwalny DG-04: nie znaleziono nowych właścicieli vec ani śladu częściowego pod sprawdzanymi nazwami.

## Szkic
[drafts/pl/linear_algebra/AL-10-uzupelnienia-tensorowe.tex](../../drafts/pl/linear_algebra/AL-10-uzupelnienia-tensorowe.tex) (ścieżka względem korzenia repozytorium: drafts/pl/linear_algebra/AL-10-uzupelnienia-tensorowe.tex). Trzy sekcje, cztery dowody: vec(AXB), niezmienniki Kroneckera, istnienie śladu częściowego i jego rachunek. Jawnie rozróżniono porządek kolumnowy od leksykograficznej bazy tensorowej, uwzględniono dowolne ciało i przypadki zerowych wymiarów. Nie użyto SVD ani diagonalizacji z dalszych rozdziałów.

## Propozycje przykładów (nie włączono do szkicu)
1. Wektoryzacja prostokątnego X i iloczynu AXB o różnych wymiarach; porównanie obu stron.
2. Ślady częściowe macierzy 4×4 zapisanej w czterech blokach 2×2, z niediagonalnymi blokami; porównanie obu śladów całkowitych.

Przykłady czekają na zatwierdzenie przed napisaniem rachunków. Nie zmieniono aktywnego TeX, manifestów ani formalnych E3/DG-01. Szkic wymaga audytu naprawczego, stabilizacji teorii 2+1, kontroli etykiet i integracji; CI/PDF nie uruchamiano. Globalna kontrola archiwów i właścicieli poza wybranymi źródłami nie jest zamknięta.
