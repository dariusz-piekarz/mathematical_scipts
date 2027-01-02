# AP-14 — importerzy ALG/AP, aliasy i projekt metadanych, partia 12

AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. AP-owner; gałąź ap-14-inactive-draft-2026-12-13. Źródło AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad; nieaktywne preview ALG-17 943ae94640f06a1a8903878f6c681a828af94297, ALG-18 f785df6dc9a009a467b2663c41d32151d4564cca. Bez zmian matematyki i aktywnych źródeł.

## Importerzy
Mapa audits/commutative_algebra/2026-12-13-AP-14-migration-map-11.json, blob f43e3478888336dde8a07009306d3d3dc4c3f45c: 36/36 odczytanych rozdziałów bez trafień (23 pozostałe ALG i 13 AP). Wraz z donorami 25/25 ALG, 13/13 AP. W donorach 21 i 7 wystąpień kwalifikowanych odsyłaczy po przygotowaniu preview, w tym przypomnienia. Pozostałe skrypty i produkcyjny resolver pozostają otwarte; wyszukiwarka GitHub obejmuje tylko domyślną gałąź, więc nie zastępuje skanu ITER6.

## Aliasy
16/16 proponowanych aliasów bez trafień do/ze starych etykiet w całej odczytanej konfiguracji:
- kandydat AP-13, application/config/ALIASY_PO_SCALENIACH.json bfe142bff7cfc8f2541f8bf15a1d687f44928a9f, 3981 kwalifikowanych i 31 źródłowych;
- baza ITER6 939140b5e354b8e1e7a0c1303e4d554b04ea8583, blob 1a6d9702c6478a412e478c818e7c89f065efbfb6, 3971 kwalifikowanych i 31 źródłowych.
Projekt 16 aliasów w mapie 11, nie jest jeszcze aktywną konfiguracją.

## Projekt metadanych (wyłącznie instrukcja zmian, nie aktywacja)
Docelowe źródło chapters/pl/commutative_algebra/14-filtracje-algebra-reesa-i-przeciecie-krulla.tex ma zachować blob szkicu 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad. Archiwa pre-ap-14 muszą być dokładnymi kopiami donorów na uzgodnionej bazie (oczekiwane bloby 197bf51d9babaae776fc688360c9be7131b655f4, 5d156c4eefe8e6a74e3d9a3ed57e175801623ffb); nie archiwizować starszej produkcji zamiast donorów. Master AP b652ec2cc13367db135812a6f0d86ba18bf2ab2d: dopisać input po AP-13 i zmienić date z 13 na 14 rozdziałów. Sprawdzić długość nagłówka przy kompilacji. Katalog books.json cdf2651e8c5a627f3bc539195bdde8c5d3a05f15: dopisać ścieżkę AP-14 do AP. Manifest AP dc2b2814f5ea575cefa50e3ab158e0302b2c5cff: nowy rekord path, sha256 i size_bytes. Manifest ALG-II 01abc1c9e14a46bac8bb97407593184b46e149c5: przeliczyć dokładnie dwa rekordy ALG-17/18 na rzeczywistej treści po aktywacji; najpierw sprawdzić stare SHA256. Nie modyfikować ALG I/III bez stwierdzonych importerów.
- audit_registry.json aaef20edaf8710ae6b09750ef628008ef48ea09b: nowy rekord AP-14, M/E linked, techniczne statusy otwarte; donorzy zachowują dowody historyczne z CI/PDF wymagającymi rozliczenia nowych blobów.
- global_detail_audit.json 1e0f60c2d8b610161f1235c4de184a08d5a9cbb7: AP-14 in_progress, candidate_blob szkicu, dowody z raportów 06–10, 10 historycznych dowodów, 3 przykłady, 16 historycznych jednostek i dwie nowe części teoretyczne 2+1; dla ALG-17/18 dopisać ap14_migration i pending_source_blob, zachować historyczne rekordy i dowody (52 i 28 pozostających bloków proof).
- example_detail_audit.json 30da4d485f6912a4dd215eb954abfc7ff62b42bd: AP-14 3/3 przykłady historyczne, status E0 do technicznego odbioru; dla donorów aktywne liczniki po migracji 12 i 13, zachować wcześniejsze liczniki i odbiory w historii, nie awansować E3.
- global_library_inventory.json 5e7e3a6518a15ea43b25d7f71c25e81a9f66cda6: AP 14/14, display_order 14, blob szkicu, odsyłacze do raportów 06–10; ALG-17/18 zaktualizować blob i ap14_migration bez utraty historii.
- Test migracyjny: 16 fizycznych etykiet wyłącznie w AP-14, brak lokalnych ref do usuniętych celów, dokładne archiwa, 94 i 59 pozostających etykiet, aktualizacja fixture i grafu rzeczywistych importerów. Uruchomienie po aktywacji.

Powyższe bloby metadanych są migawką kandydata AP-13, nie zgodą na nadpisanie aktualnych rejestrów ITER6. PR #46: state open, merged=false, mergeable=false, head ffcf662c663988c810163a586ad4841e58e05b45. Nie nadano statusów formalnych ani nie uruchomiono CI/PDF. Następnie: kontrola kontekstu preview (w szczególności geometria stożka i zastosowanie przeniesionych tez), globalni importerzy na przypiętej bazie, ograniczone przekazanie i uzgodnienie AP-13. Bez ponawiania matematyki.
