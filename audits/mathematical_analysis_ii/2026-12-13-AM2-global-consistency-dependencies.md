# AM2-S — etap 2: uzgodnienie zależności (13.12.2026)

Właściciel AM2-S-2026-12-13; przypięta migawka c4fb6959d2b2b27e32c604882845435591f08a6e. Kontynuacja 2026-12-13-AM2-global-consistency-preflight.md. Zmiany od poprzedniej migawki wyłącznie w raporcie, rejestrze i planie. AGENTS.md i standardy na tych samych blobach. Bez ponawiania E3, DG-01 ani dowodów.

## Rzeczywiste drzewa Git i historyczne mapy

Odczyt pełnego drzewa Git (8368 wpisów, bez obcięcia) oraz drzewa kandydata CI ef68d062dff2e0abb498386a7e70afb8fabadc03. Spośród 81 odrębnych historycznych ścieżek z E (clean_audit_evidence.dependency_blobs i dependency_reconciliation) wszystkie 81 istnieją po mapowaniu 8 renumerowanych plików AM1. 23 mają co najmniej jeden zgodny historyczny blob, 58 mają zmiany (34 wewnętrzne, 24 zewnętrzne). Wszystkie 81 rzeczywistych blobów są identyczne z kandydatem CI. To zastępuje wcześniejszą diagnostykę opartą na inwentaryzacji (27/46/8), a nie dowodzi kompletności wszystkich niejawnych zależności.

34/34 zmienionych wewnętrznych zależności: bieżący blob odpowiada completed_consolidation_revalidation.current_blob M oraz verified/E3 na tym samym blobie w M/E i inwentaryzacji AM2; wykorzystać udokumentowane lokalne rewalidacje. Nie otwierać ponownie odebranych jednostek.

Siedem zewnętrznych rozbieżności migawki inwentaryzacji z rzeczywistym drzewem. Poniżej rzeczywiste bloby, użyte do porównań; nie aktualizowano cudzych wpisów inwentaryzacji, zgłosić koordynatorowi:

| Zależność | Aktualny blob Git |
|---|---|
| AL-08 | 54e1301ee07faa6487020d5dc782dd4ab7f96266 |
| AL-10 | 4914539f93225e5a5af56eb6e6d122787408a420 |
| AL-11 | 569958d13750da3a2c9b71d2fb2a898e44127988 |
| RTPC-03 | 8e17a40b15e2d5a461a8f089388c51553dfbc8e2 |
| FA-11 | cb593cb1da27f83de06925d4bd3b02a64386f88d |
| DG-16 | 91f9761129cc03d5553ecd130059071df873f3a0 |
| AT-09 | 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a |

## Uzupełnienie porównania zmienionych zewnętrznych interfejsów

- AM1-30 (18657333469cfc952e6b459c653db0bad836dc40): Newton–Leibniz, całkowalność funkcji ciągłych i nagłówek zgodne co do zakresu; ma1:thm:riemann-uniform-limit nie występował na pobranym historycznym blobie 877804b6e4be8273051f1c791bd65f13d244e212. Mapa am1_series_calculus_approximation_integration.json dokumentuje przeniesienie z AM1-33 (historycznie AM1-32) do AM1-30. Odczyt bieżącego pełnego dowodu daje dokładnie oszacowanie zapisane w AM2-10, w. 70–86; AM2 przytacza twierdzenie i odsyła do dowodu AM1, nie dubluje go.
- AM1-31 (d43a96677898fc3de354acc5e6b2356ae1b4f972): części i podstawienie; jawne funkcje przedłużone p,q i typy, zachowane warunki. AM1-32 (21a26f2ab5f4bea21ed0d36fe13f83334b276af7): odsyłacz do rozdziału o całkach niewłaściwych zachowany. AM1-33 (b01244d270c65f54c02f283d2daf6a24690eb8c2): reguła Leibniza zachowana, jawne istnienie pochodnej i funkcja G. AM1-34 (fada01bbf8ea3754586b2cec4aba75475a55b28f): Pappus, torus, długość drogi i wzór dla C^1 — doprecyzowanie tych samych hipotez, konstrukcji i normy. AM1-36 (d05864848c4d212b856af5bd25075f0fb123787e): kryterium Jordana doprecyzowano dla dowolnego podzbioru przedziału, jawny brzeg i mierzalność; w AM2-28 w. 1057 odsyłacz tematyczny przed samodzielną wielowymiarową wersją.
- AL-08/10/11: odczytano aktualne i historyczne sformułowania definicji wieloliniowości, polaryzacji, linearyzacji, projekcji/ilorazów oraz form naprzemiennych. AL-08 poprawia opis dzielenia lewej strony polaryzacji przez k!, nie zmienia wzoru; AM2-17 w. 896–928 dowodzi wersji wektorowej przez rozwinięcie, nie stosuje bezpośrednio twierdzenia skalarnego. W. 475–510: ciała R/C, wymiar E skończony, k dodatnie, k! niezerowe, izomorfizmy algebraiczne i jawna linearyzacja; hipotezy AL-10/11 zachowane. AL-11 jawnie rozlicza k=0 w formach naprzemiennych.
- RTPC-03: rtpc:thm:ac-lebesgue, ma1:thm:bv-banach, ma1:thm:ac-banach-separable identyczne po normalizacji białych znaków i komentarzy.
- FA-11 cor:bounded-inverse11 oraz DG-16 prop:proper-immersja: sformułowania identyczne na starym i bieżącym blobie.
- AT-09: kryterium pierwotnej rozszerzone na dopuszczalny brzeg i jawnie rzeczywiste formy, Stokes z jawnymi typami i zwartym nośnikiem. AM2-39/40 odsyłają tematycznie do tych ogólnych wersji po samodzielnych dowodach. TOP-04 (2f9c415001ae94d1a5b61d542f3aa7733f178f40): thm:grupa-podstawowa istnieje, neutralny to klasa pętli stałej, działanie indukuje składanie dróg; AM2-39 w. 1456 używa dokładnie tego opisu. W odczytanym TOP-04 brak odsyłaczy do AM2. Nie stwierdzono cyklu dowodowego w tym połączeniu.
- AM2-19: w. 364–369 rodzina na [-1,1] z AM1-23 ma wymagane pochodne w x_m=2^{-m}, konstrukcja rzeczywiście obecna w dowodzie AM1-23. W. 1077 analogia argumentu o nieprzeliczalnej rodzinie rozłącznych kul, nie zastosowanie twierdzenia do innych przedziałów. W. 1996–2029 tabela jawnie ustala I=[-1,1] i funkcje rzeczywiste z jednostronnymi pochodnymi. Kontekst jawny, zawężenie w AM1-23 zgodne.
- AM2-01 w. 321 i AM2-13 w. 371: implikacja z domkniętości ciągowej na domkniętość wykorzystuje wybór przeliczalny ujawniony w AM1-07. W. 382 AM2-13 to kierunek odwrotny, bez tego dodatkowego założenia. Brak sprzeczności w klasycznej matematyce z wyborem; na odczytanych źródłach AM2 nie znaleziono jawnej ogólnej konwencji aksjomatycznej. Rozliczyć, czy wymaga się lokalnego dopisku o wyborze przeliczalnym; nie zmieniano źródeł i nie uruchamiano z tego powodu nowych audytów.

## Aliasy i właściciele

Porównano ALIASY_PO_SCALENIACH.json na bd70a178ba350765e6f4b22d773057314d507d35 (dbb5136ca993a32ac688cafff6eea91e395da90b) z migawką (1f77d03121767fbfce632c5b9c8893a3620fcb1a): wyłącznie qualified_label_aliases, 48 dodanych, 4 usunięte; żaden zmieniony rekord nie dotyczy identyfikatorów AM2/AM1/RTPC/TOP/AT/DG/ME/GMT/LA/GT/FA/OP/FSG/PDE/DT. Pozostałe sekcje bez zmian. To kontrola zakresu zmian aliasów, nie nowy wykonany resolver.

AM2-12 → AM1-18: 6/6 przeniesionych etykiet występuje dokładnie raz w źródle AM1-18 (fb727712c1894027040752ae8fe8dcfe1d577796), zero definicji tych etykiet w AM2-12 (4c045857c6b12f5ae86d896cf9a75e273532003b), 6/6 zgodnych aliasów kwalifikowanych, 16 bezpośrednich odsyłaczy do właściciela. Stone–Weierstrass (rzeczywisty i zespolony) pozostaje w AM2-12. Wykonano odczytową część kontroli test_weierstrass_migration.py, nie uruchomiono testu parsera; istniejący test i dowód migracji zachować. Mapa migracji 4eedcba0c3b2c7e2dec10b0a67dba2fa4f26df54 nadal zawiera historyczne pending CI/PDF; aktualny dowód AM2 jest w raportach 13.12.

## Następny krok / ograniczenia

Pozostaje jeden globalny przegląd jawnych zależności na poziomie jednostek, właścicieli (w tym AM2-01/07/14–22 wobec FA/RTPC, część całkowa wobec ME/GMT/DG), kolejności definicji, przejść i kolizji etykiet. Wykorzystać aktualne istniejące raporty; nie ponawiać lokalnych odbiorów. Rozliczyć pozostałe wejścia wykonawcze resolvera i CI: wszystkie 81 historycznych źródeł zgodne z kandydatem, ale RTPC-01 zmieniony od niego i należy do wejść pomocniczej kompilacji RTPC. Ustalić rzeczywisty wpływ na cztery importowane etykiety RTPC-19 i dostępne nowe przebiegi zamiast automatycznie powtarzać CI. Odczyt listy przebiegów przez endpoint workflow/runs niedostępny w obecnym złączu (INVALID_ARGUMENT); nie jest to wynik CI. Wykonać wymagane celowane regresje spójności i walidację rejestru. S nadal 40/40 in_progress, 0/40 PASS. E3/DG-01/CI/PDF/R zachowane. Bez przejścia do RTPC przed domknięciem S.

Nie dokonano zmian matematyki, aliasów ani wspólnych rejestrów innych skryptów.
