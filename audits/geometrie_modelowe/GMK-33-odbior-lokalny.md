# GMK-33 — odbiór lokalny
Baza: 28dbdfa86fcb07a2dbd37c0918f5499a19b22a87, draft/geometrie-modelowe.
Zakres: nowy rozdział 33, master 01–33, aktualizacja planu. Źródła GMK-01–32 bez zmian.

## Audyty naprawcze, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyczny oraz semantyczny, hipotezy i ilustracje). Brak błędnych twierdzeń. Uzupełniono definicje i doprecyzowano:
- miarę Lebesgue’a w ramie, orientację i pole zorientowane, pełny dowód skalowania pola przez moduł wyznacznika (Tonelli dla ścinania i zmian diagonalnych, redukcja Gaussa, zbiory borelowskie, zupełność miary); przypadek osobliwy bez 0 razy nieskończoność;
- podgrupy zachowujące pole i orientację, niezmienniczość ilorazów pól, wzory barycentryczne przez zorientowane pola, podział przez środkowe i pole trójkąta środkowego;
- transformację Q i H, pełną klasyfikację dziewięciu postaci normalnych równań stopnia dokładnie dwa nad R z dowodem redukcji i rozróżnienia klas, osobne rozróżnienie klas rzeczywistych zbiorów zer (dwie postacie puste dają ten sam zbiór), kryteria rzędu i wyznacznika, znak poziomu po redukcji, przypadki stopnia poniżej dwóch;
- przykład diagonalizacji wyrazu mieszanego, elipsa jako afiniczny obraz koła i pole obszaru eliptycznego, metryczne ogniska, kierownice i mimośród; uściślono dodatnie mianowniki;
- styczna przez niezerową pochodną i twierdzenie o funkcji uwikłanej, asymptoty hiperboli i ich niezmienniczość, normy operatorowe i ucieczka do nieskończoności.
R3/S3 PASS. E3: 12000 dokładnych całkowitoliczbowych przypadków afinicznej klasyfikacji (9 postaci), kontrola wyznaczników, algebra transformacji wielomianu oraz tożsamości metrycznych ognisk i kierownicy. PASS. Testy liczbowe nie zastępują dowodów.
DG-01: 8 ilustracji — determinant pola i orientacja, ilorazy pól, trzy niezdegenerowane rzeczywiste typy stożkowych, przypadki zdegenerowane, redukcja obróconej elipsy, obraz koła, ogniska i kierownica, asymptoty. Sprawdzono rzeczywiste współrzędne i zaktualizowano prowadnice podpisów pól.

## Suma kontrolna zmienionych źródeł (SHA256)
c097734edd87a351c525fe725131e2cab06d2c60d553fc728253f59e4fe1201f  33-wyznacznik-pola-i-stozkowe.tex
d30e7071706b14e440f42fe9f539b5f11e7b52381dfb2c4dea567d415400887f  podglad-01-33.tex
28fef8965d28f2e2de0379f0fcf3e0f2918ec8afab38b180a4369f232cf1251d  plan_geometrii_plaszczyzn_i_kleina.md

## Odbiór techniczny
Reader: 33 dokumenty, 1636 jednostek, 554 etykiety, 556/556 poprawnych odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 327 stron, GMK-33 od s. 316. Wszystkie 798 linków wewnętrznych poprawne, brak widocznych komend LaTeX i zakazanej terminologii, brak ostrzeżeń o odsyłaczach i Overfull. Ogląd wszystkich nowych stron i ośmiu ilustracji (w tym testowe powiększenie podpisów pól). Bez aktywacji na ITER6 i bez produkcyjnego CI.
Następny: GMK-34 — geometria figur afinicznych.
