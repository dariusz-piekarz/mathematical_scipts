# GMK-34 — odbiór lokalny i domknięcie części afinicznej
Baza: 9b8d7a8214e231803f13c598ff4886e49de1a245, draft/geometrie-modelowe.
Zakres: nowy rozdział 34, rozszerzenie GMK-33 o kwadryki w Rⁿ i R³, uzupełnienia GMK-31, master 01–34, plan. Inne źródła bez zmian.

## Audyty naprawcze, E3/DG-01 i R3/S3
Dwa niezależne odczyty GMK-34; dwa niezależne odczyty uzupełnienia kwadryk; dwa przeglądy całej części afinicznej (pokrycie treści i spójność). Wszystkie główne tezy poprawne. Każda istotna uwaga lokalna uwzględniona.
- GMK-31: naturalna topologia niezależna od ramy; obraz, przeciwobraz, włókna i rząd ogólnego odwzorowania afinicznego, także nieodwracalnego; ostrożne rozróżnienie przeciwobrazu od odwrotności.
- GMK-33: pełny dowód klasyfikacji równań kwadratowych w Rⁿ według inercji, rzędu i zachowania części liniowej na jądrze, poziomu centralnego; rząd macierzy rozszerzonej; tabela 17 rozłącznych klas równań stopnia dwa w R³, które dają 15 klas rzeczywistych zbiorów (trzy równania puste mają ten sam zbiór); dowód braku innych utożsamień; wyjaśnienie osobliwości algebraicznych, hiperpłaszczyzn stycznych, przekrojów dowolną płaszczyzną, w szczególności wszystkich przypadków przekroju stożka; proste tworzące hiperboloidy jednopowłokowej, paraboloidy hiperbolicznej i stożka; ostre rozróżnienie zdegenerowanego równania od pustego zbioru zer. Cztery nowe ilustracje powierzchni i przekrojów.
- GMK-34: konfiguracje z ramą i klasyfikacja przez współrzędne; sympleksy, ściany, barycentrum i stosunek k:1; równoległościany, przekątne i środek symetrii; wszystkie 7 regionów parametrów oznaczonych czworokątów, wypukłość, wklęsłość i samoprzecięcia, równoległość oraz ilorazy podziału przekątnych, Varignon także w przestrzeni; dowód transformacji objętości przez det w Rⁿ i wzory na objętości sympleksu i równoległościanu; fundamentalne twierdzenie afiniczne w Rⁿ z twierdzenia płaskiego; punkty stałe, kierunki i podprzestrzenie niezmiennicze, jednokładności, ścinania, rzuty w Rⁿ, sprzężenia oraz komplet normalnych postaci płaskich; rzut centralny jako kontrprzykład afiniczności i przejście do geometrii rzutowej.
R3/S3 PASS. E3: 12000 transformacji kwadryk wszystkich 17 klas (odczyt inercji, typu, znaku poziomu) i 11830 nieosobliwych konfiguracji czworokątów (wyczerpanie i rozłączność siedmiu regionów). PASS. Testy liczbowe nie zastępują dowodów. DG-01: 11 nowych ilustracji w GMK-34 i 4 nowe ilustracje zbiorcze kwadryk/stożka w GMK-33; współrzędne i czytelność sprawdzone. Pomocniczy plik dodatku kwadryk nie jest plikiem produkcyjnym ani jednostką Reader.
Audyt pokrycia i spójności GMK-31–34: plan pokryty; uogólnienia z płaszczyzny na Rⁿ pozostają świadomie w kolejnych rozdziałach, bez dublowania. Dodano dwie krótkie luki wskazane w audycie. Przegląd odsyłaczy i brak cykli do późniejszych rozdziałów w części afinicznej. Zachowano 47 rozdziałów docelowych.

## Suma kontrolna zmienionych źródeł (SHA256)
e06c7b1314d82f6647442b3344c52415aa98353e6daaf27d103799bb4088cd07  31-przestrzen-afiniczna-i-przeksztalcenia.tex
e6f5454ac7fb58dd36537a49f34dfab841303a0bf7c1d1733f963733e786b315  33-wyznacznik-pola-i-stozkowe.tex
f83918ee04afc9ade9296c6c85573c3c9eb0c0f999f2e8e56f688ae5b0f7f12a  34-figury-i-przeksztalcenia-afiniczne.tex
25d9d413ea6b60843a1f100cd15f6442985e7b2469563453fcb8a9e20c48b7a1  podglad-01-34.tex
ed4176bb2a4f868302495221f9683f57e28c68370e186769bbcea37d3db59ef1  plan_geometrii_plaszczyzn_i_kleina.md

## Odbiór techniczny
Reader: 34 dokumenty, 1750 jednostek, 594 etykiety, 577/577 poprawnych odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów. Pomocniczy plik 33-kwadryki-dodatek.tex wyłączony z indeksu i nie trafia do repozytorium (jego treść włączona w GMK-33).
PDF: 349 stron, dodatek kwadryk od s. 327 (nagłówek sekcji w spisie), GMK-34 od s. 336. Wszystkie 830 linków wewnętrznych poprawne, brak widocznych komend LaTeX i zakazanej terminologii, brak ostrzeżeń odsyłaczy i Overfull. Ogląd nowych stron GMK-33 i GMK-34 oraz ilustracji w oddzielnym powiększeniu; sprawdzono zmianę perspektywy przekroju parabolicznego. Bez aktywacji na ITER6 i bez produkcyjnego CI.
Następny: GMK-35 — płaszczyzna rzutowa i prosta w nieskończoności.
