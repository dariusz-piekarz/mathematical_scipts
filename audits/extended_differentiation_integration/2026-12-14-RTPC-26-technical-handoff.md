# RTPC-26 — odbiór techniczny i przekazanie centralne (14.12.2026)

Przydział RTPC-DK01-26-2026-12-14. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, wskazane standardy, plan globalny, inwentaryzacja, rejestry, CI_ZADANIA_ODBIORU, CI_ZAKRESOWE_SCALANIE i przekazanie RTPC-25 odczytane. Odbiór merytoryczny d7ececf78c76c8cc6153ce609b63ea1bed1e3aa5 (blob raportu ac1362ba74563bfca09146b577ae3b1c51a1355b), stabilizacje 281e1584900bb04fadb0d6c6d7b92c0e21e21486 i 59aca7df59dc8634b1cadf154219be83387c57d6. R3/S3 12/12 osobno, teoria 10/10 (2+1), dowody 6/6, przykłady 2/2 (1+1). Pokrycie DK-01 merytorycznie kompletne, brak nowych defektów. Bez ponawiania matematyki.

Źródło: commit 9e5f09ba7b396245ec487da2bb52d3802d1848fd, blob e1ffa1d80de8b2ad35a55ed10821a7b672377bc7, zgodny z trzema czystymi odbiorami. Aktualne 9/9 zależności zgodne:
- RTPC-24: 46d373f8d6d110f224173456cf8a666173ca177d
- RTPC-25: 88cbd3ebd86ad248036ba46e53c5c93a6ec53868
- FA-06: 4979dd42f42c84bc97491a79baff40933fc080a5
- FA-08: 67410e35c027ac20b360fe4f11a54a8a2122ae73
- FA-11: cb593cb1da27f83de06925d4bd3b02a64386f88d
- FA-12: 1054d3936c5cb3977bf7075087c242ea97add9e7
- ME-04: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
- ME-08: f3b6b0a687891c507585dabd9738ef8acad83c7b
- ME-14: c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5
Katalog f71006c74698bf05e6f57a0a12d33a26d838d8a0 i dokument książki 0acf646a9051826925d54eade9d6fead35e1a3ac: 29/29 wejść w identycznej kolejności, RTPC-26 na pozycji 26. 12 etykiet, 26/26 statycznych celów odsyłaczy i poprawne środowiska udokumentowane wcześniej, nie powtarzano kontroli semantycznych.

## Odbiór wykonawczy na przypiętym commicie źródła 9e5f09b

- 49273839889 AF-15B, job 151598711518: 41/41 testów PASS; log potwierdza checkout dokładnego SHA.
- 49273839923 Migrated integration theory regressions, job 151598712438: success.
- 49273840196 Canonical content index and reference checks, job 151598712902: success. Log indeksu: 787 dokumentów, 19483 etykiety, 0 nierozwiązanych wystąpień, 0 niejednoznacznych wystąpień, 0 kolizji wewnątrz skryptu. Nie jest to pełny odbiór aplikacji; import DG 20/36, bramki chapter/graph coverage i chart terminology w tym workflow pominięte. Osobna bramka terminologii map PASS.
- 49273840572 Scoped CI structural change router 2/3: success, classify job 151598714343 potwierdza checkout źródła; rtpc-fsg job 151598840079 skipped. Wcześniejszy błąd niezarejestrowanego routingu complex_analysis_i nie wystąpił w tym przebiegu; nie jest to dowód kompilacji RTPC.
- 49273840015 AF-14, 49273840053 AF-15, 49273839866 AF-15A: success.
- 49273839951 notacja, 49273839867 terminologia polska, 49273839970 gradacja, 49273840367 mapa, 49273839855 zwartość ciągowa: success.
- 49273840025 AM I: success; 49273839859 AM II: in_progress przy odczycie, bez PASS.

## Wspólna bramka CI/PDF i rejestry

Workflow rtpc-fsg-validation.yml nadal blob 4000c49f88404785b21532535ec4bb008af4c9b9, zakres siedmiu książek. Brak izolowanego RTPC-26. Udokumentowana blokada PDF z przebiegu 49237079943/job 151474641570: Overfull hbox RTPC-21 linia 621 (110.854 pt), RTPC-22 linia 515 (2.46552 pt) i linie 592–598 (24.33257 pt). Aktualne bloby RTPC-21 912d8a0c984a5cd26ad2ff247aed9d5e6096880c oraz RTPC-22 abae741bd98819c52b65116c024aacadcc3ec179 niezmienione. Nie uruchomiono ponownie wspólnego workflow na tych samych znanych defektach ani nie modyfikowano przekazanych rozdziałów. Oględziny PDF RTPC-26 nieprzeprowadzone. Wspólne CI/PDF i końcowy odbiór na centralnie przypiętym kandydacie pozostają otwarte. Wykorzystać aktualny dowód indeksu, jeśli wejścia zgodne; nie dublować zaliczonych kontroli.

Rejestry: global_detail_audit.json 446ce2ac31d7c6661afd40fd48ec5e4d33dab1e2, RTPC-26 pending baseline 70bb63c805ca95f678e599e6c343b7c8daaf8f88; example_detail_audit.json fdd6d99d5fa48054e41e7e81c7a7cd157fb47d73 E0; audit_registry.json 07c644490c4be6660b158787ec0693aa2202a2e8 M/E linked, pozostałe unknown. Wymogi §6 AGENTS i standardu E3 nie pozwalają na formalny awans bez aktualnego CI/PDF. Zachowano wszystkie statusy i ich historię; globalne rejestry bez zmian do centralnej formalizacji. DK-01 pokrycie R3/S3 rozliczone w sceptycznym raporcie.

Stan: merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Lokalne dostępne bramki wykonawcze PASS, formalne E3/DG-01 otwarte. Przydział merytoryczny RTPC-DK01-26-2026-12-14 zwolniony; centralny właściciel: uzgodnienie składu RTPC-21/22, wspólne CI/PDF i rejestry na aktualnym kandydacie. Nie ponawiać matematyki RTPC-26.

**RTPC-27 — Następnie:** miary i porównanie całek — rozliczenie historii, istniejącego statusu DG-01 in_progress, aktualnego źródła c7c6766226b77fee10c43a0bbd0960427d6725c8, zakresu i ewentualnego wcześniejszego przydziału, następnie DK-01. W bieżącym katalogu audytów RTPC nie znaleziono raportu z RTPC-27 w nazwie; sprawdzić historię poprzedników.
