# AT-19 — częściowy odbiór techniczny, 2026-12-06

Źródło 985b0289f2e700919e3f01b4dafedea4fa65c2b4; merytoryczne 2+1 zakończone w raporcie sceptycznym. Nie ponawiano odczytów matematycznych. Porównano kompletne drzewa Git źródłowego commitu 5d4ca2960abbb994bac18f733c35436fc77776af i bieżącej gałęzi: brak zmian w plikach wejściowych AT-01–20, książce, współdzielonym składzie i workflow kompilacji, brak usunięć. Zmiany w innych działach, raportach i rejestrach nie wpływają na ten PDF.

## Zaliczone kontrole

- CI AT19–20 47653008277 PASS, job 146093056193. Dwie kompilacje; brak nierozwiązanych odsyłaczy/cytowań i overfull hbox w logu drugiego przebiegu. Artefakt 15988724987 (algebraic-topology-audit-ch19-20-pdf), 339 stron. Pobrano ZIP, zweryfikowano SHA-256 4ef9f1c311a10c3dc24d4ecc6eb1e4572e69195203367e69f5f5d0606219093a zgodne z metadanymi GitHub.
- Odbiór wizualny zakresu AT-19 PASS: wszystkie 12 stron PDF 320–331 wyrenderowano i obejrzano. Wzory, oznaczenia, polskie znaki, numeracja i odsyłacze, listing na stronach 324–325, schemat przecięcia na 328, kwadrat torusa na 330 i końcowy akapit na 331: bez widocznych obcięć i kolizji. Ostatnia strona jest krótka, ale nie pusta. Nie oceniano pozostałych stron tomu. Jest to PDF celowanego audytu z rozdziałami poprzedzającymi, nie całego tomu 31 rozdziałów.
- Test wykonania listingu Python/Plotly na kodzie odczytanym z aktualnego źródła: zapis HTML zakończony pomyślnie. Dla k=-3,-2,-1,0,1,2,3 sprawdzono 24 strzałki (216 elementów z separatorami), zgodność kierunków z (cos(kθ),sin(kθ)), 361 wartości argumentu, wartości końcowe k, etykiety, początkowy k=1 i aktualizowane ślady 1,2. Wszystkie 7 przypadków PASS. Nie jest to dowód działania suwaka w aplikacji.
- Notacja i terminologia: CI 47653008313 i 47653008233 PASS. Log regresji aplikacji job 146094017938 pokazuje zaliczone testy źródłowe AT19–20, m.in. odsyłacze, etykiety i przykłady; cały job jest FAIL.

## Otwarte blokady

- Chromium: próba otwarcia wygenerowanego lokalnego HTML przerwana przez net::ERR_BLOCKED_BY_ADMINISTRATOR. Brak wyniku testu kliknięć i renderowania w przeglądarce. Nie obchodzono ograniczenia.
- Globalny AT 47653008321, job 146093056187: 198 błędów, 6 ostrzeżeń; niezaliczony audyt struktury, etykiet, powtórzeń i terminologii. W pobranym logu brak wpisu wskazującego bezpośrednio AT-19, co nie oznacza globalnego PASS.
- AT–DG–AG 47653008275, job 146093056353: test_overlap_metrics_track_unique_content_not_just_name_collisions FAIL (0.249 nie większe od 0.4). Kompilacja AG PASS. Nie zmieniano progu ani testu.
- Aplikacja 47653008307: joby Linux i Windows FAIL m.in. w AT17–18 oraz grafie TOP–DG; reader-ui FAIL (timeout w browser_reader_preview.py). Nie naprawiano zakresu innych rozdziałów ani aplikacji w tym zadaniu.
- Formalne E3 i DG-01 wstrzymane do zamknięcia właściwych pozostałych bramek. Zachowano wszystkie trzy czyste dowody 2+1; nie zerować stabilizacji. Bez zmian źródła, przykładów i rysunków, bez zmian innych rozdziałów. Odrębnego lokalnego planu AT nie znaleziono w drzewie.

Następnie: techniczna blokada pozostaje w kolejce; zgodnie z regułą niewstrzymywania pozostałych audytów można rozpocząć AT-20, a brakujące odbiory wykonać na zgodnych wejściach przed formalnym E3/DG-01.
