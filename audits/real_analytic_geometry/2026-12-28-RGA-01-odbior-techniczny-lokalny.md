# RGA-01 — lokalny odbiór techniczny i przekazanie
Źródło c7cfe76d1afc09b175c8244d65e0f553065e7dfa; izolowany master 254032e7519e2c82c132153a2bddaa6397cdd4d6. Baza 4af98331e3c617440c1c32cc3d16dc0f5807bae0 i punktowa rewalidacja DK-01 w tym samym kandydacie. Merytoryka: 27 jednostek R3/S3, 15 dowodów, 6 przykładów; raporty E3/DG01 i DK01 zachowane. Nie aktywowano katalogu.

## Rzeczywiste zależności
AM2-21 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4, AM2-24 f3406e33f66a993c3b158ce8ccefc455e6969c13, AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559, DG-01 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf.
Bez awansowania statusów zależności, szczególnie DG-01 pozostaje pending/E0 — użyty kontrakt o atlasach i różniczce czytany na aktualnym blobie, to nie nowy audyt DG.

## Wykonawczy parser i resolver
Niezmienione application/backend/latex_parser.py (926365d1874a7cba4137f69fcdbcbae39ae07712) i application/backend/label_registry.py (15602aab36bc71cc1ec1e85424e1bc9868b57a6c). Faktycznie wywołano parse_document dla czterech wyżej wskazanych zależności oraz szkicu i resolve dla wszystkich wystąpień referencji (zbiór właścicieli z tych pięciu dokumentów). Identyfikatory zależności: AM2-21, AM2-24, AZ1-09, DG-01. 
- Dokładna ścieżka robocza RGA-01 zwraca id 01-rozmaitosci-i-odwzorowania-analityczne; parser 32 etykiety, 39 referencji, 0 ostrzeżeń; 24 resolved + 15 external_resolved, 0 missing/ambiguous.
- Diagnostyczna nazwa płaska RGA-01--01-rozmaitosci-i-odwzorowania-analityczne.tex bez zmiany treści daje RGA-01, ten sam wynik 39/39. To nie jest pełna produkcyjna baza ani aktywacja.
- Brak mapowania real_analytic_geometry→RGA w REPOSITORY_CATEGORIES i domeny RGA w PREFIX_DOMAINS. Po pojawieniu się odsyłaczy RGA-02→RGA-01 katalogowa aktywacja wymaga tej zmiany wraz z testem, rejestracji, routingiem i produkcyjnym resolverem. Nie modyfikowano współdzielonego parsera w tej partii.

## Kompilacja
Lokalny pdfTeX 1.40.26 początkowo bez formatu; w zapisywalnym katalogu utworzono rzeczywisty format poleceniem pdftex -ini -etex -jobname=pdflatex pdflatex.ini, z TEXMF wskazującym zainstalowaną dystrybucję. Dodano lokalny katalog map fontów z dostarczonych lm.map, AMS i rsfs, bez zmian repozytorium i systemu. Natomiast próba standardowego mastera zakończyła się błędem Babel: Unknown option 'polish'/brak polish.ldf; kompletnego polskiego TeX brak.
Diagnostyczna kopia mastera ze zmianą tylko opcji Babel na polish,provide=* (źródło rozdziału niezmienione). Trzy przebiegi ukończone; sumy AUX/TOC/OUT identyczne we wszystkich trzech po ponownym skompilowaniu. Ostatni log: 0 Warning/Overfull/Underfull/Missing character/błędów. PDF 13 stron, 308563 bajty, SHA256 beff41188b4c4402a2ff099b7ab566569082e495e6ef7672fbccf161f267f861. AUX ma 32/32 etykiety, 0 słów poza stroną, 0 błędnych wewnętrznych celów linków, 0 „??”. Wizualny przegląd 13/13 stron na czterech arkuszach, brak nałożeń/przycięć, spis treści i tytuł poprawne. To tylko pomocniczy PDF diagnostyczny, brak pełnej polskiej konfiguracji językowej. Nie dostarczamy częściowych PDF.

Merytoryczny odczyt RGA-01 oraz dostępne kontrole lokalne zakończone; **standardowa kompilacja, formalny CI/PDF i aktywacja pozostają otwarte**. Centralne bramki rozliczyć wspólnie na przypiętych źródłach po przygotowaniu kolejnych rozdziałów, bez otwierania niezmienionych dowodów. Następnie RGA-02 — pierścienie zbieżnych szeregów, przygotowanie i dzielenie Weierstrassa (wersja rzeczywista), noetherowskość.
