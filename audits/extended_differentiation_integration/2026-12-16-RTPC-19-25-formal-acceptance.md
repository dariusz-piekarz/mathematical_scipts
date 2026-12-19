# RTPC-19–25 — wspólny formalny odbiór E3/DG-01 (16.12.2026)

Baza produkcyjna 6bae398aab3e04eeb5656b06fd39ebf1f3bfee9e. Poprzedni odbiór RTPC-18/26: bbfeff4db3c05c010040fdce7e28b71bb3e43baf; jedyny późniejszy commit dotyczy dokumentu planu DG. Nie powtarzano matematyki, stabilizacji, kompilacji, resolvera ani zewnętrznych skryptów.

## Technika

[Izolowany CI/PDF + resolver 49635114186](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49635114186) — oba joby zakończone success, kandydat 45a3d265551fcae6d1843aa4e3de07ec82d55ec9, wykonawczy ref e7044af117c6fe001268c79bb9028dd543b5f6af. PDF 400 stron, artefakt 16924574204; SHA256 acf120e2b611419be3bd69a900100e706093295f96e1e5b4a62f977377e65151; wszystkie 13/13 sum kontrolnych zgodne, labels-before i labels-final zgodne, końcowe logi bez blokad. Wcześniejszy odbiór wykazał zgodność 111/111 rzeczywistych wejść kompilacji z ITER6 po wstawieniu RTPC-18; wszystkie siedem bieżących blobów to dokładne wejścia FLS. Bieżące zmiany po tym odbiorze wyłącznie formalizacja RTPC-18/26, nieaktywne archiwum DG i plan DG. Oględziny poglądowe wszystkich stron fizycznych 220–294: 74 strony rozdziałów oraz karta części VII (228). Rysunki RTPC-19/20 widoczne, brak dostrzeżonych defektów składu; poprawki overfull RTPC-21/22 nie wykazują wcześniejszych blokad.

Resolver job 152866528631, artefakt 16925072079: self-test PASS, kontrakt 73/73, regresje 3/3; scoped-pr RTPC, 29 rozdziałów i 478 dokumentów w zakresie jawnym, 0 blokad referencji/terminologii; na przypiętym kandydacie 28674/28674 odsyłaczy rozpoznanych. Zmiany aliasów po przypięciu dotyczyły ALG/AP/CAT/KAT, nie RTPC; wynik wykorzystano zakresowo, nie jako nowy globalny resolver. Nie domyka S ani ukrytego grafu.

## Rozliczenie siedmiu rozdziałów

| RTPC | R3/S3 osobno | Teoria | Dowody | Przykłady | PDF (fizyczne) |
|---|---:|---:|---:|---:|---|
| 19 | 14/14 | 6/6 | 6/6 | 8/8 | 220–227 |
| 20 | 20/20 | 12/12 | 11/11 | 8/8 | 229–240 |
| 21 | 23/23 | 19/19 | 16/16 | 4/4 | 241–252 |
| 22 | 23/23 | 21/21 | 12/12 | 2/2 | 253–268 |
| 23 | 15/15 | 13/13 | 11/11 | 2/2 | 269–279 |
| 24 | 7/7 | 6/6 | 4/4 | 1/1 | 280–284 |
| 25 | 17/17 | 13/13 | 10/10 | 4/4 | 285–294 |
| Suma | 119/119 | 90/90 | 70/70 | 29/29 | 74 strony + karta części |

### RTPC-19

Źródło: `chapters/pl/extended_differentiation_integration/19-granice-calek-i-pochodnych.tex` — `9c878afbe70cc4627ebc060a180fc1e88970bf43`. 3/3 sekcji, R3/S3 osobno 14/14, teoria 6/6 (2+1), dowody 6/6, przykłady 8/8 (6 oznaczonych i 2 w tekście ciągłym) (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-13-RTPC-19-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-19-stabilization-2-and-skeptical.md

Rozliczenie delty: RTPC-17: dziewięć korekt weak-star, bez zmiany pochodnych. RTPC-21: jedyny jawny cel thm:riemann-existence15a ma identyczną deklarację, hipotezy i tezę; nowe dowody źródłowo odebrane, korekta składu nie dotyczy twierdzenia.

Zależności (10/10 uzgodnionych):
- chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex: 4b9c0d0e64d07e895df55dee35619bfa91183783
- chapters/pl/mathematical_analysis_i/22-twierdzenia-o-wartosci-sredniej.tex: 7144941f847ae2510419857f52b5ae1d08f55477
- chapters/pl/mathematical_analysis_i/29-funkcje-pierwotne.tex: c690b2584807b5334879c991ad420415ebd14230
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/mathematical_analysis_ii/10-ciaglosc-rozniczkowanie-i-calkowanie-granic.tex: 4cf7afad74fe86e2e1f73027804d0535611920ad
- chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex: 8616b2a5f08b3069255c4002af7d06c8ef7041bf
- chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex: c016a7c4af92e562c6342eb07da4f1d85dc66d78
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex: 72208e8feab3dc4efc91b63307376c4ea37b93b6 → cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1
- chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex: dafe32ff3c4c72efd46255533518a5ead7933b97 → 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3

### RTPC-20

Źródło: `chapters/pl/extended_differentiation_integration/20-funkcje-pierwotne.tex` — `a714c6d9618d9ee7cbe2677e0b4502c53abd27f0`. 9/9 sekcji, R3/S3 osobno 20/20, teoria 12/12 (2+1), dowody 11/11, przykłady 8/8 (6 oznaczonych i 2 w tekście ciągłym) (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-13-RTPC-20-skeptical-and-handoff.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-20-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-20-stabilization-2.md

Rozliczenie delty: RTPC-17: wyłącznie nazewnictwo weak-star. RTPC-18: dodanie odrębnej sekcji 7, elementy użyte przez Volterrę (Taylor, różniczkowanie) niezmienione. RTPC-22: tylko odesłanie do rozdziału sec:integral-vector15b; tytuł, etykieta i zakres zachowane. REVIEW integral-domain rozliczony w 2026-12-14-RTPC-22-technical-handoff.md (3a04514).

Zależności (12/12 uzgodnionych):
- chapters/pl/mathematical_analysis_i/22-twierdzenia-o-wartosci-sredniej.tex: 7144941f847ae2510419857f52b5ae1d08f55477
- chapters/pl/mathematical_analysis_i/29-funkcje-pierwotne.tex: c690b2584807b5334879c991ad420415ebd14230
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex: 8616b2a5f08b3069255c4002af7d06c8ef7041bf
- chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex: c016a7c4af92e562c6342eb07da4f1d85dc66d78
- chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex: b8c84a3e028fb7c30ce85930f621a234f9e65851
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex: 9341c0b1629f30630e736782dd10edd5a5bb6bdc
- chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex: 72208e8feab3dc4efc91b63307376c4ea37b93b6 → cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1
- chapters/pl/extended_differentiation_integration/18-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex: 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df → 37b9ebbc44dd238251197da39f16e716646c870a
- chapters/pl/extended_differentiation_integration/19-granice-calek-i-pochodnych.tex: 9c878afbe70cc4627ebc060a180fc1e88970bf43
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: 94417400b0fcad227a04be0c1ed4be4e743748a7 → 0fd7a8e40ecd2149f495e405b1580a33b9b29aff

### RTPC-21

Źródło: `chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex` — `0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3`. 4/4 sekcji, R3/S3 osobno 23/23, teoria 19/19 (2+1), dowody 16/16, przykłady 4/4 (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-13-RTPC-21-skeptical-and-handoff.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-21-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-21-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-21-22-overfull-repair.md

Rozliczenie delty: RTPC-17: zmiana terminologiczna. RTPC-22: dwie zapowiedzi rozdziału sec:integral-vector15b, zgodny tytuł i zakres. Własne źródło: db2855d8 → 912d8a0c (pięć korekt AF→FA), → 0c7bc3f9 (overfull, rozbicie tej samej nierówności Leibniza). Aktualny resolver i PDF PASS.

Zależności (12/12 uzgodnionych):
- chapters/pl/functional_analysis/03-sieci-struktura-jednostajna-i-zupelnosc.tex: 0e579febde01c95ee8d0c2779d3d6bfb6498c414
- chapters/pl/functional_analysis/05-przestrzenie-lokalnie-wypukle-i-seminormy.tex: f2036e58a51c604c23a2a0d144770ba030181445
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex: b274553bd95a29c9ef8ee594b1460a25a1951c81
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex: 4ffef9134b31be75daf4d26c07d4baf70ab90448
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b
- chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex: 72208e8feab3dc4efc91b63307376c4ea37b93b6 → cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: 94417400b0fcad227a04be0c1ed4be4e743748a7 → 0fd7a8e40ecd2149f495e405b1580a33b9b29aff
- chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex: 8616b2a5f08b3069255c4002af7d06c8ef7041bf
- chapters/pl/mathematical_analysis_ii/32-calki-zalezne-od-parametrow.tex: c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7
- chapters/pl/extended_differentiation_integration/20-funkcje-pierwotne.tex: a714c6d9618d9ee7cbe2677e0b4502c53abd27f0

### RTPC-22

Źródło: `chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex` — `0fd7a8e40ecd2149f495e405b1580a33b9b29aff`. 3/3 sekcji, R3/S3 osobno 23/23, teoria 21/21 (2+1), dowody 12/12, przykłady 2/2 (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-13-RTPC-22-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-13-RTPC-22-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-22-skeptical-and-technical.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-22-technical-handoff.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-21-22-overfull-repair.md

Rozliczenie delty: RTPC-21: tylko typografia nierówności Leibniza, odsyłacze do definicji całki Riemanna i twierdzenia o istnieniu bez zmian. RTPC-27: tekstowa zapowiedź ogólnej teorii wariacji pozostaje adekwatna; bez korzystania z nowych hipotez. Własny blob abae741b → 0fd7a8e4: wyłącznie dwa rozbicia wzorów, bez zmian matematyki. Kontrakty AF-15B 49237079957 PASS; końcowy PDF bez wcześniejszych overfull.

Zależności (13/13 uzgodnionych):
- chapters/pl/measure_theory/01-rodziny-zbiorow-i-przestrzenie-mierzalne.tex: 9bf638e425995a6a6863dfc5656dd1c419e670ae
- chapters/pl/measure_theory/02-miary-i-ich-podstawowe-wlasnosci.tex: 7eb4751ce38e55a5cbc8f2c796fe4ca0b1b20e7c
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2
- chapters/pl/measure_theory/06-funkcje-mierzalne-i-ich-aproksymacja.tex: 7cc4bf6e9b3bdbd04c8ec25a93e9d764ac52a696
- chapters/pl/measure_theory/07-konstrukcja-calki-lebesguea.tex: f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b
- chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex: f19810777ce1c0780a1ccb53636b76199a9ffa0f
- chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex: c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex: a929412e3ed8784163d6fd3101c468d518a836a3
- chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex: 912d8a0c984a5cd26ad2ff247aed9d5e6096880c → 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3
- chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex: 26038f358a3986106ad07d8e01cd93aa7a4ea137 → 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77

### RTPC-23

Źródło: `chapters/pl/extended_differentiation_integration/23-birkhoff.tex` — `39db9c77e4311609e37f6a24a9940400621965af`. 7/7 sekcji, R3/S3 osobno 15/15, teoria 13/13 (2+1), dowody 11/11, przykłady 2/2 (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-14-RTPC-23-skeptical-and-handoff.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-23-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-23-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-21-22-overfull-repair.md

Rozliczenie delty: RTPC-21/22: wyłącznie zaakceptowane rozbicia wzorów. RTPC-27: odczyt zmienionych deklaracji thm:birkhoff-vector-measure15b, prop:birkhoff-seminorm15b, ex:pettis-infinite-variation15b, rtpc:ex:ell2-exact-semivariation: doprecyzowane typy, indeksy i hipotezy kontekstu skończonej zupełnej dodatniej miary, zachowane wzory, postaci miar i wnioski. Zgodne z zastosowaniami w RTPC-23; bez ponawiania dowodów odebranego RTPC-27.

Zależności (4/4 uzgodnionych):
- chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex: 912d8a0c984a5cd26ad2ff247aed9d5e6096880c → 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: abae741bd98819c52b65116c024aacadcc3ec179 → 0fd7a8e40ecd2149f495e405b1580a33b9b29aff
- chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex: 26038f358a3986106ad07d8e01cd93aa7a4ea137 → 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b

### RTPC-24

Źródło: `chapters/pl/extended_differentiation_integration/24-dunford.tex` — `46d373f8d6d110f224173456cf8a666173ca177d`. 4/4 sekcji, R3/S3 osobno 7/7, teoria 6/6 (2+1), dowody 4/4, przykłady 1/1 (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-14-RTPC-24-skeptical-review.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-24-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-24-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-24-technical-handoff.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-21-22-overfull-repair.md

Rozliczenie delty: RTPC-22: typografia. RTPC-25: odczyt def:pettis15b — jawna dodatniość, skalaryzacje Dunforda, reprezentacja każdego zbioru, przypadek pusty i separacja; ta sama definicja i konsekwencja osadzenia w X. Własny blob 7201e4ca → 46d373f8: dwie korekty terminologii weak-star, zachowane etykiety, odsyłacze, środowiska.

Zależności (7/7 uzgodnionych):
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: abae741bd98819c52b65116c024aacadcc3ec179 → 0fd7a8e40ecd2149f495e405b1580a33b9b29aff
- chapters/pl/extended_differentiation_integration/25-pettis.tex: 4100dca7cabb80c9a728968c61f052751404ee92 → 88cbd3ebd86ad248036ba46e53c5c93a6ec53868
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex: cb593cb1da27f83de06925d4bd3b02a64386f88d
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b
- chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex: c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5

### RTPC-25

Źródło: `chapters/pl/extended_differentiation_integration/25-pettis.tex` — `88cbd3ebd86ad248036ba46e53c5c93a6ec53868`. 8/8 sekcji, R3/S3 osobno 17/17, teoria 13/13 (2+1), dowody 10/10, przykłady 4/4 (1+1); CI/PDF PASS.

Dowody merytoryczne:
- audits/extended_differentiation_integration/2026-12-14-RTPC-25-skeptical-review.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-25-stabilization-1.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-25-stabilization-2.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-25-technical-handoff.md
- audits/extended_differentiation_integration/2026-12-14-RTPC-21-22-overfull-repair.md

Rozliczenie delty: RTPC-22: typografia. RTPC-24, FA-08/09/26: wyłącznie kontekstowa terminologia weak-star, bez zmiany twierdzeń o dualu, Alaoglu, refleksywności, module wypukłości ani Milmana–Pettisa. RTPC-27: thm:pettis-vector-measure15b doprecyzowano założenia, typ P_A, definicję absolutnej ciągłości; nie zmieniono normowej addytywności i zbieżności bezwarunkowej użytej w rozdziale. Własny blob 22d44e73 → 88cbd3eb: wyłącznie przywrócenie literału liniowości; AF-15B 49266564239 PASS.

Zależności (11/11 uzgodnionych):
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: abae741bd98819c52b65116c024aacadcc3ec179 → 0fd7a8e40ecd2149f495e405b1580a33b9b29aff
- chapters/pl/extended_differentiation_integration/23-birkhoff.tex: 39db9c77e4311609e37f6a24a9940400621965af
- chapters/pl/extended_differentiation_integration/24-dunford.tex: 7201e4ca5cf8dcc6a5eb490ae9d1f1e7dca43a49 → 46d373f8d6d110f224173456cf8a666173ca177d
- chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex: 26038f358a3986106ad07d8e01cd93aa7a4ea137 → 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/08-pary-dualne-i-topologie-slabe.tex: a3687572d42483b0e41aa927eada135631e29bf7 → 67410e35c027ac20b360fe4f11a54a8a2122ae73
- chapters/pl/functional_analysis/09-banach-alaoglu-krein-milman-i-topologia-mackeya.tex: d9c3b3e3044908f4b2e860025fb440e036929673 → 2a631405cb1440018041234409f45e69b244626e
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex: a929412e3ed8784163d6fd3101c468d518a836a3
- chapters/pl/functional_analysis/26-geometria-przestrzeni-banacha-refleksywnosc-i-zwartosc-slaba.tex: fc0bf7b8bb0ef7dbb70a41fa44e70e0701399636 → 0d8b965ae3588ef241754e087e9ef11ff96c09e9
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b

Formalizacja: E3/DG-01 i CI/PDF PASS w czterech rejestrach na wskazanych aktualnych blobach; wszystkie niezwiązane wpisy i historyczne pola snapshot zachowane. Status S niezmieniony. Nie wnioskować o pełnym grafie zależności niejawnych ani o aktualności innych skryptów.
