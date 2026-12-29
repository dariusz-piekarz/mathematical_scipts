# RP3 — Globalny audyt spójności i kompletności tomu III
29 XII 2026. Zakres: wprowadzenie + RP3-01–22, po wszystkich audytach jednostkowych.

## Wynik kontroli globalnej
- 23/23 aktywnych jednostek (22 rozdziały + wprowadzenie), kolejność P3-00–22 identyczna w katalogu, masterze i manifeście. 430 jednostek formalnych, 227 własnych dowodów, 108 przykładów i kontrprzykładów; brak środowisk zadań.
- 757/757 odsyłaczy Reader (676 do właścicieli RP3, 81 zewnętrznych), 680/680 fizycznych odsyłaczy LaTeX (w tym 5 XR do innych tomów), 417 etykiet Reader, bez zduplikowanych etykiet i nierozwiązanych celów. 32 właścicieli zewnętrznych. Dwa odsyłacze wprowadzenia do RP3-01/02 oraz RP3-05→RP3-06 są odsyłaczami organizacyjnymi, nie założeniami w dowodach.
- Przejście od deterministycznej całki Wienera do losowej Itô i wzoru Itô, następnie SDE/Feynman–Kac/Girsanow i miara Wienera, procesy Lévy'ego/Poisson/skoki, słabe i silne rozwiązania, całki po trajektoriach, rachunek ogólnych półmartyngałów, zmiana miary i czas lokalny, problem martyngałowy ↔ słabe SDE, Milstein. RP3-17 korzysta z dokładnych wyników P2-13/20; RP3-18 z RP3-11/12/17 i P2-03/14/20; RP3-19–22 z wcześniejszych wyników i właściwych właścicieli spoza tomu. Nie utożsamiamy ciągłych i skokowych całkowników, nawiasu opcjonalnego z przewidywalnym, słabej i ścieżkowej jednoznaczności ani silnego i słabego rzędu.
- DG-01/E3/S3/R3 z audytów jednostkowych i zweryfikowanych blobów; standardy 0 unresolved/326. Zmienione po audycie jednostkowym są wyłącznie określone fragmenty: RP3-03 fleksja, RP3-00 skład trzech całek oraz skrócenie redundantnych podsumowań RP3-04/07 po wykryciu dwóch trzywierszowych stron w poprawnie złożonym PDF produkcyjnym. Są rozliczone w odpowiednich raportach. Pierwszy dedykowany CI/PDF 52528774530 PASS, ale artefakt 239-stronicowy nie został przekazany ze względu na te dwie strony. Nowa kompilacja będzie odbiorem dokładnych zmienionych źródeł. Nie powtarzano dowodów niezmienionych.
- Diagnostyczny pełny skład Unicode: 241 stron, bez błędów poleceń, niezdefiniowanych odsyłaczy, powielonych etykiet/kotwic, braków znaków i overfull. To nie jest PDF produkcyjny. Dedykowany workflow P3 sprawdzi manifest, strukturę i PDF pdfLaTeX. Router: workflow i manifest trafiają tylko do RP3, test strukturalny do RP3 bez dodatkowej kompilacji, full=false. Testy kontraktu routera 23/23 PASS.

## Dokładne źródła rozdziałów
| ID | Blob | Dowody | Przykłady |
|---|---|---:|---:|
| P3-00 | `ad7add9f3af5b18f53294de0ea0d47b22954b7c5` | 0 | 0 |
| P3-01 | `d3790ba3d907804570688e49d772cbbc2fa5ea19` | 12 | 9 |
| P3-02 | `66641d6f3796e7125398dce3abaa565ffe20975d` | 14 | 10 |
| P3-03 | `babdcf3413ff56e620eb67bd9ccf1b9de10ccb6f` | 9 | 6 |
| P3-04 | `f054b04687adbd2929ff81b3328e65342c9edda1` | 8 | 7 |
| P3-05 | `b393446c5306d501a76bac0bdf43b68957f8f682` | 8 | 7 |
| P3-06 | `e8ebfc5fc5c6f8fb829412c5ccbadcda01c9128d` | 13 | 7 |
| P3-07 | `e8d5438c14b6ef49a1661590419e3043dbdba9dc` | 8 | 4 |
| P3-08 | `543f4301c59158ffe07eda7f3c27255ef8235026` | 6 | 6 |
| P3-09 | `7c2bb83173155548ed94ac1ac8a484aedd3cf5d5` | 12 | 5 |
| P3-10 | `9dfc7faef2126c5fe34bd094da7fb7bb469bc749` | 11 | 6 |
| P3-11 | `2b4396d1c47438aee606265a22d86e840b3a571a` | 14 | 5 |
| P3-12 | `610cba83578e02075245952c3da572c4f1c214d8` | 10 | 6 |
| P3-13 | `48e20b52a0d6381dc39599bd42d4ecba9bb859f5` | 9 | 6 |
| P3-14 | `3cb5e0a789939bb81ebca722b565b4164f07f4e1` | 10 | 4 |
| P3-15 | `94b479d03979cc2b9c3070fee9326070dba2375a` | 9 | 5 |
| P3-16 | `809676b022d5278c962fd5ed57ea829f1cd02be1` | 10 | 3 |
| P3-17 | `245631a1ce41713d1b3c1cf3dcae1579b3d33b32` | 12 | 4 |
| P3-18 | `05a8df2bd2e224a3b8f0cfc923fc569d2c98a05c` | 12 | 1 |
| P3-19 | `2853b9393c562dc25be32b69845f835a622d55d2` | 12 | 2 |
| P3-20 | `0ac2f594c7bf3839f97206f270ab9e63da25532a` | 10 | 2 |
| P3-21 | `c8a5941245f5ddd41d4c10f57695fcba6582db15` | 9 | 2 |
| P3-22 | `8a32abee1130311ead3da16b90a4673e0057ed2d` | 9 | 1 |

## Właściciele zewnętrzni
| ID | Blob |
|---|---|
| DT-03 | `9d01aaac51655cedcfbd3c8d8817ce2821dc31de` |
| DT-09 | `f550e353bf6a17024a5a12389b01febf0362fd5f` |
| DT-14 | `c65fa2c4cb04d24588515d987c4d73397c08d034` |
| GT-20 | `5e9802d7b5ba2794ba55ce0a2351cd27f1617f3c` |
| ME-16 | `9dcf0faae0f8ca8543f836886b0ba9bc9f2f3821` |
| ME-18 | `477a761b0cf9c5680991ce188bdb041a02024264` |
| ME-21 | `9f219d4462f70a91f8f366b125c2c8ff21ea5954` |
| ME-22 | `3c58cff0b475c68c09d68aa9ddae2329639a6d7e` |
| OP-06 | `58e3daebc5e72156b4c5dcaed0331ffeb5b1795d` |
| OP-15 | `912d84eca1a2ac64c1f50d8e003ffa6238ba510f` |
| P1-04 | `de9e8715657a13f440341da9a0cab791d6213956` |
| P1-15 | `d5e8bf6b64481f6ea5e229518c02581f7f6766d3` |
| P1-16 | `6fd0bc139906b9b5caef018941adcc3cf5b7f223` |
| P2-03 | `a28e0ed2d0063efc1b39ca5393562ea2a0984488` |
| P2-04 | `af5eef12e78621a6fe25f2aed302a93fa02f6bf2` |
| P2-07 | `b2c6ba7284bce16f471c18babe8eaf200064082b` |
| P2-12 | `2f4d6447fffe6dec6011c128374de8a9710862b9` |
| P2-13 | `50b68b6d7d8afd6ef7c0bf2f44699a4f864218b6` |
| P2-14 | `6710c9e48d30e31eb7485acbc8247c08ebb88b6f` |
| P2-15 | `9522824329632b8bcdca29f6de7f53087af0f47c` |
| P2-19 | `84d32eb498e4912b0a9a385c414763c331576f68` |
| P2-20 | `fdd08d9f5d001b93105a64e1254e2c019e7bc8c6` |
| P4-14 | `b9f3888a9642db1c5355182cf5e785f656970120` |
| P4-15 | `384e16eab308bc341c26351a0c0e01d1c3c6eae2` |
| P4-16 | `a670a2896c6804f1608299254a4fb50e9e7cf28c` |
| P4-18 | `aadfd0828cafe9f0ece63df18fd74d0b5ca3bf95` |
| P4-23 | `fdacba438e77cca2f430cb1937a3d75a6690a621` |
| PDE-08 | `4deea8b64c90a25428c56eb2e63ad1153f4d42c0` |
| PDE-12 | `1bec39efd8297d4f1288c8a8066f5ee86d271568` |
| PDE-22 | `76c18b5a6c68ed0cfa7b9b163fe1adc92c64f20b` |
| RRZ-06 | `670fc0be4f3baa7e1872c09f110c04b3f5f8d076` |
| RRZ-09 | `ee1b712de21a609dbd2470213c19828962bb075f` |

Odbiór produkcyjny PDF/CI i wpisy końcowe rejestrów pozostają odrębnym etapem.
