# AT-30–31 — formalizacja odbioru po scaleniu (15.12.2026)

Przypięta baza odczytu i rodzic zapisu be4349a70bda811f44ae778169ae8fedf06ebefa. PR #64 scalony, merge eda081524b3c2e5f2345677a2951de081ccf5ef7. Porównanie merge z bazą: 126 zmienionych ścieżek, brak zmian w sprawdzonych rodzinach źródeł AT/DG/ALG/AG, shared, latex, książkach AT/ALG i ich dedykowanych workflow. Wykorzystano historyczny odbiór techniczny, nie twierdzimy, że nowy routing globalny został odebrany w tej partii.

| Rozdział | Aktualny blob | Sekcje | Dowody (zakres kompletności) | Przykłady | Zależności |
|---|---|---:|---:|---:|---:|
| AT-30 | 276b912e0a1b2f2693592d518af9a097fb3b5dc3 | 9/9 | 10/10 | 9/9 | 4/4 |
| AT-31 | a75ae46e624483e0dc596c4b51207bfda0f510ef | 5/5 | 1/1 | 4/4 | 4/4 |

Odczyt 10/10 blobów: AT-30 -> AT-13 baa937f791cd4c54ee310d1b652bb2758e280c6f, AT-14 29dafc67bd825c449fc2b59ee54174ce25254379, AT-15 d2bca73c5cf9b4baad4a88e0bb2e97e7edffb312, AT-16 36c80e8f69493da51726347898e37675402c253b; AT-31 -> DG-01 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf, DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d, DG-15 cbcc2adeaaa46e817c2ece8f83e8146224d1e677, DG-16 91f9761129cc03d5553ecd130059071df873f3a0. Zgodność z mapami kandydackimi CI/PDF. AT-30 raport techniczny 14 XII: 1439/1439 wierszy, 34/34 ref, 15/15 celów; AT-31 raport przekazania 14 XII: 544/544 wierszy, 20/20 zakresów, 11/11 kwalifikowanych odsyłaczy; cztery asercje tekstowe rozliczone w historycznym CI. Nie wykonywano nowego audytu matematycznego ani resolvera.

Historyczny CI AT 49400451999 PASS, 221/221 regresji, 9/9 testów audytora, resolver PASS, trzy kompilacje; PDF 16812924156, 883 strony, montaż wizualny AT-30 fizyczne 737–752 (16/16), AT-31 878–883 (6/6), według raportu 2026-12-14-AT-21-31-central-final-technical-reconciliation.md. Nie wykonywano nowych oględzin. Cztery rejestry: wyłącznie po dwa wpisy AT-30/31; zachowano historyczne E3/DG-01, DK-01, CI/PDF, historyczne bloby i statusy migawkowe oraz S/R/J/O. Formalny stan integracji uzgodniony z faktem scalenia. Globalna spójność, pełny graf niejawny, archiwa, ręczna przeglądarka i aktualny PDF PR #67 odrębnie. Nie nadano globalnego PASS.
