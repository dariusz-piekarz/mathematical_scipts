# RTPC-26 — formalny odbiór E3/DG-01 (16.12.2026)

Baza produkcyjna do integracji 288a1b24247837b33c366a8324b80e7e28562060. Jedyny nowy commit względem uzgodnionej bazy 204650a6c887be623704037d6c591ffa6b3f64de odzyskuje nieaktywne archiwum DG w sources/pl/differential_geometry_review_2026_12_16; nie zmienia źródeł produkcyjnych ani rejestrów. Rozdział `chapters/pl/extended_differentiation_integration/26-gelfand.tex`, blob docelowy `e1ffa1d80de8b2ad35a55ed10821a7b672377bc7`. 5/5 sekcji, R3 i S3 osobno 12/12, teoria 10/10, dowody 6/6, 2 oznaczonych przykładów; odbiór historyczny i delta, CI/PDF PASS. Matematyki zaakceptowanej wcześniej nie powtarzano. Właściwe raporty:
- audits/extended_differentiation_integration/2026-12-14-RTPC-26-stabilization1.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-26-stabilization2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-26-skeptical.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-26-technical-handoff.md

## Odbiór techniczny i zgodność zakresu

[Przebieg 49635114186](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49635114186) — oba joby completed/success; wykonawczy ref e7044af117c6fe001268c79bb9028dd543b5f6af, walidowany kandydat 45a3d265551fcae6d1843aa4e3de07ec82d55ec9. Artefakt 16924574204, RTPC 400 stron; fizyczne 295–302, 8/8 stron obejrzanych poglądowo; końcowe logi PASS, stabilne etykiety, 13/13 SHA256; SHA256 PDF acf120e2b611419be3bd69a900100e706093295f96e1e5b4a62f977377e65151. Oględziny w formie poglądowych plansz stron; brak zauważonych problemów składu, bez powtarzania audytu treści. Porównanie labels-before / labels-final identyczne. Wszystkie 111 rzeczywistych wejść repozytorium z plików FLS zgodne z aktualną bazą po podstawieniu odebranego RTPC-18. Brak zmian innych producentów AUX. 

Resolver job 152866528631, artefakt 16925072079: 73/73 kontraktów, 3/3 regresji RTPC i self-test PASS; zakres wyłącznie RTPC, 794 dokumenty, 28674/28674 odsyłaczy rozpoznanych, 0 nierozwiązanych/niejednoznacznych na przypiętym kandydacie, 0 blokad referencji i terminologii. Późniejsze zmiany ITER6 obejmują rejestry, obce rozdziały AG/AP oraz katalog i aliasy; zmiana mapy aliasów dotyczy ALG/AP/CAT/KAT, nie RTPC. Wynik nie jest nowym globalnym resolverem ani odbiorem globalnego S; nie przypisuje się późniejszej bazie tych globalnych liczników. 

## Zależności

9/9 aktualnych blobów zgodnych z przekazaniem:
- chapters/pl/extended_differentiation_integration/24-dunford.tex: 46d373f8d6d110f224173456cf8a666173ca177d
- chapters/pl/extended_differentiation_integration/25-pettis.tex: 88cbd3ebd86ad248036ba46e53c5c93a6ec53868
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/08-pary-dualne-i-topologie-slabe.tex: 67410e35c027ac20b360fe4f11a54a8a2122ae73
- chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex: cb593cb1da27f83de06925d4bd3b02a64386f88d
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b
- chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex: c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5

## Formalizacja

E3/DG-01 na docelowym blobie w czterech rejestrach, CI/PDF PASS. Zachowane historyczne pola snapshot i status S (nie wnioskować o pełnym grafie zależności niejawnych). Bez ponownego audytu matematycznego i bez kompilacji niezwiązanych książek. Rejestry uzgodniono z bieżącą bazą, nie nadpisano zmian innych skryptów.
