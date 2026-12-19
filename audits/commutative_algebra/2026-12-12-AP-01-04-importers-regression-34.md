# AP — importerzy i regresja, partia 34

Kandydat wejściowy c0dd978a138c9e7471693cc4096eb8c3b09a399e. AGENTS odczytany, przydział AP-owner niezmieniony. Porównanie ITER6 od e38c5c2: 18 ścieżek, brak zmian w plikach aliasów, parserze, generatorze, katalogu, źródłach DA i planie AP.
DA-02 blob 09464c8b705e81122d1f1557e03821d7f0276077: cztery historyczne ref w wierszach 128,145,179,189 wymagają prefiksu AP- zamiast AA-; w w.179 także opis AA-12 -> AP-01.
DA-10 blob e4c376aaec2144df516310bf939f1e5b5745a743: w.468 AA-aa:tw:localization-saturation -> AP-aa:tw:localization-saturation.
Master DA nadal ma externaldocument[AA-]{abstract_algebra}; zachować go dla innych odsyłaczy i dodać externaldocument[AP-]{commutative_algebra}. Dodać odpowiednią zależność kompilacji AP przed DA. Pięć źródłowych aliasów starych i pięć nowych przygotowane w partii 33. Alias aplikacyjny nie jest aliasem LaTeX. Nie zmieniano DA bez uprawnienia właściciela. Odbiór PDF DA pozostaje blokowany do uzgodnienia i wykonania zmian.

Dodano test rzeczywistej tożsamości 4 modułów AP, 93 historycznych odsyłaczy do 82 celów i 10 źródłowych aliasów DA, używający produkcyjnego parsera i resolvera. Zaktualizowano dawny test DA-10 oczekujący fizycznego właściciela AA-12 do AP-02; rozszerzono test eksportu DA-02 o przekierowania do AP-01/02. Testy zapisane, jeszcze nie uruchomione. Workflow manifestów obejmuje AP, bez osłabienia bramek. Manifesty i rejestry do wykonania; nie nadano statusów. Następnie odtworzenie manifestów AP/AA/ALG oraz aktualizacja rejestrów i wykonawczy odbiór.
