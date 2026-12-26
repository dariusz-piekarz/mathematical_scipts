# AP — mapa migracyjna 488 etykiet ALG

AP-owner; migawka c71d56b1b11aac29cce510e66c15ceb0474ccecb. Projektowa klasyfikacja kompletna na poziomie etykiet (nie wykonana migracja). 7 źródeł głównych oraz 3 interfejsy. Zakresy środowisk LaTeX i bezpośrednio następujących proof odczytano mechanicznie; oddalone dowody obu wersji Nullstellensatz przypisano po nagłówkach. Nie utożsamiać granic środowisk z automatycznym wycięciem: tekst poprzedzający, założenia wspólne, rysunki, listy i nieetykietowane obliczenia wymagają decyzji właściciela. Nie ponawiano E3/DG-01.

## Źródła

| ALG | Blob | Etykiety główne |
|---|---|---:|
| 00 | 5da4153f9802f312fe4c2dc03408e3f5863beace | 25 |
| 01 | 4ec44141b30fb14f5920038d2b1f2737068cef99 | 29 |
| 04 | ae439f8c70f08db07b339bf94118b71202a7ca52 | 107 |
| 15 | 5a42d552294d3f1057a226698d576a5c1132b152 | 67 |
| 16 | 9a550408185710ac8361c158683d2cd7cbcfe3c4 | 73 |
| 17 | 6def4b4e114f9f66318fe819943bca4063ad07af | 121 |
| 18 | 974c9e0b9f9134f498789319f0b907cd36e4335d | 66 |
| 03 | 0c592cd50458d9d4b24101e242012de536a46bf3 | interfejs |
| 12 | 4c9b9f130002c6e953c67ecc10573cfe143dc91c | interfejs |
| 22 | eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31 | interfejs |

Bilans: 168 kandydatów AP, 22 etykiet do uzgodnienia z AA (nie oznacza usunięcia z ALG), 298 pozostających w ALG. Wszystkie 488 wierszy. Mapa AA 134/134 pozostaje odrębna. Dla tezy mieszanej, np. normalność na otwartych afinicznych, edim/regularność schematu, wybór jednego właściciela części algebraicznej nie pozwala przekierować pełnej tezy do węższego wyniku. Sekcje zachowują historyczne etykiety, nawet jeżeli zmieni się ich zawartość.

## Mapa etykiet i granice formalnych jednostek

| ALG | Wiersz etykiety | Etykieta | Projektowy właściciel | Środowisko | Wiersze jednostki | Wiersze dowodu |
|---|---:|---|---|---|---|---|
| 00 | 2 | `ch:pierscienie` | ALG-00 | navigation/other | — | — |
| 00 | 72 | `def:pierscien` | AA-09 | definicja | 71–86 | — |
| 00 | 103 | `lem:reguly` | AA-09 | lemat | 102–108 | 109–117 |
| 00 | 156 | `st:modulo` | AA-09 | stwierdzenie | 155–159 | 160–172 |
| 00 | 219 | `uw:formalna-funkcja` | AA-11 | uwaga | 218–244 | — |
| 00 | 316 | `lem:bezout-int` | AA-10 | lemat | 315–319 | 320–338 |
| 00 | 341 | `tw:jednostki-mod` | AA-10 | twierdzenie | 340–344 | 345–354 |
| 00 | 365 | `def:dziedzina-cialo` | AA-09 | definicja | 364–370 | — |
| 00 | 388 | `tw:skonczona` | AA-09 | twierdzenie | 387–390 | 391–399 |
| 00 | 671 | `tw:iloraz` | AA-09 | twierdzenie | 670–676 | 677–699 |
| 00 | 729 | `tw:izo` | AA-09 | twierdzenie | 728–735 | 736–755 |
| 00 | 789 | `tw:odp-idealow` | AA-09 | twierdzenie | 788–795 | 796–814 |
| 00 | 855 | `tw:crt` | AA-09 | twierdzenie | 854–864 | 865–894 |
| 00 | 944 | `tw:kryterium` | AA-09 | twierdzenie | 943–951 | 952–976 |
| 00 | 1035 | `tw:pierwiastek` | AP-01 | twierdzenie | 1034–1039 | 1040–1062 |
| 00 | 1113 | `tw:dzielenie` | AA-11 | twierdzenie | 1112–1117 | 1118–1139 |
| 00 | 1165 | `tw:korzenie` | AA-11 | twierdzenie | 1164–1168 | 1169–1181 |
| 00 | 1202 | `st:kx-glowne` | AA-11 | stwierdzenie | 1201–1207 | 1208–1223 |
| 00 | 1226 | `tw:bezout-pol` | AA-10 | twierdzenie | 1225–1232 | 1233–1240 |
| 00 | 1252 | `tw:irreducible` | AA-11 | twierdzenie | 1251–1257 | 1258–1277 |
| 00 | 1306 | `st:eval-point` | AP-08 | stwierdzenie | 1305–1313 | 1314–1337 |
| 00 | 1351 | `pr:parabola` | ALG-00 | przyklad | 1350–1393 | — |
| 00 | 1554 | `sec:ufd-preparation` | ALG-00 | navigation/other | — | — |
| 00 | 1580 | `lem:gauss-ufd` | AA-11 | lemat | 1579–1589 | 1590–1638 |
| 00 | 1641 | `tw:polynomial-UFD` | AA-11 | twierdzenie | 1640–1646 | 1647–1738 |
| 01 | 2 | `ch:afiniczna` | ALG-01 | navigation/other | — | — |
| 01 | 73 | `st:V-ideal` | ALG-01 | stwierdzenie | 72–77 | 78–87 |
| 01 | 133 | `tw:zariski-top` | ALG-01 | twierdzenie | 132–143 | 144–171 |
| 01 | 206 | `st:A1-top` | ALG-01 | stwierdzenie | 205–210 | 211–224 |
| 01 | 305 | `tw:I-basic` | ALG-01 | twierdzenie | 304–311 | 312–328 |
| 01 | 359 | `tw:galois` | ALG-01 | twierdzenie | 358–374 | 375–395 |
| 01 | 414 | `st:closure` | ALG-01 | stwierdzenie | 413–418 | 419–428 |
| 01 | 551 | `lem:acc` | AP-03 | lemat | 550–559 | 560–581 |
| 01 | 584 | `tw:hilbert-basis` | AP-03 | twierdzenie | 583–587 | 588–629 |
| 01 | 632 | `wn:noetherian-polys` | ALG-01 | wniosek | 631–637 | 638–655 |
| 01 | 735 | `tw:weak-NS` | AP-08 | twierdzenie | 734–740 | 1151–1183 |
| 01 | 752 | `tw:strong-NS` | AP-08 | twierdzenie | 751–760 | 1258–1272 |
| 01 | 830 | `lem:frac-construction` | AA-19 | lemat | 829–835 | 836–871 |
| 01 | 903 | `lem:independence-algebraic` | AA-21 | lemat | 902–911 | 912–932 |
| 01 | 935 | `lem:integral-finite` | AP-07 | lemat | 934–942 | 943–958 |
| 01 | 961 | `lem:determinant-integral` | AP-07 | lemat | 960–965 | 966–991 |
| 01 | 994 | `lem:field-integral` | AP-07 | lemat | 993–997 | 998–1005 |
| 01 | 1008 | `lem:localization-not-field` | AP-08 | lemat | 1007–1014 | 1015–1035 |
| 01 | 1038 | `tw:zariski-lemma` | AP-08 | twierdzenie | 1037–1044 | 1045–1093 |
| 01 | 1111 | `lem:maximal-exists` | AP-03 | lemat | 1110–1116 | 1117–1129 |
| 01 | 1132 | `lem:extension-trivial` | AP-08 | lemat | 1131–1137 | 1138–1149 |
| 01 | 1186 | `wn:maximal-point` | AP-08 | wniosek | 1185–1191 | 1192–1204 |
| 01 | 1218 | `lem:rabinowitsch` | AP-08 | lemat | 1217–1224 | 1225–1256 |
| 01 | 1299 | `tw:radical-correspondence` | ALG-01 | twierdzenie | 1298–1307 | 1308–1319 |
| 01 | 1338 | `wn:coordinate-ring` | ALG-01 | wniosek | 1337–1344 | 1345–1349 |
| 01 | 1389 | `tw:irreducible-prime` | ALG-01 | twierdzenie | 1388–1396 | 1397–1435 |
| 01 | 1470 | `tw:finite-components` | ALG-01 | twierdzenie | 1469–1478 | 1479–1525 |
| 01 | 1571 | `tw:affine-morphism` | ALG-01 | twierdzenie | 1570–1587 | 1588–1630 |
| 01 | 1658 | `pr:cusp` | ALG-01 | przyklad | 1657–1708 | — |
| 04 | 2 | `ch:krzywe-snopy` | ALG-04 | navigation/other | — | — |
| 04 | 8 | `sec:plan-krzywe` | ALG-04 | navigation/other | — | — |
| 04 | 32 | `sec:lokalizacja` | ALG-04 | navigation/other | — | — |
| 04 | 69 | `def:loc` | AP-02 | definicja | 68–79 | — |
| 04 | 103 | `st:loc-popr` | AP-02 | stwierdzenie | 102–108 | 109–135 |
| 04 | 138 | `tw:loc-up` | AP-02 | twierdzenie | 137–147 | 148–164 |
| 04 | 204 | `tw:Ap-local` | AP-02 | twierdzenie | 203–210 | 211–229 |
| 04 | 270 | `tw:idealy-loc` | AP-02 | twierdzenie | 269–280 | 281–302 |
| 04 | 317 | `sec:moduly` | ALG-04 | navigation/other | — | — |
| 04 | 424 | `tw:loc-exact` | AP-02 | twierdzenie | 423–431 | 432–444 |
| 04 | 487 | `tw:noeth-mod` | AP-03 | twierdzenie | 486–492 | 493–519 |
| 04 | 522 | `lem:nakayama` | AP-04 | lemat | 521–526 | 527–542 |
| 04 | 545 | `wn:generatory-local` | AP-04 | wniosek | 544–550 | 551–561 |
| 04 | 589 | `sec:flatness` | ALG-04 | navigation/other | — | — |
| 04 | 732 | `tw:lokalizacja-plaska` | AP-06 | twierdzenie | 731–738 | 739–778 |
| 04 | 814 | `sec:integral` | ALG-04 | navigation/other | — | — |
| 04 | 841 | `tw:integrality-module` | AP-07 | twierdzenie | 840–847 | 848–874 |
| 04 | 909 | `prz:normalizacja-ostrza` | AP-09 | przyklad | 908–950 | — |
| 04 | 1006 | `tw:primary-kx` | AP-10 | twierdzenie | 1005–1018 | 1019–1053 |
| 04 | 1076 | `tw:noether-norm` | AP-08 | twierdzenie | 1075–1084 | 1085–1132 |
| 04 | 1192 | `subsec:going-up` | ALG-04 | navigation/other | — | — |
| 04 | 1203 | `lem:integral-field` | AP-07 | lemat | 1202–1207 | 1208–1215 |
| 04 | 1218 | `tw:lying-over` | AP-07 | twierdzenie | 1217–1223 | 1224–1252 |
| 04 | 1255 | `tw:incomparability` | AP-07 | twierdzenie | 1254–1261 | 1262–1283 |
| 04 | 1286 | `tw:going-up` | AP-07 | twierdzenie | 1285–1294 | 1295–1302 |
| 04 | 1305 | `wn:dim-integral` | AP-09 | wniosek | 1304–1308 | 1309–1325 |
| 04 | 1328 | `tw:dim-trdeg` | AP-09 | twierdzenie | 1327–1335 | 1336–1389 |
| 04 | 1439 | `lem:param-local` | AP-18 | lemat | 1438–1444 | 1445–1453 |
| 04 | 1456 | `tw:dvr` | AP-17 | twierdzenie | 1455–1468 | 1469–1513 |
| 04 | 1516 | `wn:krzywa-dvr` | ALG-04 | wniosek | 1515–1521 | 1522–1537 |
| 04 | 1567 | `sec:snopy` | ALG-04 | navigation/other | — | — |
| 04 | 1610 | `def:snop` | ALG-04 | definicja | 1609–1624 | — |
| 04 | 1687 | `prz:presheaf-not-sheaf` | ALG-04 | przyklad | 1686–1711 | — |
| 04 | 1715 | `def:stalk` | ALG-04 | definicja | 1714–1724 | — |
| 04 | 1776 | `tw:germ-zero` | ALG-04 | twierdzenie | 1775–1781 | 1782–1788 |
| 04 | 1791 | `sec:spek-snop` | ALG-04 | navigation/other | — | — |
| 04 | 1793 | `ga:def:prime-spectrum` | AP-01 | definicja | 1793–1802 | — |
| 04 | 1877 | `def:O-Spec` | ALG-04 | definicja | 1876–1908 | — |
| 04 | 1911 | `tw:structural-sheaf` | ALG-04 | twierdzenie | 1910–1922 | 1923–2011 |
| 04 | 2014 | `ga:def:ringed-space` | ALG-04 | definicja | 2013–2020 | — |
| 04 | 2023 | `ga:def:locally-ringed-space` | ALG-04 | definicja | 2022–2033 | — |
| 04 | 2036 | `ga:def:ringed-space-morphism` | ALG-04 | definicja | 2035–2046 | — |
| 04 | 2049 | `ga:def:locally-ringed-space-morphism` | ALG-04 | definicja | 2048–2056 | — |
| 04 | 2100 | `ga:def:scheme` | ALG-04 | definicja | 2099–2109 | — |
| 04 | 2124 | `sec:wiazki` | ALG-04 | navigation/other | — | — |
| 04 | 2299 | `sec:curves-intro` | ALG-04 | navigation/other | — | — |
| 04 | 2357 | `def:ord` | ALG-04 | definicja | 2356–2374 | — |
| 04 | 2421 | `sec:divisors` | ALG-04 | navigation/other | — | — |
| 04 | 2528 | `def:O-D` | ALG-04 | definicja | 2527–2548 | 2550–2574 |
| 04 | 2577 | `tw:O-D-invertible` | ALG-04 | twierdzenie | 2576–2586 | 2587–2636 |
| 04 | 2640 | `tw:Pic-div` | ALG-04 | twierdzenie | 2639–2649 | 2650–2703 |
| 04 | 2733 | `sec:differentials` | ALG-04 | navigation/other | — | — |
| 04 | 2753 | `st:kahler` | AP-22 | stwierdzenie | 2752–2763 | 2764–2783 |
| 04 | 2905 | `sec:cech-curve` | ALG-04 | navigation/other | — | — |
| 04 | 2989 | `tw:curve-coh` | ALG-04 | twierdzenie | 2988–2996 | 2997–3018 |
| 04 | 3030 | `sec:rr` | ALG-04 | navigation/other | — | — |
| 04 | 3033 | `lem:exact-point` | ALG-04 | lemat | 3032–3049 | 3050–3074 |
| 04 | 3077 | `tw:rr-euler` | ALG-04 | twierdzenie | 3076–3086 | 3087–3143 |
| 04 | 3146 | `wn:div-zero` | ALG-04 | wniosek | 3145–3149 | 3150–3159 |
| 04 | 3162 | `tw:serre-curve` | ALG-04 | twierdzenie | 3161–3174 | — |
| 04 | 3204 | `tw:rr` | ALG-04 | twierdzenie | 3203–3212 | 3213–3229 |
| 04 | 3232 | `wn:degK` | ALG-04 | wniosek | 3231–3236 | 3237–3245 |
| 04 | 3264 | `sec:pp1-rr` | ALG-04 | navigation/other | — | — |
| 04 | 3267 | `tw:p1-coh` | ALG-04 | twierdzenie | 3266–3276 | 3277–3320 |
| 04 | 3363 | `sec:genus-plane` | ALG-04 | navigation/other | — | — |
| 04 | 3378 | `tw:adjunction-plane` | ALG-04 | twierdzenie | 3377–3386 | 3387–3463 |
| 04 | 3466 | `tw:plane-genus` | ALG-04 | twierdzenie | 3465–3474 | 3475–3481 |
| 04 | 3536 | `sec:elliptic` | ALG-04 | navigation/other | — | — |
| 04 | 3605 | `tw:elliptic-group` | ALG-04 | twierdzenie | 3604–3617 | 3618–3647 |
| 04 | 3767 | `sec:hurwitz` | ALG-04 | navigation/other | — | — |
| 04 | 3802 | `tw:RH` | ALG-04 | twierdzenie | 3801–3814 | 3815–3903 |
| 04 | 3972 | `sec:residua-p1` | ALG-04 | navigation/other | — | — |
| 04 | 4075 | `tw:sum-res-p1` | ALG-04 | twierdzenie | 4074–4083 | 4084–4125 |
| 04 | 4139 | `sec:serre-p1` | ALG-04 | navigation/other | — | — |
| 04 | 4148 | `tw:serre-p1-explicit` | ALG-04 | twierdzenie | 4147–4162 | 4163–4204 |
| 04 | 4270 | `sec:elliptic-poles` | ALG-04 | navigation/other | — | — |
| 04 | 4281 | `tw:ell-poles` | ALG-04 | twierdzenie | 4280–4287 | 4288–4298 |
| 04 | 4340 | `prz:weierstrass-LmO` | ALG-04 | przyklad | 4339–4426 | — |
| 04 | 4429 | `sec:ramification-examples` | ALG-04 | navigation/other | — | — |
| 04 | 4562 | `sec:cech-full` | ALG-04 | navigation/other | — | — |
| 04 | 4695 | `sec:affine-cech-proof` | ALG-04 | navigation/other | — | — |
| 04 | 4704 | `tw:affine-cech-exact` | AP-02 | twierdzenie | 4703–4717 | 4718–4789 |
| 04 | 4874 | `sec:residue-compact` | ALG-04 | navigation/other | — | — |
| 04 | 4912 | `tw:residue-general` | ALG-04 | twierdzenie | 4911–4919 | 4920–4945 |
| 04 | 5035 | `sec:principal-residue-pairing` | ALG-04 | navigation/other | — | — |
| 04 | 5159 | `st:cech-res-pairing` | ALG-04 | stwierdzenie | 5158–5177 | 5178–5195 |
| 04 | 5271 | `tw:serre-hodge-dependent` | ALG-04 | twierdzenie | 5270–5286 | 5287–5353 |
| 04 | 5376 | `sec:mittag-residue` | ALG-04 | navigation/other | — | — |
| 04 | 5418 | `tw:mittag-curve` | ALG-04 | twierdzenie | 5417–5434 | 5435–5516 |
| 04 | 5563 | `sec:summary-four` | ALG-04 | navigation/other | — | — |
| 04 | 5621 | `sec:ga4-residua-wielo` | ALG-04 | navigation/other | — | — |
| 04 | 5663 | `subsec:ga4-cauchy-product` | ALG-04 | navigation/other | — | — |
| 04 | 5666 | `tw:ga4-polydisc-cauchy` | ALG-04 | twierdzenie | 5665–5681 | 5682–5698 |
| 04 | 5701 | `wn:ga4-monomial-res` | ALG-04 | wniosek | 5700–5716 | 5717–5725 |
| 04 | 5779 | `subsec:ga4-groth-res` | ALG-04 | navigation/other | — | — |
| 04 | 5782 | `def:ga4-groth-res` | ALG-04 | definicja | 5781–5814 | — |
| 04 | 5832 | `tw:ga4-jac-res` | ALG-04 | twierdzenie | 5831–5845 | 5846–5863 |
| 04 | 5891 | `subsec:ga4-res-multiple` | ALG-04 | navigation/other | — | — |
| 04 | 5897 | `tw:ga4-res-monomial` | ALG-04 | twierdzenie | 5896–5907 | 5908–5921 |
| 04 | 5954 | `tw:ga4-res-transform` | ALG-04 | twierdzenie | 5953–5970 | — |
| 04 | 5996 | `prz:ga4-res-degenerate` | ALG-04 | przyklad | 5995–6038 | — |
| 04 | 6041 | `st:ga4-res-annihilates` | ALG-04 | stwierdzenie | 6040–6050 | 6051–6076 |
| 04 | 6113 | `subsec:ga4-poincare-res` | ALG-04 | navigation/other | — | — |
| 04 | 6116 | `def:ga4-poincare-res` | ALG-04 | definicja | 6115–6131 | 6132–6152 |
| 04 | 6203 | `subsec:ga4-global-multi-res` | ALG-04 | navigation/other | — | — |
| 04 | 6206 | `prz:ga4-four-residues` | ALG-04 | przyklad | 6205–6241 | — |
| 04 | 6244 | `tw:ga4-euler-jacobi` | ALG-04 | twierdzenie | 6243–6255 | — |
| 15 | 2 | `ga:ch:divisors-picard` | ALG-15 | navigation/other | — | — |
| 15 | 5 | `ga:sec:divisor-rational-functions` | ALG-15 | navigation/other | — | — |
| 15 | 23 | `ga:lem:divisor-function-field` | ALG-15 | lemat | 22–29 | 30–43 |
| 15 | 46 | `ga:def:rational-function-sheaf` | ALG-15 | definicja | 45–54 | 56–70 |
| 15 | 73 | `ga:ex:divisor-rational-units` | ALG-15 | przyklad | 72–88 | — |
| 15 | 91 | `ga:sec:cartier-divisors` | ALG-15 | navigation/other | — | — |
| 15 | 94 | `ga:def:cartier-divisor` | ALG-15 | definicja | 93–111 | 112–139 |
| 15 | 142 | `ga:def:cartier-principal-effective` | ALG-15 | definicja | 141–150 | — |
| 15 | 153 | `ga:thm:effective-cartier-ideal` | ALG-15 | twierdzenie | 152–160 | 161–188 |
| 15 | 191 | `ga:ex:cartier-double-line` | ALG-15 | przyklad | 190–209 | — |
| 15 | 212 | `ga:ex:cartier-infinity` | ALG-15 | przyklad | 211–229 | — |
| 15 | 232 | `ga:sec:cartier-line-bundle` | ALG-15 | navigation/other | — | — |
| 15 | 241 | `ga:def:cartier-line-bundle` | ALG-15 | definicja | 240–256 | — |
| 15 | 259 | `ga:thm:cartier-line-bundle` | ALG-15 | twierdzenie | 258–283 | 284–349 |
| 15 | 352 | `ga:ex:cartier-twists-p1` | ALG-15 | przyklad | 351–379 | — |
| 15 | 382 | `ga:sec:cartier-picard` | ALG-15 | navigation/other | — | — |
| 15 | 385 | `ga:def:picard-group` | ALG-15 | definicja | 384–394 | 395–411 |
| 15 | 414 | `ga:thm:cartier-picard` | ALG-15 | twierdzenie | 413–430 | 431–493 |
| 15 | 496 | `ga:thm:picard-cocycles` | ALG-15 | twierdzenie | 495–510 | 511–564 |
| 15 | 567 | `ga:ex:cartier-picard-p1` | ALG-15 | przyklad | 566–634 | — |
| 15 | 637 | `ga:sec:normal-codimension-one` | ALG-15 | navigation/other | — | — |
| 15 | 646 | `ga:def:normal-scheme` | ALG-15 | definicja | 645–653 | — |
| 15 | 656 | `ga:lem:normal-affine-local` | AP-17 | lemat | 655–668 | 669–720 |
| 15 | 723 | `ga:ex:normal-cusp-comparison` | ALG-15 | przyklad | 722–757 | — |
| 15 | 760 | `ga:thm:normal-local-dvr` | AP-17 | twierdzenie | 759–765 | 766–820 |
| 15 | 823 | `ga:def:prime-divisor` | ALG-15 | definicja | 822–838 | — |
| 15 | 841 | `ga:cor:divisor-order` | ALG-15 | wniosek | 840–862 | 863–890 |
| 15 | 893 | `ga:ex:prime-divisor-orders` | ALG-15 | przyklad | 892–917 | — |
| 15 | 920 | `ga:sec:weil-divisors` | ALG-15 | navigation/other | — | — |
| 15 | 929 | `ga:def:weil-divisor` | ALG-15 | definicja | 928–941 | — |
| 15 | 944 | `ga:thm:principal-weil-divisor` | ALG-15 | twierdzenie | 943–956 | 957–999 |
| 15 | 1002 | `ga:def:divisor-class-group` | ALG-15 | definicja | 1001–1014 | — |
| 15 | 1017 | `ga:thm:ufd-trivial-class-group` | ALG-15 | twierdzenie | 1016–1021 | 1022–1051 |
| 15 | 1054 | `ga:ex:weil-affine-plane` | ALG-15 | przyklad | 1053–1090 | — |
| 15 | 1093 | `ga:ex:weil-p1-arbitrary-field` | ALG-15 | przyklad | 1092–1139 | — |
| 15 | 1142 | `ga:sec:normal-intersection-height-one` | ALG-15 | navigation/other | — | — |
| 15 | 1151 | `ga:thm:normal-intersection-height-one` | AP-17 | twierdzenie | 1150–1160 | 1161–1238 |
| 15 | 1241 | `ga:cor:normal-regularity-orders` | ALG-15 | wniosek | 1240–1258 | 1259–1278 |
| 15 | 1281 | `ga:ex:normal-punctured-plane` | ALG-15 | przyklad | 1280–1308 | — |
| 15 | 1311 | `ga:sec:cartier-weil-comparison` | ALG-15 | navigation/other | — | — |
| 15 | 1314 | `ga:thm:cartier-weil-comparison` | ALG-15 | twierdzenie | 1313–1334 | 1335–1372 |
| 15 | 1375 | `ga:cor:picard-class-inclusion` | ALG-15 | wniosek | 1374–1379 | 1380–1395 |
| 15 | 1398 | `ga:def:locally-factorial` | ALG-15 | definicja | 1397–1404 | — |
| 15 | 1407 | `ga:thm:locally-factorial-cartier-weil` | ALG-15 | twierdzenie | 1406–1414 | 1415–1481 |
| 15 | 1484 | `ga:ex:cartier-weil-standard-spaces` | ALG-15 | przyklad | 1483–1521 | — |
| 15 | 1524 | `ga:sec:non-cartier-cone` | ALG-15 | navigation/other | — | — |
| 15 | 1527 | `ga:ex:quadric-cone-non-cartier` | ALG-15 | przyklad | 1526–1688 | — |
| 15 | 1691 | `ga:sec:divisor-localization` | ALG-15 | navigation/other | — | — |
| 15 | 1701 | `ga:thm:class-group-localization` | ALG-15 | twierdzenie | 1700–1722 | 1723–1784 |
| 15 | 1787 | `ga:cor:class-group-codim-two` | ALG-15 | wniosek | 1786–1793 | 1794–1800 |
| 15 | 1803 | `ga:ex:class-group-localization-p1` | ALG-15 | przyklad | 1802–1840 | — |
| 15 | 1843 | `ga:sec:class-group-factoriality` | ALG-15 | navigation/other | — | — |
| 15 | 1846 | `ga:thm:class-group-factoriality` | ALG-15 | twierdzenie | 1845–1856 | 1857–1942 |
| 15 | 1945 | `ga:cor:cartier-weil-factorial-equivalence` | ALG-15 | wniosek | 1944–1955 | 1956–1994 |
| 15 | 1997 | `ga:sec:quadric-cone-class-picard` | ALG-15 | navigation/other | — | — |
| 15 | 2000 | `ga:ex:quadric-cone-class-picard` | ALG-15 | przyklad | 1999–2087 | — |
| 15 | 2090 | `ga:ex:punctured-cone-picard` | ALG-15 | przyklad | 2089–2152 | — |
| 15 | 2155 | `ga:sec:weil-divisor-sheaves` | ALG-15 | navigation/other | — | — |
| 15 | 2163 | `ga:def:reflexive-sheaf` | ALG-15 | definicja | 2162–2172 | — |
| 15 | 2175 | `ga:lem:fractional-module-double-dual` | AP-17 | lemat | 2174–2188 | 2189–2280 |
| 15 | 2283 | `ga:def:weil-divisor-sheaf` | ALG-15 | definicja | 2282–2299 | — |
| 15 | 2302 | `ga:thm:weil-divisor-sheaf` | ALG-15 | twierdzenie | 2301–2307 | 2308–2472 |
| 15 | 2475 | `ga:sec:reflexive-rank-one-class-group` | ALG-15 | navigation/other | — | — |
| 15 | 2478 | `ga:thm:reflexive-class-group` | ALG-15 | twierdzenie | 2477–2485 | 2486–2572 |
| 15 | 2575 | `ga:thm:reflexive-product` | ALG-15 | twierdzenie | 2574–2587 | 2588–2639 |
| 15 | 2642 | `ga:ex:reflexive-quadric-cone` | ALG-15 | przyklad | 2641–2701 | — |
| 15 | 2704 | `ga:sec:divisors-picard-summary` | ALG-15 | navigation/other | — | — |
| 16 | 2 | `ga:ch:proj-hilbert-ample` | ALG-16 | navigation/other | — | — |
| 16 | 5 | `ga:sec:proj-affine-gluing` | ALG-16 | navigation/other | — | — |
| 16 | 20 | `ga:lem:proj-homogeneous-prime-chart` | ALG-16 | lemat | 19–32 | 33–84 |
| 16 | 87 | `ga:thm:proj-chart-transitions` | ALG-16 | twierdzenie | 86–98 | 99–139 |
| 16 | 142 | `ga:ex:proj-weighted-charts` | ALG-16 | przyklad | 141–164 | — |
| 16 | 167 | `ga:sec:proj-graded-module-sheaves` | ALG-16 | navigation/other | — | — |
| 16 | 170 | `ga:thm:proj-graded-module-sheaf` | ALG-16 | twierdzenie | 169–179 | 180–214 |
| 16 | 217 | `ga:def:proj-twist` | ALG-16 | definicja | 216–225 | — |
| 16 | 228 | `ga:thm:proj-degree-one-twists` | ALG-16 | twierdzenie | 227–240 | 241–259 |
| 16 | 262 | `ga:ex:proj-weighted-twist-multiplication` | ALG-16 | przyklad | 261–285 | — |
| 16 | 288 | `ga:sec:proj-veronese` | ALG-16 | navigation/other | — | — |
| 16 | 291 | `ga:def:proj-veronese` | AP-13 | definicja | 290–301 | — |
| 16 | 304 | `ga:thm:proj-veronese-invariance` | ALG-16 | twierdzenie | 303–319 | 320–360 |
| 16 | 363 | `ga:lem:proj-veronese-generation` | AP-13 | lemat | 362–369 | 370–381 |
| 16 | 384 | `ga:sec:proj-closed-subschemes` | ALG-16 | navigation/other | — | — |
| 16 | 387 | `ga:thm:proj-homogeneous-quotient` | ALG-16 | twierdzenie | 386–399 | 400–432 |
| 16 | 435 | `ga:def:proj-saturated-ideal` | AP-13 | definicja | 434–449 | — |
| 16 | 452 | `ga:thm:proj-saturated-correspondence` | ALG-16 | twierdzenie | 451–470 | 471–531 |
| 16 | 534 | `ga:cor:proj-closed-saturated` | ALG-16 | wniosek | 533–541 | 542–555 |
| 16 | 558 | `ga:ex:proj-double-point-saturation` | ALG-16 | przyklad | 557–593 | — |
| 16 | 596 | `ga:ex:proj-veronese-conic` | ALG-16 | przyklad | 595–646 | — |
| 16 | 649 | `ga:sec:proj-hilbert-polynomial` | ALG-16 | navigation/other | — | — |
| 16 | 667 | `ga:def:proj-hilbert-function` | AP-13 | definicja | 666–676 | — |
| 16 | 679 | `ga:thm:proj-hilbert-series` | AP-13 | twierdzenie | 678–688 | 689–728 |
| 16 | 731 | `ga:thm:proj-hilbert-polynomial` | AP-13 | twierdzenie | 730–736 | 737–770 |
| 16 | 773 | `ga:cor:proj-hilbert-additivity` | AP-13 | wniosek | 772–780 | 781–790 |
| 16 | 793 | `ga:ex:proj-hilbert-hypersurface` | AP-13 | przyklad | 792–837 | — |
| 16 | 840 | `ga:ex:proj-hilbert-saturation` | ALG-16 | przyklad | 839–862 | — |
| 16 | 865 | `ga:sec:proj-hilbert-euler` | ALG-16 | navigation/other | — | — |
| 16 | 874 | `ga:lem:proj-coherent-graded-presentation` | ALG-16 | lemat | 873–879 | 880–911 |
| 16 | 914 | `ga:lem:proj-hilbert-global-sections` | ALG-16 | lemat | 913–922 | 923–974 |
| 16 | 977 | `ga:def:proj-euler-characteristic` | ALG-16 | definicja | 976–991 | — |
| 16 | 994 | `ga:lem:proj-graded-prime-filtration` | AP-13 | lemat | 993–1000 | 1001–1022 |
| 16 | 1025 | `ga:thm:proj-hilbert-euler` | ALG-16 | twierdzenie | 1024–1038 | 1039–1097 |
| 16 | 1100 | `ga:cor:proj-scheme-hilbert-euler` | ALG-16 | wniosek | 1099–1118 | 1119–1136 |
| 16 | 1139 | `ga:ex:proj-hilbert-euler-plane-curve` | ALG-16 | przyklad | 1138–1171 | — |
| 16 | 1174 | `ga:sec:proj-hilbert-dimension-degree` | ALG-16 | navigation/other | — | — |
| 16 | 1177 | `ga:lem:proj-graded-noether-normalization` | AP-13 | lemat | 1176–1186 | 1187–1224 |
| 16 | 1227 | `ga:thm:proj-hilbert-dimension` | ALG-16 | twierdzenie | 1226–1237 | 1238–1349 |
| 16 | 1352 | `ga:def:proj-degree` | ALG-16 | definicja | 1351–1361 | — |
| 16 | 1364 | `ga:st:proj-degree-positive-integer` | ALG-16 | stwierdzenie | 1363–1366 | 1367–1380 |
| 16 | 1383 | `ga:ex:proj-degree-veronese` | ALG-16 | przyklad | 1382–1408 | — |
| 16 | 1411 | `ga:sec:proj-hyperplane-sections` | ALG-16 | navigation/other | — | — |
| 16 | 1414 | `ga:thm:proj-hyperplane-hilbert` | ALG-16 | twierdzenie | 1413–1432 | 1433–1490 |
| 16 | 1493 | `ga:lem:proj-zero-dimensional-degree` | ALG-16 | lemat | 1492–1505 | 1506–1563 |
| 16 | 1566 | `ga:cor:proj-degree-linear-section` | ALG-16 | wniosek | 1565–1579 | 1580–1595 |
| 16 | 1598 | `ga:ex:proj-degree-conic-tangent` | ALG-16 | przyklad | 1597–1625 | — |
| 16 | 1628 | `ga:sec:proj-line-bundle-morphisms` | ALG-16 | navigation/other | — | — |
| 16 | 1636 | `ga:thm:proj-morphism-by-sections` | ALG-16 | twierdzenie | 1635–1646 | 1647–1697 |
| 16 | 1700 | `ga:cor:proj-morphism-classification` | ALG-16 | wniosek | 1699–1707 | 1708–1719 |
| 16 | 1722 | `ga:def:proj-very-ample` | ALG-16 | definicja | 1721–1732 | — |
| 16 | 1735 | `ga:ex:proj-generated-not-very-ample` | ALG-16 | przyklad | 1734–1766 | — |
| 16 | 1769 | `ga:sec:proj-ample-line-bundles` | ALG-16 | navigation/other | — | — |
| 16 | 1780 | `ga:lem:proj-segre-embedding` | ALG-16 | lemat | 1779–1791 | 1792–1811 |
| 16 | 1814 | `ga:lem:proj-very-ample-tensor-generated` | ALG-16 | lemat | 1813–1819 | 1820–1843 |
| 16 | 1846 | `ga:def:proj-ample` | ALG-16 | definicja | 1845–1850 | — |
| 16 | 1853 | `ga:thm:proj-ample-criteria` | ALG-16 | twierdzenie | 1852–1878 | 1879–1913 |
| 16 | 1916 | `ga:cor:proj-ample-tensor-powers` | ALG-16 | wniosek | 1915–1925 | 1926–1949 |
| 16 | 1952 | `ga:ex:proj-ample-projective-space` | ALG-16 | przyklad | 1951–1973 | — |
| 16 | 1976 | `ga:sec:proj-separation-points-tangents` | ALG-16 | navigation/other | — | — |
| 16 | 1992 | `ga:def:proj-separation-points-tangents` | ALG-16 | definicja | 1991–2009 | — |
| 16 | 2012 | `ga:thm:proj-separation-embedding` | ALG-16 | twierdzenie | 2011–2018 | 2019–2161 |
| 16 | 2164 | `ga:ex:proj-point-tangent-separation` | ALG-16 | przyklad | 2163–2191 | — |
| 16 | 2194 | `ga:sec:proj-cohomological-ampleness` | ALG-16 | navigation/other | — | — |
| 16 | 2197 | `ga:lem:proj-zero-regular-generation` | ALG-16 | lemat | 2196–2206 | 2207–2317 |
| 16 | 2320 | `ga:thm:proj-cohomological-ampleness` | ALG-16 | twierdzenie | 2319–2329 | 2330–2365 |
| 16 | 2368 | `ga:ex:proj-vanishing-not-ample` | ALG-16 | przyklad | 2367–2384 | — |
| 16 | 2387 | `ga:sec:proj-section-ring` | ALG-16 | navigation/other | — | — |
| 16 | 2390 | `ga:def:proj-section-ring` | ALG-16 | definicja | 2389–2404 | — |
| 16 | 2407 | `ga:lem:proj-eventual-ring-equality` | ALG-16 | lemat | 2406–2414 | 2415–2441 |
| 16 | 2444 | `ga:thm:proj-ample-section-ring` | ALG-16 | twierdzenie | 2443–2453 | 2454–2600 |
| 16 | 2603 | `ga:ex:proj-section-ring-p1` | ALG-16 | przyklad | 2602–2629 | — |
| 16 | 2632 | `ga:sec:proj-hilbert-ample-summary` | ALG-16 | navigation/other | — | — |
| 17 | 2 | `ga:ch:local-algebra` | ALG-17 | navigation/other | — | — |
| 17 | 5 | `ga:sec:local-regularity` | ALG-17 | navigation/other | — | — |
| 17 | 20 | `ga:def:local-embedding-dimension` | AP-09 | definicja | 19–32 | — |
| 17 | 35 | `ga:st:local-maximal-generators` | AP-09 | stwierdzenie | 34–38 | 39–53 |
| 17 | 56 | `ga:cor:local-regular-zero` | AP-09 | wniosek | 55–59 | 60–68 |
| 17 | 71 | `ga:def:local-associated-graded` | AP-14 | definicja | 70–86 | — |
| 17 | 89 | `ga:thm:local-graded-surjection` | AP-14 | twierdzenie | 88–99 | 100–117 |
| 17 | 120 | `ga:lem:local-graded-localization` | AP-14 | lemat | 119–128 | 129–148 |
| 17 | 151 | `ga:ex:local-affine-regular` | AP-16 | przyklad | 150–189 | — |
| 17 | 192 | `ga:ex:local-node-and-dual-numbers` | AP-14 | przyklad | 191–237 | — |
| 17 | 240 | `ga:sec:local-artin-rees` | ALG-17 | navigation/other | — | — |
| 17 | 248 | `ga:def:local-rees` | AP-14 | definicja | 247–264 | — |
| 17 | 267 | `ga:lem:local-rees-finite` | AP-14 | lemat | 266–279 | 280–307 |
| 17 | 310 | `ga:thm:local-artin-rees` | AP-14 | twierdzenie | 309–320 | 321–359 |
| 17 | 362 | `ga:cor:local-adic-submodule` | AP-14 | wniosek | 361–369 | 370–385 |
| 17 | 388 | `ga:ex:local-artin-rees-shift` | AP-14 | przyklad | 387–417 | — |
| 17 | 420 | `ga:sec:local-krull-intersection` | ALG-17 | navigation/other | — | — |
| 17 | 423 | `ga:thm:local-krull-intersection` | AP-14 | twierdzenie | 422–435 | 436–453 |
| 17 | 456 | `ga:cor:local-finite-order` | AP-14 | wniosek | 455–472 | 473–490 |
| 17 | 493 | `ga:cor:local-graded-domain` | AP-14 | wniosek | 492–499 | 500–510 |
| 17 | 513 | `ga:ex:local-krull-jacobson` | AP-14 | przyklad | 512–528 | — |
| 17 | 531 | `ga:sec:local-hilbert-samuel` | ALG-17 | navigation/other | — | — |
| 17 | 559 | `ga:def:local-hilbert-samuel` | AP-16 | definicja | 558–575 | — |
| 17 | 578 | `ga:thm:local-hilbert-samuel-polynomial` | AP-16 | twierdzenie | 577–585 | 586–634 |
| 17 | 643 | `ga:lem:local-hilbert-samuel-quotient` | AP-16 | lemat | 642–649 | 650–687 |
| 17 | 690 | `ga:lem:local-chain-hilbert-bound` | AP-16 | lemat | 689–695 | 696–725 |
| 17 | 728 | `ga:lem:local-minimal-primes-finite` | AP-10 | lemat | 727–733 | 734–765 |
| 17 | 768 | `ga:lem:local-prime-avoidance` | AP-10 | lemat | 767–773 | 774–793 |
| 17 | 796 | `ga:lem:local-system-parameters` | AP-16 | lemat | 795–800 | 801–844 |
| 17 | 847 | `ga:lem:local-primary-generator-bound` | AP-16 | lemat | 846–851 | 852–891 |
| 17 | 894 | `ga:thm:local-hilbert-samuel-dimension` | AP-16 | twierdzenie | 893–900 | 901–911 |
| 17 | 914 | `ga:cor:local-krull-height` | AP-16 | wniosek | 913–922 | 923–938 |
| 17 | 941 | `ga:sec:local-regular-characterization` | ALG-17 | navigation/other | — | — |
| 17 | 950 | `ga:thm:local-regular-graded` | AP-18 | twierdzenie | 949–970 | 971–1042 |
| 17 | 1045 | `ga:lem:local-graded-regular-quotient` | AP-18 | lemat | 1044–1056 | 1057–1099 |
| 17 | 1102 | `ga:def:local-regular-sequence` | AP-18 | definicja | 1101–1117 | — |
| 17 | 1120 | `ga:thm:local-regular-parameters` | AP-18 | twierdzenie | 1119–1134 | 1135–1171 |
| 17 | 1174 | `ga:cor:local-regular-dvr` | AP-18 | wniosek | 1173–1178 | 1179–1205 |
| 17 | 1208 | `ga:ex:local-parameters-not-minimal-generators` | AP-18 | przyklad | 1207–1254 | — |
| 17 | 1257 | `ga:sec:local-associated-primes` | ALG-17 | navigation/other | — | — |
| 17 | 1268 | `ga:def:local-associated-prime` | AP-10 | definicja | 1267–1281 | — |
| 17 | 1284 | `ga:lem:local-max-annihilator` | AP-10 | lemat | 1283–1289 | 1290–1303 |
| 17 | 1306 | `ga:lem:local-ass-exact` | AP-10 | lemat | 1305–1313 | 1314–1334 |
| 17 | 1337 | `ga:thm:local-ass-finite` | AP-10 | twierdzenie | 1336–1349 | 1350–1369 |
| 17 | 1372 | `ga:thm:local-zero-divisors-ass` | AP-10 | twierdzenie | 1371–1378 | 1379–1391 |
| 17 | 1394 | `ga:thm:local-ass-localization` | AP-10 | twierdzenie | 1393–1404 | 1405–1439 |
| 17 | 1442 | `ga:def:local-module-support` | AP-10 | definicja | 1441–1456 | — |
| 17 | 1459 | `ga:lem:local-support-min-ass` | AP-10 | lemat | 1458–1465 | 1466–1508 |
| 17 | 1511 | `ga:ex:local-embedded-associated-prime` | AP-10 | przyklad | 1510–1551 | — |
| 17 | 1554 | `ga:sec:local-depth` | ALG-17 | navigation/other | — | — |
| 17 | 1562 | `ga:lem:local-depth-dimension-drop` | AP-19 | lemat | 1561–1568 | 1569–1603 |
| 17 | 1606 | `ga:def:local-depth` | AP-19 | definicja | 1605–1617 | — |
| 17 | 1620 | `ga:lem:local-depth-zero` | AP-19 | lemat | 1619–1627 | 1628–1652 |
| 17 | 1655 | `ga:lem:local-ext-residue-action` | AP-19 | lemat | 1654–1661 | 1662–1680 |
| 17 | 1683 | `ga:thm:local-depth-ext` | AP-19 | twierdzenie | 1682–1698 | 1699–1771 |
| 17 | 1774 | `ga:ex:local-depth-embedded` | AP-19 | przyklad | 1773–1797 | — |
| 17 | 1800 | `ga:sec:local-cohen-macaulay` | ALG-17 | navigation/other | — | — |
| 17 | 1810 | `ga:lem:local-ass-regular-reduction` | AP-19 | lemat | 1809–1816 | 1817–1871 |
| 17 | 1874 | `ga:thm:local-depth-associated-bound` | AP-19 | twierdzenie | 1873–1880 | 1881–1904 |
| 17 | 1907 | `ga:def:local-cohen-macaulay` | AP-19 | definicja | 1906–1921 | — |
| 17 | 1924 | `ga:cor:local-regular-cm` | AP-19 | wniosek | 1923–1927 | 1928–1937 |
| 17 | 1940 | `ga:cor:local-cm-ass-equidimensional` | AP-19 | wniosek | 1939–1950 | 1951–1978 |
| 17 | 1981 | `ga:def:local-module-parameters` | AP-19 | definicja | 1980–1988 | — |
| 17 | 1991 | `ga:lem:local-module-parameters` | AP-19 | lemat | 1990–2002 | 2003–2068 |
| 17 | 2071 | `ga:thm:local-cm-parameters` | AP-19 | twierdzenie | 2070–2081 | 2082–2134 |
| 17 | 2137 | `ga:thm:local-depth-localization-bound` | AP-19 | twierdzenie | 2136–2145 | 2146–2186 |
| 17 | 2189 | `ga:cor:local-cm-localization` | AP-19 | wniosek | 2188–2200 | 2201–2235 |
| 17 | 2238 | `ga:ex:local-cm-node` | AP-19 | przyklad | 2237–2286 | — |
| 17 | 2289 | `ga:sec:local-koszul` | ALG-17 | navigation/other | — | — |
| 17 | 2300 | `ga:def:local-koszul` | AP-18 | definicja | 2299–2324 | — |
| 17 | 2327 | `ga:st:local-koszul-basic` | AP-18 | stwierdzenie | 2326–2337 | 2338–2382 |
| 17 | 2385 | `ga:lem:local-koszul-extension` | AP-18 | lemat | 2384–2395 | 2396–2434 |
| 17 | 2437 | `ga:thm:local-koszul-regular` | AP-18 | twierdzenie | 2436–2450 | 2451–2501 |
| 17 | 2504 | `ga:cor:local-regular-permutation` | AP-18 | wniosek | 2503–2508 | 2509–2524 |
| 17 | 2527 | `ga:thm:local-koszul-self-dual` | AP-18 | twierdzenie | 2526–2546 | 2547–2616 |
| 17 | 2619 | `ga:ex:local-koszul-two-elements` | AP-18 | przyklad | 2618–2652 | — |
| 17 | 2655 | `ga:sec:local-complete-intersections` | ALG-17 | navigation/other | — | — |
| 17 | 2658 | `ga:def:local-complete-intersection` | AP-20 | definicja | 2657–2683 | — |
| 17 | 2686 | `ga:thm:local-ci-cm` | AP-20 | twierdzenie | 2685–2694 | 2695–2722 |
| 17 | 2725 | `ga:cor:local-hypersurface-cm` | AP-20 | wniosek | 2724–2731 | 2732–2740 |
| 17 | 2743 | `ga:ex:local-ci-fat-point` | AP-20 | przyklad | 2742–2774 | — |
| 17 | 2777 | `ga:sec:local-serre-normality` | ALG-17 | navigation/other | — | — |
| 17 | 2786 | `ga:def:local-serre-conditions` | AP-20 | definicja | 2785–2812 | — |
| 17 | 2829 | `ga:lem:local-serre-s1-ass` | AP-20 | lemat | 2828–2833 | 2834–2856 |
| 17 | 2859 | `ga:thm:local-serre-reduced` | AP-20 | twierdzenie | 2858–2862 | 2863–2910 |
| 17 | 2913 | `ga:lem:local-serre-s2-intersection` | AP-20 | lemat | 2912–2922 | 2923–2962 |
| 17 | 2965 | `ga:lem:local-normal-depth-two` | AP-20 | lemat | 2964–2971 | 2972–3010 |
| 17 | 3013 | `ga:thm:local-serre-normality` | AP-20 | twierdzenie | 3012–3017 | 3018–3174 |
| 17 | 3177 | `ga:cor:local-cm-normal-serre` | AP-20 | wniosek | 3176–3185 | 3186–3199 |
| 17 | 3202 | `ga:ex:local-serre-s2-not-r1` | AP-20 | przyklad | 3201–3219 | — |
| 17 | 3222 | `ga:ex:local-serre-r1-not-s2` | AP-20 | przyklad | 3221–3360 | — |
| 17 | 3363 | `ga:sec:local-cm-type` | ALG-17 | navigation/other | — | — |
| 17 | 3371 | `ga:def:local-cm-type` | AP-21 | definicja | 3370–3379 | — |
| 17 | 3398 | `ga:lem:local-ext-change-regular` | AP-21 | lemat | 3397–3409 | 3410–3504 |
| 17 | 3507 | `ga:cor:local-type-reduction` | AP-21 | wniosek | 3506–3521 | 3522–3554 |
| 17 | 3557 | `ga:sec:local-artinian-gorenstein` | ALG-17 | navigation/other | — | — |
| 17 | 3560 | `ga:def:local-socle` | AP-21 | definicja | 3559–3569 | — |
| 17 | 3572 | `ga:def:local-gorenstein` | AP-21 | definicja | 3571–3583 | — |
| 17 | 3586 | `ga:cor:local-gorenstein-socle` | AP-21 | wniosek | 3585–3597 | 3598–3605 |
| 17 | 3608 | `ga:thm:local-ci-gorenstein` | AP-21 | twierdzenie | 3607–3614 | 3615–3636 |
| 17 | 3639 | `ga:lem:local-artinian-k-dual` | AP-21 | lemat | 3638–3655 | 3656–3719 |
| 17 | 3722 | `ga:ex:local-artinian-types` | AP-21 | przyklad | 3721–3764 | — |
| 17 | 3767 | `ga:sec:local-canonical-modules` | ALG-17 | navigation/other | — | — |
| 17 | 3782 | `ga:lem:local-finite-length-ext` | AP-21 | lemat | 3781–3791 | 3792–3821 |
| 17 | 3824 | `ga:thm:local-canonical-existence` | AP-21 | twierdzenie | 3823–3846 | 3847–3940 |
| 17 | 3943 | `ga:lem:local-canonical-artin-type` | AP-21 | lemat | 3942–3952 | 3953–3997 |
| 17 | 4000 | `ga:thm:local-canonical-gorenstein` | AP-21 | twierdzenie | 3999–4013 | 4014–4077 |
| 17 | 4080 | `ga:ex:local-canonical-ci` | AP-21 | przyklad | 4079–4099 | — |
| 17 | 4102 | `ga:sec:local-gorenstein-injective` | ALG-17 | navigation/other | — | — |
| 17 | 4105 | `ga:def:local-injective-dimension` | AP-21 | definicja | 4104–4115 | — |
| 17 | 4118 | `ga:lem:local-injective-test` | AP-21 | lemat | 4117–4125 | 4126–4153 |
| 17 | 4156 | `ga:lem:local-minimal-free-resolution` | AP-21 | lemat | 4155–4170 | 4171–4190 |
| 17 | 4193 | `ga:thm:local-regular-injective-dimension` | AP-21 | twierdzenie | 4192–4199 | 4200–4226 |
| 17 | 4229 | `ga:thm:local-canonical-injective-dimension` | AP-21 | twierdzenie | 4228–4244 | 4245–4320 |
| 17 | 4323 | `ga:lem:local-artin-finite-injective` | AP-21 | lemat | 4322–4329 | 4330–4437 |
| 17 | 4440 | `ga:thm:local-gorenstein-injective` | AP-21 | twierdzenie | 4439–4450 | 4451–4491 |
| 17 | 4506 | `ga:sec:local-strict-hierarchy` | ALG-17 | navigation/other | — | — |
| 17 | 4518 | `ga:lem:local-ci-quadratic-bound` | AP-20 | lemat | 4517–4530 | 4531–4596 |
| 17 | 4599 | `ga:ex:local-gorenstein-not-ci` | AP-21 | przyklad | 4598–4671 | — |
| 17 | 4674 | `ga:ex:local-hilbert-samuel-examples` | AP-21 | przyklad | 4673–4716 | — |
| 17 | 4719 | `ga:sec:local-algebra-summary` | ALG-17 | navigation/other | — | — |
| 18 | 2 | `ga:ch:flat-families-deformations` | ALG-18 | navigation/other | — | — |
| 18 | 5 | `ga:sec:family-flat-introduction` | ALG-18 | navigation/other | — | — |
| 18 | 18 | `ga:def:family-over-base` | ALG-18 | definicja | 17–27 | — |
| 18 | 30 | `ga:st:family-constant` | ALG-18 | stwierdzenie | 29–35 | 36–46 |
| 18 | 49 | `ga:sec:family-flat-pid` | ALG-18 | navigation/other | — | — |
| 18 | 52 | `ga:thm:family-pid-flat` | AP-06 | twierdzenie | 51–57 | 58–116 |
| 18 | 119 | `ga:cor:family-dvr-flat` | ALG-18 | wniosek | 118–124 | 125–133 |
| 18 | 136 | `ga:ex:family-torsion-embedded-point` | ALG-18 | przyklad | 135–158 | — |
| 18 | 161 | `ga:sec:family-flat-closure` | ALG-18 | navigation/other | — | — |
| 18 | 164 | `ga:thm:family-flat-closure-affine` | ALG-18 | twierdzenie | 163–173 | 174–192 |
| 18 | 195 | `ga:cor:family-saturation` | ALG-18 | wniosek | 194–204 | 205–213 |
| 18 | 216 | `ga:ex:family-saturation-vertical` | ALG-18 | przyklad | 215–230 | — |
| 18 | 233 | `ga:thm:family-flat-closure-global` | ALG-18 | twierdzenie | 232–240 | 241–271 |
| 18 | 274 | `ga:sec:family-hilbert` | ALG-18 | navigation/other | — | — |
| 18 | 315 | `ga:lem:family-flat-affine-sections` | ALG-18 | lemat | 314–319 | 320–336 |
| 18 | 339 | `ga:lem:family-flat-complex` | AP-06 | lemat | 338–351 | 352–390 |
| 18 | 393 | `ga:thm:family-flat-hilbert-base-change` | ALG-18 | twierdzenie | 392–404 | 405–443 |
| 18 | 446 | `ga:thm:family-hilbert-constant` | ALG-18 | twierdzenie | 445–451 | 452–509 |
| 18 | 512 | `ga:thm:family-hilbert-dvr` | ALG-18 | twierdzenie | 511–518 | 519–578 |
| 18 | 581 | `ga:ex:family-projective-conic` | ALG-18 | przyklad | 580–663 | — |
| 18 | 666 | `ga:ex:family-hilbert-nonreduced-base` | ALG-18 | przyklad | 665–687 | — |
| 18 | 690 | `ga:sec:family-normal-cone` | ALG-18 | navigation/other | — | — |
| 18 | 705 | `ga:def:family-extended-rees` | AP-14 | definicja | 704–725 | — |
| 18 | 728 | `ga:thm:family-extended-rees-fibers` | AP-14 | twierdzenie | 727–745 | 746–799 |
| 18 | 802 | `ga:lem:family-extended-rees-localization` | AP-14 | lemat | 801–807 | 808–823 |
| 18 | 826 | `ga:def:family-normal-cone` | ALG-18 | definicja | 825–860 | — |
| 18 | 863 | `ga:st:family-normal-cone-symmetric` | ALG-18 | stwierdzenie | 862–873 | 874–905 |
| 18 | 908 | `ga:thm:family-deformation-normal-cone` | ALG-18 | twierdzenie | 907–920 | 921–966 |
| 18 | 969 | `ga:st:family-normal-cone-cartier` | ALG-18 | stwierdzenie | 968–973 | 974–1001 |
| 18 | 1004 | `ga:ex:family-normal-cone-coordinate` | ALG-18 | przyklad | 1003–1029 | — |
| 18 | 1032 | `ga:ex:family-normal-cone-cusp` | ALG-18 | przyklad | 1031–1075 | — |
| 18 | 1078 | `ga:sec:family-regular-immersion` | ALG-18 | navigation/other | — | — |
| 18 | 1089 | `ga:lem:family-filtered-injectivity` | AP-18 | lemat | 1088–1093 | 1094–1100 |
| 18 | 1103 | `ga:lem:family-regular-ideal-colon` | AP-18 | lemat | 1102–1111 | 1112–1124 |
| 18 | 1127 | `ga:thm:family-regular-ideal-graded` | AP-18 | twierdzenie | 1126–1136 | 1137–1215 |
| 18 | 1218 | `ga:cor:family-regular-ideal-symmetric` | AP-18 | wniosek | 1217–1228 | 1229–1242 |
| 18 | 1245 | `ga:def:family-regular-immersion` | ALG-18 | definicja | 1244–1254 | — |
| 18 | 1257 | `ga:thm:family-regular-normal-bundle` | ALG-18 | twierdzenie | 1256–1262 | 1263–1285 |
| 18 | 1288 | `ga:ex:family-regular-immersion-nonreduced` | ALG-18 | przyklad | 1287–1330 | — |
| 18 | 1333 | `ga:sec:family-first-order` | ALG-18 | navigation/other | — | — |
| 18 | 1346 | `ga:def:family-first-order-deformation` | ALG-18 | definicja | 1345–1367 | — |
| 18 | 1370 | `ga:thm:family-dual-flat` | AP-06 | twierdzenie | 1369–1382 | 1383–1438 |
| 18 | 1441 | `ga:cor:family-dual-algebra-extension` | ALG-18 | wniosek | 1440–1452 | 1453–1465 |
| 18 | 1468 | `ga:ex:family-dual-double-point` | ALG-18 | przyklad | 1467–1501 | — |
| 18 | 1504 | `ga:sec:family-embedded-deformations` | ALG-18 | navigation/other | — | — |
| 18 | 1526 | `ga:lem:family-embedded-flat-intersection` | ALG-18 | lemat | 1525–1533 | 1534–1556 |
| 18 | 1559 | `ga:thm:family-embedded-tangent` | ALG-18 | twierdzenie | 1558–1572 | 1573–1639 |
| 18 | 1642 | `ga:cor:family-embedded-global` | ALG-18 | wniosek | 1641–1654 | 1655–1706 |
| 18 | 1709 | `ga:ex:family-embedded-double-point` | ALG-18 | przyklad | 1708–1743 | — |
| 18 | 1746 | `ga:sec:family-abstract-deformations` | ALG-18 | navigation/other | — | — |
| 18 | 1760 | `ga:def:family-derivation` | ALG-18 | definicja | 1759–1771 | — |
| 18 | 1774 | `ga:st:family-ambient-automorphism` | ALG-18 | stwierdzenie | 1773–1785 | 1786–1803 |
| 18 | 1806 | `ga:st:family-derivation-action` | ALG-18 | stwierdzenie | 1805–1817 | 1818–1832 |
| 18 | 1835 | `ga:thm:family-abstract-tangent` | ALG-18 | twierdzenie | 1834–1847 | 1848–1907 |
| 18 | 1950 | `ga:st:family-abstract-automorphisms` | ALG-18 | stwierdzenie | 1949–1955 | 1956–1976 |
| 18 | 1979 | `ga:cor:family-hypersurface-t1` | ALG-18 | wniosek | 1978–1987 | 1988–2006 |
| 18 | 2009 | `ga:ex:family-abstract-double-point-char` | ALG-18 | przyklad | 2008–2029 | — |
| 18 | 2032 | `ga:ex:family-abstract-node` | ALG-18 | przyklad | 2031–2063 | — |
| 18 | 2066 | `ga:sec:family-higher-deformations` | ALG-18 | navigation/other | — | — |
| 18 | 2074 | `ga:def:family-higher-deformation` | ALG-18 | definicja | 2073–2112 | — |
| 18 | 2115 | `ga:thm:family-higher-flat` | AP-06 | twierdzenie | 2114–2127 | 2128–2174 |
| 18 | 2177 | `ga:st:family-small-extension-kernel` | ALG-18 | stwierdzenie | 2176–2188 | 2189–2215 |
| 18 | 2218 | `ga:thm:family-hypersurface-lifting` | ALG-18 | twierdzenie | 2217–2227 | 2228–2307 |
| 18 | 2310 | `ga:ex:family-node-higher-lift` | ALG-18 | przyklad | 2309–2331 | — |
| 18 | 2334 | `ga:ex:family-obstructed-square-zero` | ALG-18 | przyklad | 2333–2411 | — |
| 18 | 2414 | `ga:sec:family-summary` | ALG-18 | navigation/other | — | — |

## Jednostki bez etykiet i granice mieszane do zachowania

- ALG-00: 1026–1063 definicja pierwiastnika i pełne kryterium zredukowania, AP-01; 1305–1338 pełne jądro ewaluacji AP-08; ogólne pierścienie/arytmetyka pozostają AA lub jako most dydaktyczny ALG. Nie przenosić paraboli wyłącznie dlatego, że zawiera rachunek algebraiczny.
- ALG-01: 543–630 definicja noetherowskości i Hilbert AP-03; wniosek 631–656 zachowuje geometryczną tezę o skończonym podzbiorze pierwotnych równań. Przy NS zachować tezy 734–767 razem z oddalonymi dowodami, lem. extension-trivial, ewaluację z ALG-00 oraz lokalną notację V_k/I_k. Korespondencja geometryczna i rysunek pozostają ALG. Definicje ciał ułamków/niezależności są interfejsem AA, nie nową teorią AP.
- ALG-04: 61–165 multiplikatywność, 0∈S i konstrukcja; 194–230 lokalizacja pierwsza; 269–304 odpowiedniość; 405–445 lokalizacja modułu i dokładność AP-02; 469–520 noetherowskość i rozszerzenia AP-03; 521–562 Nakayama AP-04; 731–779 tensor i płaskość AP-06; 818–875 całkowitość AP-07; 898–907 definicja domknięcia AP-07; 908–951 przykład AP-09; 953–979 definicja prymarności i pierwszy pierwiastnik AP-10; 1155–1164 definicja wymiaru AP-09; 1428–1437 definicja regularności dim 1 do uzgodnienia AP-09/18; 1793–1848 Spec i rachunek D(f) AP-01 (argument przez wcześniejszy AA-12, nie AP-02); 2735–2784 różniczki AP-22. 4703–4790 kompleks lokalizacji AP-02 wymaga algebraicznej różniczki i d²=0 z 4570–4620, nie całej kohomologii snopów. Utrzymać rozróżnienie części algebraicznej i geometrycznej, zachować rysunki i geometryczne przykłady.
- ALG-15: cztery jednostki AP-17, normalność na otwartych ma mieszany wniosek o schemacie, zachować go ALG. Podwójne sprzężenie modułu ułamkowego używa przecięcia wysokości jeden. Klasy dywizorów i snopy pozostają ALG.
- ALG-16: wydzielić algebraiczne kryterium pierwszości jednorodnej z dowodu ga:lem:proj-homogeneous-prime-chart, bez przeniesienia całej mapy Proj. Przed ga:def:proj-hilbert-function zachować wspólne założenia z 648–666 (standardowe stopniowanie i skończona generacja). W ga:thm:proj-hilbert-dimension wydzielić tylko pomocnicze oszacowanie algebraiczne po uzgodnieniu; teza o wymiarze schematu pozostaje ALG. Przykład hiperpłaszczyzny wymaga rozliczenia odsyłacza do stożkowej Veronese'a.
- ALG-17: zachować wspólne hipotezy przed blokami, w szczególności 4–19, 240–247, 530–558, 1256–1267, 1553–1561 i 3766–3781. Przeniesienie minimalnych pierwszych i unikania pierwszych do AP-10 przed Ass i AP-16. Przykład 151–191 AP-16; 192–239 AP-14; 4673–4717 AP-21 z uwagi na wcześniejszy przykład D i regularność. Rozdzielić geometryczne konkluzje, zachować przykład ostrza jako przesłankę tylko po sprawdzeniu pełnej tezy. Koszul przed modułami kanonicznymi.
- ALG-18: zachować definicje R_1/R_n wraz z kryteriami płaskości w AP-06; rozszerzona Rees AP-14 z płaskością nad k[t]; regularny ideał i gr/Sym AP-18; geometryczne zastosowania pozostają ALG. Nie przemieszczać definicji rodzin i deformacji do AP.

## Interfejsy ALG-03/12/22

| Źródło | Zakres | Decyzja |
|---|---|---|
| ALG-03 | 411–476, tw:normalize-cusp | Teza mieszana (dowód domknięcia całkowitego oraz bijekcja niebędąca izomorfizmem nad algebraicznie domkniętym k). AA-24/AP-09 ma pełniejszy rachunek algebraiczny nad dowolnym k. Pozostawić etykietę ALG-03 i geometryczną konkluzję, podmienić wyłącznie algebraiczną przesłankę po uzgodnieniu. |
| ALG-12 | 1252–1371, ga:lem:affine-flat | Teza o morfizmie pozostaje ALG. Wydzielić czysto algebraiczne kryterium A płaskie nad R iff A_q płaskie nad R_p dla p=q∩R; dowód pełny, zgodność tensoru z lokalizacją, znikanie jądra po lokalizacji, przypadek A=0. AP-06. Nie uznać samego izomorfizmu tensorowego za dowód. |
| ALG-12 | 1560–1607, ga:def:smooth-standard, ga:thm:smooth-flat-geometric | Standardowo gładka algebra z odwracalnym minorem i przypadek r=0 do AP-22. Pełna charakteryzacja gładkości jest jawnie wynikiem zewnętrznym w ALG; nie nadawać jej statusu udowodnionej w AP. Geometria włókien i morfizmów pozostaje ALG. |
| ALG-12 | ga:st:jacobian-lifting, w.1761 i nast. | AP-22: pełne podnoszenie przez J²=0, dowolna charakterystyka, odwracalność minora i podnoszenie jednostek, jednoznaczność gdy n=r. Sprawdzić przejście od ideałów o kwadracie zerowym do nilpotentnych oraz formalną gładkość/étale przed nadaniem statusu. |
| ALG-22 | 327–372, ga:def:cotangent-presentation-complex, ga:st:cotangent-h-zero | AP-22 może wykorzystać prawostronnie dokładny ciąg konormalny i własność uniwersalną Ω. Pełny dwuwyrazowy kompleks prezentacji i jego niezależność pozostają ALG; nie utożsamiać z pełnym kompleksem kotangensowym. |
| ALG-22 | 860–900, ga:thm:cotangent-smooth | ALG zachowuje wynik o L_{A/R}, oparty na zewnętrznych twierdzeniach. AP-22 zachować lokalną wolność i skończoną prezentację Ω jako algebraiczny interfejs, bez przejmowania dowodu z teorii pochodnej. |
| ALG-22 | 1118–1174, ga:lem:cotangent-lift-flat | Pierwszy akapit dowodu zawiera ogólny wynik: płaski moduł nad lokalnym pierścieniem artinowskim jest wolny, również bez skończonego generowania. Wyodrębnić AP-06, używa nilpotentności m z AP-04 i Tor z CAT/KAT-24. Główna teza o małym rozszerzeniu pozostaje ALG. |

## Jawne odsyłacze do kandydatów AP

Odczyt wszystkich dziesięciu wskazanych źródeł na bieżących blobach. Rozpoznanie odsyłaczy kwalifikowanych, lokalnych, oraz jednoznacznych etykiet niekwalifikowanych w zbiorze 488; nie jest to produkcyjny resolver. Zidentyfikowano 228 wystąpień. Wskazany AP jest właścicielem projektowym, nie zatwierdzonym celem aliasu. W szczególności nie zmieniać odsyłaczy do pełnych tez mieszanych bez rozliczenia pozostałej części.

| ALG źródło | Wiersz | Makro | Cel | Projekt AP |
|---|---:|---|---|---|
| 01 | 605 | ref | `lem:acc` | AP-03::lem:acc |
| 01 | 642 | ref | `tw:hilbert-basis` | AP-03::tw:hilbert-basis |
| 01 | 1078 | ref | `lem:integral-finite` | AP-07::lem:integral-finite |
| 01 | 1080 | ref | `lem:determinant-integral` | AP-07::lem:determinant-integral |
| 01 | 1081 | ref | `lem:field-integral` | AP-07::lem:field-integral |
| 01 | 1085 | ref | `lem:localization-not-field` | AP-08::lem:localization-not-field |
| 01 | 1089 | ref | `lem:integral-finite` | AP-07::lem:integral-finite |
| 01 | 1092 | ref | `lem:determinant-integral` | AP-07::lem:determinant-integral |
| 01 | 1124 | ref | `lem:acc` | AP-03::lem:acc |
| 01 | 1151 | ref | `tw:weak-NS` | AP-08::tw:weak-NS |
| 01 | 1159 | ref | `lem:maximal-exists` | AP-03::lem:maximal-exists |
| 01 | 1173 | ref | `lem:extension-trivial` | AP-08::lem:extension-trivial |
| 01 | 1258 | ref | `tw:strong-NS` | AP-08::tw:strong-NS |
| 01 | 1269 | ref | `lem:rabinowitsch` | AP-08::lem:rabinowitsch |
| 04 | 105 | ref | `def:loc` | AP-02::def:loc |
| 04 | 462 | ref | `tw:loc-exact` | AP-02::tw:loc-exact |
| 04 | 559 | ref | `lem:nakayama` | AP-04::lem:nakayama |
| 04 | 774 | ref | `tw:loc-exact` | AP-02::tw:loc-exact |
| 04 | 805 | ref | `tw:loc-exact` | AP-02::tw:loc-exact |
| 04 | 939 | ref | `tw:integrality-module` | AP-07::tw:integrality-module |
| 04 | 1121 | ref | `tw:integrality-module` | AP-07::tw:integrality-module |
| 04 | 1183 | ref | `tw:dim-trdeg` | AP-09::tw:dim-trdeg |
| 04 | 1242 | ref | `lem:integral-field` | AP-07::lem:integral-field |
| 04 | 1299 | ref | `tw:lying-over` | AP-07::tw:lying-over |
| 04 | 1313 | ref | `tw:lying-over` | AP-07::tw:lying-over |
| 04 | 1314 | ref | `tw:going-up` | AP-07::tw:going-up |
| 04 | 1323 | ref | `tw:incomparability` | AP-07::tw:incomparability |
| 04 | 1350 | ref | `tw:incomparability` | AP-07::tw:incomparability |
| 04 | 1381 | ref | `wn:dim-integral` | AP-09::wn:dim-integral |
| 04 | 1417 | ref | `wn:dim-integral` | AP-09::wn:dim-integral |
| 04 | 1420 | ref | `prz:normalizacja-ostrza` | AP-09::prz:normalizacja-ostrza |
| 04 | 1448 | ref | `wn:generatory-local` | AP-04::wn:generatory-local |
| 04 | 1531 | ref | `lem:param-local` | AP-18::lem:param-local |
| 04 | 1534 | ref | `tw:dvr` | AP-17::tw:dvr |
| 04 | 1540 | ref | `tw:dvr` | AP-17::tw:dvr |
| 04 | 1543 | ref | `prz:normalizacja-ostrza` | AP-09::prz:normalizacja-ostrza |
| 04 | 1562 | ref | `tw:dvr` | AP-17::tw:dvr |
| 04 | 1929 | ref | `tw:idealy-loc` | AP-02::tw:idealy-loc |
| 04 | 2347 | ref | `prz:normalizacja-ostrza` | AP-09::prz:normalizacja-ostrza |
| 04 | 2803 | ref | `st:kahler` | AP-22::st:kahler |
| 04 | 3393 | ref | `st:kahler` | AP-22::st:kahler |
| 04 | 3778 | ref | `lem:param-local` | AP-18::lem:param-local |
| 04 | 3778 | ref | `tw:dvr` | AP-17::tw:dvr |
| 04 | 3879 | ref | `tw:dvr` | AP-17::tw:dvr |
| 04 | 4505 | ref | `prz:normalizacja-ostrza` | AP-09::prz:normalizacja-ostrza |
| 04 | 4732 | ref | `tw:loc-exact` | AP-02::tw:loc-exact |
| 04 | 4802 | ref | `tw:affine-cech-exact` | AP-02::tw:affine-cech-exact |
| 15 | 739 | ref | `ga:lem:normal-affine-local` | AP-17::ga:lem:normal-affine-local |
| 15 | 817 | atlasref | `ALG-04::tw:dvr` | AP-17::tw:dvr |
| 15 | 866 | ref | `ga:thm:normal-local-dvr` | AP-17::ga:thm:normal-local-dvr |
| 15 | 1025 | ref | `ga:lem:normal-affine-local` | AP-17::ga:lem:normal-affine-local |
| 15 | 1192 | ref | `ga:lem:normal-affine-local` | AP-17::ga:lem:normal-affine-local |
| 15 | 1220 | atlasref | `ALG-04::tw:dvr` | AP-17::tw:dvr |
| 15 | 1270 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 1578 | ref | `ga:lem:normal-affine-local` | AP-17::ga:lem:normal-affine-local |
| 15 | 1637 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 1867 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 2252 | ref | `ga:thm:normal-local-dvr` | AP-17::ga:thm:normal-local-dvr |
| 15 | 2278 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 2351 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 2439 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2494 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2522 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2538 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2625 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2655 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 15 | 2686 | ref | `ga:lem:fractional-module-double-dual` | AP-17::ga:lem:fractional-module-double-dual |
| 15 | 2694 | ref | `ga:thm:normal-intersection-height-one` | AP-17::ga:thm:normal-intersection-height-one |
| 16 | 598 | ref | `ga:lem:proj-veronese-generation` | AP-13::ga:lem:proj-veronese-generation |
| 16 | 738 | ref | `ga:thm:proj-hilbert-series` | AP-13::ga:thm:proj-hilbert-series |
| 16 | 1057 | ref | `ga:lem:proj-graded-prime-filtration` | AP-13::ga:lem:proj-graded-prime-filtration |
| 16 | 1142 | ref | `ga:ex:proj-hilbert-hypersurface` | AP-13::ga:ex:proj-hilbert-hypersurface |
| 16 | 1240 | ref | `ga:lem:proj-graded-noether-normalization` | AP-13::ga:lem:proj-graded-noether-normalization |
| 16 | 1316 | atlasref | `ALG-04::wn:dim-integral` | AP-09::wn:dim-integral |
| 16 | 1437 | ref | `ga:lem:proj-graded-prime-filtration` | AP-13::ga:lem:proj-graded-prime-filtration |
| 16 | 1535 | atlasref | `ALG-01::tw:zariski-lemma` | AP-08::tw:zariski-lemma |
| 16 | 2075 | atlasref | `ALG-01::tw:zariski-lemma` | AP-08::tw:zariski-lemma |
| 17 | 101 | ref | `ga:st:local-maximal-generators` | AP-09::ga:st:local-maximal-generators |
| 17 | 135 | atlasref | `ALG-04::tw:lokalizacja-plaska` | AP-06::tw:lokalizacja-plaska |
| 17 | 162 | ref | `ga:lem:local-graded-localization` | AP-14::ga:lem:local-graded-localization |
| 17 | 180 | ref | `ga:thm:local-hilbert-samuel-dimension` | AP-16::ga:thm:local-hilbert-samuel-dimension |
| 17 | 214 | ref | `ga:lem:local-graded-localization` | AP-14::ga:lem:local-graded-localization |
| 17 | 588 | ref | `ga:lem:local-rees-finite` | AP-14::ga:lem:local-rees-finite |
| 17 | 593 | ref | `ga:thm:local-graded-surjection` | AP-14::ga:thm:local-graded-surjection |
| 17 | 598 | atlasref | `ALG-16::ga:thm:proj-hilbert-polynomial` | AP-13::ga:thm:proj-hilbert-polynomial |
| 17 | 803 | ref | `ga:lem:local-chain-hilbert-bound` | AP-16::ga:lem:local-chain-hilbert-bound |
| 17 | 902 | ref | `ga:lem:local-chain-hilbert-bound` | AP-16::ga:lem:local-chain-hilbert-bound |
| 17 | 907 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 932 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 961 | ref | `ga:thm:local-graded-surjection` | AP-14::ga:thm:local-graded-surjection |
| 17 | 1021 | ref | `ga:thm:local-hilbert-samuel-dimension` | AP-16::ga:thm:local-hilbert-samuel-dimension |
| 17 | 1040 | ref | `ga:cor:local-graded-domain` | AP-14::ga:cor:local-graded-domain |
| 17 | 1061 | ref | `ga:cor:local-finite-order` | AP-14::ga:cor:local-finite-order |
| 17 | 1138 | ref | `ga:st:local-maximal-generators` | AP-09::ga:st:local-maximal-generators |
| 17 | 1141 | ref | `ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 17 | 1150 | ref | `ga:lem:local-graded-regular-quotient` | AP-18::ga:lem:local-graded-regular-quotient |
| 17 | 1182 | ref | `ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 17 | 1198 | atlasref | `ALG-04::tw:dvr` | AP-17::tw:dvr |
| 17 | 1213 | ref | `ga:ex:local-affine-regular` | AP-16::ga:ex:local-affine-regular |
| 17 | 1245 | ref | `ga:lem:local-graded-regular-quotient` | AP-18::ga:lem:local-graded-regular-quotient |
| 17 | 1353 | ref | `ga:lem:local-max-annihilator` | AP-10::ga:lem:local-max-annihilator |
| 17 | 1385 | ref | `ga:lem:local-max-annihilator` | AP-10::ga:lem:local-max-annihilator |
| 17 | 1504 | ref | `ga:thm:local-ass-localization` | AP-10::ga:thm:local-ass-localization |
| 17 | 1590 | ref | `ga:lem:local-minimal-primes-finite` | AP-10::ga:lem:local-minimal-primes-finite |
| 17 | 1592 | ref | `ga:lem:local-support-min-ass` | AP-10::ga:lem:local-support-min-ass |
| 17 | 1594 | ref | `ga:thm:local-zero-divisors-ass` | AP-10::ga:thm:local-zero-divisors-ass |
| 17 | 1639 | ref | `ga:lem:local-prime-avoidance` | AP-10::ga:lem:local-prime-avoidance |
| 17 | 1731 | ref | `ga:lem:local-depth-zero` | AP-19::ga:lem:local-depth-zero |
| 17 | 1741 | ref | `ga:lem:local-depth-dimension-drop` | AP-19::ga:lem:local-depth-dimension-drop |
| 17 | 1777 | ref | `ga:ex:local-embedded-associated-prime` | AP-10::ga:ex:local-embedded-associated-prime |
| 17 | 1830 | ref | `ga:thm:local-ass-localization` | AP-10::ga:thm:local-ass-localization |
| 17 | 1862 | ref | `ga:lem:local-support-min-ass` | AP-10::ga:lem:local-support-min-ass |
| 17 | 1890 | ref | `ga:thm:local-depth-ext` | AP-19::ga:thm:local-depth-ext |
| 17 | 1930 | ref | `ga:thm:local-regular-parameters` | AP-18::ga:thm:local-regular-parameters |
| 17 | 1952 | ref | `ga:thm:local-depth-associated-bound` | AP-19::ga:thm:local-depth-associated-bound |
| 17 | 1969 | ref | `ga:lem:local-support-min-ass` | AP-10::ga:lem:local-support-min-ass |
| 17 | 2046 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 2060 | ref | `ga:thm:local-hilbert-samuel-dimension` | AP-16::ga:thm:local-hilbert-samuel-dimension |
| 17 | 2061 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 2063 | ref | `ga:lem:local-system-parameters` | AP-16::ga:lem:local-system-parameters |
| 17 | 2084 | ref | `ga:thm:local-depth-ext` | AP-19::ga:thm:local-depth-ext |
| 17 | 2087 | ref | `ga:lem:local-depth-dimension-drop` | AP-19::ga:lem:local-depth-dimension-drop |
| 17 | 2103 | ref | `ga:cor:local-cm-ass-equidimensional` | AP-19::ga:cor:local-cm-ass-equidimensional |
| 17 | 2115 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 2170 | ref | `ga:thm:local-depth-associated-bound` | AP-19::ga:thm:local-depth-associated-bound |
| 17 | 2241 | ref | `ga:ex:local-node-and-dual-numbers` | AP-14::ga:ex:local-node-and-dual-numbers |
| 17 | 2283 | ref | `ga:ex:local-depth-embedded` | AP-19::ga:ex:local-depth-embedded |
| 17 | 2463 | ref | `ga:lem:local-koszul-extension` | AP-18::ga:lem:local-koszul-extension |
| 17 | 2606 | ref | `ga:thm:local-koszul-regular` | AP-18::ga:thm:local-koszul-regular |
| 17 | 2697 | ref | `ga:cor:local-regular-cm` | AP-19::ga:cor:local-regular-cm |
| 17 | 2701 | ref | `ga:thm:local-cm-parameters` | AP-19::ga:thm:local-cm-parameters |
| 17 | 2721 | ref | `ga:thm:local-koszul-regular` | AP-18::ga:thm:local-koszul-regular |
| 17 | 2734 | ref | `ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 17 | 2745 | ref | `ga:ex:local-koszul-two-elements` | AP-18::ga:ex:local-koszul-two-elements |
| 17 | 2747 | ref | `ga:thm:local-ci-cm` | AP-20::ga:thm:local-ci-cm |
| 17 | 2826 | atlasref | `ALG-15::ga:lem:normal-affine-local` | AP-17::ga:lem:normal-affine-local |
| 17 | 2836 | ref | `ga:lem:local-depth-zero` | AP-19::ga:lem:local-depth-zero |
| 17 | 2837 | ref | `ga:thm:local-ass-localization` | AP-10::ga:thm:local-ass-localization |
| 17 | 2868 | ref | `ga:lem:local-minimal-primes-finite` | AP-10::ga:lem:local-minimal-primes-finite |
| 17 | 2881 | ref | `ga:lem:local-serre-s1-ass` | AP-20::ga:lem:local-serre-s1-ass |
| 17 | 2931 | ref | `ga:lem:local-max-annihilator` | AP-10::ga:lem:local-max-annihilator |
| 17 | 2949 | ref | `ga:thm:local-depth-ext` | AP-19::ga:thm:local-depth-ext |
| 17 | 2978 | ref | `ga:lem:local-depth-zero` | AP-19::ga:lem:local-depth-zero |
| 17 | 3002 | ref | `ga:cor:local-krull-height` | AP-16::ga:cor:local-krull-height |
| 17 | 3025 | atlasref | `ALG-15::ga:thm:normal-local-dvr` | AP-17::ga:thm:normal-local-dvr |
| 17 | 3027 | ref | `ga:cor:local-regular-dvr` | AP-18::ga:cor:local-regular-dvr |
| 17 | 3056 | ref | `ga:lem:local-serre-s2-intersection` | AP-20::ga:lem:local-serre-s2-intersection |
| 17 | 3067 | ref | `ga:thm:local-serre-reduced` | AP-20::ga:thm:local-serre-reduced |
| 17 | 3089 | ref | `ga:lem:local-max-annihilator` | AP-10::ga:lem:local-max-annihilator |
| 17 | 3092 | ref | `ga:lem:local-serre-s2-intersection` | AP-20::ga:lem:local-serre-s2-intersection |
| 17 | 3196 | ref | `ga:thm:local-ci-cm` | AP-20::ga:thm:local-ci-cm |
| 17 | 3204 | ref | `ga:ex:local-cm-node` | AP-19::ga:ex:local-cm-node |
| 17 | 3324 | atlasref | `ALG-15::ga:thm:normal-local-dvr` | AP-17::ga:thm:normal-local-dvr |
| 17 | 3383 | ref | `ga:thm:local-depth-ext` | AP-19::ga:thm:local-depth-ext |
| 17 | 3392 | ref | `ga:lem:local-ext-residue-action` | AP-19::ga:lem:local-ext-residue-action |
| 17 | 3525 | ref | `ga:thm:local-cm-parameters` | AP-19::ga:thm:local-cm-parameters |
| 17 | 3542 | ref | `ga:thm:local-cm-parameters` | AP-19::ga:thm:local-cm-parameters |
| 17 | 3600 | ref | `ga:cor:local-type-reduction` | AP-21::ga:cor:local-type-reduction |
| 17 | 3620 | ref | `ga:thm:local-regular-parameters` | AP-18::ga:thm:local-regular-parameters |
| 17 | 3627 | ref | `ga:thm:local-ci-cm` | AP-20::ga:thm:local-ci-cm |
| 17 | 3632 | ref | `ga:cor:local-type-reduction` | AP-21::ga:cor:local-type-reduction |
| 17 | 3706 | ref | `ga:lem:local-primary-generator-bound` | AP-16::ga:lem:local-primary-generator-bound |
| 17 | 3724 | ref | `ga:ex:local-ci-fat-point` | AP-20::ga:ex:local-ci-fat-point |
| 17 | 3763 | ref | `ga:thm:local-ci-gorenstein` | AP-21::ga:thm:local-ci-gorenstein |
| 17 | 3795 | ref | `ga:thm:local-regular-parameters` | AP-18::ga:thm:local-regular-parameters |
| 17 | 3797 | ref | `ga:thm:local-koszul-self-dual` | AP-18::ga:thm:local-koszul-self-dual |
| 17 | 3874 | ref | `ga:lem:local-module-parameters` | AP-19::ga:lem:local-module-parameters |
| 17 | 3929 | ref | `ga:thm:local-depth-ext` | AP-19::ga:thm:local-depth-ext |
| 17 | 3956 | ref | `ga:lem:local-finite-length-ext` | AP-21::ga:lem:local-finite-length-ext |
| 17 | 3994 | ref | `ga:lem:local-finite-length-ext` | AP-21::ga:lem:local-finite-length-ext |
| 17 | 4020 | ref | `ga:thm:local-canonical-existence` | AP-21::ga:thm:local-canonical-existence |
| 17 | 4033 | ref | `ga:cor:local-type-reduction` | AP-21::ga:cor:local-type-reduction |
| 17 | 4043 | ref | `ga:lem:local-canonical-artin-type` | AP-21::ga:lem:local-canonical-artin-type |
| 17 | 4083 | ref | `ga:thm:local-ci-cm` | AP-20::ga:thm:local-ci-cm |
| 17 | 4092 | ref | `ga:ex:local-artinian-types` | AP-21::ga:ex:local-artinian-types |
| 17 | 4205 | ref | `ga:thm:local-regular-parameters` | AP-18::ga:thm:local-regular-parameters |
| 17 | 4220 | ref | `ga:lem:local-injective-test` | AP-21::ga:lem:local-injective-test |
| 17 | 4259 | ref | `ga:lem:local-ext-change-regular` | AP-21::ga:lem:local-ext-change-regular |
| 17 | 4270 | ref | `ga:thm:local-canonical-existence` | AP-21::ga:thm:local-canonical-existence |
| 17 | 4339 | ref | `ga:lem:local-finite-length-ext` | AP-21::ga:lem:local-finite-length-ext |
| 17 | 4413 | ref | `ga:lem:local-minimal-free-resolution` | AP-21::ga:lem:local-minimal-free-resolution |
| 17 | 4435 | ref | `ga:thm:local-canonical-gorenstein` | AP-21::ga:thm:local-canonical-gorenstein |
| 17 | 4454 | ref | `ga:thm:local-canonical-gorenstein` | AP-21::ga:thm:local-canonical-gorenstein |
| 17 | 4465 | ref | `ga:lem:local-ext-change-regular` | AP-21::ga:lem:local-ext-change-regular |
| 17 | 4475 | ref | `ga:lem:local-injective-test` | AP-21::ga:lem:local-injective-test |
| 17 | 4484 | ref | `ga:lem:local-artin-finite-injective` | AP-21::ga:lem:local-artin-finite-injective |
| 17 | 4521 | ref | `ga:def:local-complete-intersection` | AP-20::ga:def:local-complete-intersection |
| 17 | 4537 | ref | `ga:thm:local-ci-cm` | AP-20::ga:thm:local-ci-cm |
| 17 | 4560 | ref | `ga:thm:local-regular-parameters` | AP-18::ga:thm:local-regular-parameters |
| 17 | 4588 | ref | `ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 17 | 4690 | ref | `ga:ex:local-node-and-dual-numbers` | AP-14::ga:ex:local-node-and-dual-numbers |
| 17 | 4701 | ref | `ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 17 | 4738 | ref | `ga:thm:local-ci-gorenstein` | AP-21::ga:thm:local-ci-gorenstein |
| 17 | 4740 | ref | `ga:def:local-gorenstein` | AP-21::ga:def:local-gorenstein |
| 17 | 4745 | ref | `ga:ex:local-ci-fat-point` | AP-20::ga:ex:local-ci-fat-point |
| 17 | 4747 | ref | `ga:ex:local-gorenstein-not-ci` | AP-21::ga:ex:local-gorenstein-not-ci |
| 17 | 4752 | ref | `ga:ex:local-artinian-types` | AP-21::ga:ex:local-artinian-types |
| 17 | 4769 | ref | `ga:cor:local-cm-localization` | AP-19::ga:cor:local-cm-localization |
| 17 | 4771 | ref | `ga:ex:local-serre-s2-not-r1` | AP-20::ga:ex:local-serre-s2-not-r1 |
| 17 | 4774 | ref | `ga:ex:local-serre-r1-not-s2` | AP-20::ga:ex:local-serre-r1-not-s2 |
| 18 | 130 | ref | `ga:thm:family-pid-flat` | AP-06::ga:thm:family-pid-flat |
| 18 | 442 | ref | `ga:lem:family-flat-complex` | AP-06::ga:lem:family-flat-complex |
| 18 | 473 | ref | `ga:lem:family-flat-complex` | AP-06::ga:lem:family-flat-complex |
| 18 | 493 | atlasref | `ALG-16::ga:thm:proj-hilbert-polynomial` | AP-13::ga:thm:proj-hilbert-polynomial |
| 18 | 539 | ref | `ga:thm:family-pid-flat` | AP-06::ga:thm:family-pid-flat |
| 18 | 548 | ref | `ga:lem:family-flat-complex` | AP-06::ga:lem:family-flat-complex |
| 18 | 699 | atlasref | `ALG-17::ga:def:local-rees` | AP-14::ga:def:local-rees |
| 18 | 700 | atlasref | `ALG-17::ga:def:local-associated-graded` | AP-14::ga:def:local-associated-graded |
| 18 | 753 | ref | `ga:thm:family-pid-flat` | AP-06::ga:thm:family-pid-flat |
| 18 | 927 | ref | `ga:lem:family-extended-rees-localization` | AP-14::ga:lem:family-extended-rees-localization |
| 18 | 944 | ref | `ga:thm:family-extended-rees-fibers` | AP-14::ga:thm:family-extended-rees-fibers |
| 18 | 1072 | atlasref | `ALG-17::ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 18 | 1085 | atlasref | `ALG-17::ga:def:local-regular-sequence` | AP-18::ga:def:local-regular-sequence |
| 18 | 1086 | atlasref | `ALG-17::ga:cor:local-regular-permutation` | AP-18::ga:cor:local-regular-permutation |
| 18 | 1157 | ref | `ga:lem:family-filtered-injectivity` | AP-18::ga:lem:family-filtered-injectivity |
| 18 | 1162 | ref | `ga:lem:family-regular-ideal-colon` | AP-18::ga:lem:family-regular-ideal-colon |
| 18 | 1268 | ref | `ga:thm:family-regular-ideal-graded` | AP-18::ga:thm:family-regular-ideal-graded |
| 18 | 1279 | ref | `ga:cor:family-regular-ideal-symmetric` | AP-18::ga:cor:family-regular-ideal-symmetric |
| 18 | 1306 | atlasref | `ALG-17::ga:thm:local-regular-graded` | AP-18::ga:thm:local-regular-graded |
| 18 | 1455 | ref | `ga:thm:family-dual-flat` | AP-06::ga:thm:family-dual-flat |
| 18 | 1542 | ref | `ga:thm:family-dual-flat` | AP-06::ga:thm:family-dual-flat |
| 18 | 2287 | ref | `ga:thm:family-higher-flat` | AP-06::ga:thm:family-higher-flat |
| 18 | 2371 | ref | `ga:thm:family-higher-flat` | AP-06::ga:thm:family-higher-flat |
| 03 | 455 | ref | `lem:determinant-integral` | AP-07::lem:determinant-integral |
| 22 | 322 | atlasref | `ALG-04::st:kahler` | AP-22::st:kahler |
| 22 | 947 | atlasref | `ALG-17::ga:thm:local-koszul-regular` | AP-18::ga:thm:local-koszul-regular |
| 22 | 966 | atlasref | `ALG-18::ga:thm:family-regular-ideal-graded` | AP-18::ga:thm:family-regular-ideal-graded |
| 22 | 1886 | atlasref | `ALG-04::lem:nakayama` | AP-04::lem:nakayama |

## Aliasy i dalsze bramki

Konfiguracja ALIASY_PO_SCALENIACH.json na blobie 34106c0b3626abc4658534b90c8f21454671bfa6: 3760 qualified_label_aliases, 24 źródłowych label_aliases. Trafienia do/ze starych kwalifikowanych celów kandydatów AP: 0; źródłowe aliasy do kandydatów: 0. Nie tworzyć łańcuchów i nie przepinać tych 168 etykiet automatycznie — część zachowa historyczny cel przy pełnej tezie mieszanej, inne wymagają scalenia z AA. Brak trafień nie dowodzi braku odsyłaczy w całej bibliotece. Nie wykonano skanu wszystkich aktywnych źródeł, archiwalnych importów TeX, testów i manifestów pod kątem każdej etykiety ani produkcyjnego resolvera. Nie sprawdzono pełnych granic wszystkich nieetykietowanych jednostek; wymienione zakresy są listą roboczą z poprzednich porównań, nie automatycznym planem wycinania. Nie uruchomiono CI/PDF. Nie zmieniano źródeł, aliasów ani statusów.

Następnie: uzgodnić mapę docelowych etykiet z mapą 134 AA (tezy identyczne, złożone, uogólnione, alternatywne dowody), dokładne granice nieetykietowanych jednostek dla pierwszej migracji AP-01–04 oraz pełny skan przychodzących odsyłaczy, testów i importów. Potem uzgodnienie właścicieli AA/ALG i atomowy plan aktywacji; nie modyfikować cudzych źródeł przed zgodą.
