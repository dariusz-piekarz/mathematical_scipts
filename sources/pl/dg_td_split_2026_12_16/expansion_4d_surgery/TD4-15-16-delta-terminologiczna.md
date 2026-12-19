# TD4-15/16 — jednorazowa delta terminologiczna: rozwłóknienie

17.12.2026 • polecenie użytkownika i istniejący [standard](../../../../docs/pl/standardy_terminologiczne.md#rozwłóknienie); wejście `9b7d5a7f57d9e86e599fa00292c739f19c42322d`. Odczytano AGENTS, obowiązujące standardy i plan. Nie chodzi o nową regułę, lecz naprawę przeoczonej już obowiązującej terminologii *fibration*. Nie zmieniamy odrębnych pojęć włókna, sumy włóknistej i wiązki włóknistej; etykiety, ścieżki i historyczne raporty pozostają niezmienione.

| Zakres | Blob przed | Blob po | Delta |
|---|---|---|---|
| TD4-15 | `aed90f83dfb718f807ef12c991e8924746fd3394` | `e09e6f3267e4b3143cd05e653d547217deb6932d` | w. 93, 912, 959, 1124, 1131 |
| TD4-16 | `db92bd7d0336471335c365e6b3b731da5fe60e69` | `21583003c5ade726c9691d1a839eb0f56e7788ce` | w. 239, 240, 404 |

- TD4-15: określenia dotyczące lokalnego rozwłóknienia, obramowania pochodzącego z rozwłóknienia, rozwłóknień Lefschetza i holomorficznego rozwłóknienia; wszystkie pięć użyć oznacza niezmienione obiekty matematyczne.
- TD4-16: włókna dwóch rozwłóknień i globalne rozwłóknienia w definicji, rozwłóknienie Serre'a w dowodzie stwierdzenia o meridianie; wyłącznie nazwa, dokładny ciąg i hipotezy pozostają bez zmian.
- Jedna lokalna rewalidacja tych fragmentów i dotkniętego kontekstu: zgodność znaczenia PASS; konstrukcje, rachunki, 44 etykiety łącznie, jednostki i dowody zachowane. Nie powtarzano matematyki, E3/DG-01 ani S3/R3. Zależność TD4-16 → TD4-15 jest zgodna semantycznie (oba kwalifikowane cele mają identyczne etykiety, treść matematyczną i hipotezy), jej blob zaktualizowano; wcześniejsze dowody pozostają na swoich historycznych blobach.
- Przegląd terminologii TD4-15/16 po zmianie: brak błędnej formy rzeczownika „włóknienie” i terminu „fibracja” w bieżącym tekście; plan TD4-17 i aktualne opisy poprawione. Zauważone analogiczne użycia w aktywnych źródłach TOP-07, GT31 i GT33 pozostają u ich właścicieli, nie modyfikujemy cudzych zakresów ani etykiet. Należy przekazać je do terminologicznej delty, bez ponawiania matematyki.

## Odbiór techniczny zmienionych wejść

| Rozdział | latexmk | PDF | Lokalny ref / cele kwalifikowane | Ponowna kontrola |
|---|---|---|---|---|
| TD4-15 | PASS, 2 przebiegi | 13 stron | 18/18, 9/9 | str. 2, 11–13 |
| TD4-16 | PASS, 2 przebiegi | 16 stron | 18/18, 16/16 (2 cele robocze) | str. 3, 5 |

Zastosowano te same przypięte preambuły i recepty izolowanego odbioru. Oba końcowe logi bez diagnostyk blokujących, 44/44 etykiety w AUX, 29/29 stron niepustej ekstrakcji, bez dosłownych „??” i znaków zastępczych. Porównano raster dawnych i nowych PDF strona po stronie (skala 0,85): pozostałe 23 strony identyczne pikselowo; sześć zmienionych obejrzano ponownie, bez ucięcia/kolizji. Nowe metryki: [TD4-15](TD4-15-terminology-preview-receipt.json), [TD4-16](TD4-16-terminology-preview-receipt.json); wcześniejsze metryki i raporty pozostają dowodami historycznymi. Brak formalnego E3/DG-01, produkcyjnego CI i resolvera, gdyż TD4 nie jest jeszcze aktywnym tomem.

Następnie TD4-17: rozpoznanie istniejących źródeł i budowa rozdziału, z językiem „rozwłóknienia Lefschetza” od początku.
