# AT-25 — pierwsza stabilizacja sekcji 7–12 (2026-12-07)

Źródło: chapters/pl/algebraic_topology/25-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex; blob przed 35dc103977e8d625cd183e041060bb6fed273e91, po ee7f58a97019b0bf1544feb57f2d3e4ef1bd8485. Podstawa: 3599142fa8ff71ac9295c387380f6b29f15803cc. Odczytano AGENTS, obowiązujące standardy DG-01, E, terminologii, CI, odpowiednie wpisy planu globalnego, inwentaryzacji i rejestrów. Odrębny lokalny plan AT nieodnaleziony. Porównano drzewo źródeł z raportami poprzednich faz: KAT-24 9cde627131db132316eaf3b358343638bbdfbed8, KAT-25 b6833370d6c9516933fcb97d2fc9dd79b0f3cfd8, DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d, AT-11 739627de81c28127018f6d79883524c405fc19b5, AT-23 a0b8fab593b99ad688428c7a9cbe187a4a88cbbb, AT-24 50091c60c3a259936128d6bc1036b5f267a73b31, AT-26 a69f1759f95c66d7ef9f01dc556517faf19c0649, AT-27 26e7ed09e420ab3e9f901fb22594142f2e10455a i archiwalny monolit 16aec93ec6786de10d559621e77489b2c71d25fa. Zgodne; nie ponawiano zaliczonych audytów.

## Teoria
- 7 PASS: sprawdzono lokalną stałość przejść na kohomologii (lokalna spójność drogowa, homotopie, warunek sklejenia); niezależność podziału i homotopii drogi przez prostokąty. Ehresmann: poziomy lift pola, zwartość przeciwobrazu domknięcia przez właściwość, przedłużanie ODE, gładkość odwrotnego transportu; produkt nad małymi kulami i snopowienie. Konwencja (h^{-1})^* poprawna.
- 8 korekta: sprawdzono wybór kuli i parametru, jednostkę sprzężenia, dokładność kiełka, długi ciąg w stopniach ujemnych i zerowym. Zauważono nieścisłość w objaśnieniu istniejącego rysunku: sqrt(t) jest modułem każdej współrzędnej, norma w C² to sqrt(2t). Poprawiono tekst i podpis bez zmiany rysunku. Konserwatywnie pozostawiono sekcję do ponownego czystego odczytu.
- 9 korekta: A1 — doprecyzowano dobre określenie i gładkość dyfeomorfizmu T*S^n, wzajemną odwrotność i ekwiwariantność retrakcji względem antypody oraz zgodność transportu kohomologicznego z odwrotnością. Zmieniono nieadekwatny tytuł (rachunków jest więcej niż dwa). Ponowny odczyt potrzebny.
- 10 korekta: sprawdzono źródłowo definicję liczby przecięcia w AT-11, kolejność stycznych i znak dla łuku radialnego. Uzupełniono definicję skręcenia Dehna, model z funkcją odcięcia, różnicę podniesionych zmian kąta i przejście do klasy -δ. Globalna identyfikacja pozostaje twierdzeniem zewnętrznym, lokalny rachunek nie zastępuje jej dowodu. Ponowny odczyt potrzebny.
- 11 PASS: przesunięcie [-1] obu funktorów i zakres algebraiczny, koncentracja w stopniu n dla nieprzesuniętej stałej, po przesunięciu n+1 i [-1] stopień 0. Wynik zewnętrzny jasno wskazany; dokładna bibliografia nadal otwarta.
- 12 PASS: poprawiono wyłącznie składnię podsumowania, bez zmiany twierdzeń ani ich hipotez, statusów lub zależności.

## Przykłady
Odczytano pięć pozostałych przykładów na podstawie repair-02, bez ponownego wykonywania sprawdzonych rachunków i testów.
- Węzeł płaski PASS: jawna nierówność i warunek małego parametru, retrakcja na okrąg, transport zachowujący normę, rozróżnienie lokalnego i globalnego wyniku.
- Zmiana parzystości PASS: bezpośrednia aplikacja znaku z twierdzenia A1 w wymiarach 1 i 2; uzupełnienie dowodu nie zmienia przesłanek ani rezultatu.
- z^m korekta: określono warunek |t|<δ^m, wybór argumentu, bazę e_j i rozszerzenie współczynników do C przed podaniem wartości własnych; kojądro zamiast kokernelem. Rachunki wielomianu, bazy całkowitej, relacji i wyznacznika pozostają niezmienione. Ponowny czysty odczyt potrzebny.
- Algorytm korekta: określono dziedzinę m, r, θ i znaczenie radius jako modułu parametru, a nie promienia pierwiastków. Kod i asercje niezmienione; wcześniejszy test zachowano. Ponowny czysty odczyt potrzebny.
- Macierz monodromii PASS: konwencja sparowania jawna, oba obrazy i macierz wynikają z formuły, nilpotentność N i nieidentyczność poprawne; uzupełnienie uzasadnienia znaku nie zmienia wzoru.

## Kontrole
TeX zmieniono w sekcjach 8, 9, 10, 12; 17/17 etykiet zachowanych w kolejności; 9 środowisk przykładów, z czego 7 niezmienionych; 2 lokalnie poprawione. Listing i wszystkie bloki TikZ identyczne. Bilans begin/end PASS. Nie uruchomiono CI ani kompilacji, nie otwierano istniejących HTML. Pełny resolver, bibliografia, porównanie archiwalne, CI, PDF i odbiór HTML otwarte. Brak nowych przykładów i rysunków, brak formalnego E3/DG-01.

Stan: naprawczy teorii 12/12, pierwsza stabilizacja 9/12 (1–7,11–12), druga i sceptyczna 0/12. Naprawczy przykładów 9/9, czysty 7/9, sceptyczny 0/9. Następnie ponowny czysty odczyt 8–10 (w tym 2 przykłady) oraz druga stabilizacja 1–3.
