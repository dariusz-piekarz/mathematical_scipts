# RTPC-25 — odbiór techniczny i przekazanie centralne (14.12.2026)

Przydział RTPC-DK01-25-2026-12-14. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, wskazane standardy, plan globalny, rejestry, CI_ZADANIA_ODBIORU, CI_ZAKRESOWE_SCALANIE i przekazanie RTPC-24 (02402b562da834f73e2d2cc5e16086544f89f2de) odczytane. Odbiór merytoryczny: 296c242e9c9448b50cd2a3d057cd2eb5747a9d70, blob raportu a54f66eaf2f4eebbf74c14de54e0ba488b8c3b98. Teoria 13/13 (2+1), dowody 10/10, przykłady 4/4 (1+1), R3/S3 17/17 osobno. Bez ponawiania matematyki.

## Lokalna regresja techniczna i naprawa

Na commicie źródła 1e4ec3afcd00d531de982acb8889d1d35e9119c4, blob 22d44e73570ce76509fc37826c3c7047fa856b30, przebieg AF-15B 49263892639, job 151564527518, wykazał 1 niezaliczony test z 41: test_audit09_definitions_and_construction wymaga literału „Całka Pettisa jest liniowa”. Test na blobie 8319920e2527aa8c22df11d300de11ae5cb4d74e. Przywrócono sformułowanie w istniejącym dowodzie (z „Przypomnijmy liniowość całki Pettisa.” na „Całka Pettisa jest liniowa; przypomnijmy uzasadnienie.”), bez zmiany matematyki, etykiet, przykładów i testów. Commit d648494637a69ad8ba0dd4641d69ac6a4ed57eec, nowy blob 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, porównanie pełnych plików po odwróceniu jedynej zamiany potwierdziło identyczność. Nie zeruje 2+1/1+1 ani DK-01 zgodnie z AGENTS §5.1. Ponowiony AF-15B 49266564239: success.

Na poprzednim commicie: 49263892608 indeks/odsyłacze success, 49263892663 migracyjne regresje success, AF-14/15/15A success, bramki notacji, polskiej terminologii, map i zwartości ciągowej success. Router 49263892813, job 151564528411, failure: ValueError: Unregistered CI book routing: ['complex_analysis_i'], rtpc-fsg skipped. Odrębny przebieg terminologii gradacji 49263906332, job 151564575378, failure: AT-35 (aktywne źródło i kopia kandydata), linia 2305, „use z gradacją / zgodny z gradacją”; inny przebieg 49263892644 success. Zgłoszenie poza RTPC, do koordynacji z właścicielem AT; nie naprawiano cudzego zakresu.

## Przebiegi na poprawionym commicie (odczyt API)

- 49266575224 Sequential compactness terminology: success
- 49266575002 Mathematical analysis I validation: skipped
- 49266575031 Mathematical analysis II validation: skipped
- 49266575162 Grading and highest-weight terminology: failure
- 49266564395 Functional analysis - chapter 15A audit (migrated): success
- 49266564341 Scoped CI structural change router 2/3: failure
- 49266564295 Sequential compactness terminology: success
- 49266564239 Functional analysis - chapter 15B audit (migrated): success
- 49266564281 Functional analysis - chapter 14 audit (migrated): success
- 49266564236 Functional analysis - chapter 15 audit (migrated): success
- 49266564293 Mathematical analysis II validation: in_progress
- 49266564212 Migrated integration theory regressions: success
- 49266564193 Chart terminology — mapa: success
- 49266564571 Mathematical analysis I validation: in_progress
- 49266564231 Canonical content index and reference checks: in_progress
- 49266564356 Polish mathematical terminology: success
- 49266564243 Grading and highest-weight terminology: success
- 49266564310 Mathematical notation and terminology gate: success

## Wspólne bramki

Workflow rtpc-fsg-validation.yml blob 4000c49f88404785b21532535ec4bb008af4c9b9 niezmieniony; siedem książek, bez izolowanego RTPC-25. Blokada PDF z przebiegu 49237079943/job 151474641570: trzy Overfull hbox (RTPC-21 linia 621, 110.854 pt; RTPC-22 linia 515, 2.46552 pt, linie 592–598, 24.33257 pt). Aktualne bloby RTPC-21 912d8a0c984a5cd26ad2ff247aed9d5e6096880c i RTPC-22 abae741bd98819c52b65116c024aacadcc3ec179 zgodne z raportem RTPC-24, zatem nie ponawiano wspólnej bramki przed usunięciem defektów. Oględziny PDF nieprzeprowadzone. Produkcyjny indeks/odsyłacze na nowym commicie rozliczyć według powyższej tabeli przebiegów, nie przypisywać wcześniejszego PASS nowemu wejściu. Centralny odbiór pełnego zakresu na przypiętym kandydacie po naprawie routera i składu; osobno rozliczyć ewentualne regresje AT. Nie awansowano formalnych E3/DG-01 ani rejestrów.

Stan RTPC-25: merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Lokalne AF-15B naprawione i PASS; pozostałe przebiegi zgodnie z odczytem, otwartych nie oznaczono PASS. Przydział merytoryczny RTPC-DK01-25-2026-12-14 zwolniony, odpowiedzialność centralna za końcowe bramki i rejestry. Następnie RTPC-26 — całka Gelfanda, zakres, historia i DK-01 na blobie 49521143f3cf864854a68c4308fc92d7cb0bec0d. Bez ponawiania matematyki RTPC-25.
