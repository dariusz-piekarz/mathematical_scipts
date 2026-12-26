# AP-22 — podgląd migracji i rozliczenie świadectw 06

Data 2026-12-15. Gałąź ap-22-inactive-draft-2026-12-15. Szkic AP-22 blob 9056bcfa587175f75a1a0d3e67db81a580462ee6 bez zmian.

## Podgląd izolowany

| Donor | Blob źródłowy | Blob preview | Etykiety | Dowody | Przykłady |
|---|---|---|---|---|---|
| ALG-04 | f3c5fd51239a553f7180222746a529942f505b7a | e21bc360346f01fa53ff216487b6ef694849feb3 | 84→83 | 47→46 | 47→47 |
| ALG-12 | 062c3dbd9d5aa77598a51b8d9a123de907a1f272 | ea04fef376dbf5aa730c703995602621f418a7de | 34→33 | 15→14 | 8→8 |

Preview: audits/commutative_algebra/ap22-migration-preview/ALG-04.tex.txt (commit 01f7f267595001b5cb7590b52a513ea8a6b5e0ae) i ALG-12.tex.txt (26e306f3a64aae4786bb8098aad52680ebf5354a). W ALG-04 zachowano 45 identycznych dowodów, jeden dowód i jeden przykład z przekierowaniem lokalnego ref do st:kahler; wyłączono jeden przeniesiony dowód. W ALG-12 zachowano 12 identycznych dowodów, dwa skrócone dowody geometryczne z odsyłaczami do twierdzeń algebraicznych AP-22, usunięto jeden przeniesiony dowód. Wszystkie osiem przykładów ALG-12 identyczne. Łącznie 55 przykładów zachowanych, 54 identyczne, jeden z przekierowanym odsyłaczem.

Usunięte fizyczne etykiety: wyłącznie ALG-04::st:kahler oraz ALG-12::ga:st:jacobian-lifting. Zbiór lokalnych ref/eqref bez celu we własnym pliku nie zmienił się (ALG-04 sześć różnych istniejących wcześniej kluczy spoza pliku, ALG-12 zero). Osiem nowych różnych kwalifikowanych krawędzi donor→AP-22 ma fizyczne cele w szkicu, 8/8. Krawędź ALG-04→KAT-09 dotycząca konstrukcji różniczek przejęta przez AP-22. Nie jest to globalny resolver ani kompilacja.

## Importerzy i graf

Odczytano oczekiwane krawędzie application/tests/test_algebraic_geometry_graph.py oraz potwierdzono trafienia w aktualnych źródłach:
- ALG-18, blob c281e57edec82b0eb8324b537df10f13f4f2700c, wiersz 968: ALG-12::ga:st:jacobian-lifting → po migracji AP-22::ga:st:jacobian-lifting.
- ALG-22, blob eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31, wiersz 322: ALG-04::st:kahler → AP-22::st:kahler.
- ALG-22, wiersz 871: ALG-12::ga:def:smooth-standard pozostaje u dotychczasowego właściciela (lokalny model geometryczny).
- Dwa lokalne wystąpienia st:kahler w ALG-04 przekierowane w preview. Nie stwierdzono lokalnego użycia ga:st:jacobian-lifting poza jego definicją w donorze.

Dwa proponowane aliasy zapisane w 2026-12-15-AP-22-alias-proposal-05.json (commit dfd7e31a2d8bbfe7c0b41eef4381c1f62a4d2604). Nie aktywowano aliasów. Wyszukiwanie GitHub na gałęzi domyślnej nie zwróciło trafień dla obu kluczy; wobec potwierdzonych trafień z plików nie traktować go jako kompletnego skanu. Globalna klasyfikacja importerów na przypiętej gałęzi pozostaje otwarta.

AP-22→ALG-12 dotyczy ga:thm:smooth-flat-geometric (zewnętrzna charakteryzacja geometryczna, odsyłacz informacyjny poza dowodami AP-22). ALG-12→AP-22 dotyczy definicji algebraicznej, zmiany bazy, składania i podnoszenia. Nie stwierdzono kołowego uzasadnienia tych twierdzeń; graf dokumentów zawiera jednak obie skierowane krawędzie. Rozliczyć w dokładnym grafie zgodnie z konwencją testów; nie usuwać odsyłacza tylko dla ukrycia cyklu. Nie uruchomiono testów grafu.

## Świadectwa historyczne

Odczytano raporty 2026-12-07-ALG-04-final-technical-acceptance.md, 2026-12-04-ALG-12-reference-repair.md oraz 2026-11-29-ALG-12-detail-reopen.md. Pierwszy potwierdza historyczny lokalny E3/DG-01 ALG-04 na bebfb26b3b3c9c7e34d129acf941cee5b909ce5c. Drugi dotyczy technicznej naprawy odsyłaczy i jawnie nie nadaje E3. Trzeci opisuje m.in. niezależny odczyt 15 dowodów i 8 przykładów na 626dbdb1137235559d7e3f4991a91c3c39c2a0d2. Obecne rejestry M/E wskazują późniejsze reviewed_blob: ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52, ALG-12 4c9b9f130002c6e953c67ecc10573cfe143dc91c. Pobrano oba bloby i porównano całe bloki jednostek (wraz z przyległymi dowodami, gdzie występują) z obecnymi donorami.

Identyczność 5/5: ALG-04 st:kahler; ALG-12 ga:def:smooth-standard, ga:st:smooth-base-change, ga:st:smooth-composition, ga:st:jacobian-lifting. To potwierdza zachowanie konkretnych historycznych bloków w aktualnych donorach, nie formalny PASS całych aktualnych plików ani zmodyfikowanych wersji w AP-22. Wcześniejszy licznik 18 jednostek/12 dowodów stabilizacji oznacza zakres nowej teorii w szkicu z wyłączeniem dwóch historycznych dowodów; część stabilizowanego materiału (standardowa gładkość, zmiana bazy i składanie) ma także historyczny odpowiednik w ALG-12, więc nie należy traktować 18 jako liczby wyników całkowicie nowych dla biblioteki.

Na AP-22 zachować świadectwa 2+1 na aktualnym blobie i powyższą tożsamość donorów; końcowe formalne E3/DG-01 nadal otwarte, w szczególności wymagają rozliczenia zmienionych fragmentów i technicznego odbioru. Nie powtarzać zaakceptowanych historycznych dowodów i rachunków. Nie zmieniano aktywnych plików, rejestrów, manifestów ani ITER6. Nie uruchamiano CI, PDF i resolvera.

Następnie pełny skan importerów na przypiętej gałęzi, dopasowanie testów migracyjnych i dokładnego grafu do preview, rozliczenie zakresowe E3/DG-01 i przygotowanie atomowego kandydata na stosie AP-21. Centralne bramki rozliczać wspólnie, bez dodatkowych kompilacji niezmienionych wejść.
