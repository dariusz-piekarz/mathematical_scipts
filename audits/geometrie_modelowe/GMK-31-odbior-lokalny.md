# GMK-31 — odbiór lokalny
Baza: 65b00667dfb4cbd1e165e30804a7980263adf44f, draft/geometrie-modelowe.
Zakres: nowy rozdział 31, master 01–31 (część V: Geometria afiniczna), uzupełniony plan części V. Dodatkowo korekta terminologii GMK-30: rozróżnienie krzywizny Gaussa, skalarnej i współczynnika skalowania; źródła 01–29 bez zmian.

## Audyty naprawcze, E3/DG-01 i R3/S3
Dwa niezależne odczyty, matematyczny oraz semantyczny (hipotezy, dziedziny, samodzielność i ilustracje). Bez błędnych twierdzeń. Wprowadzono wszystkie doprecyzowania:
- przestrzeń afiniczna jako torsor: jawne typy punktów i wektorów oraz różnica punktów, dodawanie wektora i niezależność kombinacji od początku;
- kombinacje afiniczne, niezależność, otoczka, podprzestrzenie, ich kierunki, wzory na przecięcia i rozpiętość; definicja odcinka, półprostej, wypukłości, otoczki wypukłej; równoległość i przypadek skośnych prostych w większym wymiarze;
- ramy, współrzędne, macierz zmiany ramy; typy macierzy dla różnowymiarowych przestrzeni; obrazy ramy, równoważność dwóch definicji odwzorowania afinicznego, grupa afiniczna jako iloczyn półprosty;
- zachowanie incydencji, wymiaru, równoległości, skierowanych stosunków odcinków, środków, wypukłości i otoczek;
- fundamentalne twierdzenie geometrii afinicznej nad R w wymiarze 2: dowód od bijekcji zachowującej całe proste, poprzez ramy, zachowanie równoległości, addytywność i multiplikatywność, dodatniość automorfizmu R oraz gęstość Q; jawne odróżnienie twierdzenia globalnego od przekształceń na podobszarach i przypadku wymiaru 1;
- granice zachowywania kąta i długości: kontrprzykład ścinania, kryterium podobieństwa w tej samej ortonormalnej ramie A=λQ oraz uogólnienie na dowolną ramę z macierzą Grama, A^T G A=λ²G. Uzasadniono ścisłe zawierania grup.
R3/S3 PASS. E3: 12000 dokładnych całkowitoliczbowych konfiguracji dla kombinacji afinicznych, skierowanych stosunków i równoległych wektorów, składania, odwrotności oraz kryterium metrycznego. PASS. Testy liczbowe nie zastępują dowodów.
DG-01: 5 ilustracji — działanie przez wektory, zmiana ramy, stosunki, krok addytywności w twierdzeniu fundamentalnym, ścinanie. Weryfikacja współrzędnych i próbny render; rozdzielono etykiety dwóch prostych na rysunku fundamentalnego twierdzenia.
Plan V rozszerzono bez zmiany liczby 47 rozdziałów: GMK-33 obejmie pełną klasyfikację stożkowych, GMK-34 także jednokładności, ścinania, rzuty równoległe, punkty stałe i kierunki niezmiennicze.

## Suma kontrolna zmienionych źródeł (SHA256)
7b5de130beea314586f743d2f3abfc8467621cf02ce84c7a9a1ffebc6e10626b  30-porownanie-trzech-geometrii.tex
5022b8ae2cc82c7b475d4463be8decd0055eb4d155fa7ef199813bb9f49ac2e0  31-przestrzen-afiniczna-i-przeksztalcenia.tex
b85832c881e53bb949fd65f832cf69afc0dab686ac1fb0d302be7b1a0a32507d  podglad-01-31.tex
ebcb40a27c25dcc0e793f42ae3601868688a0998cee91025789981f1cfa639e2  plan_geometrii_plaszczyzn_i_kleina.md

## Odbiór techniczny
Reader: 31 dokumentów, 1525 jednostek, 511 etykiet, 523/523 poprawne odsyłacze źródłowe, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 306 stron, część V od s. 297, GMK-31 od s. 298, korekta terminologii GMK-30 na s. 288. Wszystkie 750 linków wewnętrznych poprawne, brak widocznych komend LaTeX i zakazanej terminologii, brak ostrzeżeń o odsyłaczach i Overfull. Obejrzano wszystkie nowe strony, pięć ilustracji w oddzielnym powiększeniu oraz stronę z korektą GMK-30.
Bez aktywacji GMK na ITER6 i bez produkcyjnego CI.
Następny: GMK-32 — współrzędne barycentryczne i środkowe.
