# AT — globalny audyt spójności, etap 26: zależności i właściciele AT-32–35

09.12.2026. Migawka odczytu 6dd831248c3f1bac881100929d79e918217400b6. Bez zmian TeX, bez powtarzania odebranych rachunków i bez nowych statusów E3/DG-01.

## Rejestry i graf
Porównano 36/36 blobów źródłowych AT z M: wszystkie zgodne. 43/43 zapisane krawędzie zależności blobowych w M (26 różnych ścieżek, cztery rozdziały posiadają jawne mapy dependency_blobs) zgodne z aktualnymi katalogami źródeł. Nie oznacza to kompletności map w pozostałych 32 rozdziałach ani globalnej zgodności wszystkich zależności semantycznych. Historyczny graf krytyczny 89 węzłów i 79 krawędzi przeliczono DFS: zero cykli. Rozszerzenie o 22 wybranych krawędzi AT-32–35: 114 węzłów, 101 krawędzi, 0 wykrytych cykli; zachowano rozróżnienie krawędzi dowodowych i odsyłaczy porównawczych. Graf: audits/algebraic_topology/2026-12-09-AT-critical-proof-dependency-extension-32-35.json. Nie jest to pełny graf wszystkich dowodów; historycznych krawędzi nie odczytano ponownie semantycznie.

## Właściciele, zakresy, duplikacja
Odczytano aktualne źródła AT-32–35, wyodrębniono tytuły jednostek i odsyłacze oraz sprawdzono wskazane konteksty. Wykorzystano wcześniejsze raporty integracyjne i skan AT-35 (25 archiwalnych i 39 aktywnych źródeł w tym wcześniejszym skanie); nie deklaruje się nowego skanu wszystkich archiwów.

| Styk | Ustalenie | Dalszy krok |
|---|---|---|
| AT-32 / AT-06,14 | Lokalizacja i model wymierny są nowymi konstrukcjami; w. 473 rozróżnia niezerowość wymiernego kwadratu Whiteheada i integralną normalizację AT-14. | Zachować rozróżnienie. |
| AT-32 / AT-08 | W. 323–354: model iloczynu używa algebraicznego Künnetha nad ciałem oraz zewnętrznego kohomologicznego Künnetha nad Q. AT-08:1215–1230 formułuje całkowitoliczbowy ciąg dla skończonych CW, nie identyczną wypowiedź nad ciałem. | Kandydat do uzgodnienia wspólnego właściciela wariantu nad ciałem, bez mechanicznego zastąpienia cytatu całkowitoliczbową wersją. Sprawdzić również KAT. |
| AT-32 / LIE | W. 434: różniczkowa konstrukcja Chevalleya–Eilenberga jest wejściem zewnętrznym. | Po odbiorze LIE-19 sprawdzić, czy obejmuje wersję z gradacją i różniczką; nie utożsamiać jej ze zwykłą kohomologią algebry Liego. |
| AT-33 / AT-12,14–18, KAT-24 | W. 7–17,147–203,456–484,1127,1464: filtracje, zwykłe operacje, widma i Ext/Tor mają wskazane wcześniejsze źródła. Struktura Hopfa, cobar, Adams/May/Novikov stanowią odrębny zakres; głębokie wyniki zewnętrzne nazwano jawnie. | Zachować rozgraniczenie, dalszy skan źródeł spoza AT otwarty. |
| AT-34 / AT-13,33 | W. 180–185 i 1902–1908: rezolucja grupowa nad Z[G] różna od rezolucji algebry Hopfa; konstrukcja BG należy do AT-13. | Nie przenosić dowodu rezolucji grupowej do AT-33. |
| AT-34 / AT-12 | W. 1885–1897: algebraiczny LHS przyjęty zewnętrznie; skończeniewymiarowy wariant Serre'a nie jest stosowany do dowolnego BK. Porównanie całych ciągów pozostaje poza zakresem. | Zachować rozróżnienie. |
| AT-35 / AT-12,13,34 | W. 740–815: jawna konwencja działania, monodromia z AT-34, BG i porównanie grupowe; wykorzystano zewnętrzny ogólny Serre'a, nie ograniczony wariant AT-12. | Wariant ogólny jest kandydatem do scentralizowania w AT-12, ale obecne użycie nie jest nieuzasadnione. |
| AT-35 / AA-03 | W. 1513–1535: pierścień Burnside'a nie jest lematem Burnside'a o liczbie orbit. | Nie usuwać jako duplikatu. |
| AT-35 / AT-17 | W. 2254–2278: zwykła teoria stabilna tylko jako porównanie; właściwa stabilna ekwiwariantna kategoria jest wejściem zewnętrznym. | Nie nadawać statusu pełnej konstrukcji G-widm. |

## Ograniczenia i następny krok
Zbiorczy skan tytułów całych 36 plików w jednym wywołaniu API zakończył się błędem; nie liczono go jako przeprowadzonego. Odczyty AT-32–35, AT-03/05/08/13 i wybranych zakresów zakończyły się poprawnie. Nie wykryto podstaw do natychmiastowej zmiany odebranych dowodów w zbadanych stykach. Kolejka: odtworzyć pełny skan tytułów partiami, sprawdzić właścicieli Künnetha nad ciałem i tensorowych kompleksów w KAT, następnie pozostałe duplikaty oraz aktualność historycznych krawędzi AT-00–31, archiwa i niejawne zależności. Nie uruchamiano nowego CI/PDF dla samego raportu. P2 otwarte.
