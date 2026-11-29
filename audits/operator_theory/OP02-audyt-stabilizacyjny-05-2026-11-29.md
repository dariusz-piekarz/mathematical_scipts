# OP02 — pierwsza czysta stabilizacja po rozbudowie przykładów

Źródło a7ce24bc127f313968bff80a35602b9d59e9719e, 464 wiersze, 15 etykiet. Rewizja 45cfe9fb882d09e987e3fb1f9560053895870968. Na HEAD 9ee9bccd3989ec086c020e457ae59c984e07d51d blob pozostaje identyczny.

CI książki 46313508443 PASS, terminologia 46313508416 PASS, dedykowany audyt migracji AF32 46313508482 PASS. Artefakt 15330723567: 179 stron, OP02 na stronach pliku 13–18 (drukowane 7–12). Obejrzano render wszystkich sześciu stron; nie stwierdzono nachodzenia wzorów, obcięcia tekstu ani brakujących glifów. Globalne CI 46313508494 anulowane.

Sprawdzono cztery różne zewnętrzne odsyłacze (AF13, LA13, LA14) oraz osiem różnych zwykłych odsyłaczy (OP01–02): wszystkie 12 prowadzą do istniejących etykiet. Brak zmian w treści.

Kontrola matematyczna: przy liniowości pierwszego argumentu znaki rozwinięcia form kwadratowych i wybór fazy w dowodzie normy są poprawne. W nowym przykładzie diagonalnym |a_j|<1 dla każdego j, |a_j|→1, a z niezerowej współrzędnej jednostkowego x wynika ścisła nierówność ||Ax||<1, bez zakładania jednostajnego oddalenia |a_j| od jedności. Rzeczywistość współczynników daje samosprzężoność, ujemna pierwsza współrzędna wyklucza dodatniość, A² jest dodatni i ma normę 1. Dla B=A² forma B-B² jest nieujemna współrzędnościowo. W przykładzie rzutów P,Q: (PQ)²=PQ/2, PQ(1,-2)=(-1/2,0), forma ujemna, obrazy mają zerowe przecięcie mimo PQ≠0. Argumenty są poprawne i kompletne. Nie znaleziono nowych usterek; wcześniejsze porównanie archiwalne zachowuje ważność.

Wynik: 1/2 czystych stabilizacji na nowym blobie. Druga stabilizacja i odbiór kontrolny otwarte; nie jest to zewnętrzna recenzja. Globalne CI nadal wymaga potwierdzenia.
