# AZ I — wspólny odbiór techniczny i formalizacja sześciu rozdziałów

16.12.2026. Zakres użytkownika 01–39,47–50 (43 rozdziały). AZ1-40–46 wyłączone. Kandydat aktywacji `0b0b635f0523a2ae42524c406d1cf1f54f37d9e7`, commit wejść odbioru `b87b66f1753492fc49f14135ac23ca2b39d92c7a`, rodzic zapisu `f736d3575ef6447f344b0c0cb009f55f3cc0f86e`. Delta po odbiorze: dwa commity, wyłącznie raport RTPC, plan DG i trzy pliki nieaktywnego źródła DG; brak zmian AZ I i rzeczywistych zależności. Sześć aktywnych blobów ponownie sprawdzono na rodzicu zapisu. Zachowano wszystkie wcześniejsze świadectwa i zmiany pozostałych właścicieli.

## Zakres i dowody merytoryczne

Źródło: `audits/complex_analysis_i/2026-12-16-AZ1-38-50-common-activation.md`; raporty naprawcze, E3/DG-01 i S3/R3 wskazane w czterech rejestrach. 85/85 jednostek R3 i 85/85 S3, 68/68 dowodów, 3/3 przykłady. Nie ponawiano żadnego poprzedniego audytu matematycznego.

| ID | Pozycja | Aktywny blob | R3/S3 osobno | DG-01 dowody | E3 przykłady | Druk | Fizyczne |
|---|---:|---|---:|---:|---:|---|---|
| AZ1-38 | 38 | `027731538aa77ff1f88fa6b10207f5f4f4e926a8` | 25/25 | 17/17 | 2/2 | 519–531 | 528–540 |
| AZ1-39 | 39 | `f9ee9a566032da0733c0aef6d6e67468fa59861e` | 12/12 | 11/11 | 1/1 | 532–537 | 541–546 |
| AZ1-47 | 40 | `9cb1657189ff34fe95e59511961d280ab1f4cc0a` | 11/11 | 9/9 | 0/0 | 538–544 | 547–553 |
| AZ1-48 | 41 | `4243185a48ab1836fd493dd08ea35715b680f5a4` | 10/10 | 9/9 | 0/0 | 545–550 | 554–559 |
| AZ1-49 | 42 | `a24382cf2861046fcac04b0dc930eadebf22a2a4` | 13/13 | 11/11 | 0/0 | 551–558 | 560–567 |
| AZ1-50 | 43 | `364ffe4194837119b079c03ce48aec806c442567` | 14/14 | 11/11 | 0/0 | 559–567 | 568–576 |

## Odbiór techniczny

- 49923552276 PASS (job 153868690738), AZ I 43/43; 49922839575 manifest/migracje PASS, 49923552377 kontrakt zakresu PASS, 49923552424 terminologia PASS. Trzy przebiegi, AUX/TOC stabilne. Bez kompilacji niezwiązanych skryptów.
- Produkcja: 49922839829, job 153865768491, indeks 810 dokumentów, 19800 etykiet, 4155 poprawnych odsyłaczy czytelniczych, 0 nierozwiązanych, 0 niejednoznacznych i 0 kolizji wewnątrz skryptu. Workflow jako całość FAIL wyłącznie przez istniejący defekt terminologiczny archiwalnego DG; nie zaliczamy globalnego workflow. Lokalny zakres AZ I: 105 atlasref, 76 odsyłaczy lokalnych, 91 etykiet, statyka bez usterek. 73/73 routing i 6/6 regresje zakresu.
- Niezależny defekt globalny: `sources/pl/differential_geometry_review_2026_12_16/tex/rozdzialy/34-donaldson.tex`, w. 181 i 224, dwa użycia „karcie”. AP manifest/migracje 49922839580 FAIL niezwiązany z AZ I (nieaktualny commutative_algebra_manifest.json). Ani DG, ani AP nie zmieniano; nie oznaczamy tych przebiegów jako PASS. Zgodnie z AGENTS odbiór zakresowy AZ I odrębny od globalnego stanu biblioteki.
- Artefakt `17057222216` z przebiegu `49923552276`, ZIP SHA256 `cd902a55cc7447c0ea6fa3684aa9f40e754bde75064208ca874c664436e15e57`. PDF SHA256 `7edd4a86e90a8a620314a6a04790909953c9617d3758146762a749237f7e4a2c`, 3696305 bajtów, 576 stron fizycznych, A4. AUX/TOC z przebiegów 2 i 3 identyczne; końcowy log bez overfull, undefined references, multiply defined, undefined control sequence i LaTeX Warning. Sprawdzono numerację 38→38, 39→39, 47→40, 48→41, 49→42, 50→43. Oględziny układu wszystkich 49 nowych stron fizycznych 528–576 i granicy 527 w renderowanych montażach stron: brak widocznego obcięcia, nachodzących bloków lub nieoczekiwanych stron pustych. Oględziny układu nie zastępują odczytu matematycznego; ten rozliczony wyżej.
- Zależności: zgodne bloby jawnych i dodatkowych właścicieli z raportami przygotowania; pojedyncze zmiany komentarzy przy aktywacji AZ1-38/47/48 rozliczone w raporcie aktywacji. Mapy konkretnych zależności zapisane w rejestrze kanonicznym.

## Formalizacja

Cztery istniejące rejestry uzgodnione w kolejności katalogowej. E3 43/43; DG-01 verified 43/43; CI i PDF PASS sześciu nowych rozdziałów, zachowane wcześniejsze odbiory. R dla zakresu, nie dla niezależnych globalnych bramek. J i O nie awansowane; S sześciu rozdziałów pozostaje otwarte do końcowego globalnego S. Inwentaryzacja utrzymuje historyczny charakter audit_status i otrzymuje aktualne świadectwo. Brak zmian źródeł i wejść kompilacji; nie ponawiać CI.

**AZ I — Następnie:** globalne S całych 43 pozycji: zgodność wcześniejszych świadectw i przyrost nowych relacji, pełny graf niejawny i rozliczenie archiwów. Bez ponawiania E3, DG-01, S3/R3 czy identycznego CI/PDF.

Uzgodnienie tuż przed zapisem: `f736d3575ef6447f344b0c0cb009f55f3cc0f86e` → `ec528a0550d135f6252eed55b9fd52d368f99272`, dwa commity, wyłącznie RTPC-21 (niezwiązane wejście), bez zmian AZ I, rejestrów i zależności wskazanych w raporcie. Rzeczywisty rodzic zapisu: `ec528a0550d135f6252eed55b9fd52d368f99272`.
