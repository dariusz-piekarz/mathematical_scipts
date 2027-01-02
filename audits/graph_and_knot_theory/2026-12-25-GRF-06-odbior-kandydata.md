# GRF-06 — skojarzenia, twierdzenia Halla i Kőniga

GW-05, blob `c0085171d7804af5169de5dbf69b99c4927c9b0b`. GRF-06 `619c742b8065a239693e84720adc3cf312643b23`, fragment dla GRF-08 `6a98e0df7559e3b1db647123fde8f1c3ed6dd099` (oryginalne linie 624–840, zachowane bajtowo). Nie zmieniono aktywnego GW.

W całości zachowano 12 dowodów (9+3), 6 przykładów (4+2), 4 TikZ (2+2), 7 definicji (6+1), 6 twierdzeń (4+2), 4 stwierdzenia (3+1), lemat i wniosek. 19/19 etykiet rozdzielonych (15+4). Pozostawiono pełną teorię skojarzeń, ścieżek powiększających, twierdzenie Berge'a, twierdzenie Halla (oraz systemy różnych reprezentantów i deficyt), twierdzenie Kőniga, pokrycia krawędziowe i identyczność Gallai oraz zbiory niezależne. Fragment GRF-08 zachowuje wszystkie dowody i przykłady hamiltonowskości, w tym twierdzenia Diraca i Ore'a.

Dwa odczyty delty M/DG-01/R3/S3: po rozdzieleniu definicje skojarzeń, sąsiedztwa zbioru, ścieżek powiększających i pokryć pozostają w tej samej kolejności; dowody nie wymagają przyszłego rozdziału hamiltonowskości. Wstęp i zakończenie jedynie aktualizują zakres tomu i kolejność rozdziałów. E3: wszystkie 6 przykładów identyczne; nie ponawiano odbioru niezmienionych dowodów i przykładów. Zachować odsyłacz przychodzący PRMO-40 do `thm:tg-hall` oraz istniejące `ch:tg-skojarzenia`. Do przyszłego GRF-07 pozostają ogólne skojarzenia i twierdzenie Tutte'a, do AGRF algorytmy i złożoność.

Test `grf/test_grf06_split.py`: wszystkie środowiska zachowane, lokalne odsyłacze tomu rozwiązane, 145 jednoznacznych etykiet. 5/5 HTML rozliczonych: gw_05_konig, gw_matching, gw_05_hall → GRF-06; gw_05_hamilton, gw_05_dirac → GRF-08. Bramki językowe 0 naruszeń.

PDF nieaktywnego kandydata GRF-01–06: 70 stron, SHA-256 `c2ac44929fc64a7a6acd6b382d2f4ba2e1a3d71c82d56a0db724968378897442`. Spis i strony 64–70 przejrzane, log czysty. Odbiór merytoryczny migracji i techniczny kandydata PASS. Produkcyjny CI/PDF po integracji; fragment GRF-08 nieodebrany jako samodzielny rozdział.
