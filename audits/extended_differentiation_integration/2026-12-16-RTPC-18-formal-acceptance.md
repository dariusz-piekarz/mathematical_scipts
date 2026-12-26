# RTPC-18 — formalny odbiór E3/DG-01 (16.12.2026)

Baza produkcyjna do integracji 288a1b24247837b33c366a8324b80e7e28562060. Jedyny nowy commit względem uzgodnionej bazy 204650a6c887be623704037d6c591ffa6b3f64de odzyskuje nieaktywne archiwum DG w sources/pl/differential_geometry_review_2026_12_16; nie zmienia źródeł produkcyjnych ani rejestrów. Rozdział `chapters/pl/extended_differentiation_integration/18-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex`, blob docelowy `37b9ebbc44dd238251197da39f16e716646c870a`. 8/8 sekcji, R3 i S3 osobno 36/36, teoria 29/29, dowody 24/24, 7 oznaczonych przykładów oraz nienumerowany kontrprzykład i rachunki w tekście; odbiór historyczny i delta, CI/PDF PASS. Matematyki zaakceptowanej wcześniej nie powtarzano. Właściwe raporty:
- audits/extended_differentiation_integration/2026-12-13-RTPC-18-stabilization-2-part2-and-skeptical.md
- audits/extended_differentiation_integration/2026-12-15-RTPC-18-constrained-extrema-R3-S3-01.md
- audits/extended_differentiation_integration/2026-12-15-RTPC-18-constrained-extrema-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-15-RTPC-18-constrained-extrema-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-15-RTPC-18-constrained-extrema-skeptical-acceptance.md
- audits/extended_differentiation_integration/2026-12-15-RTPC-18-constrained-extrema-activation-handoff.md

## Odbiór techniczny i zgodność zakresu

[Przebieg 49635114186](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49635114186) — oba joby completed/success; wykonawczy ref e7044af117c6fe001268c79bb9028dd543b5f6af, walidowany kandydat 45a3d265551fcae6d1843aa4e3de07ec82d55ec9. Artefakt 16924574204, RTPC 400 stron; fizyczne 195–219, 25/25 stron obejrzanych poglądowo; końcowe logi PASS, stabilne etykiety, 13/13 SHA256; SHA256 PDF acf120e2b611419be3bd69a900100e706093295f96e1e5b4a62f977377e65151. Oględziny w formie poglądowych plansz stron; brak zauważonych problemów składu, bez powtarzania audytu treści. Porównanie labels-before / labels-final identyczne. Wszystkie 111 rzeczywistych wejść repozytorium z plików FLS zgodne z aktualną bazą po podstawieniu odebranego RTPC-18. Brak zmian innych producentów AUX. 

Resolver job 152866528631, artefakt 16925072079: 73/73 kontraktów, 3/3 regresji RTPC i self-test PASS; zakres wyłącznie RTPC, 794 dokumenty, 28674/28674 odsyłaczy rozpoznanych, 0 nierozwiązanych/niejednoznacznych na przypiętym kandydacie, 0 blokad referencji i terminologii. Późniejsze zmiany ITER6 obejmują rejestry, obce rozdziały AG/AP oraz katalog i aliasy; zmiana mapy aliasów dotyczy ALG/AP/CAT/KAT, nie RTPC. Wynik nie jest nowym globalnym resolverem ani odbiorem globalnego S; nie przypisuje się późniejszej bazie tych globalnych liczników. 

## Zależności

14/14 aktualnych blobów zgodnych z przekazaniem:
- chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex: b4b63a78e859a905f7fb728a2bc930c16c8afc87
- chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex: cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1
- chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex: cb593cb1da27f83de06925d4bd3b02a64386f88d
- chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex: a929412e3ed8784163d6fd3101c468d518a836a3
- chapters/pl/linear_algebra/08-odwzorowania-wieloliniowe.tex: 54e1301ee07faa6487020d5dc782dd4ab7f96266
- chapters/pl/mathematical_analysis_i/24-twierdzenie-taylora.tex: 03c805050d997f7be0ed0976e51a13b12e5ef838
- chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex: d59f49a4be995e49ad0414898c1f0ba57d5d4f52
- chapters/pl/mathematical_analysis_ii/07-algebry-banacha-i-szereg-neumanna.tex: 13e140daaaa524211beae9b4283cf534bfff0951
- chapters/pl/mathematical_analysis_ii/17-pochodne-wyzszych-rzedow.tex: 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0
- chapters/pl/mathematical_analysis_ii/18-twierdzenie-taylora.tex: 2b379ccb347a4134b74dba32e96bb8d3051a77ab
- chapters/pl/mathematical_analysis_ii/20-ekstrema-swobodne-i-wypuklosc.tex: 143531a9e67d455726f1647c4b9876e46f5cc620
- chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex: 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4
- chapters/pl/mathematical_analysis_ii/22-twierdzenie-o-funkcji-uwiklanej.tex: 890b2949ba6395aca7c68f1b2f55249ee5c568b5
- chapters/pl/mathematical_analysis_ii/26-ekstrema-zwiazane.tex: e792f0da26ad9484ec2c053e6c8bc79c9a08817b

## Formalizacja

E3/DG-01 na docelowym blobie w czterech rejestrach, CI/PDF PASS. Zachowane historyczne pola snapshot i status S (nie wnioskować o pełnym grafie zależności niejawnych). Bez ponownego audytu matematycznego i bez kompilacji niezwiązanych książek. Rejestry uzgodniono z bieżącą bazą, nie nadpisano zmian innych skryptów.
