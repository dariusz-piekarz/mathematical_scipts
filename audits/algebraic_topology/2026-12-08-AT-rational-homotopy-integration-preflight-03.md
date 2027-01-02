# AT — bezpieczne scalenie bramek zakresowych (03)

08.12.2026. Gałąź przygotowawcza b08082caefa692fc3209bf376b335c65527e6037; preflight 48080344460 zakończony success na tym dokładnym headzie. Od wspólnej bazy e73839dbaecf3ff1a38b59617d1135e6d00eda79 ITER6 przesunął się o cztery commity do 39f9c3b04bbaefae9a3b688f30de0534f87cfc63. Zmiany dotyczyły raportów AT/DA/LIE, planów, rejestru DG-01, inwentaryzacji, manifestu LIE i szkicu DA-13; brak przecięcia z pięcioma plikami bramek. Utworzono commit scalający edeafd3bc56c5e211bb9f34be52d23a439f61305 z oboma rodzicami, na drzewie aktualnego ITER6 wymieniono wyłącznie pięć blobów z odebranej gałęzi, aktualizacja ref z oczekiwanym headem bez force zakończona sukcesem.

Porównanie po scaleniu potwierdza dokładnie pięć zmienionych plików: globalny skaner AT, walidator historycznej migracji, resolver, testy zakresowe i workflow preflight. Zachowano wszystkie równoległe zmiany. Kandydat 32 pozostaje na blobie d3af05b8e25ae7e2b247713717daf9050738f673. Nie zmieniono aktywnych źródeł AT ani rejestrów i katalogu. Nie powtarzano 2+1 i 1+1.

CI na gałęzi przygotowawczej PASS. Na scalonym headzie zaobserwowano uruchomienia 48081266735 (aplikacja) i 48081267044 (notacja i terminologia), w kolejce podczas odczytu. Nie nadano im PASS; preflight i pełny resolver po aktywacji wymagają sprawdzenia na rzeczywistym rozszerzonym katalogu. Nie wykonano kompilacji ani odbioru PDF.

Następnie: kontrola pozostałych ograniczeń zakresowych i właścicieli materiału w aktywnych/archiwalnych źródłach, odbiór uruchomionych bramek, przygotowanie aktywacji AT-32 bez renumeracji wcześniejszych rozdziałów. Pełny E3/DG-01 po technicznym odbiorze. 
