# AT-20 — centralna korekta składu (14.12.2026)

Baza 583bc57d7713abfff63721d1ece3cbb350e089d8. Korekta wyłącznie składu 07811ccb0552af09a0a839111aca77074c4247d0 -> 57ddac135928e6d5a15bb97a74668e36a8a31938: trzy ślady w przykładzie torusa rozłożone w aligned; wszystkie matematyczne tokeny, 7 etykiet, 6 dowodów, 5 przykładów i odsyłacze zachowane. Historyczny lokalny odbiór DK-01 z 12.12 zachowany, bez ponawiania matematyki. CI/PDF aktualnego źródła otwarte.

Wykorzystano przekazanie odbioru technicznego z 12.12.2026 w planie AT, bez otwierania matematyki. Defekt: przebieg 49318147613, job 151753683612, końcowy log trzyprzebiegowej kompilacji, overfull 16.3753pt, AT-20 wiersze 1850–1854. Jedyna zmiana źródła: trzy równości śladów w przykładzie torusa w środowisku aligned, przecinki i wartości pozostają te same. Porównanie po usunięciu wyłącznie separatorów składu (aligned, &, łamanie wierszy, odstępy, \\qquad) daje identyczne tokeny. Reszta źródła identyczna. Nie nadawano nowego PASS, nie zmieniono cudzych rozdziałów ani testów.

Odbiór końcowy: jeden wspólny CI/PDF na przypiętych wejściach po integracji poprawki regresji PR #62 (celowany 49331244842 PASS) oraz rozliczeniu pozostałych blokad. Formalizacja pozostaje otwarta.
