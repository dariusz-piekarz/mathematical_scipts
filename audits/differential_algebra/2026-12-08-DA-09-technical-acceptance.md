# DA-09 — lokalny odbiór techniczny i formalny

2026-12-08. Źródło cd7f029141563e040410b8cc56381a50992a7047. Raporty repair, stabilization-01-examples, stabilization-02-skeptical-examples, skeptical-acceptance. 5 sekcji, 4 dowody (1 zmieniony, 3 historyczne), 5 przykładów (1 uzupełniony, 4 historyczne), 25 etykiet, 34 odsyłacze do 18 istniejących celów. Teoria 2+1 i przykłady 1+1 zakończone.

CI 48020708093, job 147320804015 completed/success, wszystkie etapy walidacji manifestów, regresji i kompilacji PASS. Artefakt 16150365420 algebra-books-validation pobrany. validated-revision.txt wskazuje 9b0491e914d057e3aff1939eeaf5bd7efac6ba8f, zgodnie z head_sha CI. Porównanie drzew tej rewizji i gałęzi biblioteka-matematyczna-iteracja-6: wszystkie 9 źródeł rozdziałów DA, entrypoint i manifest (11/11 plików) mają identyczne blob SHA. Manifest blob 6602be24470f95563538313e7e5ddc41b9b207cd.

PDF books/pl/differential_algebra.pdf 70 stron, 722806 bajtów, SHA256 152476f71c51b863b3bd0deb88eaee9e046cb2870f724412c8ea164074b51b1e, is_repaired=False. Wyrenderowano i obejrzano fizyczne strony 63–70 (drukowane 59–66), brak widocznych kolizji, ucięć, błędów składu wzorów i tabeli. Strona 70 krótka, naturalne zakończenie rozdziału. Sprawdzono współrzędne wyrazów wszystkich 70 stron: 0 poza stroną. Log bez dopasowań LaTeX Warning, Package Warning, Overfull, Underfull, LaTeX Error, Undefined control sequence. Nie jest to wizualny odbiór pozostałych rozdziałów.

Dodatkowo wykonano rzeczywisty niezależny test SymPy w bieżącym odbiorze: n=6 i n=12, P_{-1}=0, globalna tożsamość transportowa po usunięciu mianowników, gcd po specjalizacji w x=2 stopnia 0 — oba PASS. Test wielokrotnych czynników F=(x-2)(T-2/x)^3(T+1/x)^2: tożsamość transportowa PASS, moniczna część bezkwadratowa G=T²-T/x-2/x², wyróżnik 9/x², G(2,T)=T²-T/2-1/2.

Globalna regresja 48020708090 i bramka standardów 48020708128 zakończone failure. Według raportu pierwszej stabilizacji regresja zawierała 14 błędów poza DA-09, a standardy trzy zgłoszenia DA-04, bez zgłoszeń DA-09. Aplikacja 48020708002: wszystkie trzy joby windows-tests, index-and-test, reader-ui zakończone failure; przyczyn nie weryfikowano w tej fazie. Nie deklaruje się globalnego CI PASS. Nie uruchamiano ponownie CI dla niezmienionego źródła.

Lokalne kryteria E3 i DG-01 spełnione na wskazanym blobie. Globalny odbiór spójności, terminologii, zależności jawnych i niejawnych, cykliczności i aplikacji pozostaje otwarty. Następnie DA-10 — zbiory charakterystyczne, pseudodzielenie i redukcja różniczkowa, po kontroli właścicieli wyników i zależności.
