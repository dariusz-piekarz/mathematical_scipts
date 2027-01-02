# DA-19 — pierwsza stabilizacja, partia 3/4

10.12.2026, DA-owner, podstawa odczytu `4d0a7c528a0fa0acef0c37fc21e78cc3a0bc424d`, blob `ecb6ef4bd37a631fc761e65087c4692a3cda1065` -> `56860a15abf65fb415871951b0532764cf5d28e6`. Odczyt aktualnego AGENTS, planu, standardów, rejestrów i raportów 01b oraz repair-03. Sekcja 4, wiersze 1443–2198 (756 wierszy), trzy dowody; 14 grup. Wykorzystano udokumentowaną w repair-03 weryfikację tekstu publikacji, bez deklarowania nowego odczytu PDF.

| Jednostka / wiersze | R3 | S3 | Kontrola dowodu i hipotez |
|---|---|---|---|
| 1443–1462, kontekst | PASS | PASS | efektywność K, komutowanie, zachowanie wszystkich par |
| 1464–1493, rg-autoreduced-ranks | PASS | PASS | rozłączne symbole dla zera i stałych, porządek prefiksów, równoważność z autoredukcją jednomianów |
| 1495–1596, rg-interleaved-reduction | PASS | PASS | dwa rodzaje pseudodzielenia, niezmiennik, stopnie wyższych zmiennych, ograniczenie rang i przynależność do ograniczonego ideału; zakończenie |
| 1598–1654, rg-queue-state | PASS | PASS | typy danych, kolejność par redukcyjnych, pseudodzielenie przez singleton, równania zachowane w F_G |
| 1656–1700, rg-three-branches | PASS | PASS | znikanie wyrazu najwyższego stopnia, trzy rozłączne przypadki, odwracalność dodatniego d, wszystkie rozszerzenia |
| 1702–1791, reguły kolejki | PASS | defekt S3, poprawiono | warunek wyjścia przed pobraniem, przetworzenie ostatniego stanu; pozostałe reguły, zera i stałe, trzy gałęzie, wszystkie pary, autoredukcja rang poprawne |
| 1793–1852, N1–N6 | PASS | PASS | rozszerzenie ograniczonych ideałów o stałe, rozróżnienie N2 od N3, hipotezy I1–I6 na podstawie repair-03 |
| 1853–1866, q w I(G) | PASS | PASS | N2, N4, N5, równania, obie kategorie par i odwracalność mnożników na zbiorze rozwiązań |
| 1868–1926, końcowa redukcja | PASS | PASS | wybór największej właściwej pochodnej, spadek rangi i sprzeczność, zachowanie rang, skończoność, hipotezy cytowanych Propozycji 29–35 |
| 1928–1975, test sprzeczności | PASS | PASS | h=0, lokalizacja, usuwanie mianowników, zwykła baza Gröbnera i niezerowa stała, jawnie cytowany algorytm Buchbergera |
| 1977–2017, rg-algorithm | PASS | PASS | efektywność, zewnętrzne Twierdzenie 28, wariant z pełnymi parami, puste przecięcie |
| 2018–2088, silniejszy N3 | PASS | PASS | ograniczone inkluzje z Lematów 38 i 48, skończony zapis rozwiązania, para niepobrana/nowa/pobrana, q=0 i osobliwe gałęzie, dopełnienie potęg bez globalnego zastępowania ograniczonej przynależności |
| 2090–2123, rg-global-queue-invariant | PASS | PASS | indukcja na przetworzonych stanach, odrzucenie sprzecznych gałęzi, przejście do L, duplikaty; bez zmiany dowodu |
| 2125–2198, zakończenie i wynik | PASS | PASS | ścisły spadek rangi A, następnie liczby par, następnie drzewo równań z malejącymi rangami; lemat Königa i skończone drzewo stanów, brak pierwszości/minimalności |

S3-34 (nowe): dotychczasowe zdania 1716–1719 mogły sugerować sprawdzenie pustki kolejki bezpośrednio po pobraniu stanu, a więc pominięcie przetworzenia ostatniej czwórki. Przeniesiono jawnie test na początek każdej iteracji, przed pobraniem, z natychmiastowym zakończeniem tylko dla pustej kolejki na początku. To nie zmiana zamierzonego algorytmu ani jego dowodów, lecz konieczne doprecyzowanie instrukcji. Odczyt 13/14 grup czysty; grupa reguł kolejki oczekuje odrębnego lokalnego czystego odczytu po zmianie, w tym sprawdzenia zastosowania niezmiennika globalnego. Nie zalicza się całej partii jako czystej. 0 nowych R3, 1 S3, 0 DG.

Kontrola statyczna JS: 40/40 etykiet, wszystkie 22 bloki proof bajtowo identyczne, zbilansowane środowiska, 10/10 lokalnych celów ref sekcji 4, 3091 wierszy. Odwrócenie jedynej podmiany przywraca dokładnie całe źródło wejściowe, zatem pozostałe sekcje niezmienione. 5/5 bezpośrednich blobów zależności zgodnych z raportem draft-01: DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, DA-10 e4c376aaec2144df516310bf939f1e5b5745a743, DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f, DA-12 145a959374721b5f81ff33cd1ec6c51665337f76, DA-14 7f1513a7f591a5a2e99f20a0dc3a1552f410f032. Nie ponawiano partii 01a/01b.

Pierwsza stabilizacja: odczyt 3/4 partii, 4/6 sekcji, 14/22 dowodów, 46 grup (45 czystych, jedna do ponownego odczytu), 2196/3091 wierszy odczytanych; 2/4 partii całkowicie czystych, pełne rundy 0/2. Bez formalnego odbioru DK-01/E3/DG-01, aktywacji i nowych przykładów. Brak checkoutu, wykonawczego CLI pilotażu i skanerów; produkcyjny resolver, pełne archiwa, ogólny właściciel Buchbergera, CI/PDF otwarte. Następnie lokalny czysty odczyt zmienionej grupy reguł kolejki, potem pierwsza stabilizacja partii 4/4 (sekcje 5–6, 8 dowodów).

Przed publikacją uzgodniono bieżący HEAD `db5fc1643c13c7f4c49ec1163c72ff79a031bacf`, bez zmian w zakresie DA ani standardów.
