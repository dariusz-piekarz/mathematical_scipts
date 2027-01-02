# RP4 — Globalny audyt spójności i kompletności tomu IV
29 XII 2026. Zakres: wprowadzenie + RP4-01–40, po osobnych audytach jednostkowych.

## Wynik kontroli globalnej
- 41/41 aktywnych jednostek (40 rozdziałów i wprowadzenie), kolejność P4-00–40 identyczna w katalogu, masterze i manifeście. 1011 jednostek formalnych, 540 własnych dowodów, 206 przykładów i kontrprzykładów; brak środowisk zadań.
- 513/513 odsyłaczy Reader (429 lokalnych i 84 zewnętrzne, 31 zewnętrznych rozdziałów), 429/429 fizycznych odsyłaczy LaTeX, 476 etykiet Reader; brak zduplikowanych etykiet i nierozwiązanych celów. 24 odsyłacze do późniejszych rozdziałów są organizacyjne lub (P4-03→P4-08, lem:uniform-lln) odnoszą się do niezależnego dowodu jednostajnego PWLL w P4-08, który opiera się wyłącznie na P1 i skończonych sieciach; nie jest to cykl dowodowy.
- Przebieg: eksperyment→wiarygodność→decyzje/estymacja→informacja, asymptotyka, testy i przedziały; regresja i modele zależne, wnioskowanie bayesowskie, symulacje i MCMC, bootstrap; metody odporne i nieparametryczne, ANOVA/MANOVA, powtarzane i przyczynowe; U/V i procesy empiryczne, DQM/LAN/Le Cam/GMM, regresja nieparametryczna, PCA/LDA/CCA, przeżycie, brakujące, wysokowymiarowa, modele mieszane/REML/klastry. Odróżniamy identyfikację od estymacji, wyniki dokładne od asymptotycznych, modelową i planową losowość, zwykłą i warunkową niepewność, wnioskowanie klasyczne i bayesowskie oraz niezależność klastrów od niezależności obserwacji.
- Wszystkie 41 blobów mają osobne raporty M/DG-01/E3/S3/R3 z dokładnym zakresem. Po audytach jednostkowych zmieniono wyłącznie skład i rozmieszczenie fragmentów 22, 26 i 27 (overfull i krótkie strony w globalnej diagnostyce), z zapisanym ponownym odbiorem fragmentów; treść twierdzeń, dowodów i obliczeń bez zmian. Standardy 0 unresolved/320. Zewnętrzne zależności wskazane dokładnymi właścicielami i blobami poniżej.
- Wszystkie osiem nowych dedykowanych skryptów regresyjnych RP4-33–40 przeszło ponowne wykonanie po integracji; łącznie 20820 dokładnych i 89105 numerycznych kontroli (regresja nie zastępuje dowodów). Starsze regresje oraz listingi Python rozliczono jednostkowo; listingi Julia sprawdzono statycznie. Testy kontraktu routera 52/52 PASS. Workflow, manifest i master kierują odbiór wyłącznie do RP4, nowe skrypty regresyjne do zakresu referencyjnego RP4, full=false.
- Odbiór produkcyjny CI/PDF jest odrębnym etapem. Nie oznaczamy rejestrów jako przyjęte przed weryfikacją konkretnego artefaktu.

## Dokładne źródła rozdziałów
| ID | Blob | Dowody | Przykłady |
|---|---|---:|---:|
| P4-00 | `a62c201784be9d23d7bb542dffab061379a6f81c` | 0 | 0 |
| P4-01 | `eb06456bbecba806231d16410ceaa272f6b3d819` | 7 | 14 |
| P4-02 | `3c2de1fe0a50f21014ff62134aaefdb173ca2014` | 20 | 8 |
| P4-03 | `36172f4dcab394b94e00135e3db15fdc576029d4` | 13 | 8 |
| P4-04 | `b3a07a5c19c1326302d4b96764d769485ad4abcc` | 11 | 5 |
| P4-05 | `9183e21d8de5807b6346f14425ae8ec059f7d4b1` | 10 | 7 |
| P4-06 | `07523f0e543004a8556af43fdfa55d4c2da39e95` | 12 | 11 |
| P4-07 | `0c60477ff29f957c4a739b2ef78e218068f5fa8f` | 11 | 8 |
| P4-08 | `70f4069f1268bba30521a337d6972e361267c71d` | 13 | 7 |
| P4-09 | `1ffb5b33317118afc2b7f9b77320abf47adfd2f5` | 11 | 6 |
| P4-10 | `b8b966ca2ab306dce4d0a902708f2a2a39c040c3` | 15 | 3 |
| P4-11 | `8a6f384b098cd38f1c7f2a4bee577f1e6eb8bd74` | 12 | 4 |
| P4-12 | `539c9ae42e1324fe977e29a62061a303aeea3f7e` | 12 | 6 |
| P4-13 | `658bb2d01945da4287c844e7a30fbf703bd24772` | 16 | 5 |
| P4-14 | `016575ea484750076d9d894ffe0a1fa30155841f` | 14 | 5 |
| P4-15 | `71a2faea57a7f7de64670fcc4b65f992438d7080` | 13 | 4 |
| P4-16 | `5c09048d683d533f9fa0a1ee7c8bde6bed4ae304` | 15 | 4 |
| P4-17 | `9217f4bb41d583bcf6ebfefb28786a7915cb68b9` | 8 | 7 |
| P4-18 | `652a8292c4d4243673cb7753536ecad2e0317e38` | 17 | 5 |
| P4-19 | `deee139207dc6fdd1d8aab1baaf22733e08f6cfd` | 12 | 6 |
| P4-20 | `feafa774c8d0a2db41850b5e886b174c1e70ea69` | 11 | 6 |
| P4-21 | `6676c08cab9ad0291f44449069cd0daa8c6288a7` | 14 | 3 |
| P4-22 | `3d4fc1504d6a083474b5f9f4a56ab73a6358eb89` | 12 | 4 |
| P4-23 | `f02ebbec29eb98ca968c9ad92d1c46e9f7a0ad06` | 12 | 4 |
| P4-24 | `1d2246dfac75396d44f5deaa3445a9e11be696e4` | 13 | 4 |
| P4-25 | `73afe4ba1ad17b95e525e031f845368b5f97ca5b` | 14 | 3 |
| P4-26 | `51f4d2ce2dfbcc2679e3db37f522e9af6b06fee5` | 20 | 3 |
| P4-27 | `8aec50ea8a5dc51fcd88703031e6bfc7969fb032` | 10 | 7 |
| P4-28 | `199f949a91c1e4ba0fba40530ab3ed7a0ad54539` | 15 | 5 |
| P4-29 | `e4a5cbc9264a6bcbe6669083acc9353bef293e92` | 18 | 2 |
| P4-30 | `3e3aaed3d0db0342fc88d33f950f32b7c5ceb9ec` | 18 | 5 |
| P4-31 | `ca003e26d036acc4847e152ab594a2ff311a05ec` | 19 | 5 |
| P4-32 | `79b626cd9205d29ee2aeb8ce62d59a60bd658102` | 7 | 7 |
| P4-33 | `012e8e88862315bf298d1baf8b3dc8d580362330` | 13 | 6 |
| P4-34 | `5e26289b816784a264f4fb55fd5879fddb0760a9` | 19 | 5 |
| P4-35 | `74ed7511304c195f51641aa108e122f46c2206c5` | 12 | 1 |
| P4-36 | `ea8dafe280aa2829242ae7b82923805fef13b2a1` | 17 | 2 |
| P4-37 | `c090d21c168be520956089833150ac7810c8a04d` | 13 | 4 |
| P4-38 | `829c51e350a34943106562bc52505e7629b3ffdd` | 15 | 4 |
| P4-39 | `197d44a74aafbf2b7fb2e97ccef503e7df0c71c0` | 13 | 1 |
| P4-40 | `325f28800cf77ab10f2ac9cdd884fecda9c76cc1` | 13 | 2 |

## Dokładne wejścia zależności zewnętrznych
| ID | Blob |
|---|---|
| AZ1-09 | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` |
| HA-25 | `bfe8ef7f9b149f698770a18146f8c004ea652919` |
| LA-15 | `ebba5da8f3de2f328104ad2d69475c065b7b9af1` |
| LA-17 | `899ccfb69d8e6fc72e13c37c85ed8d452561c7ca` |
| ME-22 | `3c58cff0b475c68c09d68aa9ddae2329639a6d7e` |
| OP-14 | `74d3701503c238394121572c240ce714b62f8dad` |
| P1-02 | `c9944675d157910b303ecfcd7b48077ca4413f31` |
| P1-03 | `fc0709f478ac5cefd85932cef1fe8c9b259cc240` |
| P1-04 | `de9e8715657a13f440341da9a0cab791d6213956` |
| P1-05 | `1d8642ad50eb4f070c4c414e52ddd8b78040fb70` |
| P1-06 | `9bbe6c82672ad239c9fa75da4fc2f2d9efc8b1dc` |
| P1-07 | `cbb20fa4693b850523602ec808a320b29bb0bd09` |
| P1-08 | `7ca47eaeb7307ab03330faf32e81dd6e19de693c` |
| P1-09 | `c3b22b4b9acbb53b4cc8f2c2559cb32a31a470a2` |
| P1-10 | `eca85f95bdfbb5c44ff715cc52a9a05f1b193a9e` |
| P1-11 | `888ba84d84e632c6a1d11dd88c1a2e2f884410d0` |
| P1-12 | `c953802d5a1e8596bda68f7b4296b31aa3f86076` |
| P1-13 | `ed01378839d1312e3ebe7e9f0f606c2ddfeff0a9` |
| P1-15 | `d5e8bf6b64481f6ea5e229518c02581f7f6766d3` |
| P1-16 | `6fd0bc139906b9b5caef018941adcc3cf5b7f223` |
| P1-18 | `56bcf77ae40e48c5fd349c24f2a53f865947fc10` |
| P1-20 | `aa9757029ad8751bc1266289ebf19823a06a7ea6` |
| P2-01 | `2997ce49c040ed9dcfbb10fd0603e3285061c8c2` |
| P2-05 | `9abbfcfe0f86d41760390c30d27ee02135b8a618` |
| P2-06 | `f622c457da888cc8feb6ee8ea2ef3a5c10019178` |
| P2-16 | `58f52dfb4d331f66ba4e74036e41a304022cd4ee` |
| P2-18 | `45005fbbbbf25aaadd5e6f5c299a42f12038bda0` |
| P2-20 | `fdd08d9f5d001b93105a64e1254e2c019e7bc8c6` |
| P3-06 | `e8ebfc5fc5c6f8fb829412c5ccbadcda01c9128d` |
| P3-18 | `05a8df2bd2e224a3b8f0cfc923fc569d2c98a05c` |
| RTPC-18 | `c28b026d144ce6ca6f1f743a5b2dcc3542120d10` |

## Diagnostyka składu
Pełny skład Unicode: 410 stron, wszystkie rozdziały i wprowadzenie, brak niezdefiniowanych odsyłaczy, powielonych etykiet/kotwic, brakujących znaków, overfull i stron z najwyżej pięcioma liniami treści. Nie jest to artefakt produkcyjny. Produkcyjnie wykonamy odrębny workflow P4 pdfLaTeX, kontrolę wszystkich stron i łączy.

Produkcja pierwszej wersji (52573696992, artefakt 18165269541, 409 stron, gate PASS) ujawniła trzy ostatnie strony o 4–5 liniach (P4-02, P4-09, P4-12). Nie przekazano pliku. Zmieniono wyłącznie powtórzenia i kolejność uwag końcowych; R3/E3/S3 zmienionych fragmentów, wszystkie tezy i listingi zachowane, tabela blobów uaktualniona. Ponowny odbiór produkcyjny dla zmienionych źródeł.

Drugi CI 52574418447 i 9/9 workflow PASS, art. 18167816646, 406 stron, 776 poprawnych linków, brak stron <=5 linii. Wizualny odbiór ujawnił trzy krótkie strony zawierające tylko podsumowanie/przykład (P4-01,34,40). Uporządkowano końcowe powtórzenia i przykład bez utraty treści; nowy dokładny odbiór PDF.
