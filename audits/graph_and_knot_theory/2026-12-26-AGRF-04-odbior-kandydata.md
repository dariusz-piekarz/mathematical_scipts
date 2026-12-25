# AGRF-04 — odbiór kandydata: drzewa czerwono-czarne

Kandydat nieaktywny, źródło `000bec2831bbf5ca72726d0f4916c73d642f6ae4`.
GW-02 historyczny `ae23508283ebbb2214c7e2bb64bddcf4824cc68d`;
fragment RB `07e439ab2d89fcce6a10f4ef8fe588bfbf1a93ff`.
Zachowano wszystkie trzy historyczne dowody bez zmian,
dwa przykłady, dwa TikZ i wszystkie stare etykiety.
Nowa sekcja, dowód i uwaga o wspólnym strażniku oraz
koszcie animacji. Razem 4 dowody, 13 etykiet. Jawny
odsyłacz do GW-44 (później AGRF-05).

M/DG-01/E3/R3/S3 historyczne: raport GW-02 z 24 XII
`2026-12-24-GW-02-ponowny-pelny-audyt.md`.
M1 delty: zachowanie klucza z przypisaną wartością przy
kopiowaniu następnika; b(w)=b(x)+1, czarne NIL o b=0,
jednoznaczność strony deficytu nawet przy wspólnym strażniku.
Przy rotacji nie zmieniamy pola rodzica strażnika dla innych
pustych pozycji.
M2: przesunięcie deficytu do rzeczywistego rodzica, zakończenie
w korzeniu, czarny NIL, rozróżnienie rzeczywistych wierzchołków
i koncepcyjnych liści, rozróżnienie rachunku czarnej wysokości
od liczby obiektów w implementacji. Koszt animowania stanów
jest odrębny od kosztu teoretycznej naprawy. Sprawdzono fazy
naprawy w rzeczywistym silniku i granice rotacji (2 i 3).
DG-01 dwa przejścia: warunek niekorzenia, istnienie
rodzica i niepustego rodzeństwa, identyfikacja strony,
chwilowy wskaźnik rodzica strażnika, wartość przy
następniku, asymptotyczne założenia kosztu. E3/R3/S3:
przejrzano przykłady, ilustracje i odsyłacze, poprawiono
błędny rodzaj liczebnika w przykładzie usuwania.
Nie ma całek.

Testy na aktualnym dokładnym blobie HTML
`df029a1fafc230702b81bb6d67037edbd1a4cf7d`:
historyczny test 5434 operacje, wszystkie 6 przypadków
insercji (z lustrzanymi) i 8 delecji wystąpiły — PASS.
Nowy niezależny `test_agrf04_rb.js`: 618 par permutacji
wstawiania/usuwania do 4 kluczy, 5000 mieszanych operacji
i całkowite opróżnienie, niezależna weryfikacja zbioru,
rodziców, acykliczności, koloru, czarnej wysokości,
rzeczywistej wysokości i ograniczenia liczby rotacji — PASS.
Historyczne dowody, TikZ, etykiety zachowane — PASS.

Zachowany interaktywny gw_02_red_black.html,
kotwica sec:gw-rb-insertion. Rejestracja przy migracji.
Podgląd 35 stron, SHA256
`00377e0b8bf51756d6e71f5595ae311d395d1f0f1060963e7d87ab5268fe18a0`.
Nowe strony i diagramy sprawdzone wizualnie, skład
bez ostrzeżeń i przepełnień. Produkcyjny CI po podziale.
