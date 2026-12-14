# AT-27 — domknięcie DK-01 i przekazanie do odbioru centralnego (13.12.2026)

Status: merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Wyłączny przydział merytoryczny AT-27 zwolniony po zakończeniu. Nie ponawiano AT-26 ani odebranej matematyki AT-27. AGENTS.md i wymagane dokumenty odczytano na gałęzi; bloby zgodne z poprzednią partią.

## Przypięte wejścia
- Gałąź repair/at-27-dk01-2026-12-13; końcowy commit źródła bf3cc0ebc1c19bdefe0746faf73835e0b599f570.
- chapters/pl/algebraic_topology/27-wariacje-struktur-hodge-a-koneksja-gaussa-manina-i-degeneracje.tex, końcowy blob 9b931577beee84ab6eb86a6046718e25db339d7a. Bazowy blob ITER6 f35063e07a08c959f9c0b216383b761efa752d59 nadal potwierdzony.
- Zależność AT-11: 86ce39eb155ae126f3da4c4a03d806e0618a2f0a. Zależność AT-26: 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd (zgodna w chwili odczytu na ITER6; uzgodnić z PR #47 na kandydacie centralnym).
- AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c; DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e; CI zakresowe d6c014e8191536c4c06e88f8710597dea17d5751.
- Zachować historyczne E3/DG-01 i 2+1/1+1. Rejestry na bazowym blobie f35063e07a08c959f9c0b216383b761efa752d59; raport 2026-12-07-AT-26-technical-acceptance.md (dawna numeracja, blob raportu 4d853975684e5ab45727afbeb597b952e9bb4037, wskazuje historyczny blob e400073467d347c92666a17b18b89b0753eeac8e i historyczne CI 47846320418/PDF 16071404581). Nie utożsamiać historycznego CI z aktualnym źródłem.

## Dowody pokrycia na końcowym źródle
Wcześniejsze partie zachowano znak w znak przy kolejnych zmianach; raporty odczytano i połączono bez powtórnego audytu. Każdy raport zawiera osobne oceny R3/S3 oraz lokalną rewalidację.
| Wiersze | R3 | S3 | Raport (prefiks 2026-12-13-AT-27-DK01-) |
|---|---|---|---|
| 1–173 | PASS | PASS | sections-01-02.md |
| 174–369 | PASS | PASS | section-03.md |
| 370–511 | PASS | PASS | sections-04-05.md |
| 512–784 | PASS | PASS | section-06-part-01.md |
| 785–962 | PASS | PASS | section-06-part-02.md |
| 963–1170 | PASS | PASS | section-06-part-03.md |
| 1171–1329 | PASS | PASS | section-07-part-01.md |
| 1330–1610 | PASS | PASS | section-07-part-02.md |
| 1611–1627, wyniki wyprowadzone | PASS | PASS | Uściślono zakres równania Picarda–Fuchsa, użycie porównania koneksji, Frobeniusa, centrum i hipotezy lematu. |
| 1628–1653, status wyników zewnętrznych | PASS | PASS | Oddzielono dowód przy użyciu klasycznych twierdzeń od przyjętych wyników Schmida; rozróżniono regularność i quasi-unipotencję, nie przypisano twierdzeniom późniejszych narzędzi. |

Sekcja 8: jednorazowa lokalna rewalidacja po zapisie; bez ponawiania dowodów. Łącznie 8/8 sekcji, 1653/1653 wierszy, 11/11 środowisk proof (w tym dowody typu Status), 5/5 przykładów. R3/S3 PASS w lokalnym zakresie DK-01. Wszystkie 15 etykiet zachowane względem bazy. Zbilansowane środowiska; 15/15 różnych celów ref występuje jednoznacznie w sprawdzonych AT-11, AT-26, AT-27 (nie jest to produkcyjny resolver). Bez zmian listingów i paneli. Bibliografia zachowana bez odrębnej weryfikacji publikacji.

## Bramki przekazane centralnie
1. Centralny koordynator: uzgodnić bazę i zależności, szczególnie PR #47, przypiąć kandydata, rozliczyć manifest, rejestry i inwentaryzację z tym raportem. Nie powtarzać DK-01, E3/DG-01 ani stabilizacji niezmienionych jednostek.
2. Centralny koordynator: produkcyjny resolver/indeks oraz obowiązkowe bramki CI zakresowe na przypiętym kandydacie. Kompilacja aktualnego PDF i oględziny zmienionych stron, rysunków/listingów. Uruchomienie testów listingów i kontrola paneli zgodnie z wymaganym zakresem. Brak checkoutu wykonawczego w sesji właściciela, brak aktualnego PASS dla tych kontroli. Nie zaliczać nieuruchomionych przebiegów.
3. Po potwierdzeniu bramek i zgodności wejść — integracja, formalizacja rejestrów i zamknięcie. Nie powtarzać wspólnych bramek wyłącznie z powodu niezwiązanych zmian HEAD. Niezależne defekty innych skryptów pozostawić w ich kolejce zgodnie z AGENTS.md §2.2 i obowiązującą ochroną gałęzi.

Następny zakres merytoryczny: AT-28 dopiero po przekazaniu kandydata AT-27. Nie wracać do matematyki AT-27 w oczekiwaniu na centralny odbiór.
