# ALG-21 — odbiór techniczny, partia 01 (07.12.2026)

Commit integracji 6c0bc619b9504dc0ec87804137c0acaa76f1090d, blob a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5.

- Dedykowany CI 47805457687: PASS; kontrola 124 etykiet, 212 zwykłych odsyłaczy i wszystkich kwalifikowanych celów; manifest, kompilacja, końcowy PDF i log PASS.
- Globalny ALG 47805457684 i manifesty obu tomów 47805456915: PASS. Terminologia 47805456980, listingi 47805457383: PASS.
- Pełna aplikacja 47805457616: job index-and-test FAIL (1419 testów, 38 niepowodzeń, 12 pominięć), ale test_exact_reading_edges w test_algebraic_geometry_graph zakończony ok, na tym samym commicie. Nie przypisujemy PASS całej aplikacji; pozostałe niepowodzenia obejmują m.in. AT, DG i inne zakresy. Cross-volume AT-DG-AG 47805457064 FAIL na metryce nakładania 0.249 > 0.4; nie zmieniamy progu.
- PDF: artefakt 16052982100, 430 stron. Pobrano ZIP z PDF i logiem. Rozdział 21 zajmuje fizyczne strony 367–430 (64 strony), 27 sekcji w zakładkach PDF. Obejrzano renderowane miniatury wszystkich 64 stron w czterech arkuszach po 16; nie stwierdzono istotnych usterek układu. Nie jest to ponowny pełny odczyt matematyczny.
- Bramka notacji 47805457513: FAIL, 27 zgłoszeń REVIEW w ALG-21. Odczytano każdy kontekst; wszystkie rozstrzygnięto indywidualnie jako dopuszczalne inkluzje algebraiczne lub kratowe. Bez zmiany źródła i bez osłabiania skanera. Poniżej zakres rozstrzygnięć; nowe uruchomienie jeszcze nie odebrane.

- Wiersz 306, b7d71a832d1a8d50e38660d3edb6851ae9a169d1802b21996cd3078506f46c34: Dosłowna inkluzja podalgebry monoidu do algebry grupowej; odpowiadający morfizm schematów jest już nazwany otwartym zanurzeniem.
- Wiersz 382, 8c13fc30f43411030752886a2fc00daef986fc626ff5bff2ba4e2bd0a6edc4d7: Inkluzja podalgebry w drugim czynniku koakcji.
- Wiersz 1047, 6bce0ffecf8dd0b17596ed807207d55d3331cc750bc5793a90568aecd67fefed: Inkluzja k[t²,t³] w pierścieniu k[t], indukująca morfizm normalizacji.
- Wiersz 1122, ac59f9a448871f3982dc2b0139139b66a2169ecfc149356f0cd5a1b5978ed1bc: Identyfikacja algebry z obrazem j*; naturalna inkluzja podalgebry.
- Wiersz 1191, abd21643a3b82e9e85e8aa7b3fcb3cc5095ad6fa197dbbeb56d52a7be39a3880: Inkluzja ciał ułamków indukowana przez j*.
- Wiersz 1380, 1f3009163805a99530ef3a08a281a042722c6c347579404f27b72f78546d574f: Inkluzja algebr monoidów z inkluzji stożków dualnych; morfizm schematów odróżniony jako otwarte zanurzenie.
- Wiersz 1446, fbfde9ab5fa92a740ccf86a0bc1a4051b8cacd9203ea05fdc886bc67ab0ddba6: Inkluzja podalgebr k[S_sigma] w k[S_tau]; odpowiadający morfizm nazwany otwartym zanurzeniem.
- Wiersz 1456, 28906cf4ed4fa928b9bf9b196a48e93e5710020b08912f4de38c1d962bccc446: Inkluzja podalgebry w algebrę grupową przedłużana do lokalizacji.
- Wiersz 1462, eaccbd3493a6ac2428c96a38c21d0f3889d0a659c12a9ee30adc6ab52a16ead9: Injektywna inkluzja podalgebry w algebrę grupową.
- Wiersz 1487, 5c69c5adc1d0a159399ae305b0cc7c767d62ac8fb2ff292375d211d86ec644ef: Złożenie inkluzji podalgebry z homomorfizmami działania.
- Wiersz 1490, f726b5783d82c9e8eb395fd4f7543e8c1ef83ef021bc0df401b5227420f934f8: Złożenie literalnych inkluzji podalgebr monoidów.
- Wiersz 1491, 295eb4b0f7f22e486c2cc18f196832f2e9d054f666d6e71272c7eb46f66e2edb: Naturalna inkluzja podalgebry monoidu w algebrę grupową.
- Wiersz 1496, 2821154cc4cb9c465342175e8a855dce9d8d72d7e97c3242e6b8c9e1e22b1eef: Naturalna inkluzja algebr, niezależna od wyboru funkcjonału.
- Wiersz 1545, 17438e28c19e4f86c0f5433689990ad9975067e7854413282713e084b6d2dda9: Inkluzje podalgebr monoidów odpowiadające ścianom.
- Wiersz 1547, 07358f69e349b8507206aaaa898a495a961e447c6743872ed4314b066a76d709: Złożenie literalnych inkluzji podalgebr.
- Wiersz 1854, e8662dceb9c5a89beafb9a50ade02c7b88c53530b031806309e86b420f01ce62: Naturalne inkluzje obu podalgebr do k[S_delta], użyte do konstrukcji homomorfizmu tensorowego.
- Wiersz 1871, 3f6557e896fd2158b4b0f0477f3aa11686d82c8a5c71d31df8d47bf8f66aa742: Homomorfizmy inkluzji podalgebr monoidów.
- Wiersz 1875, d28407f10afc3820304b6735b419873d644dd0df38550d37daa9d845fde3a4d9: Przedłużenie obu inkluzji podalgebr na iloczyn tensorowy.
- Wiersz 2272, bed818bfdc7e36009be1c292662de3fd9e0592b9f1463c7870f640af046c0a24: Literalne inkluzje lub równości podalgebr wspólnego pierścienia Laurenta.
- Wiersz 2368, 7b42de03cdfdd1e0f1f2f0dc737f8ab027cad70f83bc09119c0a4c6c91c6135d: Inkluzje podalgebr monoidów w algebry grupowe torusów.
- Wiersz 2973, 94994c3b23dc38791aaa70d8e4d63e222e0fbc3caa6b56a390c7b3f26ba54cc4: Inkluzja podkraty L_tau w M, a nie zanurzenie geometryczne.
- Wiersz 3199, e1d6b0f79c08df933ab1b02d0edabce8e827f1adb06159b9bed85e5dfd53d7e6: Inkluzja pierścienia szeregów formalnych do ciała szeregów Laurenta.
- Wiersz 3204, feb0efdbaa4de41690151c60eade967d407301c68873834c6b160edc4158d707: Injektywna inkluzja k[[t]] w k((t)).
- Wiersz 3921, c2897f2710619f0c6ed1d4b3ba5c91723569d44b5e2ef3f1a1a46f20cde4fe20: Homomorfizm strukturalny skalarów k do k-algebry, literalna inkluzja.
- Wiersz 4909, ca5ff4b346e6b63357ae3b62c97d8f2d2e0ce90ca4c2204528cbc1be991b4c3c: Inkluzja podkraty L_Sigma w M w ciągu dokładnym.
- Wiersz 5425, c89f0bf372f8cd7fc28bb7f21cad382389474a479affd71c55e1137ce501fe5c: Inkluzja podkraty L_Sigma w M w ciągu dokładnym.
- Wiersz 5808, 42e67904eac4519667f266ddda8be3af93e036637b52550b7f605ad02996c34f: Inkluzje pierścieni sekcji w jedno ciało funkcji.

Formalne E3/DG-01 pozostają otwarte do potwierdzenia aktualnej bramki notacji i kontroli archiwów. Nie powtarzać niezmienionych audytów merytorycznych. Bez nowych rysunków.
