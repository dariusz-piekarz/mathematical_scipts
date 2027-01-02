# AM2-01–40 — końcowy odbiór zakresowy interakcji i formalizacja

13.12.2026, #29. Uzupełnienie 2026-12-13-AM2-local-technical-acceptance.md. Bez nowych audytów matematycznych.

## Dowody
- Pierwszy przebieg 49040294412 / 150844829530, commit 17f69aea64d2eeb3b798592c8a2f13efb0df3064, artefakt 16645085470: 7/44 kompletne PASS, 37 FAIL w próbie obrotu kamery mimo rysowania WebGL. Globalny wynik przebiegu pozostaje FAIL.
- Drugi przebieg 49040862980 / 150846673281, commit 772def85056ce970ca92da4b588cdbf744e9206b, artefakt 16644923454: SUCCESS, 37/37 PASS, bez ponawiania 7 figur. Zmieniono tylko test: rzeczywisty widoczny canvas zamiast wrappera. Żadnej zmiany rendererów ani matematyki.
- Odczytano oba JSON z pobranych ZIP. Zbiory 7 i 37 identyfikatorów są rozłączne i pokrywają dokładnie 44 figury pierwszego przebiegu; 27/27 blobów identycznych w obu artefaktach. 37/37 aktywnych kontekstów WebGL z operacjami rysowania i zdarzeniami obrotu kamery, 38 kontrolek klawiaturowych, 0 pageerror. Chromium SwiftShader (programowy WebGL, nie test fizycznej karty GPU). Test rzeczywistych listingów i cyklu hosta; wcześniejsze niezależne kontrole geometrii pozostają ważne.
- Baza obu przebiegów 0a449885fc2e6e17c3fce51f5d38742aab9031b2. Porównanie z aktualną ITER6: tylko plan AP i dwie nowe akceptacje migracji ALG-01 → AP-08 dla importerów ALG-16/21, nie AM2. Brak zmian źródeł AM2, rendererów, preambuły i ścieżek zależności AM2 w tym porównaniu. Tymczasowy workflow i test nie są scalane do produkcji.
- 27/27 blobów z artefaktów zgodnych z inwentaryzacją i oczekującą rewalidacją E/M; poprzednie 13 rozdziałów już odebrane. Podstawy matematyczne, PDF (488 stron), 82 TikZ, resolver i reader-ui: poprzedni raport lokalny, 1377/1377 R3/S3. Pełny CI aplikacji nadal FAIL poza AM2; nie nadajemy globalnego PASS.

| Rozdział | Blob | Figury PASS |
|---|---|---:|
| AM2-01 | d59f49a4be995e49ad0414898c1f0ba57d5d4f52 | 1 |
| AM2-08 | 0b4d1ddf68c094055c4987c853854ff48d0d95a8 | 1 |
| AM2-09 | c2099871bd8f0ac72d3424f16ecbdee5c241a360 | 1 |
| AM2-11 | f56c1a4531d06da2d374a634544f40f5dc2fb273 | 1 |
| AM2-13 | e7a3ce5bf99aa05916e387b0bdbd2681b56dca36 | 1 |
| AM2-14 | 13da0e04fb9a148758690b6e3c945d0b5a865e47 | 1 |
| AM2-15 | 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac | 2 |
| AM2-16 | 8616b2a5f08b3069255c4002af7d06c8ef7041bf | 1 |
| AM2-17 | 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0 | 1 |
| AM2-18 | 2b379ccb347a4134b74dba32e96bb8d3051a77ab | 1 |
| AM2-20 | 143531a9e67d455726f1647c4b9876e46f5cc620 | 2 |
| AM2-21 | 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4 | 1 |
| AM2-22 | 890b2949ba6395aca7c68f1b2f55249ee5c568b5 | 2 |
| AM2-23 | c82983676cfeec0996a476c4493b09f0a8194516 | 1 |
| AM2-25 | 7ebf59578eb4acf31a18838e6af97091a3639355 | 1 |
| AM2-26 | e792f0da26ad9484ec2c053e6c8bc79c9a08817b | 2 |
| AM2-27 | aa5b4e522e79fb195fb63f29ef043919449a94f6 | 1 |
| AM2-28 | 3a0c89487cef8963a2ab2fb60c91025ce3761465 | 2 |
| AM2-29 | b638547519cd89821bfec132fe7d6c8ef5a7a16a | 2 |
| AM2-30 | 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb | 3 |
| AM2-31 | debfbd9e7e1f38a33bf84f6dd7409b8b5018eb8b | 1 |
| AM2-34 | 5d538557108ebb8cfd9d2c1e58209e857fac1019 | 1 |
| AM2-35 | b8c84a3e028fb7c30ce85930f621a234f9e65851 | 3 |
| AM2-36 | 3dfd28ab86a3b30582421c520dc2616725aa82bc | 1 |
| AM2-37 | 702eff7d4126d48a0de994205093e69463de8bda | 4 |
| AM2-39 | 01d2c5c8e7e4066108b1a97d698298e63a45cc65 | 2 |
| AM2-40 | 273a00c2d55f5e4bb2add3e9728d9d5504e62d1b | 4 |

Zakresowy komplet dowodów dla 40/40 rozdziałów. Formalizacja E3 i DG-01 korzysta z istniejących odbiorów i lokalnych rewalidacji; nie jest nowym audytem matematycznym. Pozostałe wspólne regresje aplikacji rozliczane poza AM2.
