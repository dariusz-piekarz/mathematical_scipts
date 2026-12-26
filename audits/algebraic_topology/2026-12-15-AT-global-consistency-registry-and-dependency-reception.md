# AT-00–36 — globalna spójność: rejestry i zapisana mapa zależności (15.12.2026)

Przypięte wejście b5ae42947b4f220122242f1b3d3b840a4b45543c. Porównania od c8fc0338e983abaedd02c1d6d8f97403383feea2 do c453988787cbb7ce170950973d28e4e06d63bcc6 oraz dalej do wejścia nie wykazały zmian źródeł AT ani wspólnych wejść AT; ostatni commit dotyczył wyłącznie raportu RTPC. Istniejący odbiór 37/37 źródeł zachowany, bez powtarzania.

## Cztery rejestry i katalog

- Pięć list po 37 pozycji, identyczny zbiór i kolejność (dodatek AT-31 na końcu). Rejestry: 37/37 historyczne verified, 37/37 E3 i 37/37 CI/PDF ze zgodnym source_blob inwentarza.
- W każdym z M, E i inventory: 16 dawnych pending z 09.12 (AT-03, AT-08, AT-09, AT-11, AT-12, AT-14, AT-15, AT-18, AT-20, AT-26, AT-28, AT-29, AT-30, AT-33, AT-34, AT-35). Dla AT-03–30 z tej listy nowsze dk01_revalidation wskazują aktualny blob, lokalną deltę PASS oraz odbiór techniczny/formalny; AT-33–35 mają post_integration_reconciliation z rozliczeniem zależności i PDF. Przeniesiono całe dawne pending do historical_pending_consolidation_revalidation wraz z odsyłaczem do późniejszego świadectwa. Nie zmieniono historycznego pending na PASS dla starszego wejścia.
- AT-33: starszy blob 0f183baf8a812dddc2afeda9b511aaeb2e9d63e7, aktualny 9bd15bcfb938e0bcf82970ec9e173ac5a2b79a6d. Porównanie całych tekstów: trzy grupy zmian z etapów 52, 53 i 56 (skończoność wymiaru i kierunek mapy Künnetha, odrębny Künneth widmowy/płaskość, kanoniczne strzałki koproduktu). Odbiory lokalne zapisane w tych raportach; żadnej nowej matematyki.
- AT-35: ddb03634fe49487b50338fd5c293283cde053e4f → c94d9d81688920c0568b2a5acc488a4bf531c6a1, jedyny zmieniony wiersz 2305: terminologia gradacji.
- AT-36: 279e88ff530efc33884926ec0025aa46fb104378 → c15affe2e61def678bb5c844dd82b145e843ea3b, jedyny zmieniony wiersz 1113: karta → mapa.
- AT-34: własny blob niezmieniony. Dla AT-33–36 istniejący raport 2026-12-15-AT-33-36-formal-acceptance.md rozlicza 26/26 zmienionych relacji i istniejące CI/PDF. Zapisano current_source_formal_reconciliation w M/E/inventory oraz aktualne reviewed_blob i mapy w M/E, zachowując poprzednie pola jako previous_source_acceptance. Jest to formalizacja istniejącego odbioru, nie ponowne E3, DG-01 ani DK-01.
- Nie nadano globalnego S ani nie zmieniono R/J/O. Inwentarz ma oddzielne historyczne blob i aktualne source_blob (37/37 różne); nie nadpisywano migawki. Odczyt audit_registry_view.py pokazuje, że pole inventory_matches_source porównuje historyczne blob; nie jest to dowód nieaktualności source_blob. Nie zmieniano globalnego narzędzia.

## Zapisane zależności

Zsumowano mapy post_integration_reconciliation.dependency_blobs, w pozostałych przypadkach dk01_revalidation.dependency_blobs lub formalne dependency_blobs. 287 relacji: 185 wewnętrznych (wszystkie zgodne z aktualnym source_blob AT) oraz 102 zewnętrzne. 58 różnych zewnętrznych źródeł odczytano na przypiętym refie przez SHA pliku: 58/58 zgodne. 17 rozbieżności z historycznym inwentarzem zewnętrznym okazało się zgodnych w Git; 3 moduły wspólne poza inwentarzem rozdziałów także 3/3 zgodne. Nie zmieniano rejestrów innych właścicieli. Wynik zgodności zapisanej mapy 287/287. Nie jest to dowód kompletności grafu niejawnego.

## PR #67

Otwarty, mergeable=false. Kandydat 2176e5a20bd315eaf99fe58a095b4bd49165edbd; stan rozbieżny z ITER6, jeden commit po stronie PR. Odczyt istniejących przebiegów pull_request: 49502297546 (notacja i terminologia), 49502297444 (gradacja), 49502297502 (zwartość ciągowa), wszystkie success. Brak przebiegu AT CI/PDF na tym head w odczytanych runach pull_request i push. Nie nadawano PASS PDF PR #67 ani nie scalano. Historyczny przebieg 49400451999: resolve oraz global / validate-complete-book success, ale dotyczy poprzedniego kandydata. Nie uruchomiono nowych przebiegów.

**AT-00–36 — Następnie:** sprawdzenie kompletności grafu niejawnego i archiwów, odbiór ręcznej przeglądarki oraz rozliczenie PR #67 i aktualnego PDF. Globalne S otwarte; bez powtarzania matematyki.
