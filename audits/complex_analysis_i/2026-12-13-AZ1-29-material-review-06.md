# AZ1-29 — sekcja 5: wzór Schwarza–Christoffela

13.12.2026. Przydział czatu AZ I, gałąź az1-29-boundary-2026-12-13. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, commit c7bc5406951d850fdb51804f4dbbbbd1e2f5c54d, blob b598978c64c0d65cb7270f016bd6c7235da8f9d9; poprzedni blob e0c1b1ad819d19aa28e3750d6546cc0f8cafde97, pierwszy commit sekcji 9aef29d3bc87c76a449c78c54b82a57be37de6e9. Odczytano AGENTS.md, standardy terminologiczne, DG-01, DK-01, E3, CI, plany, inwentaryzację i rejestry na gałęzi. Bez zmian ITER6.

## Szkic
Sekcja 5, od wiersza 2242, 7 jednostek, 6 dowodów:
- az1:def:jordan-polygon — definicja obszaru wielokątnego Jordana, dopuszczalne kąty proste i rozwarte/wklęsłe, również kąt pi.
- az1:lem:polygon-local-sector — geometria lokalna wierzchołków i boków, wybór sektora przy użyciu Jordana–Schoenfliesa.
- az1:lem:polygon-half-plane-map — homeomorficzne przedłużenie w topologii sfery, normalizacja nieskończoności poza wierzchołkami.
- az1:lem:sc-reflected-derivative — dodatnia pochodna po odbiciu na podstawie pierwszego niezerowego wyrazu Taylora.
- az1:lem:sc-corner-factorization — spłaszczenie sektora, odbicie, zgodność gałęzi logarytmów, faktoryzacja pochodnej; boki i wierzchołki wklęsłe.
- az1:thm:schwarz-christoffel — logarytmiczna pochodna, usunięcie osobliwości w przeciwobrazach wierzchołków, odbicie, zachowanie w nieskończoności i Liouville; suma kątów, iloczyn potęg, całka niezależna od drogi.
- az1:cor:sc-side-integrals — równania boków, w tym ostatni bok przez nieskończoność, zbieżność całek przez alfa>0 i sumę wykładników -2. W tekście wyraźnie odróżniono konieczne warunki parametrów od twierdzenia o dowolnych parametrach.

Cały szkic 44 jednostek, 35 dowodów (5/5 planowanych sekcji). Bez nowych przykładów. Statycznie zgodne środowiska, unikatowe etykiety, wszystkie lokalne ref rozwiązane w szkicu. Sekcja 5: 6 wystąpień atlasref do 5 celów.

## Zależności i dalsze kroki
Sprawdzono kontrakty AZ1-25 (8e0d4ffef53e6a087cfc66c2c046a9a17f108344, az1:thm:sector-power-biholomorphism, az1:thm:biholomorphism-characterization), AZ1-28 (cc4de72fad9ec9defb980e93293668c87c721271, az1:thm:riemann-mapping), AZ1-09 (a4d65eb2a4b36b2d7c34be313b291b8da818c559, az1:thm:taylor-disk), AZ1-10 (fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c, az1:thm:liouville), lokalne twierdzenia o odbiciu i obszarach Jordana. Celowany odczyt AZ1-25/28 bez istniejącego wzoru Schwarza–Christoffela. Pełna kwerenda archiwalna niezamknięta; nie udało się odczytać AZ1-07 po przypuszczalnej nazwie pliku (404), nie wykorzystano z niego nowego odsyłacza. Przy audycie naprawczym rozliczyć oznaczenia logarytmu i całek, precyzję sferycznej normalizacji, zakres warunków parametrów, zgodność notacji w całym rozdziale oraz rzeczywiste zależności. Nie nadano PASS R3/S3, DG-01, E3, DK-01 ani CI/PDF. Następnie audyt naprawczy sekcji 1–2 (10 jednostek, 9 dowodów), potem sekcje 3–5 i stabilizacja 2+1. Bez aktywacji i ponawiania AZ1-01–28.
