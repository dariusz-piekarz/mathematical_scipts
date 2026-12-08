# Plan rozszerzenia algebry różniczkowej

Uzgodniono 2026-12-08. Stan początkowy: DA-01–07 lokalnie odebrane, DA-08–09 do odbioru. Docelowy zakres 19 rozdziałów (9 istniejących, 10 planowanych); numery robocze, ostateczna kolejność zależy od rzeczywistych zależności dowodowych.

| Rozdział roboczy | Zakres | Priorytet | Stan |
|---|---|---|---|
| DA-08 | Kwadratowy przypadek algorytmu Kovacica | istniejący | audyt naprawczy |
| DA-09 | Trzeci przypadek algorytmu Kovacica i skończone grupy Galois | istniejący | lokalny odbiór E3/DG-01, CI/PDF PASS; globalne bramki otwarte |
| DA-10 | Zbiory charakterystyczne, pseudodzielenie i redukcja różniczkowa | wysoki | zintegrowany; teoria 2+1 (10/10), przykłady 1+1 (7/7) PASS; lokalny odbiór E3/DG-01; niezależne CI/PDF PASS; globalne bramki otwarte |
| DA-11 | Twierdzenie Ritta–Raudenbuscha i rozkład ideałów różniczkowych | wysoki | teoria 2+1 (8/8), przykłady 1+1 (5/5) PASS; lokalny odbiór E3/DG-01 i niezależne CI/PDF PASS; globalne bramki otwarte |
| DA-12 | Różniczkowa geometria algebraiczna i topologia Kolchina | wysoki | teoria 2+1 (8/8), przykłady 1+1 (5/5) PASS; lokalny odbiór E3/DG-01 i niezależne CI/PDF PASS; globalne bramki otwarte |
| DA-13 | Stopień przestępności różniczkowej i wielomian wymiaru Kolchina | wysoki | zintegrowany bez renumeracji; teoria 2+1 (8/8), przykłady 1+1 (5/5) PASS; formalny odbiór i CI/PDF otwarte |
| DA-14 | Równania różniczkowe cząstkowe w ujęciu algebraicznym | średni | aktywny przydział: czat właściciela DA; szkic poza skryptem; audyt naprawczy teorii 7/7 zakończony; pierwsza stabilizacja 7/7 PASS (4 zachowane czyste odczyty + 3 rewalidacje); druga stabilizacja 7/7 PASS; sceptyczny odbiór 7/7 PASS (teoria 2+1 domknięta); pierwszy odbiór przykładów 3/3 PASS; sceptyczny odbiór przykładów 3/3 PASS (1+1 domknięte); preflight integracyjny: 4/4 zależności zgodne, kandydat właściciela Dicksona DA-14 (kontrola celowana rozszerzona o historyczne źródła i szkice, brak wcześniejszego właściciela; pełny grep 971 różnych blobów TeX wymaga checkoutu, otwarty); blokada odbioru DA-13: run 48085685676 completed/success, artefakt 16183458273 dostępny; manifest i kompilacja PASS na markerze CI; aktualność wejść i oględziny PDF do osobnego odbioru; DA-14 pozostaje poza skryptem; na polecenie użytkownika odroczono integrację/odbiór do zakończenia CI, zachowując wyniki |
| DA-15 | Moduły różniczkowe i kategorie tannakowskie | wysoki | aktywny przydział: czat właściciela DA; szkic poza skryptem; 8 dowodów, 3 przykłady, 1 twierdzenie jawnie zewnętrzne; audyt naprawczy 8/8 dowodów zakończony, cytowania zweryfikowane bezpośrednio lub przez wskazane źródła wtórne; pierwsza stabilizacja 8/8 PASS (5 zachowanych czystych odczytów + 3 rewalidacje; zgodność ostatniego dowodu potwierdzona); druga stabilizacja 8/8 PASS; sceptyczny odbiór, przykłady 1+1 i odbiór techniczny otwarte; kontrola importu KAT i własności przed integracją |
| DA-16 | Parametryczna teoria Picarda–Vessiota | średni | plan |
| DA-17 | Silnie normalne rozszerzenia Kolchina | średni | plan |
| DA-18 | Różniczkowo domknięte ciała i teoria DCF₀ | średni | plan |
| DA-19 | Eliminacja różniczkowa, algorytm Rosenfelda–Gröbnera | wysoki | plan |

Najpierw zakończyć DA-08–09. Przed tworzeniem nowych rozdziałów ustalić własność wyników i zależności (wielomian wymiaru w przypadku wielu komutujących derywacji wymaga ich wcześniejszego wprowadzenia; twierdzenia o zerach wymagają odpowiednich hipotez różniczkowego domknięcia). Numery robocze nie przesądzają o kolejności w książce. Każdy nowy materiał w standardzie E3/DG-01 od początku, stabilizacja 2+1 teorii i 1+1 przykładów, integracja i odbiór techniczny. Nie powtarzać odbiorów niezmienionego materiału; tylko kontrola integracji i rzeczywistych nowych zależności. Na końcu globalny audyt spójności, odsyłaczy jawnych/niejawnych, cykliczności, CI, PDF i aplikacji.
