# HA-10 / HA-19 — stabilizacja 01, stan po naprawie składu

Kandydat HA10: blob cf8f9dccb8c454fc53f702f0466a97880451ccb9 (ba0d440). HA19: blob f0bceae64740ab523ff71b96614a08541c6fc8ed (61e2040).

- Pierwszy CI 46285980050: kompilacje AF/DT/HA PASS, diagnostyka końcowa FAIL: Overfull hbox 13.58041pt, HA10, wiersze 116–129. Wzór warstwowy wydzielono do osobnego środowiska matematycznego; brak zmiany dowodu.
- CI 46286203729 na wcześniejszym źródle: test walidatora tymczasowej aktywacji i regresje PASS, kompilacje PASS; diagnostyka nadal FAIL (rewizja sprzed poprawki składu).
- Run 46286252165 anulowany w kolejce przez nowszy przebieg.
- Aktualny run 46286346220, job 141419872450, commit fa86adedf27f68f6857d25770f57fb2328c3b38e: kontrola zachowania 34 etykiet + 1 nowej PASS; test tymczasowej aktywacji, walidator historycznych relokacji, regresje oraz rzeczywisty indeks Atlasu z bramką grafu odsyłaczy PASS (cały krok zakończony success). W chwili zapisu kompilacja AF trwała, końcowa diagnostyka HA niepotwierdzona. Log niezakończonego joba nie był jeszcze dostępny, dlatego nie podajemy liczby rozdziałów ani liczby sprawdzonych odsyłaczy. Nie dokonano aktywacji.

Pozostaje zaliczenie końcowej diagnostyki, inspekcja PDF obu rozdziałów, drugi czysty przebieg, audyt kontrolny i atomowa aktywacja. Nie zmieniono aktywnych źródeł ani aliasów. Nie traktować tego raportu jako czystej stabilizacji całego kandydata.


## Domknięcie pierwszej czystej stabilizacji

Run 46286346220 zakończony success, wszystkie kroki PASS. Artefakt 15320029179 pobrany i rozpakowany; pełny PDF 169 stron. TOC: HA10 s. 39, HA11 s. 42, HA19 s. 110, HA20 s. 123. Kontrola wizualna renderów wszystkich stron 39–42 i 110–123 (18 stron, w tym strony graniczne) nie wykazała uciętych wzorów, nakładania tekstu, błędnych glifów ani problemów przejścia między rozdziałami. Sprawdzono rzeczywisty końcowy plik log: brak Overfull, undefined references, multiply-defined oraz Missing character. Weryfikacja obejmuje oba rozdziały i ich granice, nie pozostałe strony całego skryptu.

Pierwsza czysta stabilizacja zakończona. Pozostaje drugi niezależny przebieg na identycznych źródłach, audyt kontrolny i aktywacja.
