# Globalny audyt spójności — importy 34 skryptów (04.12.2026)

Migawka 53187cf2430b310143c4e6c62985259341d343b8. Odczytano katalog books.json i wszystkie 34 pliki główne na tym samym SHA.

Po usunięciu komentarzy porównano statyczne argumenty input/include (normalizacja ścieżek względem books/pl) z rozdziałami i suplementami katalogowymi. Wynik: 708 importów, 708 pozycji oczekiwanych, zero braków i nadmiarów, kolejność rozdziałów zgodna w 34/34 tomach. Nie sprawdzano pełnej kolejności suplementów niezależnie od rozdziałów ani dynamicznych makr.

## Importy externaldocument

Wszystkie odczytane statyczne nazwy wskazują istniejące tomy katalogowe.

- AA -> algebra różniczkowa, teoria reprezentacji; teoria reprezentacji -> AA; algebry Liego -> teoria reprezentacji; algebra różniczkowa -> teoria Galois; teoria Galois -> AA.
- DT -> AF; HA -> DT; AF -> RTPC.
- Teoria sterowania -> LA.
- LOG -> teoria modeli, metamatematyka; metamatematyka -> teoria modeli, LOG; teoria modeli -> LOG, metamatematyka; logika niestandardowa -> teoria modeli, LOG, TO, ME.
- GMT -> ME.
- RP I–IV: każdy tom importuje pozostałe trzy.
- AM1 i AM2 -> RTPC; RTPC -> AM1, AF, ME; rachunek ułamkowy -> AM1, AF, ME, RTPC; FSG -> AF, RTPC.

Wzajemne importy aux nie oznaczają cykliczności matematycznej. Wymagają osobnej weryfikacji workflow, kolejności generowania aux, kolizji etykiet, celów poszczególnych odsyłaczy i semantyki zależności.

Następny etap: mapy migracji, odsyłacze ręczne i kwalifikowane, priorytet AM1/AM2–RTPC, AF–OP/FSG, DT–HA, ME–GMT, AA–TG, LOG–TM. Nie nadawano statusów DG-01 ani E3. Nie uruchomiono kompilacji ani lokalnych testów.
