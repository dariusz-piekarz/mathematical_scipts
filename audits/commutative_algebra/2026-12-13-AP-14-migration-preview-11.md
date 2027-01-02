# AP-14 — nieaktywny pakiet migracyjny, partia 11

AP-owner; baza szkicu 029e08dad3f702bc04d46f20925ef9a6cee2354b, źródło odebrane merytorycznie 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad. AGENTS.md odczytany. PR #46 nadal otwarty, merged=false, mergeable=false, head ffcf662c663988c810163a586ad4841e58e05b45. ITER6 939140b5e354b8e1e7a0c1303e4d554b04ea8583 (28 commitów od bazy PR 3c7a395). Produkcyjny ALG-17 257c3866d21f16ccfe49d2858435dc97717d8c5e, ALG-18 9a1303d5795b1211279f6f327da18776f2b2b74d, brak aktywnego AP-13. Nie aktywować AP-14 na tej bazie. Bez zmian PR #46 i ITER6.

| Rozdział | Donor | Preview | Etykiety | Dowody | Przykłady |
|---|---|---|---|---|---|
| ALG-17 | 197bf51d9babaae776fc688360c9be7131b655f4 | 943ae94640f06a1a8903878f6c681a828af94297 | 107→94 | 60→52 | 15→12 |
| ALG-18 | 5d156c4eefe8e6a74e3d9a3ed57e175801623ffb | f785df6dc9a009a467b2663c41d32151d4564cca | 62→59 | 30→28 | 13→13 |

Preview zapisane poza aktywnymi ścieżkami w ap14-migration-preview/ALG-17.tex.txt (9e06a93) oraz ALG-18.tex.txt (586a077). Usunięto dokładnie 13+3 historycznych etykiet; pozostałe etykiety zachowane w identycznej kolejności. Porównanie bloków proof/przyklad po normalizacji wyłącznie przekwalifikowanych ref: 80/80 dowodów, 25/25 przykładów pozostających w ALG identycznych. Zachowano definicję stożka stycznego, geometryczną interpretację węzła i liczb dualnych, konstrukcję stożka normalnego i deformacji. Dodano przypomnienia oraz kwalifikowane odsyłacze (21 wystąpień w ALG-17, 7 w ALG-18; w tym nowe przypomnienia). Nie usuwano pozostałych sekcji. Kontekst preview do celowanego potwierdzenia, bez ponawiania matematyki.

Mapa 16 aliasów, bloby i skan importerów: 2026-12-13-AP-14-migration-map-11.json (88f2987). 12/12 rozdziałów ALG-11–16/19–24 bez trafień, oba donory sprawdzone; łącznie 14/25 ALG. Pierwszy zbiorczy skan przekroczył limit narzędzia; nie traktować go jako dowodu pozostałego zakresu. Do odczytu ALG-00–10 i AP-01–13, następnie pozostałe skrypty oraz zgodność aliasów z konfiguracją aktualnej bazy. Produkcyjnego resolvera nie uruchamiano.

Ograniczony pakiet przekazania: 16 jednostek ALG-17/18, przypomnienia geometryczne, przekwalifikowanie rzeczywistych importerów, dokładne archiwa, 16 aliasów i metadane AP/ALG-II, testy, CI/PDF. Nie przejmować reszty ALG. Aktywacja wyłącznie na uzgodnionej bazie zawierającej AP-13 albo centralnie uzgodnionym kandydacie zależnym. Pozostają archiwa, master, katalog, manifesty, cztery rejestry, testy, CI/PDF i centralna integracja. Bez nowych formalnych statusów. Następnie dokończyć skan i rozliczyć aliasy, sprawdzić kontekst preview, uzgodnić zależność AP-13 i ograniczone przekazanie.
