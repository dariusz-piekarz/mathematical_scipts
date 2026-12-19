# AT-14 — DK-01, odbiór techniczny

12.12.2026. Lokalny odbiór [DK-01](2026-12-12-AT-14-DK01-local-close.md), naprawa terminologiczna i historia zlecenia [preflight](2026-12-12-AT-14-DK01-technical-preflight.md). Aktualny blob AT-14 29dafc67bd825c449fc2b59ee54174ce25254379, commit źródłowy 685cd23fd1fa27b500508dedd05be87c851bd241, 3516 wierszy (split newline). Cztery wyłącznie redakcyjne doprecyzowania po lokalnym domknięciu; zachowano dowody i etykiety, bez ponawiania E3/DG-01.

## Dowody wykonawcze

| Kontrola | Wynik | Dowód |
|---|---|---|
| Produkcyjny resolver | PASS | [48955773737](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48955773737), job 150573286070, zero errors i external_unqualified_review, 37 rozdziałów, 1772 wychodzące, 64 przychodzące |
| Walidator żądania | PASS | [48955821806](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48955821806), job 150573441298, commit 967d3b9b0d596ccf8d34884ca1cc43bfb120d11f |
| Audyt strukturalny pełnej książki | PASS | 37 rozdziałów, 40 źródeł, 71040 wierszy, 447 proof, 58 figures, 963 etykiety, 1559 odsyłaczy, 0 errors, 1 warning |
| Testy audytora zależności | PASS | 7/7 |
| Regresja AT | PASS | 219/219 |
| Trzy kompilacje pełnej książki | PASS | bramki niezdefiniowanych odsyłaczy, overfull hbox, niestabilnych etykiet przeszły |
| Publikacja artefaktu | PASS | 16609082135, algebraic-topology-global-book-pdf-and-audit, ZIP 6411546 B |

Ostrzeżenie strukturalne jest historyczne, AT-33:383 „Terminology Dual” (tytuł bibliograficzny; nie AT-14). Odrębna [globalna bramka terminologiczna 48955821788](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48955821788) FAIL, 132 nierozstrzygnięte / 297 kandydatów; log nie zawiera zgłoszeń AT-14. Nie przyznano jej PASS ani nie osłabiono. Nie jest to pełny odbiór aplikacji i wszystkich tomów.

## PDF i aktualność

Artefakt pobrano i rozpakowano; PDF 737 stron A4, 5447549 B. Zakres AT-14: strony fizyczne 354–385, drukowane 353–384; następny rozdział zaczyna się na stronie fizycznej 386. Wyrenderowano i obejrzano wszystkie 32 strony AT-14 w czterech arkuszach po osiem stron. Nie stwierdzono widocznego przycięcia, kolizji wzorów, rysunków ani problemów z układem. Jest to kontrola układu rozdziału, nie ponowny odczyt dowodów ani oględziny 737 stron. PDF ma 351 zakładek, 1971 odsyłaczy PDF, 0 celów wewnętrznych GOTO poza zakresem stron (nie jest to semantyczna walidacja każdego odsyłacza). Porównanie 967d3b9..9ab33644776d6029d1cc9b2d9cec43ffb111a72f: wyłącznie siedem plików raportów/planów oraz nieaktywnych szkiców AP, bez zmian źródeł AT, książki, preambuł i testów. Aktualny blob AT-14 zgodny z wejściem CI.

Wniosek: lokalny odbiór techniczny AT-14 zamknięty w zakresie powyższych dowodów. Formalne rejestry/archiwa i globalna kampania pozostają do uzgodnienia; nie nadano nowego globalnego statusu. Lokalny DK-01 15/37. Zwolnienie przydziału AT-14; następny właściciel AT przy AT-15, Operacje kohomologiczne: naturalność, iloczyny i relacje. Rozpocząć od inwentaryzacji jednostek i istniejących odbiorów, następnie lokalny audyt R3/S3 pierwszej sekcji, bez ponawiania zgodnych E3/DG-01.
