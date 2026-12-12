# AT-35 — uruchomienie odbioru technicznego

Data 09.12.2026. Aktywacja fcb142b3823c2c386804898021cd425b36fa7310; commit wejściowy CI d654e9e61fbfdd2d0bc9b5871ee7315f2a5fa8fa. Blob aktywnego AT-35 nadal 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f.

Konektor nie udostępnia workflow_dispatch. Na stagingu dodano wyłącznie at-35-integration-staging do filtrów push istniejących trzech workflow (globalny AT, resolver, preflight); bez zmiany kroków, kryteriów, uprawnień, innych filtrów lub bramek. Walidator CI rozpoznał zwykły push. Te techniczne zmiany routingu są lokalne dla stagingu i nie powinny być automatycznie przenoszone na ITER6.

- Preflight 48274097588: PASS, regresje rozszerzalnego katalogu, odczyt inwentaryzacji i artefakt.
- Globalne CI 48274097537: in_progress, walidacja checkoutu, audyt strukturalny/etykiet/duplikatów/terminologii i testy audytora zależności PASS; regresje aplikacji, kompilacja i PDF pozostają do odbioru.
- Resolver 48274097482: in_progress, budowa indeksu i kontrola właścicieli pozostają do odbioru.

Nie nadano formalnych statusów E3/DG-01. P2 i pełny skan pozostałych skryptów/archiwów otwarte. Nie powtarzano stabilizacji ani obliczeń; ITER6 nietknięty. Następnie odczytać wyniki powyższych przebiegów, logi i rzeczywisty PDF; ewentualne naprawy ograniczyć do stwierdzonych usterek. Uzgodnić aktualne rejestry przy późniejszej integracji.
