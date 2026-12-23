# GMK-EL07 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 1a94c063531d8ace281fbac0833a2d62db7becc5.
## Zakres
Miara pola ilorazu, element pola w dysku, całkowite pole, długości okręgów (z granicą maksymalną i samą prostą jako poziomicą), Girard dla obwodu dodatniego i dokładna interpretacja nadmiaru obwodu antypodalnego przez komplementarną komorę, spójność dopełnienia takiego obwodu, pola wszystkich czterech komór, L'Huilier dla właściwego obszaru, odległość od prostej boku, odpowiednik Stewarta z modułem, długość minimalna odcinka środkowej oraz promienie wszystkich czterech okręgów opisanych i czterech kół komór z macierzy Grama. Dwie ilustracje modelu powierzchniowego i komory komplementarnej.
## Weryfikacja
- Dwa niezależne audyty matematyki oraz hipotez/semantyki/kompletności: PASS po doprecyzowaniu zachowania globalnego pola, łuków komplementarnych, maksymalnego promienia, oznaczeń macierzy i długości.
- 6000 konfiguracji: cztery pola komór, nadmiar i L'Huilier, wysokości, Stewart, promienie — PASS, w tym przypadki boków maksymalnych.
- Reader: 54 dokumenty, 2546 obiektów, 908 etykiet, 839/839 odsyłaczy, 0 duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## SHA256 źródeł
f287bf126fce84d9d12dabc33a9d94c8d45542e5035c7a5245d3f10527543e8a  EL07-pola-i-zaleznosci-metryczne-eliptyczne.tex
5976b51b4d7df999387a8355df65604deb454c49068df64352df284436cea90d  podglad-01-46-INV01-EL07.tex
## PDF
520 stron; GMK-EL07 (drukowany rozdział 27) s. 244–249, ilustracje s. 246–247. 1247 linków wewnętrznych, 0 błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony EL07 sprawdzono; położenie pierwszej figury poprawiono, by nie przerywać twierdzenia Girarda. Odbiór delty i matematyki ilustracji: PASS.
Następnie: GMK-EL08 — Ceva, Menelaos, symediany i konfiguracje prostych.
