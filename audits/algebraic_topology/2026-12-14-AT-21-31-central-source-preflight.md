# AT-21–31 — centralny preflight źródeł (14.12.2026)

PR #60 scalony 8dc354c03e6845bfb850b0dbf5a5f8b2d82603bf. Przypięta baza ITER6 f1e72158e6fb76f0703b583811fc64e4b1a6abf9. Odczyt AGENTS.md i planów lokalnych, porównanie 11 rozbieżnych gałęzi repair/at-*, porównanie każdego źródła z jego merge-base, przypiętą bazą i gałęzią naprawczą. Wszystkie 11 źródeł na przypiętej bazie ma blob identyczny z odpowiednim merge-base. To potwierdza brak równoległej zmiany tego pliku na bazie, nie zgodność zależności ani PASS CI.

| AT | Blob wspólnej podstawy i przypiętej ITER6 | Blob kandydata |
|---|---|---|
| 21 | 4c69e1f0710a164d8c77c402e528070b76a3b425 | c5530093e21ae405a55bc6970750477c38e93de0 |
| 22 | 14986c49843663792c43813c09a119144b354e4e | b92c55ce34fc378e4235b616f74763ea884bbb6b |
| 23 | b0386cb852ddd00675a53da312ac24b32cedaf8a | 28bcba2dec8f9c47d64d1494f8392b6233e8d4b2 |
| 24 | b74964d9431599d1ecb099008f9256be9dcebc09 | acccb5b1699d8d23e544bc06c8c8829a88368246 |
| 25 | 89e5c6ac5430f3c77c58a288a0a9201ca155f6ab | 467e2b6d050c3d1eb1ce73702e177f67fc17f0b7 |
| 26 | 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd | d47be09233a2418a096b58ab311832730df2d345 |
| 27 | f35063e07a08c959f9c0b216383b761efa752d59 | 9b931577beee84ab6eb86a6046718e25db339d7a |
| 28 | 7f75cea7c624e2a44bee44a7596dfff718d6254c | d730919b4c2da77983ea476674c5d8aa34ea2c62 |
| 29 | 6e3a5f038b5793479d5ccc150f7a8ea904aecbaa | 46ab6363e722ceb14d751362d2049ca17abc8e21 |
| 30 | ba5bed3bef906cd8afbe749897e6d5f75f31b778 | 276b912e0a1b2f2693592d518af9a097fb3b5dc3 |
| 31 | f8299aa8e1629f667114c2311753d5b91ad65584 | a75ae46e624483e0dc596c4b51207bfda0f510ef |

AT-31: test application/tests/test_topology_chapters_29_30.py również zgodny z merge-base na ITER6 (5ffca9590c154598ab10d990d6f65deb4c4b0b1f); kandydat bd8f8ba92cb9db38d2337d72c88342b1f3434492. AT-24 ma dodatkowe zmiany AG, KAT, AT-25/26/28 oraz standardu terminologicznego: nie scalać gałęzi w całości. AT-27: końcowy wpis przekazania nieodnaleziony w planie gałęzi; rozliczyć raporty i proweniencję przed przyjęciem bloba. AT-21/24/25: sprawdzić kompletność przekazania technicznego; pozostałe wskazane bramki otwarte. AT-33–36 mają historyczne DK-01; źródła AT-33/35/36 różnią się od reviewed_blob w M, AT-34 zgodne; rozliczyć delty i istniejące dowody bez ponawiania matematyki.

Następnie: uzgodnić raporty i proweniencję AT-21–31 (szczególnie AT-27), przenieść wyłącznie właściwe źródła i dowody na wspólny kandydat, porównać zmienione zależności i współdzielone regresje, scalić wpisy czterech rejestrów i plan bez nadpisywania nowszych danych, wykonać wspólny odbiór. Bez ponawiania historycznych audytów, bez awansu rejestrów, bez zmian ITER6. Ta gałąź zawiera wyłącznie raport diagnostyczny, nie jest gotowym kandydatem do scalenia.
