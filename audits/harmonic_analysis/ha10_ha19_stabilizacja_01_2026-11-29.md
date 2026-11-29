# HA-10 / HA-19 — stabilizacja 01, stan po naprawie składu

Kandydat HA10: blob cf8f9dccb8c454fc53f702f0466a97880451ccb9 (ba0d440). HA19: blob f0bceae64740ab523ff71b96614a08541c6fc8ed (61e2040).

- Pierwszy CI 46285980050: kompilacje AF/DT/HA PASS, diagnostyka końcowa FAIL: Overfull hbox 13.58041pt, HA10, wiersze 116–129. Wzór warstwowy wydzielono do osobnego środowiska matematycznego; brak zmiany dowodu.
- CI 46286203729 na wcześniejszym źródle: test walidatora tymczasowej aktywacji i regresje PASS, kompilacje PASS; diagnostyka nadal FAIL (rewizja sprzed poprawki składu).
- Run 46286252165 anulowany w kolejce przez nowszy przebieg.
- Aktualny run 46286346220, job 141419872450, commit fa86adedf27f68f6857d25770f57fb2328c3b38e: kontrola zachowania 34 etykiet + 1 nowej PASS; test tymczasowej aktywacji, walidator historycznych relokacji, regresje oraz rzeczywisty indeks Atlasu z bramką grafu odsyłaczy PASS (cały krok zakończony success). W chwili zapisu kompilacja AF trwała, końcowa diagnostyka HA niepotwierdzona. Log niezakończonego joba nie był jeszcze dostępny, dlatego nie podajemy liczby rozdziałów ani liczby sprawdzonych odsyłaczy. Nie dokonano aktywacji.

Pozostaje zaliczenie końcowej diagnostyki, inspekcja PDF obu rozdziałów, drugi czysty przebieg, audyt kontrolny i atomowa aktywacja. Nie zmieniono aktywnych źródeł ani aliasów. Nie traktować tego raportu jako czystej stabilizacji całego kandydata.
