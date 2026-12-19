# AT-21 — sceptyczny odbiór z lokalną naprawą (2026-12-06)

Źródło przed odczytem: 0786ef253b7d2d7304f8976323af2b4a981ff40b. Po poprawce: bb002b19ebc2e7ad12bf5e410555a754394c85e4, commit 986da773c049a26b38935725bfa8d390cfde1d4b. Poprzedni raport: 2026-12-06-AT-21-stabilization-completion.md (2/2). Odczyt aktualnych standardów, planu globalnego, rejestrów i zgodności sześciu zależności wykonano przed zmianą.

## Znalezione defekty
1. Wstęp przypisywał formule Lefschetza–Hopfa z AT-19 szerszy zakres niż jej przywołana deklaracja: brakowało warunków zamkniętej gładkiej rozmaitości dodatniego wymiaru, gładkiego samoodwzorowania i nieosobliwości punktów stałych. Doprecyzowano zdanie, bez zmiany cytowanego twierdzenia.
2. W lemacie użyto V i V z daszkiem w regule zmiany map przed jawnym określeniem funkcji współrzędnych. Przeniesiono definicję V przed pierwsze użycie i określono V z daszkiem; w dowodzie zachowano to samo oznaczenie. To lokalna korekta notacji, nie zmiana argumentu ani hipotez.
3. Uwaga końcowa sugerowała stosowalność wzoru na sumę indeksów przy samym nieznikaniu na brzegu. Kontrtest: istniejąca rodzina pierścienia dla lambda=0 jest nieznikająca na brzegu, ale ma cały okrąg zer. Dopisano hipotezy twierdzenia, w tym skończoność i izolowalność zer; odróżniono dobrze określony stopień brzegowy od nieokreślonej sumy indeksów poszczególnych nieizolowanych zer. Doprecyzowano też sens pierwszego zdania uwagi.

## Sceptyczna kontrola pozostałego zakresu
- Lemat: dodatni czas jest niezbędny dla znaku; w wymiarze 1 używana jest zredukowana homologia S^0; przedłużenie przez odcięcie może mieć dodatkowe punkty stałe, lecz nie zmienia lokalnego indeksu. Nie wymaga się odwracalności DX przy porównaniu indeksów.
- Redukcja Sarda: wartość regularna może nie należeć do obrazu; pusty przeciwobraz jest dopuszczalny i stopień na dużej sferze zachowany. Nieznikanie na pierścieniu wyklucza zera w miejscu odcięcia. Nie zakłada się zachowania liczby zer.
- Wersja z brzegiem: kierunek -X wprowadza punkty brzegu do wnętrza; obraz F leży w pierwszej kopii, więc druga nie wnosi punktów stałych. Wygładzenie składania jest identyczne przy dotychczasowych punktach stałych i jednostajnie bliskie poza nimi; dodatnie minimum odległości od F wyklucza nowe punkty stałe. Homotopia służy wyłącznie niezmienniczości liczby Lefschetza. Cykliczność śladu działa między różnymi skończenie wymiarowymi przestrzeniami, r_*j_*=id. AT-19 nie wymaga orientowalności.
- Pole do wnętrza: znak (-1)^n, nie (-1)^(n-1). Przykłady dysku i powłoki, gradientu Morse'a, -x, pierścienia, rodziny lambda, wstęgi Möbiusa, trzech pól na dysku, orientacji okręgów oraz przejścia przez brzeg zgodne z hipotezami i rachunkami. Wymiar parzysty nie rozróżnia stopni 1 i (-1)^n; w chwili s=1/2 stopień brzegowy nie istnieje.
- Wzór brzegowy: wycięte kule otrzymują przeciwne orientacje jako składowe brzegu V, a dokładność ciągu pary i normalizacja dają sumę ze znakami. Przypadek bez zer działa z pustą sumą. Homotopia na brzegu nie wymaga izolowalności zer dla pośrednich parametrów.
- Zależność AT-21 -> AT-19 -> wcześniejszy rachunek AT-11 nie tworzy lokalnego cyklu dowodowego. Nie przeprowadzano globalnego audytu grafu całego skryptu.

Zależności: AT-11 739627de81c28127018f6d79883524c405fc19b5, AT-18 dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328, AT-19 3dff6b75494b2586fa14b30387a00c6f3881d2ff, DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87, DG-15 40ffa495e4fb898f11b031f73d6390667291f5d7, DG-16 05d1387d7a72b8376d9bed945b36e469bd276824. Porównanie źródeł: wszystkie etykiety, osiem środowisk przykładów i listing identyczne. Nie zmieniano innych rozdziałów.

## Stan
Sceptyczny odczyt naprawczy, nie czysty +1. Zachować wcześniejsze pokrycie niezmienionego zakresu; lokalna stabilizacja tylko zmienionych sformułowań i ich powiązań (0/2), następnie sceptyczne domknięcie. Nie powtarzać audytu niezmienionych dowodów i przykładów. E2, DG-01 in_progress; CI, PDF i wykonanie listingu nadal otwarte.
