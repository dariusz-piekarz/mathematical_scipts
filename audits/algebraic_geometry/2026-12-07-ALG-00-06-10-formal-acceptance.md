# ALG-00 oraz ALG-06–10 — odbiór formalny na podstawie istniejących audytów (07.12.2026)

Zakres: E3/DG-01 i brakujące potwierdzenia techniczne. Bez nowych pełnych audytów, powtarzania rachunków i edycji TeX. Migawka c99bff9af8fc83452050b3796a13300c10d80813. Raport 00–24-material-formal-reconciliation oraz wcześniejsze zapisy rejestrów pozostają źródłem pokrycia. 

| ALG | Aktualny blob | Dowody | Przykłady | PDF (strony fizyczne) |
|---|---|---:|---:|---|
| 00 | 5da4153f9802f312fe4c2dc03408e3f5863beace | 33 | 28 | 3–22 (20/20) |
| 06 | 4e0abcf9bc487a7950e2aba5bd21159e9efaa84e | 13 | 12 | 145–156 (12/12) |
| 07 | b9c46cf3fd26b9af5194869b6267a743efe25988 | 14 | 15 | 157–168 (12/12) |
| 08 | ab5b4c396135769f512818d02391c2d7a56710dd | 12 | 11 | 169–179 (11/11) |
| 09 | 22af6db45e40f72c067de7dd5e5d0f335253c3a6 | 14 | 12 | 180–191 (12/12) |
| 10 | 07ee012474e7bd7b0e30ef85736abfd7f6b13e67 | 16 | 11 | 192–203 (12/12) |

## Dowody ewidencyjne
ALG-00: wpis DG-01 wprost dokumentuje 2+1 13/13 sekcji, 33/33 dowodów, lokalny sceptyczny odbiór §1,9,13. E3: wcześniejszy odbiór 28 przykładów i 11 uwag, zachowane wszystkie przykłady, uwagi i 6 rysunków, kontekst §1 rozliczony w 00–24-material-formal-reconciliation. 
ALG-06: iteration-04 i iteration-05 z 22.11 to dwa odrębne czyste audyty, drugi krytyczny, wraz z testami i PDF; 04.12 focused-acceptance porównuje aktualny tekst i terminologię.
ALG-07: iteration-08 i iteration-09 z 22.11, niezależna krytyczna kontrola; 04.12 focused-acceptance potwierdza identyczność wszystkich przykładów i jedną terminologiczną zmianę dowodu.
ALG-08: iteration-04 i iteration-05 z 22.11, niezależne kontrole, przypadki brzegowe i testy; 04.12 focused-acceptance potwierdza bloki; 07.12 05–10-reference-repair rozlicza wyłącznie kwalifikator AA-37 -> AA-21.
ALG-09: iteration-04 i iteration-05 z 22.11, niezależny dodatkowy audyt, PDF i testy; 04.12 ALG-09 i ALG-09–10 focused-acceptance rozliczają dwa poprawione przykłady.
ALG-10: iteration-08 i iteration-09 z 22.11, oddzielne czyste kontrole; 04.12 ALG-09–10 focused-acceptance potwierdza 16/16 identycznych dowodów i 11/11 identycznych przykładów.
Nie deklaruje się nowych czystych odczytów ani retroaktywnie trzech nowych audytów. Historyczny niezależny odbiór i sprawdzony zakres zmian zachowane.

## Technika
ALG-00: CI 47883753097, commit d70ca9b5e052dc153f8001abee8d8a4b3c84afd7, potwierdzony aktualny blob; wszystkie kroki PASS, artefakt 16087963385 (samodzielny PDF 22 strony). ALG-06–10: globalny CI 47873940467 na e79a68fadf36c4beab22e59c0f4fe8a7bf745c2b, wszystkie kroki PASS (regresje i synchronizacja, oba PDF), wszystkie pięć aktualnych blobów zgodnych z drzewem tego commitu; artefakt 16082709455 (tom I, 203 strony).
Pobrano oba rzeczywiste ZIP, wyświetlono plansze wszystkich 79 stron rozdziałów w powyższych zakresach. Brak widocznych kolizji, obcięcia i pustych stron; ekstrakcja 79/79 bez U+FFFD, bez '??' i bez bloków tekstu poza granicami stron. Trzy logi: zero Overfull, Undefined control, undefined references, multiply defined, Missing character i LaTeX Warning. Manifest 47912506806 PASS (historyczny). Kontrola statyczna odsyłaczy 05–10-reference-repair z 07.12 potwierdza cele, nie jest nowym wykonaniem resolvera. 
Decyzja: lokalne E3 i DG-01 do formalnego zapisu na aktualnych blobach wszystkich sześciu rozdziałów na podstawie istniejących odbiorów oraz teraz sprawdzonej techniki. Globalna spójność, terminologia (47914592207 FAIL), graf i resolver pozostają odrębne; nie uruchamiano nowych testów całej gałęzi.
