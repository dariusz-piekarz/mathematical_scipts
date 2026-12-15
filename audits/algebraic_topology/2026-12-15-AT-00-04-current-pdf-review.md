# AT-00–04 — oględziny bieżącego PDF, 15.12.2026

Wykorzystano istniejący przebieg [49400451999](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49400451999), artefakt 16812924156, head a74c61b4d50545bc5ffe83df03673ee28b2feb79. PDF ma 883 strony, SHA256 a1f867bd27418e97e4d500346671e311dcc2d2b9acd1922783ca776f0a32c53f. Pobranie istniejącego artefaktu, nie nowa kompilacja.

Bezpośredni odczyt 15 plików z przypiętego commitu CI potwierdził zgodność 15/15 z aktualnymi blobami AT-00–14 odczytanymi w raporcie mapy i z wpisami CI/PDF. Nie powtarzano resolvera.

## Oględziny

Na podstawie zakładek PDF wyodrębniono fizyczne strony 8–63 (drukowane 7–62), wyrenderowano każdą i obejrzano siedem kontaktowych arkuszy po osiem stron. Kontrola układu, wzorów i rysunków w skali przeglądowej, nie nowa recenzja treści ani weryfikacja każdego znaku.

| Rozdział | Strony PDF | Obejrzane |
|---|---|---:|
| AT-00 | 8 | 1/1 |
| AT-01 | 9–14 | 6/6 |
| AT-02 | 15–25 | 11/11 |
| AT-03 | 26–45 | 20/20 |
| AT-04 | 46–63 | 18/18 |

Łącznie 56/56. Nie stwierdzono widocznych istotnych usterek układu, nakładania bloków ani obcięcia rysunków. Strony 14 i 45 mają niewielką ilość tekstu na końcach rozdziałów, nie są puste. Ekstrakcja tekstu nie wykazała ciągów ?? w zakresie 8–63. Bramka brakujących oględzin AT-00–04 rozliczona w zakresie przeglądu układu.

## Dodatkowe ustalenia

- Sprostowanie licznika jawnych celów: suma 37 wierszy tabeli mapy wynosi 62, nie 61. 62/62 odnalezionych; 502 par rozdział–argument bez zmian. Poprawiono raport w commicie 1f1f74fe841ddca7cf0ac89988fe8632a6895f0f.
- Porównanie historycznych reviewed_blob i aktualnych blobów AT-05–08 ujawniło rozległe zmiany, nie wyłącznie kosmetyczne. Nie można automatycznie podmienić reviewed_blob bez wykorzystania raportów późniejszych lokalnych odbiorów.
- W końcowym logu kompilacji odnotowano dwa ostrzeżenia LaTeX: Command \\v invalid in math mode, AT-10, wiersze 816–817. Bezpośredni odczyt potwierdza \\mathrm{\\v{C}ech} w indeksach dwóch odwzorowań. To lokalna usterka składu, do poprawy przez użycie trybu tekstowego dla nazwy Čech, nie zmiana treści matematycznej. Na tym etapie nie modyfikowano źródła ani nie uruchamiano CI.
- Raport TOP_GLOBAL_AUDIT.json: 37 rozdziałów, 40 odwiedzonych źródeł, 447 dowodów, 963 unikalne etykiety, 1866 odsyłaczy, zero błędów; ostrzeżenie terminologiczne Dual w AT-33. Zachowano je jako istniejące ustalenie, nie nowe rozliczenie AT-33.

## Decyzja

Zachować dotychczasowe historyczne statusy i odbiory. Nie aktualizowano czterech rejestrów: nadal trzeba rozliczyć semantyczne zależności, odnaleźć późniejsze odbiory AT-05–12 i obsłużyć lokalne ostrzeżenie AT-10. Nie przyznano globalnego PASS. Bez ponawiania matematyki, E3/DG-01 ani kompilacji na niezmienionych wejściach.
