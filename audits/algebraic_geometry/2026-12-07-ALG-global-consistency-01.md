# ALG — globalny audyt spójności, partia 01 (07.12.2026)

Zakres: start globalnego odbioru po formalnych E3/DG-01 25/25, kontrola ALG-00–05 oraz krytycznej zależności z ALG-14. Migawka źródeł 5744b7e883b81647ea6e8ff03a826982834c9b6c. Odczytano AGENTS.md i standardy terminologii/CI; nie powtarzano lokalnych audytów matematycznych. Porównano oba rejestry z drzewem Git: 25/25 verified, 25/25 E3, wszystkie 50 wpisów reviewed_blob zgodne.

## Statyczna kontrola źródeł partii

| ALG | Etykiety | Zwykłe odsyłacze | atlasref | Bloki proof |
|---|---:|---:|---:|---:|
|00|25|14|3|33|
|01|29|21|3|29|
|02|12|9|2|16|
|03|10|4|3|8|
|04|107|102|17|70|
|05|43|10|3|18|
|Razem|226|160|31|174|

Bez duplikatów etykiet w tym zakresie. Wszystkie 160 zwykłych odsyłaczy mają cele w tych sześciu rozdziałach. 31 wystąpień atlasref (27 różnych celów): 24 wystąpienia do innych skryptów, siedem do ALG-14. Sprawdzono rzeczywiste deklaracje wszystkich celów w aktualnych plikach AA-09,11,12,13,14,16,17,18,21,22,23,24, LA-11, KAT-03,09, TOP-28, TG-02, ALG-14. 26/27 kwalifikatorów wskazuje aktualnego właściciela bezpośrednio; jeden historyczny kwalifikator ALG-01 AA-21::aa:def:algebraic-closure ma jawny alias do TG-02, w którym etykieta występuje dokładnie raz. W application/config/ALIASY_PO_SCALENIACH.json istnieje dokładny alias etykiety, test grafu przewiduje jego rozliczenie. To statyczne potwierdzenie, nie nowy test resolvera. W tekście wyświetlanym pozostaje AA-21: domknięcie algebraiczne i nagłówek o AA zamiast TG-02 / Teorii Galois; jest to usterka migracji redakcyjnej, nie luka matematyczna. Zapisać korektę zbiorczo z pozostałymi wykrytymi migracjami, synchronizując monolit, manifest i oczekiwanie fixture; bez resetu merytorycznego.

## Cykliczność i kolejność
Pięć jawnych odsyłaczy wprzód: ALG-00 tw:korzenie (argument o wielomianach jako funkcjach); ALG-04 tw:dim-trdeg (rachunek wymiaru), tw:sum-res-p1 (przykład residuów); ALG-05 st:ga5-valuative-projective (zapowiedź), tw:ga5-flat-basechange (dowód lokalnego modelu rozdmuchania). Odczytano wszystkie pięć docelowych dowodów: indukcja po stopniu, normalizacja Noether/nieporównywalność, ułamki proste, normalizacja współrzędnych nad DVR oraz płaskość i algebra Reesa. Nie opierają się na argumentach, które je zapowiadają lub stosują.

Na poziomie rozdziałów występuje dwukierunkowe powiązanie ALG-04/14. Rozróżniono wynik i uwagę: ALG-14 dowodzi znikania afinicznego z czysto algebraicznej dokładności kompleksu lokalizacji ALG-04 tw:affine-cech-exact, która korzysta wyłącznie z dokładności lokalizacji tw:loc-exact, a nie z acykliczności. Uwaga ALG-04 po tym dowodzie jawnie oddziela rachunek od twierdzenia o kohomologii. ALG-04 tw:curve-coh korzysta z ga:cor:serre-projective-scheme; ga:thm:flasque-acyclic użyto w tw:rr-euler, natomiast tw:serre-curve jest specjalizacją zewnętrznego twierdzenia ga:thm:serre-duality-cited. ALG-14 odsyła do ALG-04 tw:p1-coh i tw:serre-p1-explicit porównawczo, nie jako podstawy ogólnej dualności. Nie stwierdzono cyklu w tym konkretnym łańcuchu.

Pomocniczy skan jawnych ref/eqref/atlasref wewnątrz proof w ALG-00–05 i ALG-14: 219 wystąpień przypisanych do ostatniej etykiety, 168 krawędzi w tym zakresie pomijając odwołania do tego samego przypisanego identyfikatora (153 różne), brak wieloelementowej silnie spójnej składowej. Pięć pozornych samoodwołań sprawdzono w rzeczywistym kontekście: nieetykietowane wnioski i dalsze dowody korzystają z wcześniejszego twierdzenia; heurystyka ostatniej etykiety nie identyfikuje ich właściwie. To kontrola pomocnicza, nie dowód braku wszystkich cykli: pozostają niejawne zależności i pozostałe rozdziały.

## Notacja i terminologia
Na run 47916885758 jedyne nierozliczone trafienie (1/156) dotyczy ALG-00 wiersz 1689, embedding-context, klucz 5b3634eae5eaefb082434063955f371ea6c1265bdbe28078069f652a7133d67c. Odczytano kontekst: jednostkę lambda włączono do czynnika h_1 przez mnożenie; nie oznacza zanurzenia. Rozliczenie kontekstowe PASS w catalog/math_standards_reviews.json, commit 816a9dd6e84249f284d8d8bae3b9585fd1cb5fa7. Bez zmiany skanera ani TeX. Run 47917330155 (notacja i terminologia) SUCCESS na tym commicie; Algebra books validation 47917330144 SUCCESS. Globalne inne bramki nie wynikają automatycznie z tego PASS.

## Stan
6/25 rozdziałów objętych pierwszą statyczną kontrolą i rozliczeniem jawnych zależności, nie pełnym globalnym odbiorem. E3 i DG-01 25/25 na niezmienionych źródłach. TeX niezmieniony. Korekta widocznego odsyłacza ALG-01 pozostaje otwarta do wspólnej partii migracyjnej. Następna partia ALG-06–10, później ALG-11–16 i dalsze; końcowe kontrole zależności niejawnych, duplikacji właścicieli, resolvera, CI i trzech PDF nadal otwarte.
