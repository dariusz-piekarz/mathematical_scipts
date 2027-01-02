# DA — globalny audyt spójności, partia 30 (11.12.2026)

DA-owner. Rewizja wykonawcza 9d1039c66c7a40686e56a9893ad5aa23260ce8c6; podstawa zapisu ca60a4945fcc8bc8a548896e319a4636df1a0094. Porównanie zmian po rewizji wykonawczej nie wykazało zmian wejść kompilacyjnych DA. Zachowano wszystkie historyczne dowody i dependency_blobs.

## Odbiór techniczny
Run 48771688454, job 149937154263 SUCCESS, wszystkie kroki PASS, w tym dokładna rewizja, manifest --check, kompilacja i domknięcie AUX/TOC oraz log gate. Artefakt 16517371897, validated-revision.txt zgodny z rewizją. PDF 196 stron, SHA256 b4452f05c0bc642fd689726056679549d6badc1e97fb9db525d049c6232f45e1. Wzorzec odebrany 16496206294, SHA256 2674562839dfb737a9833d04dbff086941173411216c75de553f30beecb5b3e6. PyMuPDF 72 dpi: 195/196 renderów identycznych, jedyna różnica fizyczna strona 17 (drukowana 11). Obejrzana w 108 dpi: przykład 2.5, poprawny układ, brak obcięcia i kolizji. Standardy run 48771688378, artefakt 16515682977: 165 PASS/128 REVIEW globalnie; 7/7 PASS DA, 0 REVIEW/ERROR DA. Globalna bramka FAIL poza DA. DA-02 aktualny 09464c8b705e81122d1f1557e03821d7f0276077; semantyczne przejście partii 29 i pełny odbiór techniczny pozwalają uzgodnić reviewed_blob i CI/PDF w czterech rejestrach. Pozostałe 18 rozdziałów bez zmian statusów.

## Uzgodnienie historycznych zależności
61 różnych wystąpień rozbieżności top-level (51 M i 10 E), 24 różne trójki właściciel/stary blob/aktualny blob. Powiązanie z istniejącymi raportami zamiast powtórzenia audytów. Skróty SHA jednoznaczne w badanych grupach; wskazane raporty zawierają pełne SHA. M/E oznacza rekord rozdziału korzystającego z wyniku.

| Właściciel | Stary → aktualny | Rekordy | Dowód przejścia / interfejsu |
|---|---|---|---|
| TG-04 | 69ce309 → b9081a9 | M01 | 05 |
| AA-21 | 6ca214b → c9149f1 | M01 | 05 |
| DA-01 | 88b3234 → a2d6edf | M02/03/04/05/08/13 | 05,07 |
| AA-09 | ee2571b → 8942c64 | M02 | 05 |
| AA-11 | 2f2acd4 → b8c4877 | M02 | 05 |
| AA-12 | 3b434de → 4f9f42b | M02/10 | 05,07 |
| DA-03 | 88f0a55 → bd2c985 | M04/05/06 | 05 |
| DA-02 | 70b4f90 → 7b5a9be → 09464c8 | M05/10/11/12/13 | 05,07,21,29 |
| DA-04 | bf0dd0d → 3ab1d38 | M05/06 | 05 |
| DA-05 | 2260abe → e640b1c | M06/07/08/09 | 05 |
| DA-06 | dc0bf0a → ca16898 → 57b1c4e | M07/08/09 | 05,06 |
| DA-07 | 6f566dc → 11db159 → b560e25 | M08/09 | 05,06 |
| DA-08 | 177f830 → f392da7 → 6a1162c | M09 | 05,06 |
| DA-10 | 229900d → cc59f31 → e4c376a | M11/13 | 07,08 |
| DA-11 | 600e0f7 → cb3f47d | M12 | 07 |
| DA-12 | e406b57 → 145a959 | M13 | 07 |
| DA-01 | dfeac4c → a2d6edf | M14,E14 | 07 |
| DA-02 | d6e54d2 → 7b5a9be → 09464c8 | M14,E14 | 07,21,29 |
| DA-10 | 8dd3d9a → cc59f31 → e4c376a | M14,E14 | 07,08 |
| DA-13 | 2b960ff → 9328e1e | M14,E14 | 07 |
| DA-01 | c0d502a → a2d6edf | M15/16/17,E15/16 | 04,05,09 |
| DA-05 | 727df7e → e640b1c | M15/16/17,E15/16 | 04,05,09 |
| DA-02 | 7b5a9be → 09464c8 | M16/17/18/19,E16 | 21,29 |
| DA-14 | 582c230 → 7f1513a | M16,E16 | 08,09 |

Wszystkie 61 przypisane do raportów rewalidacyjnych; nie oznacza to nowego niezależnego audytu wszystkich 61 zastosowań. Raporty 05,07,09 opisują celowane porównania sformułowań i bieżących zastosowań; 06,08 dokumentują późniejsze zmiany wstępów, 21,29 pojedynczą korektę DA-02. Dla DA-18/19 dodatkowo raport 15; dla DA-17 raport 10. Nie zmieniono historycznych dependency_blobs, nie przepisano starych dowodów na nowe SHA. Brak nowej potwierdzonej sprzeczności na udokumentowanych interfejsach.

Cztery rejestry: wyłącznie rekord DA-02, odtworzenie rekordu w kopii daje strukturalnie identyczny dokument wejściowy. Odbiory M/E 19/19 na aktualnych źródłach w sensie udokumentowanego przeniesienia poprzedniego odbioru po korekcie i nowym CI/PDF; nie jest to powtórzenie E3/DG-01. Zewnętrzny walidator Python rejestrów i aktualny produkcyjny resolver na rewizji po partii 27 oraz pełny odbiór aplikacyjny nadal odrębne. Bez zmian TeX. Następnie kontrola techniczna rejestrów, aktualności produkcyjnego resolvera i pełnej aplikacji; AP po DA.
