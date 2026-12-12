# AT-14 — DK-01, kontrola techniczna przedodbiorcza

12.12.2026. Lokalny odbiór: [raport domknięcia](2026-12-12-AT-14-DK01-local-close.md), plan 31a5b5b. Źródło: commit 843bfbc0b90ae792b3da0b3ab9ab893e5a94a373, blob 188fbf11d0160dedf6ca04ba03e632579f8c94cb, 3513 wierszy w konwencji split newline. Na HEAD a03673123461421e6573552394fbf6d0d7083dd1 blob identyczny. 17 etykiet, 24 różne cele odsyłaczy w źródle. Odbioru matematycznego nie powtarzano.

## Wyniki wykonawcze na commicie źródłowym 843bfbc

- [Resolver produkcyjny 48954799742](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48954799742), job 150570176707: success. 37 rozdziałów, 1772 wychodzące, 64 przychodzące, 278 zewnętrznych rozstrzygniętych, 3 aliasy, 1553 resolved, 2 included_resolved według raportu; errors=[], external_unqualified_review=0. Liczniki kategorii nie są tu sumowane jako rozłączne.
- [Indeks kanoniczny 48954799708](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48954799708): content-only success, nie pełny odbiór aplikacji; kroki wymuszające globalne pokrycie grafu i terminologię chart pominięte zgodnie z konfiguracją.
- [AT–DG–AG 48954799678](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48954799678): strukturalny audyt bez PDF success, 36 AT/20 DG/11 AG według zakresu tego odrębnego narzędzia; zero unresolved, external_unlinked i wewnętrznych duplikatów etykiet w każdym tomie. 304 cross-volume conflict labels, 15 overlap candidates, 3 shared source files — nie utożsamiać z brakiem wszelkich kolizji między tomami.
- [Terminologia 48954799687](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48954799687): failure, 132 unresolved findings / 297 candidates. W logu brak zgłoszeń dla 14-wieze-postnikowa-iloczyny-whiteheada-i-operacje-steenroda.tex. Nie wyłączono globalnej bramki ani nie nadano jej PASS.
- Polish mathematical terminology 48954799682 i Chart terminology — mapa 48954799700: success.

## Zlecenie pełnej regresji i PDF

Krótki workflow algebraic-topology-audit-ch13-14.yml (blob 01612c97947dae185707a98418b4d6666772fc8b) nadal składa tylko AT01–14, a AT10 odwołuje się do późniejszego AT30 (thm:xviii-ml); wcześniejsze rozpoznanie w raporcie AT13 pozostaje podstawą wyboru pełnego kontekstu. Wybrano algebraic-topology-global-audit.yml, blob 7e7e81de4e75042fe0813bd5ed23c597a35563d7: audyt strukturalny, testy dependency auditor, test_topology*.py, potrójna kompilacja całej książki, bramki niezdefiniowanych odsyłaczy, overfull hbox i niestabilnych etykiet, artefakt PDF.

Dwie próby CAS (3e5f9ce81125cebf795ccc06cdce61d4224ce582, 2d2c42581d0e8afeaadbac7bc635976b227d5e6d) odrzucono przy równoległych zmianach catalog/example_detail_audit.json oraz planu AM2. Nie wymuszano aktualizacji refa. Trzecia próba: commit a4621437bfe634616a291857d034752983b15d6c, jedyny rodzic 14676ac88dce5710f44c92c83a896343105c1161, reviewed_sha=rodzic, porównanie potwierdza dokładnie jeden zmieniony plik .github/ci-requests/algebraic-topology-global-audit.json. Aktualizacja refa success. [CI 48955629672](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48955629672) in_progress, [terminologia 48955629743](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48955629743) in_progress przy pierwszym odczycie. Nie przypisano im końcowych wyników.

Otwarte: wynik regresji i pełnego PDF, oględziny PDF AT-14, sprawdzenie zgodności wejść przebiegu z aktualnym HEAD. Rejestry i archiwa pozostają do uzgodnienia kampanii. Właściciel pozostaje przy AT-14. Bez ponawiania E3/DG-01 i odczytów matematycznych.
