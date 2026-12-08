# Konsolidacja rejestrów — klasyfikacja i uzgodnienie powiązań M/E

Data: 2026-12-08. Przypięty commit: `a4869a3ee240c23fa1dc50c2329850ab6039b8d2`. Niezależne porównanie pięciu plików katalogu z drzewem Git (API), nie uruchomienie skryptu Python. Lekki workflow 48086228038 nadal oczekiwał w chwili kontroli; wykonawczy odbiór pozostaje otwarty.

## Zakres

35 skryptów, 724 aktywne rozdziały. Wszystkie rejestry mają identyczne pokrycie i przypisania, brak duplikatów ścieżek i brakujących źródeł. Zgodność bloba nie potwierdza aktualności zależności ani poprawności raportów.

| Wymiar | Zaakceptowany, zgodny blob | Zaakceptowany, inny blob | Brak bloba przy akceptacji |
|---|---:|---:|---:|
| M | 203 | 8 | 0 |
| E | 236 | 11 | 0 |
| CI | 120 | 19 | 0 |
| PDF | 118 | 19 | 0 |

101 rozdziałów z odnotowanym odbiorem M/E bez obu technicznych statusów pass. Nie są to automatycznie błędy: techniczny odbiór jest niezależny.

## Uzgodnienie bezstratne

Zmieniono wyłącznie 24 pól odsyłaczowych `unknown` → `linked`, zgodnie z kontraktem rejestru (nie jest to status PASS). Zachowano wszystkie pozostałe bajty pliku poza tymi zamianami; porównano całe sparsowane JSON z oczekiwanym wynikiem. Nie zmieniono statusów źródłowych, dowodów, historii ani TeX-u.

- M: `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex` — `b7c0d58b4fd43c8f4153a76b6f66a038e907389a`
- E: `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex` — `b7c0d58b4fd43c8f4153a76b6f66a038e907389a`
- M: `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex` — `fcf00aa41c4eb011088e651b45d6ccfa54215125`
- E: `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex` — `fcf00aa41c4eb011088e651b45d6ccfa54215125`
- M: `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex` — `334c2d2d6a020b6157a8b7b0a584ccf5becfe49e`
- E: `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex` — `334c2d2d6a020b6157a8b7b0a584ccf5becfe49e`
- M: `chapters/pl/differential_algebra/01-ciala-rozniczkowe-derywacje-i-rozszerzenia.tex` — `88b323410312d10d60d9fd39bf99ce2b6f4002b7`
- E: `chapters/pl/differential_algebra/01-ciala-rozniczkowe-derywacje-i-rozszerzenia.tex` — `88b323410312d10d60d9fd39bf99ce2b6f4002b7`
- M: `chapters/pl/differential_algebra/02-pierscienie-i-wielomiany-rozniczkowe.tex` — `70b4f9096006590df3196ad5151792cabf5f5bb6`
- E: `chapters/pl/differential_algebra/02-pierscienie-i-wielomiany-rozniczkowe.tex` — `70b4f9096006590df3196ad5151792cabf5f5bb6`
- M: `chapters/pl/differential_algebra/03-twierdzenie-liouvillea-o-calkowaniu-elementarnym.tex` — `88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f`
- E: `chapters/pl/differential_algebra/03-twierdzenie-liouvillea-o-calkowaniu-elementarnym.tex` — `88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f`
- M: `chapters/pl/differential_algebra/04-kryteria-hiperwykladnicze-i-calki-nieelementarne.tex` — `bf0dd0d54eb63cb980365a2e8722c443555b3d1b`
- E: `chapters/pl/differential_algebra/04-kryteria-hiperwykladnicze-i-calki-nieelementarne.tex` — `bf0dd0d54eb63cb980365a2e8722c443555b3d1b`
- M: `chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex` — `2260abeb4b78e216e70a178743204965bd02cc3a`
- E: `chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex` — `2260abeb4b78e216e70a178743204965bd02cc3a`
- M: `chapters/pl/differential_algebra/06-algorytmy-rischa-i-kovacica.tex` — `dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a`
- E: `chapters/pl/differential_algebra/06-algorytmy-rischa-i-kovacica.tex` — `dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a`
- M: `chapters/pl/differential_algebra/07-wymierna-galaz-kovacica-dla-potencjalow-wymiernych.tex` — `6f566dc4cdb5943e4199c7575a29ed6a5ef679ed`
- E: `chapters/pl/differential_algebra/07-wymierna-galaz-kovacica-dla-potencjalow-wymiernych.tex` — `6f566dc4cdb5943e4199c7575a29ed6a5ef679ed`
- M: `chapters/pl/differential_algebra/08-kwadratowy-przypadek-algorytmu-kovacica.tex` — `177f830939264ee79f6dbcace3767b20d3b170c9`
- E: `chapters/pl/differential_algebra/08-kwadratowy-przypadek-algorytmu-kovacica.tex` — `177f830939264ee79f6dbcace3767b20d3b170c9`
- M: `chapters/pl/differential_algebra/09-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex` — `cd7f029141563e040410b8cc56381a50992a7047`
- E: `chapters/pl/differential_algebra/09-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex` — `cd7f029141563e040410b8cc56381a50992a7047`

## Otwarte rozbieżności inwentaryzacji (78)

Nie nadpisano historycznych wartości inwentaryzacji ani pola snapshot_commit. Należy zweryfikować semantykę snapshotu i zapisać osobne udokumentowane uzgodnienie.

- abstract_algebra: 1
- galois_theory: 1
- algebraic_geometry: 6
- algebraic_geometry_volume_ii: 1
- algebraic_topology: 32
- category_theory: 1
- differential_geometry_and_topology: 6
- functional_analysis: 1
- general_topology: 1
- linear_algebra: 6
- control_theory: 2
- mathematical_analysis_ii: 11
- extended_differentiation_integration: 9

| Ścieżka | Zapisany blob | Aktualny blob |
|---|---|---|
| chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex | `0a4e484168da268ff8287d4eaf7e13f07a6789fd` | `5bbcb4c5e4a479a6cec0582dde10ead4a662566e` |
| chapters/pl/galois_theory/04-slad-norma-i-wyroznik.tex | `69ce30924706334c32d24b3cf59f358746dee360` | `b9081a92bf3284c477020e610826e9ddbb53508b` |
| chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `c275ddf97b469e7d9f60eec379bd8939d68a80e7` | `3e6550eeaff1942188b22827456573dda1904f56` |
| chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | `559b2657062a3114bab9407e9d75cbf209070f80` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` |
| chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex | `40e05404d3f68f90cf3baa5c56ca45fa6e854cea` | `1004f3fa268c47cc41c6d64545b593556a28e6b4` |
| chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex | `1458e32ba9242911759cd7031cba8c9a7a66eb47` | `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` |
| chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex | `e40a0729808cb6dc923f38cf67d4fd88c79e3c6f` | `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` |
| chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex | `da30dd342cfb349fcf852615137c720a1429d66f` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex | `ab1ff035211aaa78c3aa1112b163e39969a8ebaa` | `5aa20bdc9769ea8718a03cf9e0032174356484ee` |
| chapters/pl/algebraic_topology/00-wprowadzenie-i-zakres.tex | `2c5728d3dceb6dbd37ad4450ec981268e681df45` | `af0668b25e4e7d6dbc966666d1d6fba76bd3ce78` |
| chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex | `179da722d01691fe48caa661c82cc3f313aef4a6` | `0105de9aa9e49163ae1c6035e6f41b8c7fb2cf90` |
| chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex | `bc15f22a21460bf15403608d46a2bd98f9bbce5f` | `8dc1e70c99d47b034fc27f3aadfafbc31463f3d1` |
| chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex | `139711e541ce7693db30df5adbae140a05d00c80` | `4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1` |
| chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex | `eb4d962024b86989c7e160b49131c2ff0c53524a` | `c121a2d27a0a95276f4cfdc0dbe512fd38261c2f` |
| chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex | `4fc94fc89ba4719a0cbea47c220094d7684c7b2f` | `42ddcff91f02a599ad1d6c18f847254cea8a827f` |
| chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex | `4296597e2e53f2269ae58391fd4c00067938fe4a` | `e4e8fee73a5edffeaa50fbe308e8e6fb59e60416` |
| chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex | `ef6451dc785e33cde8d1f311a4a64e1070d26ea7` | `a186c4026ff3b0f15a9a78bd763bab9709914a7c` |
| chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex | `724ca871596c9814ab1e4291eaaeaeb3cd241526` | `a0b3aa521a2b6eba7f6ddd57062f4decd47dc606` |
| chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex | `f5b9ab810c00c2166bc6f216907b58dd5a3a2611` | `ef783929f6b66df8c70bec302a5740c1ad5a1005` |
| chapters/pl/algebraic_topology/10-homologia-i-kohomologia-c-echa-od-pokryc-do-granic-przestrzeni.tex | `402d046e18b1a779272ae68ec221be2b338de71a` | `8072a2108d6a6efc97be6da6fce969760c094bd1` |
| chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex | `2d8d3efee24ecee168c3dc4880784b773e694cc9` | `7edb84c3eded92d6379c1df7cf9e4f0b681b1b3d` |
| chapters/pl/algebraic_topology/12-ciagi-spektralne-od-filtracji-do-fibracji-serre-a.tex | `5cb1d18ebb3638731e8620edd9efc2a673b8fe0b` | `de5f8ed4ad6ecc3835f94fc97daeb4fb86141844` |
| chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex | `b56e4f43950eec4eab4dbf3bd99ec4a2b7373d3b` | `aab968a4e677ea29594378a4d57261ac50772fcf` |
| chapters/pl/algebraic_topology/14-wieze-postnikowa-iloczyny-whiteheada-i-operacje-steenroda.tex | `27f1f39ae9d179ad18b4cb2eab0ab6646ce3587e` | `4095949e6a1b0ca77f378a35f3cf016c302a13d6` |
| chapters/pl/algebraic_topology/15-operacje-kohomologiczne-naturalnosc-iloczyny-i-relacje.tex | `d00d768b58af272678c52565ab3b8ce4b3f75bb9` | `24f4f8f7c24ed930d74c0fdc6377b124163ca09c` |
| chapters/pl/algebraic_topology/16-zawieszenie-twierdzenie-freudenthala-i-homotopia-stabilna.tex | `6ef572193d6e13c706d8b0c51e3a4039ce8c2901` | `d49c5eaebe647487cccafeac2e1d8c40863e930e` |
| chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex | `7fe6e17003d36e0f5b0ea4e627ddc25063c167ad` | `d473cdd6899b867b9b1708bb5544e8769bea19e6` |
| chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex | `adaa2c41ff42e048463350bdeb640555a23fc2ce` | `a2932956119eec05f288f98c3c069befe4ba613e` |
| chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex | `6bfecb2d30efe64e7c7e50b7a09b91a4ade670b2` | `e66b4b2cbed0907ba5897c291a5fc731246719e7` |
| chapters/pl/algebraic_topology/20-stopien-indeks-punktu-stalego-i-twierdzenie-lefschetza.tex | `713d235e04a9c9fa3a7d5f1ffce6c9a355c7ed8b` | `1a7c8674c11d051da5763b690cf9ad06830a4cd6` |
| chapters/pl/algebraic_topology/21-zwartosc-i-sklejanie-trajektorii-morse-a-podstawy-analityczne.tex | `e016077bd05dd0b518e139947eb1bf41fc0b2e54` | `4c69e1f0710a164d8c77c402e528070b76a3b425` |
| chapters/pl/algebraic_topology/22-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex | `bb002b19ebc2e7ad12bf5e410555a754394c85e4` | `14986c49843663792c43813c09a119144b354e4e` |
| chapters/pl/algebraic_topology/23-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex | `3c55da6df36a944563cca8e8e77038bf7100930b` | `b0386cb852ddd00675a53da312ac24b32cedaf8a` |
| chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex | `a0b8fab593b99ad688428c7a9cbe187a4a88cbbb` | `b74964d9431599d1ecb099008f9256be9dcebc09` |
| chapters/pl/algebraic_topology/25-homologia-przeciec-snopy-perwersyjne-i-twierdzenie-o-rozkladzi.tex | `50091c60c3a259936128d6bc1036b5f267a73b31` | `89e5c6ac5430f3c77c58a288a0a9201ca155f6ab` |
| chapters/pl/algebraic_topology/26-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex | `9d968947839e5c04d0c4df82ba1a814540024e48` | `ec6d2b6655371906478b1a02db02ea3abea3f328` |
| chapters/pl/algebraic_topology/27-wariacje-struktur-hodge-a-koneksja-gaussa-manina-i-degeneracje.tex | `e400073467d347c92666a17b18b89b0753eeac8e` | `f35063e07a08c959f9c0b216383b761efa752d59` |
| chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex | `15298d86fdf559ffdc4be7a585cbbbab858287d7` | `c7ded51b8376d1f26b5d405ecc21dd497eb07dd0` |
| chapters/pl/algebraic_topology/29-topologia-gladkich-zespolonych-odmian-projektowych-twierdzenia.tex | `caeda646b42435a1320a0afcc5424765342f00b8` | `f01b3b963bcefaa34c2ed03c5e7bf4c922eb7e68` |
| chapters/pl/algebraic_topology/30-dalsze-narzedzia-homotopii-granice-odwrotne-przeszkody-operacj.tex | `bd4dd8a678a55723f54cfe36b71431819a7aada9` | `87a149cdf47a1419372371f3a40776e5b8670c42` |
| chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex | `5cc0e71594ab2a33d6444272ff501d2b532e98c9` | `f8299aa8e1629f667114c2311753d5b91ad65584` |
| chapters/pl/category_theory/08-granice-i-kogranice-wspolna-teoria-konstrukcji.tex | `83656cacbeadc277e521b7cce7bf8dc13a2d3368` | `f67f1ae941433aecec182fe925fa5907bec2eafc` |
| chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex | `e4d609a5aec6b34f7b2b444ebcdfbc097edaaad2` | `733cfb374101c82466412d60486491dfbe409581` |
| chapters/pl/differential_geometry_and_topology/15-twierdzenie-sarda-i-transwersalnosc.tex | `40ffa495e4fb898f11b031f73d6390667291f5d7` | `cbcc2adeaaa46e817c2ece8f83e8146224d1e677` |
| chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex | `05d1387d7a72b8376d9bed945b36e469bd276824` | `91f9761129cc03d5553ecd130059071df873f3a0` |
| chapters/pl/differential_geometry_and_topology/17-przeciecia-dualnosc-i-klasy-charakterystyczne.tex | `82ee0db52ea6cd3fcdb1429f468e7a0bd74a5c87` | `11e21d14486676e9f61a332fdf096daf7a652231` |
| chapters/pl/differential_geometry_and_topology/18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex | `28c46447501f1bccb80d5ccf4b5eec34d47c92c5` | `72853541e9f78dbc61faf23bf63bfabe5ce50a1c` |
| chapters/pl/differential_geometry_and_topology/19-kobordyzmy-i-rachunek-uchwytow.tex | `f585f65a9a43c38f3f3397729b31c46b821c45c7` | `b8318c2d0472c73df83520e7d3084bcc77248244` |
| chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex | `5507c8f49acba25764015bf9ef1bd70ab57e8e44` | `cb593cb1da27f83de06925d4bd3b02a64386f88d` |
| chapters/pl/general_topology/23-wymiar-topologiczny.tex | `7fad68be652e0187edb93c8411178a18ab4838a8` | `24c25da4155d2217a35652f2bf39b726a3d48238` |
| chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex | `ce18ca718b03e5169c2f6720b5026a0aec1012af` | `ff1ca39cbd4b715c610635abe9ed8768206656d4` |
| chapters/pl/linear_algebra/15-rozklady-macierzy.tex | `55a2b5051fed1a4153523e5d5654a546fde466e1` | `0ebdd22af0b85d4b0f3449e257394c70258283eb` |
| chapters/pl/linear_algebra/17-wartosci-wlasne-i-nierownosci-macierzowe.tex | `cb5d8869990b9f98082240fa6896afdf74a6f52e` | `9a4e07619eda64faff518ce4a0813e0aefd56146` |
| chapters/pl/linear_algebra/25-grassmanniany.tex | `ab63f632b066bbfc5ca8581552231b06d9064656` | `88852ca138c0eb98b8c3e58073c84fed2b77b196` |
| chapters/pl/linear_algebra/26-algebry-clifforda.tex | `6d90013dd6c66d347e5ae2ac78b4c1a194aa979e` | `df790bb444afeefd295c86ff1d45bcb579f80a4f` |
| chapters/pl/linear_algebra/27-grupy-pin-spin-i-spinory.tex | `04c9d6f300ef87b458047456aecf0b555806b35d` | `172b74611e1607b8735286eabf841f19b17b2b60` |
| chapters/pl/control_theory/01-rownania-sylvestera-i-lapunowa.tex | `f9e2208b07a3e86e3a50e18850f148d1d7678ef2` | `e4dbe578c8078763ef726c2cd3165734f810c423` |
| chapters/pl/control_theory/02-dyskretne-rownanie-lapunowa-i-stabilnosc-schura.tex | `0a79284e9d1f0db121800c733ab1fd2cecf0bf5c` | `38d5db4e50e9543de75bdf37bb698ba8a99ab8a5` |
| chapters/pl/mathematical_analysis_ii/09-szeregi-funkcyjne.tex | `d785519952e7f0f9bfd6059938714aa92bfb5772` | `5c09e6586f1e1605ae13db8211df7a9ab4629a08` |
| chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex | `e2c393eca3541c8ffcfe522b6210ec6bcfa23289` | `c846bf7f73a59bfed77b980705875842e55d5fc4` |
| chapters/pl/mathematical_analysis_ii/14-pochodne-czastkowe-i-kierunkowe.tex | `04b909f1f10cda3f02f86018c5e4cffa028f2434` | `ece72ae02b05075fc1b5a0a92e2b0ad49041e941` |
| chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex | `b09ea5a0b87491b85561ab74c8001b603dc26def` | `f9998fe334be269035fc0f8191961516a7693aa9` |
| chapters/pl/mathematical_analysis_ii/17-pochodne-wyzszych-rzedow.tex | `049d9f02abcf7839ed2231c384532a74dc5dfaee` | `5507706c575403165fc160a952ad7afb9d95403a` |
| chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex | `ba94b437d915529df014676dca7656f982cb5607` | `bce44feeb5fff3640a7fc6fd72257a80d284d540` |
| chapters/pl/mathematical_analysis_ii/23-twierdzenia-o-rzedzie.tex | `9ea449ea097f424d49dc950112b9ca718e022732` | `9cfd8e332a1010ef7af51066902016122c041f69` |
| chapters/pl/mathematical_analysis_ii/24-funkcje-rzeczywiste-analityczne.tex | `9a32bf18a7a1065cc2a21b44fe07492e41558541` | `a915ce5658d1379824fac37be54c4e9ec577652c` |
| chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex | `c55a7a19af90d622d7e12d030418a15436bcafdd` | `6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e` |
| chapters/pl/mathematical_analysis_ii/36-calki-krzywoliniowe.tex | `a158e3c96d112eacd779aafb43f9e692d0809abf` | `38b406305ce270f7cd1cff6db73aebd58f3a5832` |
| chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex | `691db2f807d4807f9a0b1927c2c5c17d87341d61` | `9294eb78afe97338994874919da06fb23887e21f` |
| chapters/pl/extended_differentiation_integration/02-rozniczkowanie-a-teoria-miary.tex | `574215318283097e062181ae083faeafdde9dd35` | `5bcae09bb49b6c55e7aed0d36e53b965bc248471` |
| chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex | `2c3ef3042656b8545699081546a43b827c64c1c0` | `8e17a40b15e2d5a461a8f089388c51553dfbc8e2` |
| chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex | `20ff55bf43b0752d2adc5c52ee2eaa8001d14d29` | `9341c0b1629f30630e736782dd10edd5a5bb6bdc` |
| chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex | `7f76c71d4eef7282d1cdcc07069c9646b0b61229` | `9e953ff73964b1b5e4550ff0bd8c75d6b4553c87` |
| chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex | `1140e634e45a09047ecd0be37c254f4d865e41fe` | `51a1c1ebaeb10b7d2547a7148f99ef8503ac8b6c` |
| chapters/pl/extended_differentiation_integration/10-calka-lebesguea-stieltjesa.tex | `69dedaaf65a7f12048791e4c670c067ad4315acf` | `6a2152541a224046b85a11986d38876408edacd7` |
| chapters/pl/extended_differentiation_integration/16-calki-pfeffera.tex | `1e94e4784a578308ffed85c2f34a200f6d698e77` | `8418f6e25cd5ed5ad53af8e7fa315f9a205d6cb7` |
| chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex | `bc08b28eebe46a4bfadc253f52064d739511d58d` | `dafe32ff3c4c72efd46255533518a5ead7933b97` |
| chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex | `188f5368b6be1e1f54cfa5859cb42b81241cb5a1` | `7351fa41030ff6a9127a39e46ec4a71e4b13a62b` |

## Historyczne akceptacje wymagające klasyfikacji zmiany (57 wpisów wymiarowych)

Nie przepisywać reviewed_blob bez dowodów. Zachować historię; rewalidować wyłącznie zmieniony zakres i zależności, zgodnie z procedurą.

| Wymiar | Ścieżka | Reviewed blob | Aktualny blob |
|---|---|---|---|
| M | chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex | `0a4e484168da268ff8287d4eaf7e13f07a6789fd` | `5bbcb4c5e4a479a6cec0582dde10ead4a662566e` |
| E | chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex | `0a4e484168da268ff8287d4eaf7e13f07a6789fd` | `5bbcb4c5e4a479a6cec0582dde10ead4a662566e` |
| CI | chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex | `24a57daf52e8eaaf41455a461b831ef366dc28f6` | `ebe32d859d5edbd97fec65bb2d9ab9623740fba6` |
| PDF | chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex | `24a57daf52e8eaaf41455a461b831ef366dc28f6` | `ebe32d859d5edbd97fec65bb2d9ab9623740fba6` |
| CI | chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex | `0e710805ecbbe1d5130cc1f4b23683f2e65dcab4` | `5da4153f9802f312fe4c2dc03408e3f5863beace` |
| PDF | chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex | `0e710805ecbbe1d5130cc1f4b23683f2e65dcab4` | `5da4153f9802f312fe4c2dc03408e3f5863beace` |
| CI | chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | `686bffdb8beaa1ced08cef374189c581b526ac1c` | `4ec44141b30fb14f5920038d2b1f2737068cef99` |
| PDF | chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | `686bffdb8beaa1ced08cef374189c581b526ac1c` | `4ec44141b30fb14f5920038d2b1f2737068cef99` |
| CI | chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | `f41dfeca18ed712e032b1c87d5374f7d71e3a789` | `ae439f8c70f08db07b339bf94118b71202a7ca52` |
| PDF | chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | `f41dfeca18ed712e032b1c87d5374f7d71e3a789` | `ae439f8c70f08db07b339bf94118b71202a7ca52` |
| M | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `c275ddf97b469e7d9f60eec379bd8939d68a80e7` | `3e6550eeaff1942188b22827456573dda1904f56` |
| E | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `c275ddf97b469e7d9f60eec379bd8939d68a80e7` | `3e6550eeaff1942188b22827456573dda1904f56` |
| CI | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `108d7c38ebff3e4a84143a40b49b400b7fd32e33` | `3e6550eeaff1942188b22827456573dda1904f56` |
| PDF | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `108d7c38ebff3e4a84143a40b49b400b7fd32e33` | `3e6550eeaff1942188b22827456573dda1904f56` |
| M | chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | `559b2657062a3114bab9407e9d75cbf209070f80` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` |
| E | chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | `559b2657062a3114bab9407e9d75cbf209070f80` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` |
| M | chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex | `40e05404d3f68f90cf3baa5c56ca45fa6e854cea` | `1004f3fa268c47cc41c6d64545b593556a28e6b4` |
| E | chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex | `40e05404d3f68f90cf3baa5c56ca45fa6e854cea` | `1004f3fa268c47cc41c6d64545b593556a28e6b4` |
| M | chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex | `1458e32ba9242911759cd7031cba8c9a7a66eb47` | `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` |
| E | chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex | `1458e32ba9242911759cd7031cba8c9a7a66eb47` | `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` |
| M | chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex | `e40a0729808cb6dc923f38cf67d4fd88c79e3c6f` | `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` |
| E | chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex | `e40a0729808cb6dc923f38cf67d4fd88c79e3c6f` | `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` |
| M | chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex | `da30dd342cfb349fcf852615137c720a1429d66f` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| E | chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex | `da30dd342cfb349fcf852615137c720a1429d66f` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| M | chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex | `ab1ff035211aaa78c3aa1112b163e39969a8ebaa` | `5aa20bdc9769ea8718a03cf9e0032174356484ee` |
| E | chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex | `ab1ff035211aaa78c3aa1112b163e39969a8ebaa` | `5aa20bdc9769ea8718a03cf9e0032174356484ee` |
| CI | chapters/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex | `be2c6dc74a77c5958f813b2b8f46c142f45676f7` | `9a550408185710ac8361c158683d2cd7cbcfe3c4` |
| PDF | chapters/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex | `be2c6dc74a77c5958f813b2b8f46c142f45676f7` | `9a550408185710ac8361c158683d2cd7cbcfe3c4` |
| CI | chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | `99497485480622f6a5ba2af3eb9146d916bb6eb6` | `6def4b4e114f9f66318fe819943bca4063ad07af` |
| PDF | chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | `99497485480622f6a5ba2af3eb9146d916bb6eb6` | `6def4b4e114f9f66318fe819943bca4063ad07af` |
| CI | chapters/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex | `1fd41293caa8024a513e6275efa6aa979bbc5403` | `cf28b282a59d8fd69a521ee7f6c4c79951541b5b` |
| PDF | chapters/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex | `1fd41293caa8024a513e6275efa6aa979bbc5403` | `cf28b282a59d8fd69a521ee7f6c4c79951541b5b` |
| CI | chapters/pl/algebraic_geometry/20-grupy-algebraiczne-reduktywnosc-dzialania-przestrzenie-jednorodne.tex | `858838fd5b94ac132e5f94320e3febdce69ae0d0` | `fc65b9d0f923fb72920b8bca571918910ebe99da` |
| PDF | chapters/pl/algebraic_geometry/20-grupy-algebraiczne-reduktywnosc-dzialania-przestrzenie-jednorodne.tex | `858838fd5b94ac132e5f94320e3febdce69ae0d0` | `fc65b9d0f923fb72920b8bca571918910ebe99da` |
| CI | chapters/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex | `a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5` | `a662663f7a7bdba2b60d75cf179a439001e70709` |
| PDF | chapters/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex | `a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5` | `a662663f7a7bdba2b60d75cf179a439001e70709` |
| CI | chapters/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex | `3f5a4c4fac988be73483cbc02412d5048bf4eb41` | `eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31` |
| PDF | chapters/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex | `3f5a4c4fac988be73483cbc02412d5048bf4eb41` | `eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31` |
| CI | chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex | `bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637` | `d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9` |
| PDF | chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex | `bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637` | `d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9` |
| CI | chapters/pl/algebraic_geometry/24-geometryczna-teoria-niezmiennikow.tex | `615c7407e5321976c1b82251fc647e16899b9c45` | `a882b4e434f2489d6eaab7e4a839c5bb09291572` |
| PDF | chapters/pl/algebraic_geometry/24-geometryczna-teoria-niezmiennikow.tex | `615c7407e5321976c1b82251fc647e16899b9c45` | `a882b4e434f2489d6eaab7e4a839c5bb09291572` |
| CI | chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex | `b65c2e76ff1ba6ba165bebde6e67b50be497702b` | `aab968a4e677ea29594378a4d57261ac50772fcf` |
| PDF | chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex | `b65c2e76ff1ba6ba165bebde6e67b50be497702b` | `aab968a4e677ea29594378a4d57261ac50772fcf` |
| CI | chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex | `7fe6e17003d36e0f5b0ea4e627ddc25063c167ad` | `d473cdd6899b867b9b1708bb5544e8769bea19e6` |
| PDF | chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex | `7fe6e17003d36e0f5b0ea4e627ddc25063c167ad` | `d473cdd6899b867b9b1708bb5544e8769bea19e6` |
| CI | chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex | `d3a30d018e779224186f6dcbd3ea7877a084ebd4` | `a2932956119eec05f288f98c3c069befe4ba613e` |
| PDF | chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex | `adaa2c41ff42e048463350bdeb640555a23fc2ce` | `a2932956119eec05f288f98c3c069befe4ba613e` |
| CI | chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex | `dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328` | `e66b4b2cbed0907ba5897c291a5fc731246719e7` |
| PDF | chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex | `dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328` | `e66b4b2cbed0907ba5897c291a5fc731246719e7` |
| E | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| CI | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| PDF | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| E | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| CI | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| PDF | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| E | chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex | `e2c393eca3541c8ffcfe522b6210ec6bcfa23289` | `c846bf7f73a59bfed77b980705875842e55d5fc4` |

## Techniczny odbiór

Otwarty: dziewięć testów regresyjnych i uruchomienie narzędzia na pełnym katalogu. Dodatkowo rozważyć lekką bramkę dla zmian rejestrów; obecny workflow uruchamia się automatycznie wyłącznie po zmianie własnego kodu/testów/workflow. Brak podniesienia jakiegokolwiek statusu audytowego.
