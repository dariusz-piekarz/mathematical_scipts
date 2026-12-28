# DT — globalny odbiór końcowy (26/26)

## Zakres i dowody merytoryczne
Historyczny wspólny punkt odniesienia DG-01/E3: `59a899415a99d02b7aadf1595dee228c14a0aa0f`. Nie powtarzano stabilizacji ani pełnych audytów niezmienionych dowodów. Naprawy R3/S3 oraz jednorazowe lokalne rewalidacje zmienionych sformułowań, odpowiednich dowodów i przykładów rozliczono zgodnie z §4.1a i §5.1 AGENTS.md. 14 raportów jednostkowych zawiera 533 jednostki (516 etykietowanych, 17 bez etykiet); sprawdzono zgodność wszystkich 26 aktualnych blobów, pokrycie etykiet oraz kontekst. Zachowano 537 etykiet, 302 środowiska dowodów i 125 przykładów. Siedem raportów napraw opisuje konkretne zmiany w hipotezach, typach, notacji, całkach i przypadkach brzegowych. Nie przypisujemy tej procedurze statusu nowego niezależnego audytu 2+1. Jawny zewnętrzny wynik Hörmandera (1958, tw. 1, s. 556) pozostaje zewnętrzny, nie jest przedstawiany jako dowód własny.

Źródła: `6d5dd7f3423450f67dfcce73d05bb0cb46300d52` (drzewo `40e8a88a0a26b613dbd619c1158dca4cb5bec0be`).
Końcowe żądanie wąskiej kompilacji: `3c3efc9f34a1644970a805fba114a23485e79127` (drzewo `385e84de194c1027064fb48ebe4507a62c724387`), bez zmian źródeł.

## Spójność zależności
59 kwalifikowanych odsyłaczy, 32 różne zewnętrzne cele oraz 3 importowane cele AF: pojedyncze rozstrzygnięcie każdego na starym i aktualnym źródle. 22 sformułowania identyczne, 13 różnic odczytano semantycznie: AA-18 doprecyzowanie typu jednoznacznego izomorfizmu; AM2-12 typy algebry/sprzężenia; GMT04 normalizacja c_k=1/κ_k=v_k 2^{-k}; GMT10/11 migracja właściwych twierdzeń; ME16/21 jawne argumenty całek i ciała; PDE03 tytuły/terminologia, PDE07 typy funkcji testowych i j, rozszerzenie twierdzenia Weyla na d≥1 bez dodatkowej hipotezy, PDE08 terminologia; AF10 tytuł. Nie zmieniono wniosków wykorzystywanych przez DT. Poniżej przypięte aktualne bloby celów (odczyt różnic nie oznacza odbioru innych tomów).

- AA-18::aa:tw:tensor-universal current ['chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex']; statement_equal False blob 5bf65800d31da64c174159418d994a9b58e75e5d
- AM2-12::ma2:thm:approx-stone-complex current ['chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex']; statement_equal False blob 4c045857c6b12f5ae86d896cf9a75e273532003b
- FA-11::thm:open-mapping11 current ['chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex']; statement_equal True blob 6179d90e37935fc78cbf6eb98526d7e38c069fcc
- GMT-04::rem:hausdorff-convention-26 current ['chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex']; statement_equal False blob 45c2743fb8e2a5c5d923a31967251b283316c3b2
- GMT-04::thm:hausdorff-lipschitz-26 current ['chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex']; statement_equal True blob 45c2743fb8e2a5c5d923a31967251b283316c3b2
- GMT-10::thm:immersion-area-28 current ['chapters/pl/geometric_measure_theory/10-wzor-na-pole-powierzchni-i-krotnosci.tex']; statement_equal True blob c744356fe3c0a4e5af7ec9904f345ffd59fa59c7
- GMT-11::cor:coarea-level-28 current ['chapters/pl/geometric_measure_theory/11-wzor-koobszaru-i-calkowanie-po-wloknach.tex']; statement_equal True blob bd83f0556abb28e3d97d87b42dfd28deb582c9d8
- GT-04::thm:topog-koncowa-uniwersalnosc current ['chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex']; statement_equal True blob e162fba49d7936671995f4e2fd29056fbc1a926d
- GT-07::thm:topog-zwartosc-sieci current ['chapters/pl/general_topology/07-zwartosc.tex']; statement_equal True blob 022c8d566dbd24d5f536e9b3008e39aff04cc497
- KAT-08::def:colimit current ['chapters/pl/category_theory/08-granice-i-kogranice-wspolna-teoria-konstrukcji.tex']; statement_equal True blob f67f1ae941433aecec182fe925fa5907bec2eafc
- KAT-09::cat:ex:tensor-rep current ['chapters/pl/category_theory/09-wlasnosci-uniwersalne-jako-reprezentowanie-funktorow.tex']; statement_equal True blob ba29509af0b6b3ddb744922bf92aff007e098100
- LA-10::thm:lin10-istnienie current ['chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex']; statement_equal True blob 4914539f93225e5a5af56eb6e6d122787408a420
- ME-10::thm:cc-in-lp-10 current ['chapters/pl/measure_theory/10-regularnosc-funkcji-mierzalnych-i-aproksymacja-funkcjami-ciaglymi.tex']; statement_equal True blob 9474f350e59a763f0a9b26b89580c13feafd4501
- ME-14::thm:translation-lp-14 current ['chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex']; statement_equal True blob 352c6ee2ac2642cc234614baeca3f0ff19c360ff
- ME-16::thm:complex-variation-16 current ['chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex']; statement_equal False blob 9dcf0faae0f8ca8543f836886b0ba9bc9f2f3821
- ME-16::thm:density-variation-16 current ['chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex']; statement_equal False blob 9dcf0faae0f8ca8543f836886b0ba9bc9f2f3821
- ME-21::cor:measures-separate-21 current ['chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex']; statement_equal False blob 9f219d4462f70a91f8f366b125c2c8ff21ea5954
- ME-21::lem:density-cc-c0-21 current ['chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex']; statement_equal True blob 9f219d4462f70a91f8f366b125c2c8ff21ea5954
- ME-21::thm:riesz-complex-21 current ['chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex']; statement_equal False blob 9f219d4462f70a91f8f366b125c2c8ff21ea5954
- PDE-03::sec:pde3-green current ['chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex']; statement_equal False blob 888b0d1869bb7a8224246e7cb703c3467818d584
- PDE-07::def:pde7-derivative current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal True blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::def:pde7-distribution current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal False blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::def:pde7-test current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal False blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::thm:pde7-heat current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal True blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::thm:pde7-jump current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal False blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::thm:pde7-mollify current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal True blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-07::thm:pde7-weyl current ['chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex']; statement_equal False blob d52137a6e5a33c2869c12736d98c152abbe30ae9
- PDE-08::def:pde8-distFT current ['chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex']; statement_equal False blob 4deea8b64c90a25428c56eb2e63ad1153f4d42c0
- PDE-08::def:pde8-schwartz current ['chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex']; statement_equal True blob 4deea8b64c90a25428c56eb2e63ad1153f4d42c0
- PDE-08::def:pde8-tempered current ['chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex']; statement_equal False blob 4deea8b64c90a25428c56eb2e63ad1153f4d42c0
- PDE-08::prop:pde8-RL current ['chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex']; statement_equal True blob 4deea8b64c90a25428c56eb2e63ad1153f4d42c0
- PDE-08::thm:pde8-inversion current ['chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex']; statement_equal True blob 4deea8b64c90a25428c56eb2e63ad1153f4d42c0
- AF-import::cor:frechet-barrelled current ['chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex']; statement_equal True blob 1e811217f5f51b0c079a8e6567f06481d2c14cdf
- AF-import::thm:banach-steinhaus-lcs current ['chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex']; statement_equal False blob 1e811217f5f51b0c079a8e6567f06481d2c14cdf
- AF-import::thm:point-closed-subspace current ['chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex']; statement_equal True blob e225bc4cda99b5cad313d5f36836cb4d8e0ab46e

## Odbiór techniczny i PDF
8/8 przebiegów źródłowych SUCCESS: canonical 52251686501, integracja DT/HA 52251686551, notacja 52251686370, terminologia 52251686512, router 52251686641, mapy 52251686406, zwartość ciągowa 52251686444, grading 52251686377. Aktualne lokalne bramki foundations obu układów PASS, restructure 8/8 PASS, split active_pass. Końcowy wąski workflow [52251800058](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52251800058) SUCCESS (jedynie kontekst AUX AF i tom DT); 26 sekcji TOC; bramka logów bez ostrzeżeń overfull, niezdefiniowanych odsyłaczy lub brakujących glifów.

Artefakt 18031149046, ZIP SHA256 `8b0b57583efbc1f9e72d627ed52c2300d2c5665b894adb8e9919f5cdc9416223` zgodny z metadanymi. PDF 265 stron A4, 2 059 710 bajtów, SHA256 `0002f8a6575c1ee8575cbb7f36b1323ff7af53b326da48716c24b4d681e92abc`; przegląd układu 265/265 na arkuszach kontaktowych, powiększenia str. 19, 41, 83, 167, 183, 195, 211, 234, 243, 252, 265. 1108 linków (1100 wewnętrznych z poprawnym celem, 8 zewnętrznych), 154 pozycje zakładek; brak pustych stron i słów poza prostokątem strony. Tytuł „Teoria dystrybucji”. Strony graniczne rozdziałów mogą się pokrywać.

| Rozdział | Aktualny blob | Początek w PDF | Dowody | Przykłady | Raport jednostkowy |
|---|---|---:|---:|---:|---|
| DT-01 | `3fe4e203484eec2742157ad833a903cfc8ae07db` | 5 | 12 | 5 | [2026-12-28-DT-01-03-DK01-pokrycie.md](2026-12-28-DT-01-03-DK01-pokrycie.md) |
| DT-02 | `3bd834cd65541ddc431fefc99b9f41586dad1f4a` | 12 | 12 | 5 | [2026-12-28-DT-01-03-DK01-pokrycie.md](2026-12-28-DT-01-03-DK01-pokrycie.md) |
| DT-03 | `9d01aaac51655cedcfbd3c8d8817ce2821dc31de` | 21 | 12 | 8 | [2026-12-28-DT-01-03-DK01-pokrycie.md](2026-12-28-DT-01-03-DK01-pokrycie.md) |
| DT-04 | `9b9063387be8f61a19ac1aa2b397b077f474863e` | 29 | 11 | 4 | [2026-12-28-DT-04-06-DK01-pokrycie.md](2026-12-28-DT-04-06-DK01-pokrycie.md) |
| DT-05 | `b521fc518974920dbc0c527e2e4594e78ecdeb1d` | 39 | 13 | 9 | [2026-12-28-DT-04-06-DK01-pokrycie.md](2026-12-28-DT-04-06-DK01-pokrycie.md) |
| DT-06 | `b533d2b0c024f439f775dcb5857f092b47ac6efc` | 52 | 7 | 4 | [2026-12-28-DT-04-06-DK01-pokrycie.md](2026-12-28-DT-04-06-DK01-pokrycie.md) |
| DT-07 | `1f7d3e1676b7c90b80aa84a7ba70aba7de953900` | 58 | 14 | 7 | [2026-12-28-DT-07-08-DK01-pokrycie.md](2026-12-28-DT-07-08-DK01-pokrycie.md) |
| DT-08 | `c329245b4ac72f81c61ff603621be8a3e0966305` | 71 | 9 | 6 | [2026-12-28-DT-07-08-DK01-pokrycie.md](2026-12-28-DT-07-08-DK01-pokrycie.md) |
| DT-09 | `f550e353bf6a17024a5a12389b01febf0362fd5f` | 81 | 12 | 3 | [2026-12-28-DT-09-DK01-pokrycie.md](2026-12-28-DT-09-DK01-pokrycie.md) |
| DT-10 | `6919fe8769538cd8b5787b122bcfed4ab179421a` | 90 | 18 | 8 | [2026-12-28-DT-10-11-DK01-pokrycie.md](2026-12-28-DT-10-11-DK01-pokrycie.md) |
| DT-11 | `5eeacfbd1d73fedcd0d9245664d7f780dc5f811a` | 104 | 6 | 1 | [2026-12-28-DT-10-11-DK01-pokrycie.md](2026-12-28-DT-10-11-DK01-pokrycie.md) |
| DT-12 | `92c535c6ee9ed9ccb4642b70d99bebbad56576c4` | 109 | 5 | 1 | [2026-12-28-DT-12-13-DK01-pokrycie.md](2026-12-28-DT-12-13-DK01-pokrycie.md) |
| DT-13 | `3e6abfa7a5ac8db889a4351232286419a6b00755` | 113 | 7 | 1 | [2026-12-28-DT-12-13-DK01-pokrycie.md](2026-12-28-DT-12-13-DK01-pokrycie.md) |
| DT-14 | `c65fa2c4cb04d24588515d987c4d73397c08d034` | 118 | 7 | 1 | [2026-12-28-DT-14-16-DK01-pokrycie.md](2026-12-28-DT-14-16-DK01-pokrycie.md) |
| DT-15 | `50dc3e045d7a9745e60765cab45bc9bba7731b5c` | 124 | 6 | 2 | [2026-12-28-DT-14-16-DK01-pokrycie.md](2026-12-28-DT-14-16-DK01-pokrycie.md) |
| DT-16 | `e750d82d8bf0f1b3cf08ba33a1b63462fd82f523` | 130 | 7 | 2 | [2026-12-28-DT-14-16-DK01-pokrycie.md](2026-12-28-DT-14-16-DK01-pokrycie.md) |
| DT-17 | `e2ae5c1c913722cbe5491cd9de8dd5e06b34b024` | 136 | 19 | 2 | [2026-12-28-DT-17-18-DK01-pokrycie.md](2026-12-28-DT-17-18-DK01-pokrycie.md) |
| DT-18 | `232f10b604a4a10ba6641f93978dacf36ddfcebc` | 151 | 15 | 2 | [2026-12-28-DT-17-18-DK01-pokrycie.md](2026-12-28-DT-17-18-DK01-pokrycie.md) |
| DT-19 | `ac17d9a7fa6fae004265c677b451fa06380e90a1` | 160 | 4 | 3 | [2026-12-28-DT-19-21-DK01-pokrycie.md](2026-12-28-DT-19-21-DK01-pokrycie.md) |
| DT-20 | `9269beb97173fefa39d753ffb801f05b0806d481` | 166 | 7 | 2 | [2026-12-28-DT-19-21-DK01-pokrycie.md](2026-12-28-DT-19-21-DK01-pokrycie.md) |
| DT-21 | `e597b89c8b4a57466090a6fbef57eeee5275a5d1` | 173 | 14 | 2 | [2026-12-28-DT-19-21-DK01-pokrycie.md](2026-12-28-DT-19-21-DK01-pokrycie.md) |
| DT-22 | `ab37eb1d164bf687962f22ab608cf60b55cc6793` | 182 | 14 | 3 | [2026-12-28-DT-22-DK01-pokrycie.md](2026-12-28-DT-22-DK01-pokrycie.md) |
| DT-23 | `ec69357844dfd6cf7d19e8a491a0b038d7442093` | 195 | 16 | 9 | [2026-12-28-DT-23-DK01-pokrycie.md](2026-12-28-DT-23-DK01-pokrycie.md) |
| DT-24 | `776337d748132d2017fe28d1251939c495297724` | 214 | 24 | 16 | [2026-12-28-DT-24-DK01-pokrycie.md](2026-12-28-DT-24-DK01-pokrycie.md) |
| DT-25 | `de74a90350432ba1cf41b75f49877532fc33f37b` | 233 | 15 | 9 | [2026-12-28-DT-25-DK01-pokrycie.md](2026-12-28-DT-25-DK01-pokrycie.md) |
| DT-26 | `736338bc6815a41c7cebc8530dd5a7a89071c245` | 250 | 16 | 10 | [2026-12-28-DT-26-DK01-pokrycie.md](2026-12-28-DT-26-DK01-pokrycie.md) |

**26/26: historyczny DG-01/E3 zachowany po lokalnych rewalidacjach, R3/S3 PASS; globalna spójność i aktualny odbiór techniczny PASS.**
