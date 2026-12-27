# GMET — globalny odbiór merytoryczny po ponownym otwarciu zakresu

Zakres: 36 rozdziałów, po ponownym otwarciu z `audits/2026-12-27-GMET-AMM-ponowne-otwarcie-zakresu.md`. Wcześniejszy raport 26 rozdziałów jest historyczny. Audyty szczegółowe zachowują rozróżnienie pomiędzy merytorycznym odczytem a świadkami regresji.

## 14 luk formalnych z pierwszego inwentarza
Każdą z poniższych jednostek ponownie sprawdzono w rzeczywistym źródle. Zachowano etykiety, dodano dowody i konieczne lematy; 16 i 26 zawierają też dowód przez zastosowanie późniejszych, jawnie dowodzonych wersji.
- GMET-11: `gmet:thm:metric-cartan-hadamard` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-13: `gmet:thm:cbb-equivalence` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-13: `gmet:thm:cbb-globalization` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-15: `gmet:thm:tangent-cat0` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-16: `gmet:thm:reshetnyak-gluing` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-16: `gmet:thm:link-condition` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-16: `gmet:thm:petrunin-gluing` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-17: `gmet:thm:cone-curvature` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:alexandrov-tangent-structure` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:strainer-coordinates` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:alexandrov-singular-dimension` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:alexandrov-volume-comparison` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:alexandrov-volume-convergence` — blok dowodu, raport rozdziałowy z uzupełnieniem.
- GMET-26: `gmet:thm:perelman-stability` — blok dowodu, raport rozdziałowy z uzupełnieniem.

## Mapa treści i zależności
- GMET-01–10: odległości, konstrukcje, długość, Hopf–Rinow, normy, rzuty, zanurzenia, modele porównawcze i CAT. Nie powtarzano niezmienionych wcześniejszych odczytów. W 05/10 rewalidacja migracji FA, z poprawnymi celami definicji ścisłej/jednostajnej wypukłości.
- GMET-11–17: pełne globalizacje Cartana–Hadamarda i CBB, kąty i stożki wraz z dowodami kryteriów, sklejanie Reszetniaka i warunek ogniw; osobliwości i orbifoldy bez dublowania DG/GRTOP/GMK.
- GMET-18–25: Gromow–Hausdorff (w tym zbieżność wskazana), ultralimity, stabilność krzywizny, wymiar, drzewa rzeczywiste, hiperboliczność, brzegi wizualne i horofunkcje. Dziedziny porównań rozróżnione.
- GMET-26: przestrzenie kierunków, zbieżność stożków, strainerowe współrzędne, oszacowania wymiaru i osobliwości, rozszczepienie, regularność, objętość i jej zbieżność.
- GMET-27–33: dopisane całe działy funkcji półwklęsłych, różniczki i gradientów, kwazigeodezyjnych i odwzorowania wykładniczego gradientowego, krzywych porównawczych, geometrii objętościowej kierunków, istnienia/przedłużania kwazigeodezyjnych, zbiorów ekstremalnych i ich metryk wewnętrznych.
- GMET-34: sklejanie Petrunina, jawna zupełność metryki ilorazowej lub zwartość brzegu; dopisano kontrprzykład niezupełnego sklejenia, rozszczepienie ruchomej skali, identyfikację stożka, kontrolę kątów i nierówności różniczkowe w każdej modelowej krzywiźnie.
- GMET-35–36: funkcje i odwzorowania dopuszczalne, rachunek DER, twierdzenia lokalnej regularności, bariera i maksymalne sekcje, rozwłóknienia, teoria Morse’a, stabilność topologiczna i względna Perelmana, stożki jako modele topologiczne i niezmienniczość/ekstremalność brzegu, zbieżność metryk wewnętrznych. Sklejanie metryczne nie jest przesłanką w dowodzie stabilności. Zewnętrzne twierdzenia topologiczne MCS Siebenmanna w dokładnej wersji Kapovitcha oraz homotopijna niezmienniczość wiązek (Husemoller) są oznaczone jako zewnętrzne, nie dowodzone w GMET. Nie utożsamiamy ich z twierdzeniami geometrycznymi Aleksandrowa.

## Kontrole globalne
- Dokładna mapa sekcji i dowodów oparta o wcześniejsze raporty merytoryczne, raporty naprawcze i raporty GMET-27–36. Zmienione fragmenty 05/10/16/26/33 odczytane oddzielnie. Pełny odczyt 47 dowodów GMET-34–36 zapisany osobno. DG-01, E3, S3, R3 i DK-01 wykonano dla zmian; nie twierdzimy, że odczyt był przeprowadzony przez niezależne osoby.
- 162 sekcje, 13 podsekcji, 202 twierdzenia, 121 lematów, 45 wniosków, 368 formalnych bloków dowodowych; 100 definicji, 80 przykładów, 30 środowisk TikZ. Każda formalna jednostka ma blok proof. To kontrola strukturalna, a nie samodzielny dowód poprawności.
- 637 etykiet, 1038 wystąpień ref/eqref/pageref, brak duplikatów i nieistniejących lokalnych celów. Reader potwierdza odsyłacze do innych tomów, brak zmian niepowiązanych skryptów. Układ 34–36 zawiera kontrolowane wyprzedzające odsyłacze: pierwotne etykiety 16 i 26 nie są porzucone.
- Jawne rozróżnienie niezwartości, kompletności, utraty wymiaru, metryk wewnętrznych i zewnętrznych. W nowej teorii funkcji półwklęsłych użyto całek z dziedziną, zmienną i miarą; nazwy twierdzeń pełne, odwzorowania zamiast map poza mapami lokalnymi, rozwłóknienie, identyczność.
- Lokalnie 195/195 GMET, 35/35 Reader, 0 nierozwiązanych / 338 kandydatów notacji. Rejestry odzwierciedlają dokładne bloby; odbiór produkcyjny jeszcze oczekuje.

## Dokładne bloby rozdziałów
| GMET | Git blob | Dowody | Przykłady |
|---|---|---:|---:|
| 01 | `f4b663c68f1f9ef00a6cf915f45cea6c4172b786` | 8 | 6 |
| 02 | `a2d2092b015e2f7dcdb223b7ced88311946cd88e` | 10 | 8 |
| 03 | `c8b11eb955244f468ca9627643e4b2be466d35b2` | 9 | 5 |
| 04 | `0cc7d51d5fe518a94c172c9bdc4b07370e1589f0` | 8 | 4 |
| 05 | `72251e86b182206662987a79a903c7a6e187b8f1` | 8 | 3 |
| 06 | `a9bd442ff7c9755e43d33504eb047d1aefc885ce` | 11 | 4 |
| 07 | `2ac3929032841d2046ca725b10c6132fdc37be7f` | 11 | 4 |
| 08 | `292cc769c9c84ec3aa7307e5b3c70251e7d7e5ec` | 5 | 2 |
| 09 | `72145a9e2e93908de309e69a068f28422608c065` | 7 | 2 |
| 10 | `2d1c5af2f722deab36621a7f09265d4da1325e9d` | 10 | 1 |
| 11 | `a0cbb17c269c417ca6f1821b0a8401cc7d80a17e` | 14 | 1 |
| 12 | `08abaf45fc0c8cfb8b62622c06a6024197b90092` | 7 | 2 |
| 13 | `7d1ac2e9a871eaabee07df0a91b67eb42e490c2c` | 14 | 3 |
| 14 | `a5bc7651eb8d872775450a76263f0f58ff7ca3f6` | 9 | 2 |
| 15 | `bf49f2ff3f19c923da457abac21afb4688ed8acc` | 8 | 2 |
| 16 | `b7c84be5990af7d99fd199c1d53ec33126d7a81d` | 9 | 2 |
| 17 | `9ed15801d054b437f896f6be818076596d277961` | 7 | 2 |
| 18 | `21dc3d7094b54f799fad4d1ffe55cc406f5a34c3` | 9 | 2 |
| 19 | `3dca71b8c14ec33d1261ac4f537b122716f8c42c` | 7 | 2 |
| 20 | `9353939f50c60644b24cb7cb82ea24b94e9283a9` | 7 | 2 |
| 21 | `afed76fc95b6690416bfd0f41bff939689e4cc31` | 6 | 2 |
| 22 | `efcb17736437870002ede8535189ba379b46d33b` | 9 | 1 |
| 23 | `afc3c0bd40014c78e670dec8eb13f298baf42a77` | 7 | 1 |
| 24 | `a946493943ed0174babdb554210df7ce4e62316b` | 6 | 1 |
| 25 | `2f624456cecdfac3c95179cd416f121fb64b9b86` | 9 | 1 |
| 26 | `15c8cfec64344882139b56308a473f58c4352620` | 28 | 1 |
| 27 | `d9ec8b2ae476145599336c0bbd6b89d6a51b1b54` | 11 | 3 |
| 28 | `d00c8acd23d51e7b388e62f1a3654dc0340b3e19` | 11 | 2 |
| 29 | `b7a3e28fe1449f7df187358d4dc742d5df6c31a6` | 8 | 1 |
| 30 | `91cc06db2b0cd6d6789d94d65b4fac03badd8f31` | 16 | 2 |
| 31 | `4c00c18e98548f1a9d1d8e3114a8fbcb807d6069` | 10 | 1 |
| 32 | `2b95c36c79506ec852a8b08a4fe62f58800becd9` | 7 | 1 |
| 33 | `f0787b305b088dd2d0f7d81f5235c86cd909eced` | 15 | 1 |
| 34 | `2527fb14e938a2dc97cc8b88ff6618015a6cf8c5` | 17 | 1 |
| 35 | `deb98d6f960625f5dbeb2b2d3235563a44d35a0d` | 19 | 1 |
| 36 | `2b553f981e0bcfa0b4987d94c9d3883d562ac083` | 11 | 1 |

Lokalny skład po poprawieniu układu ostatniej strony GMET-34: 340 stron, 1249 linków, SHA-256 PDF `f872f0c859b73bfcf47f4113034a8441360902d98e79f61a72fd62204ee84ed2`; brak przepełnień, niezdefiniowanych odsyłaczy i niedozwolonych celów. Produkcyjny PDF będzie sprawdzony osobno.
