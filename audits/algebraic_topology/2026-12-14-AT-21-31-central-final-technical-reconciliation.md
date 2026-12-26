# AT-21–31 — końcowe uzgodnienie techniczne kandydata (14.12.2026)

Kandydat a74c61b4d50545bc5ffe83df03673ee28b2feb79, baza PR 9e39b6eea1e691f8a4f99662d5e81a78b9e684fd. Nie nadano nowych odczytów matematycznych. Odczyt AGENTS, planu, czterech rejestrów i raportów centralnych; historyczne dowody zachowane.

CI 49400451999: AT global i resolver PASS, audytor 9/9, regresje 221/221, trzy kompilacje, brak niezdefiniowanych odsyłaczy, niestabilnych etykiet i overfull hbox; 1 ostrzeżenie AT-33 poza zakresem. Artefakt 16812924156, 883 strony, montaż wizualny 229/229 fizycznych stron AT-21–31 (530–752 i 878–883): brak widocznych dużych defektów składu, układ rysunków/listingów i podział stron sprawdzony w miniaturach. Wcześniejszy celowany odczyt trzech poprawionych kontekstów składu zachowany. Nie jest to ponowny odczyt każdego znaku tekstu lub dowodu. ALG-I job 152021181468 z CI 49392780524 PASS na niezmienionych rzeczywistych wejściach ALG; artefakt 16808753237, 200/200 stron tekst identyczny w kompilacjach modularnej i monolitycznej, 12/12 stron montażu zmienionych modułów (142–145, 189–196). Nie przypisujemy PASS ALG do całej nieudanej wspólnej suity.

## Źródła i dowody lokalne
| Rozdział | Blob DK-01 | Aktualny blob | Fizyczne strony PDF |
|---|---|---|---|
| AT-21 | c5530093e21ae405a55bc6970750477c38e93de0 | c5530093e21ae405a55bc6970750477c38e93de0 | 530–550 |
| AT-22 | b92c55ce34fc378e4235b616f74763ea884bbb6b | b92c55ce34fc378e4235b616f74763ea884bbb6b | 551–563 |
| AT-23 | 28bcba2dec8f9c47d64d1494f8392b6233e8d4b2 | b37f39a68e88c90bfa4289e9422c65576313e380 | 564–593 |
| AT-24 | acccb5b1699d8d23e544bc06c8c8829a88368246 | 6a35302fc167b7342d3546f751cb4a540ea063f1 | 594–622 |
| AT-25 | 467e2b6d050c3d1eb1ce73702e177f67fc17f0b7 | 467e2b6d050c3d1eb1ce73702e177f67fc17f0b7 | 623–648 |
| AT-26 | d47be09233a2418a096b58ab311832730df2d345 | d7059bf199e2bb5bced28e132ea949f5a1e2d832 | 649–671 |
| AT-27 | 9b931577beee84ab6eb86a6046718e25db339d7a | 9b931577beee84ab6eb86a6046718e25db339d7a | 672–688 |
| AT-28 | d730919b4c2da77983ea476674c5d8aa34ea2c62 | bed439cf85609eb03d0c18fd9fae93612cb699f4 | 689–709 |
| AT-29 | e7d6704e4b82c1d0877b759c786c50f7a0c9f2c0 | ac0921177ecef4226a4d743050a5bea0c6f80c8c | 710–736 |
| AT-30 | 276b912e0a1b2f2693592d518af9a097fb3b5dc3 | 276b912e0a1b2f2693592d518af9a097fb3b5dc3 | 737–752 |
| AT-31 | a75ae46e624483e0dc596c4b51207bfda0f510ef | a75ae46e624483e0dc596c4b51207bfda0f510ef | 878–883 |

Bezpośrednie porównanie całych pięciu zmienionych źródeł: AT-23 trzy wiersze terminologii iloczynu tensorowego (1957,2015,2333); AT-24 w. 2114 ta sama terminologia; AT-26 w. 559/704 kwalifikowane odsyłacze TOP-09 i ALG-14, w. 613 iloczyn tensorowy, w. 747–750 zapis filtracji Hodge'a w gathered; AT-28 w. 206 lista sześciu funktorów w osobnym wzorze, w.1299 terminologia; AT-29 w.1138/1202 dosłowne `\\n` zastąpione łamaniem wiersza, w.1214/1552/1683/1809 alias TOP zamiast AT bez zmiany etykiet docelowych, w.1714–1715 lista oznaczeń z przecinkami. Wszystkie pozostałe wiersze zgodne. Raporty diagnostics-01–04 oraz wykonawczy resolver potwierdzają zakres zmian. Bez resetowania historycznego E3/DG-01 ani DK-01.

## Zależności
Dziewięć różnic w zapisanych mapach:
- AT-22: chapters/pl/algebraic_topology/20-stopien-indeks-punktu-stalego-i-twierdzenie-lefschetza.tex: 07811ccb0552af09a0a839111aca77074c4247d0 → c2658d3e3a0e64260bdfc3b9712668fdafeb7ddb
- AT-23: chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex: b74964d9431599d1ecb099008f9256be9dcebc09 → 6a35302fc167b7342d3546f751cb4a540ea063f1
- AT-24: chapters/pl/algebraic_topology/23-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex: b0386cb852ddd00675a53da312ac24b32cedaf8a → b37f39a68e88c90bfa4289e9422c65576313e380
- AT-24: chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex: 93f65d46aba0695f016c4d66e849018a2b28d6b4 → 3d8de4c42ba711ae30bfb99d222ecbb0c37b849d
- AT-24: chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex: d331bf4a3857ae3859910aaa8422dad02a792ae4 → bed439cf85609eb03d0c18fd9fae93612cb699f4
- AT-25: chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex: b74964d9431599d1ecb099008f9256be9dcebc09 → 6a35302fc167b7342d3546f751cb4a540ea063f1
- AT-25: chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex: 7f75cea7c624e2a44bee44a7596dfff718d6254c → bed439cf85609eb03d0c18fd9fae93612cb699f4
- AT-29: chapters/pl/algebraic_topology/26-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex: d47be09233a2418a096b58ab311832730df2d345 → d7059bf199e2bb5bced28e132ea949f5a1e2d832
- AT-29: chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex: d730919b4c2da77983ea476674c5d8aa34ea2c62 → bed439cf85609eb03d0c18fd9fae93612cb699f4
AT-22 → AT-20: bezpośrednio porównano całe bloby, jedyna różnica to aligned dla trzech śladów w przykładzie torusa (1850), bez zmiany wartości i twierdzeń. AT-24 → KAT-29: jedyna zmiana w w.347, skrócenie opisu kiełka G_x, bez zmiany twierdzenia, hipotez lub dowodu. Pozostałe delty celów AT-23/24/25/26/28 rozliczone w raporcie AT-23-29-central-semantic-dependencies (44 różne pary odsyłacz–cel) i AT-29-ALG-shared-module-central-revalidation (hipotezy i trzy moduły wspólne); po nich wyłącznie powyższe zmiany techniczne i językowe. Uzupełniono mapy rzeczywistych wcześniej wskazanych zależności z raportów przekazania AT-26/27/28: 10,2,4 pozycje, z porównaniem drzewa końcowego właściciela. AT-26 → AT-27 zachowano jako zgłoszoną zależność kontekstową, w aktualnym AT-26 brak jawnego odsyłacza do AT-27; nie konstruowano fikcyjnego użycia. Nie twierdzimy, że mapa wszystkich niejawnych zależności całej biblioteki jest kompletna.

## PR #64 — bramka zakresowa
Przebieg 49403295046 FAIL: raport artefaktu 16814227154, referencje PASS (0 blokad), 60/60 testów kontraktu, routing full (37 książek), 29 zgłoszeń REVIEW wszystkie w AT, reguła embedding-context. Pozostałe przebiegi PR AZ1, grading, sequential compactness PASS na historycznym head. Rozliczono indywidualnie każde trafienie: rzeczywiste inkluzje podzbiorów/par/kompleksów/snopu oraz dodanie poziomów do rodziny, nie tłumaczenie embedding. Zapisano historyczne ID i jednoznaczne context-v1, bez osłabiania skanera; ponowna wymagana bramka PR otwarta.
- AT-21:722: Dodanie poziomów do rodziny przekrojów, zwykłe użycie czasownika, nie embedding. (ID c1e10d397b5882346869778ab7325f95aec9353cb0776560b927b2cd210d2524, context-v1:42428dd13ebcb109af9bbc1d1a84690b04225f7c8584b3d608683d0e833bba13).
- AT-22:886: Kanoniczne inkluzje składowych brzegu do całego brzegu, obrazy klas fundamentalnych. (ID b74c58d2c3bc88d884701a2938655d42c28f767474bcf057c441bc9012ffbb70, context-v1:f47bee6eb80ca33ac807248449140d5b55bc79cdb0886d4160906158f776dfe5).
- AT-22:957: Kanoniczna inkluzja brzegu do V, morfizm długiego ciągu pary. (ID ef32ae3d88d70ab01ff283dafe666ad487d9f25936c9b83f75adadfdfd6c9e8f, context-v1:c6a9f524642bdfe27a6427c967584c974a4deca7511f0b141ac24cc38b7a4733).
- AT-22:970: Inkluzje składowych brzegu do brzegu V, sumowanie klas homologii. (ID d65bd3cc6b872a7458f95b24005cfda8b9747d4307cc9f6232dd730cf6057d86, context-v1:59a0125d8411b73b8942c8bdf906e2f05e11deaff28fe75c1be75370f9773f92).
- AT-23:50: Inkluzja par z identycznością na X i zawieraniem dopełnień zwartych. (ID 9a669d50d9fa02ccbadf746efe5616da8fa363804d948fd39b52adbe5eba90b6, context-v1:639fa3962f0c4a3578120eabf4c5740f7bdb1a05e31fa0ec6b33828ed46c063a).
- AT-23:2364: Kanoniczna inkluzja okręgu jednostkowego do R², cofnięcie formy. (ID 16980f7cd3b057764f5c7927baeb45163d523e761e1510cc334e5f01ac8d50e2, context-v1:8e50922e3c35bce40ae0b18f7efd2595c7a7415b5a07040f148f8ea38e878d4d).
- AT-23:2409: Inkluzje W_A do M i jego brzegu do W_A, cofnięcia form. (ID 6a4e99749024cb060db2b537fa743d34d38a4c8cd0ad5c5fe37ce52438c0a26e, context-v1:785b7d3139ba3b62ad3795f98423dd0aef3c0286c5a524be37d0a50d0c00589a).
- AT-23:2654: Inkluzja wnętrza M do W, równoważność homotopijna. (ID bc0fd8b7f71ddb3f1b5143c4469ee6ead470c4a26598ff175de767546cb3a838, context-v1:8dd980d2f099ad1048330e6cb89226e64a4129cd0d2967d6f3031d5ad68045a1).
- AT-23:2668: Inkluzja podzbioru L_i do V_i w kołnierzu, równoważność homotopijna. (ID adc784e9e64159d72de1410d049d2c110ccb475048cab1374cbd25733a789fd9, context-v1:25567ce05de8502bc6f54073b013f7008c43eb197d71c08e2841093b273247a7).
- AT-23:2674: Inkluzja brzegu W do V_i, retrakcja w kołnierzu. (ID 381af449d502515f37a3f43eb5d45bb7898228d668cff41282babc9371d86d08, context-v1:243b37841cc34cd52e40f5326140b672718cab268d9e055c904add76927b0bef).
- AT-23:2684: Inkluzje par (M,L_i) i (W,brzeg W) do (W,V_i), lemat pięciu. (ID a314e51e30209c0a942272010fb00bf73c31058eca9ed88bebc9e53ccae330a4, context-v1:d3997002c7d7b9c6662d7d766bb82d39f6aaab534dc40524f2cf071071283a1a).
- AT-23:2689: Inkluzje par dla kolejnych i, zgodność systemów. (ID 8d102265b23bb9ec5e026c428fb80552701d98ae6eb69fb6f8960d28109380ef, context-v1:ad914d11cb58be2b81d36a23df135ae5ad39e8cb60e8189f5d0d4ac41e4fdf7a).
- AT-23:2691: Obie inkluzje par z diagramu; komutatywność, nie dowolne zanurzenia. (ID c867d3fbe007811c15503dea3c17c6f69a568691358dd5dbc567c473db403fc1, context-v1:19a214aadcb7e96b30e23ddd8bd2790b52592d145c79e4f3499c67102128d306).
- AT-23:2822: Inkluzja wnętrza M do W, porównanie homologii i kohomologii. (ID 0ad815045df989dcdd453d551295599f5522f41272e0e006265a2069378fba2e, context-v1:4f118c43f1de93521a24dce90ac91ad77fba0050ee72456e0daef554ccbdaa58).
- AT-23:2838: Inkluzja par (M,L_i) do (W,V_i), naturalny morfizm homologii. (ID c9ebe726205797d8c44aa4788d3a799c0467e4645fbff36f0a6166c5385d8c18, context-v1:e1cc6d5432cdecdba831251bca1654ef55750c271c00368085f33fb45a473a0e).
- AT-23:2850: Diagramy inkluzji par, zgodność klas. (ID 8e0db220ef95e3d53a75c6a22864c9ef44ec082d0c9e56f89fa4104cb7fb354e, context-v1:e8eb23ed702dc30a038e7831de7de557ecfa7e9f5dbb1025fc1e1294eed8fee7).
- AT-23:2856: Inkluzja par z usuniętym punktem, obraz lokalnej klasy. (ID e701ac47ef9f6fe3ff3861ffb2013fad282b2236e9987aa3ca8159b678defb43, context-v1:d186fd8b1c538ccbfea2ed553bba16fbdd65bb1c745c6af6abee130b1058db74).
- AT-23:2858: Ta sama inkluzja par, izomorfizm wycinania. (ID 2f620ffb179be8cc5683255c26597fcf94356eddc248b091d2dff953f1091345, context-v1:84f350b2f0ce9bae07ad24c041960edea1ed4f864005dc0a63c9e469512ceeaa).
- AT-24:99: Inkluzje otwartych podzbiorów, ograniczenia presnopu. (ID 56822a99a4d658bcc172c39f074a06c72479b7b87606ce18b8c771a2ce57b6f4, context-v1:9ec97e8befc1cae0dbda5a50473223ebbac5fbb913ee3e2e93da7a4ced8a3205).
- AT-24:166: Inkluzja źdźbła podsnopu do źdźbła snopu. (ID 5ad9ce4027a469e4413b436aa0fdb808e681c06060c5a22b1f6e7940464707a7, context-v1:d9fb038de9980dc910b9c883dbf876bb0148817f08b2344e9a57c69afa159944).
- AT-24:1023: Inkluzja funkcji lokalnie stałych do gładkich w rezolwencie de Rhama. (ID 73caa2d6cf218009774f8ecb24c5dd755b75ccbba9752271e904250dcf93b72b, context-v1:5e9e09c0312753b25e529e92098a91bd767f31bc0870bd1998e00fca47ef6d23).
- AT-24:1042: Kanoniczna inkluzja zwartego podzbioru K do M; obraz odwrotny snopu. (ID 2e05ad27089fb337b60335f79da3dd44d07151a6350aefb07bbed78c1c09eb13, context-v1:4b296ad6d239e36929fe53161be121eed3b52209029e327aa397b58491602159).
- AT-24:1228: Inkluzje kompleksów względnych i kompleksów sekcji przy zawieraniu nośników. (ID 723191f672b0f3f78db335ed536651449907a10037e0c467b375626af771febe, context-v1:7f5014b2dc34f06f0527eecbbf79b7d06b03728fda8439bdb0173a1716fe84ba).
- AT-24:1234: Inkluzje przestrzeni sekcji z rosnącymi nośnikami, odwzorowania przejścia. (ID 75dda0e1d401bd29a615ae9ebcd8bfd87584957c61c67179578c5c738f6eb734, context-v1:0025e8f18611506edbecb8206a974bef3cf2accf81b7afe19173101fb1dcdbe4).
- AT-24:1818: Inkluzja kompleksu obciętego w kompleks I, quasi-izomorfizm. (ID 1bccdc54eb4987ccf243be12ca673d2f08f4627552baf158ed94c8662d2b83b7, context-v1:3232e62440fa8f7f60fad4e66124e5a855465ee2dc1b1cc6cc84857e0494de70).
- AT-25:1104: Naturalna inkluzja j_!F do j_*F, sekcje z warunkiem nośnika. (ID 7ef612927c5762ede1f9225dcdd4884335bdd3d2af116bef0ba4dcdea4297a95, context-v1:d53520197c3517f405643e13fcb330524118f673729280165721ca55b6adf96f).
- AT-26:2089: Inkluzja anularnego podzbioru A_t do C_t, obraz klasy cyklu. (ID 5d9124eaf03e4c4a57009d944bd996a0b07e2280766fc9d52c5f67c3b88bd574, context-v1:8e10268f855c2a3260b735d542d8451b50296e5a644727f8e0d2d91811e29028).
- AT-29:1665: Odczyt w. 1645–1675: włożenie wnętrza oznacza kanoniczną inkluzję wnętrza wiązki dysków do całej wiązki dysków, której homotopijną odwrotnością jest radialne zmniejszanie promienia; nie tłumaczenie embedding. (ID bb8249d12931a6527f731af7c73217298302ea622d568b9a31defbb210fa4444, context-v1:102fee3d87a93329c0566ae0c9b0d15dfc01a66d62e27921c145b929c0ff0191).
- AT-31:120: Odczyt w. 108–128: odwzorowania włączenia A,B jako podzbiorów M, własność bycia zanurzeniami (embeddings) nazwana wprost poprawnie w następnych wierszach. (ID 952914e6090ce841a4cd38f43c474469ede60297bcbfcca70047fb589eaaddbb, context-v1:1df674b4df0a12277f703dabee4d09d1ee0dc6063ec61b5d02abdf9d3aab46d7).

Cztery rejestry: aktualne źródła i techniczne dowody przypięte do a74c61b4d50545bc5ffe83df03673ee28b2feb79; poprzednie bloby, raporty i odczyty zachowane. Nie nadano pełnego DK-01 ALG-06/10, nie zamknięto ręcznej przeglądarki/archiwów i globalnej spójności. Usunięto z końcowego drzewa wyłącznie tymczasowy routing kandydata i odtworzono marker CI z bazy PR (historia wcześniejszych przebiegów zachowana). Nie zmieniono źródeł TeX, właściwych workflow ani ochrony produkcji. Integracja ITER6 otwarta do wymaganych bramek. Bez ponawiania CI/PDF na identycznych wejściach.
