# AZ1-29 — audyt naprawczy, partia 6: sekcja 5

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Wznowienie z c6f934813f3802747f34d3e26302d06a8afb51f6; AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan i zgodne z poprzednim odczytem bloby standardów, inwentaryzacji i rejestrów. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex: przed df469f9697c6a7382d9fc585c9242e26faa6117f, po fc102c20998ce0b7408077fa4008fea15b5f1ce0, commit c140f03b149b1fdcb6efd6309a63e7f7e2ead798. Zakres wiersze 2671–3304 przed, 2671–3402 po. 7 jednostek, 6 dowodów, tekst ciągły; 32 lokalne zamiany.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| az1:def:jordan-polygon | uzupełniono | poprawiono | Globalna różnowartościowość parametryzacji poza utożsamieniem końców, jawna dziedzina, krzywa Jordana z ilorazu zwartego przedziału, istnienie i jednoznaczność składowej, dopuszczalne współliniowe boki bez przedwczesnego użycia kąta. |
| az1:lem:polygon-local-sector | uzupełniono dowód | poprawiono | Jawny P i indeksy, dodatnia odległość od boków, dwa sektory, wspólny brzeg obu składowych z Jordana–Schoenfliesa, półdyski, niezależność kąta. |
| az1:lem:polygon-half-plane-map | uzupełniono dowód | poprawiono | T na całym domknięciu sferycznym, wzór odwrotny, ciągłość i zwartość, Carathéodory, rozdzielenie istnienia normalizacji od przedłużenia dowolnego f, odwrócenie normalizowanego twierdzenia Riemanna. |
| az1:lem:sc-reflected-derivative | uzupełniono dowód | poprawiono | Domknięty dysk w dziedzinie Taylora, współczynniki, istnienie pierwszego niezerowego wyrazu i kontrola reszty, znaki sinusów, dodatniość pochodnej. |
| az1:lem:sc-corner-factorization | uzupełniono hipotezy i dowód | poprawiono | Rozdzielono przypadki wierzchołka i wnętrza boku, jawne F i x, gałąź potęgi na sektorze, ciągłość argumentu na brzegu, odbicie, logarytm prawej półpłaszczyzny przez L(iw), zgodność logarytmów, faktoryzacja i niezerowość. |
| az1:thm:schwarz-christoffel | uzupełniono dowód | poprawiono | Typ przedłużenia, kolejność cykliczna, Q i usunięcie osobliwości w x_j, odbicie, inwolucja -1/z na domknięciu, oszacowanie na całej płaszczyźnie, Liouville, suma wykładników, iloraz f'/G i całka niezależna od drogi. |
| az1:cor:sc-side-integrals | uzupełniono oszacowania | poprawiono | Wspólna stała C, dziedzina i typ M, fazy na przedziałach, całkowalność przy wierzchołkach, jawny iloczyn ograniczeń K_k i zanik rzędu t^(-2), ciągłość w nieskończoności, oba fragmenty ostatniego boku. |

6/6 wystąpień atlasref do 5 różnych celów w 4 źródłach na przypiętej bazie c6f934813f3802747f34d3e26302d06a8afb51f6:
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: taylor-disk.
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c: liouville.
- AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344: sector-power-biholomorphism, biholomorphism-characterization.
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: riemann-mapping.

Sprawdzono kontrakty lokalne schwarz-reflection, jordan-closed-disk-model, caratheodory-jordan. Bez nowych jednostek i przykładów. Wszystkie 50 etykiet zachowane i unikatowe; stos środowisk i lokalne ref/eqref bez brakujących celów. Sekcje 1–4 niezmienione bajtowo z konstrukcji aktualizacji. Ręczny odczyt przez API, nie produkcyjny resolver, bez checkoutu i kompilacji. Kwerenda archiwalna i właściciel Jordana–Schoenfliesa nadal otwarte.

## Punkt wznowienia
Audyt naprawczy 44/44 jednostek, 35/35 dowodów, 5/5 sekcji. Sześć raportów naprawczych; 170 lokalnych zamian (25+26+24+29+34+32). Nie jest to formalny PASS DK-01 ani czysty odczyt stabilizacyjny. Następnie pierwsza stabilizacja (od sekcji 1–2, 10 jednostek i 9 dowodów) na aktualnym źródle, potem dalsze sekcje, druga stabilizacja i sceptyczny odbiór. CI/PDF, E3/DG-01, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
