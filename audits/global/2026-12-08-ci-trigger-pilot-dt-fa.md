# Migracja CI — DT i aktywna FA, 08.12.2026

Baza przygotowawcza 514d99d74d2e99e75458cf2d034aa523c332b8dc. Odczytano katalog: DT 01–26, aktywna FA 01–13 i 26–28. Negatywna próba znacznika: 48027189659, oczekiwane odrzucenie na bramce SHA; poprawne ponowne żądanie: 48027401168 PASS.

Przygotowano 26 workflow DT, 16 aktywnych workflow FA i wspólny globalny workflow FA/DT/HA. Zachowano nazwy, kompilacje i testy. Router klasyfikuje strukturalne zmiany DT/FA i kieruje je do wspólnego globalnego odbioru. W testach dodano rzeczywisty diff tymczasowego repozytorium Git. Dotychczasowe 10 historycznych workflow FA związanych z migracjami nie są automatycznie przypisywane do aktualnej FA; zachowano je. Walidacja integracji DT/HA i wyzwalacze zewnętrznych zależności DT (w tym szerokiej FA) zachowane do dokładniejszego audytu zależności. CI kontraktu i odbiór produkcyjnych kompilacji do potwierdzenia. Bez zmian źródeł matematycznych i statusów audytowych. Gałąź robocza bez zmian.
