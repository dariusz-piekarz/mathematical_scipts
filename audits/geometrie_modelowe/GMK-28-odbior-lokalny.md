# GMK-28 — odbiór lokalny
Baza: 2f284f40102b6e84d0ee4c29f448f78bdd59682a, draft/geometrie-modelowe.
Zakres: nowy rozdział 28, master 01–28, plan. Źródła 01–27 bez zmian. Zachowana terminologia „niezdegenerowany” i zapis P(△ABC).
SHA256 GMK-28: 6cea2399da7394e6d38f22d1a9e1492bca1e5f9e4166039cd0a7ea1afff34012.

## Audyt naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyczny oraz semantyczny, hipotezy i rysunki) potwierdziły twierdzenia, w tym znaki krzywizny i Gaussa–Bonneta, całkę przykładową, faktoryzację L’Huiliera i zależności promieni. Doprecyzowano powiązanie geodezyjnych z koneksją, hipotezy GB, Greena, zmianę metryki, definicje i oznaczenia oraz zakres styczności.
- Element pola: R3 PASS (wyznacznik macierzy metryk, zmiana zmiennych i zachowanie pola); S3 PASS (miara, obszar mierzalny, typ izometrii, brzeg i zwartość).
- Krzywizna: R3 PASS (ortonormalna baza, komutator, zgodność i brak torsji, tensor krzywizny, znak, geodezyjne i koneksja); S3 PASS (konwencja R, dziedzina modelu, normalizacja).
- Gauss–Bonnet i bezpośrednia całka: R3 PASS (zwarty dysk, kąty zewnętrzne, zerowanie k_g, całkowity obrót stycznej, znak Greena, skalowanie pola i krzywizny); S3 PASS (orientacja, oznaczenia, warunki twierdzeń).
- Przykład półpłaszczyzny: R3 PASS (modelowe geodezyjne, nieujemna różnica kwadratów granic, całkowanie, kąty i zgodność niedomiaru); S3 PASS (współrzędne, wartości i obszar). E3: obie całki dają 0,380251206692933.
- Połowy kątów: R3 PASS (twierdzenie cosinusów, hipotezy ostrej nierówności i dodatnie pierwiastki), S3 PASS (półobwód, dodatnie argumenty, miary).
- L’Huilier i granica Herona: R3 PASS (rozwinięcie sinusa, wzory dodawania, dokładne N=F(p−kq), D=F(p+kq), znak i granica); S3 PASS (parametry, ich zakresy oraz funkcje).
- Promienie: R3 PASS (równość odcinków stycznych, właściwe położenie stóp, połowa kąta i wzory na tanh r i tanh r_a), S3 PASS (punkt zewnętrzny, promienie dodatnie, warunkowość dopisanych).
- Pięć ilustracji: gęstość pola, kąty zewnętrzne, przekrój całkowania, porównanie pól trzech geometrii oraz promień wpisany. Podczas audytu poprawiono przekrój całkowania i oznaczenia.
E3: 12000 trójkątów — wzór L’Huiliera, połowy kątów, promienie wpisane i dopisane (dla istniejących) sprawdzone niezależnie z modelu hiperboloidy. Przykład całkowy także sprawdzony numerycznie. PASS. Testy liczbowe nie zastępują dowodów.

## Odbiór techniczny
Reader: 28 dokumentów, 1331 jednostek, 449 etykiet, 395/395 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 265 stron, GMK-28 od s. 258; 583 prawidłowe linki wewnętrzne, zero widocznych komend LaTeX i niepożądanej terminologii, brak ostrzeżeń odsyłaczy i Overfull; jedno wcześniejsze Underfull w GMK-07. Ogląd wszystkich nowych stron; ostatni przebieg identyczny wizualnie. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-29 — trójkąty idealne, wielokąty i podziały płaszczyzny.
