# AP-01–04 — konsolidacja odsyłaczy, partia 10

AP-owner; odczyty z ITER6, nie atomowa migawka HEAD. Odczytano AGENTS.md (601eb2ded9c7e0ab844e288344be7981eaf09d8a), standardy, plan globalny i lokalny, katalog, inwentaryzację i raporty partii 1–3 oraz 9. Ponownie odczytano 21 źródeł z historycznymi trafieniami; liczba i wiersze wszystkich 82 trafień zgodne z raportami. Nie powtarzano skanu 739 ścieżek ani odebranych audytów. Pełne drzewo, niejawne zależności i produkcyjny resolver nadal otwarte.

## Mapa celów
Preflight: [93 historyczne etykiety → 82 cele](2026-12-11-AP-AP-01-04-preflight.md), blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b. Ponowne parsowanie tabeli 93 wiersze, 82 różne cele. Dokładna równość zbioru kwalifikowanych etykiet w czterech szkicach: 82/82, zero braków, nadmiarów i powtórzeń.
- AP-01 13, e0974bbc289820c3216f0faab4aed2cafee16980
- AP-02 23, c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2
- AP-03 21, f7133b7e397bb7b89803a5bab26edabecd6bc4c8
- AP-04 25, 08100bd80c16b99293482dd887bcdd63bc923ead

## Wszystkie wystąpienia
Wiersz źródła → kwalifikowany cel (powtarzające się wystąpienia pogrupowano; R=ref, Q=atlasref, X=ref z importem AA-). Historyczne argumenty różne od końcowej etykiety podano w nawiasach. Skróty 1/2/3/4 oznaczają AP-01/02/03/04, nie numery rozdziałów źródłowych.

| Źródło i blob | Wiersze, mechanizm i cele |
|---|---|
| AA-12 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e | R548,594,646→2::aa:lem:local-ideal-membership; R755→2::aa:tw:localization-at-prime; R759→2::aa:tw:localization-residue-field; R857→2::aa:def:localization |
| AA-13 8745f0b833ee65bba44655ce8f905f966d85a425 | R33→3::aa:tw:noetherian-acc; R125→2::aa:lem:local-ideal-membership; R247→3::aa:lem:noether-submodules-free; Q278→3::aa:tw:hilbert-basis (ALG-01::tw:hilbert-basis); R394→3::aa:tw:noether-submodules-fg; R474→1::aa:tw:radical-ideal |
| AA-14 d84ca5e5115dc8455d5a306845e085b260f85e7e | R91→4::aa:lem:artin-quotient; R276,655→4::aa:tw:jacobson-unit-criterion; R399→4::aa:tw:artin-local-product; R464→4::aa:tw:artin-jacobson-nilpotent; R466→4::aa:wn:artin-semisimple-quotient; R495→4::aa:lem:artin-mod-over-fields; R540,713→4::aa:tw:local-nonunits; R603→4::aa:wn:nakayama-submodule; R723→4::aa:tw:nakayama-minimal-generators |
| AA-23 c9487f8c6e9945cf403329eded4de3bfe7cf4785 | R168→2::aa:tw:prime-local-correspondence; R191→2::aa:def:localization; R223→2::aa:lem:local-ideal-membership; R257,271→2::aa:tw:prime-local-correspondence (aa:tw:krull-localization-primes) |
| AA-24 dbdd0982e9f48fe6bb11ab5f34a2d2bb7baf9320 | R310→2::aa:tw:prime-local-correspondence (aa:tw:krull-localization-primes) |
| ALG-01 4ec44141b30fb14f5920038d2b1f2737068cef99 | Q291→1::aa:tw:radical-intersection-primes; Q533→3::aa:tw:hilbert-basis; R605,1124→3::aa:tw:noetherian-acc (lem:acc); R642→3::aa:tw:hilbert-basis (tw:hilbert-basis); R1159→3::lem:maximal-exists |
| ALG-03 0c592cd50458d9d4b24101e242012de536a46bf3 | Q57→2::aa:def:localization; Q132→4::aa:tw:nakayama-minimal-generators |
| ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52 | Q34→2::aa:tw:localization-universal; R105→2::aa:def:localization (def:loc); R462,774,805,4732→2::tw:loc-exact; R559→4::aa:tw:nakayama-local (lem:nakayama); R1448→4::aa:tw:nakayama-minimal-generators (wn:generatory-local); R1929→2::aa:tw:prime-local-correspondence (tw:idealy-loc); R4802→2::tw:affine-cech-exact |
| ALG-11 93aa8bd601ce0de241ef7d63188e5ee7eb4566fc | Q721,1576→1::aa:tw:radical-intersection-primes; Q1480,1672→3::aa:tw:noether-localizations; Q2016→3::aa:tw:hilbert-basis |
| ALG-13 104fae206491b106ef95928a1fb2da6f3437c015 | Q10→2::tw:affine-cech-exact; Q207,420,1521→2::tw:loc-exact; Q812→3::aa:tw:noether-submodules-fg |
| ALG-14 5aa20bdc9769ea8718a03cf9e0032174356484ee | Q1047→2::tw:affine-cech-exact; Q2205→3::aa:tw:hilbert-basis; Q2228,2279→3::aa:tw:noether-submodules-fg; Q2749→2::tw:loc-exact |
| ALG-17 6def4b4e114f9f66318fe819943bca4063ad07af | Q14→4::aa:tw:nakayama-minimal-generators; Q176→2::aa:tw:prime-local-correspondence (AA-23::aa:tw:krull-localization-primes); Q289→3::aa:tw:hilbert-basis; Q298→3::aa:tw:noether-submodules-fg; Q449→4::aa:tw:nakayama-jacobson-general; Q808→1::aa:tw:radical-intersection-primes; Q857→1::aa:def:ideal-radical |
| ALG-18 974c9e0b9f9134f498789319f0b907cd36e4335d | Q460→4::aa:tw:nakayama-minimal-generators |
| ALG-21 a662663f7a7bdba2b60d75cf179a439001e70709 | Q4829→3::aa:tw:hilbert-basis (ALG-01::tw:hilbert-basis) |
| ALG-22 eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31 | Q1886→4::aa:tw:nakayama-local (ALG-04::lem:nakayama) |
| ALG-24 a882b4e434f2489d6eaab7e4a839c5bb09291572 | Q216→3::aa:tw:hilbert-basis |
| DA-02 09464c8b705e81122d1f1557e03821d7f0276077 | X128→1::aa:def:ideal-radical; X145→1::aa:tw:radical-ideal; X179→1::aa:prz:radical-examples; X189→2::aa:def:localization |
| DA-10 e4c376aaec2144df516310bf939f1e5b5745a743 | X468→2::aa:tw:localization-saturation |
| KAT-02 d883170c31e4e15c72bbda1d25a9d29e751eeb79 | Q114→2::aa:tw:localization-universal |
| KAT-03 e0042d9d2febf248d7891f9baa1c531ee3cd56bf | Q159→1::ga:def:prime-spectrum |
| KAT-09 ba29509af0b6b3ddb744922bf92aff007e098100 | Q154 (AA-12::aa:tw:localization-universal) i Q154 (ALG-04::tw:loc-up)→2::aa:tw:localization-universal |

Razem AA 29, ALG 44, DA 5, KAT 4; R 41, Q 36, X 5. Wiersz KAT-09 liczy dwa odrębne makra. To mapa projektowa, nie dowód rozwiązywania przez produkcyjny resolver. R oznacza lokalność w starym tomie, nie koniecznie w tym samym rozdziale. Przy wycięciu duplikatów nie przenosić automatycznie każdego makra: odsyłacze wewnątrz zachowanego fragmentu AP pozostają lokalne, zachowany fragment AA/ALG wymaga przekierowania międzytomowego, odsyłacz w usuniętym duplikacie nie wymaga przepisywania. W szczególności AA-13 R247 i R474 pozostają poza pierwszą partią; AA-23 R257/271 i AA-24 R310 wymagają zachowania porządkowej wersji odpowiedniości. Nie rozstrzygano jeszcze końcowych granic AA/ALG.

## Odsyłacze w szkicach
44 wystąpienia: 13 atlasref, 31 ref. Spośród ref trzy jawnie między rozdziałami AP: AP-02 w.9→AP-01::aa:def:multiplicative-set, AP-03 w.518→AP-02::aa:lem:local-ideal-membership, AP-04 w.99→AP-02::aa:def:local-ring. Pozostałe ref wymagają zwykłego rozwiązywania w jednym masterze AP. Szczególne odsyłacze AP-02 w.182→KAT-09 i AP-01 w.346→KAT-03 sprawdzić pod kątem cykli lekturowych/dowodowych, nie uznać samego cyklu tematycznego za błąd.

## Aliasy i importy (projekt, bez zmian)
Pięć istniejących aliasów źródłowych DA z preflight odpowiada pięciu X; nie doliczać ich jako nowych wystąpień. Przepiąć bezpośrednio do AP-01 (trzy pierwsze DA-02) i AP-02 (DA-02 lokalizacja oraz DA-10 nasycenie). 93 historyczne kwalifikowane identyfikatory wymagają zachowania osiągalności (bez łańcuchów i kolizji z właścicielami). Aktualna konfiguracja aliasów i komplet testów do osobnego uzgodnienia, nie nadano PASS.

Odczytano sześć aktualnych masterów: AA 74f24409aed65e59b2a675b3b8487335a73df945 (xr-hyper, import DA i reprezentacji); DA f9df7387a52ca9df717deee024b679c92d00e50b (xr-hyper, w.18 externaldocument[AA-]{abstract_algebra}, zachować dla innych wyników AA); ALG I 4b53e1a6da945504541c25db0d8f26d692e4ba0b; ALG II 6a14442cc55aa21d4c6f56bfe58bb89db6bf5341; ALG III e886700623e350b65ac1c240f0cab0523dce0cf6; KAT f761e9a32b4639eeda59b82fcd64a6c4b777656c. ALG I/II brak bezpośrednich deklaracji externaldocument w masterach; ALG III i KAT mają providecommand atlasref z tekstem drugiego argumentu. To nie kontrola przechodnich preambuł. W DA rozważyć odrębny prefiks AP- i zmianę pięciu ref, bez usuwania importu AA; przed zmianą sprawdzić workflow, aux i kolejność kompilacji, nie zakładać że alias aplikacji tworzy etykietę LaTeX. Nie zmieniano masterów ani źródeł.

Otwarte: aktualizacja konfiguracji aliasów, importerów, testów i manifestów; uzgodnienie właścicieli AA/ALG/AP; kontrola zmian HEAD i pełnego drzewa; produkcyjny resolver, aktywacja, CI/PDF. Brak wykonawczego checkoutu; bez formalnego PASS. Następnie uzgodnienie aktualnych aliasów i importów wraz z testami regresji, bez edycji aktywnych AA/ALG przed uzgodnieniem przydziałów.
