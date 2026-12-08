# Konsolidacja rejestrów — uzgodnienie inwentaryzacji i kolejka rewalidacji

Data: 2026-12-08; przypięty commit `93537aa78e6a557e6f2ea11facd948809eb6de87`. Drzewo źródeł identyczne z poprzednim pomiarem. Pełne porównanie pięciu plików katalogu powtórzono niezależnie od oczekującego CI.

- 24 powiązania M/E: wyłącznie unknown → linked (bez PASS).
- 78 wpisów inwentaryzacji: blob uzgodniony z aktywnym drzewem; poprzednia wartość zachowana w istniejącym konwencjonalnym polu previous_inventory_blob. W 40 wpisach source_blob był już zgodny z Git, w pozostałych 38 pole nie istniało. Nie zmieniono audit_status, historycznych ścieżek, dowodów, source_blob ani historycznego snapshot_commit. Zakres inwentaryzacji sam określa ją jako aktualny katalog, z historycznym punktem odniesienia.
- 57 zaakceptowanych wpisów wymiarowych na innych blobach pozostawiono jako historyczne; nie podmieniono reviewed_blob, nie usunięto statusów ani dowodów. Lista stanowi kolejkę rewalidacji zmienionego zakresu, nie ponownego audytu całego rozdziału. Sam inny blob nie rozstrzyga, czy zmiana jest redakcyjna, matematyczna lub techniczna.

Pełna lista starych i nowych blobów w raporcie 2026-12-08-audit-registry-reconciliation-01.md. Ponowne porównanie całych JSON po zmianach potwierdziło brak innych zmian semantycznych. Odbiór wykonawczy narzędzia nadal otwarty (workflow 48086228038 queued).

## Kolejka rewalidacji (wpisy, nie rozdziały)

| Skrypt | Wymiar | Ścieżka | Reviewed blob | Aktualny blob |
|---|---|---|---|---|
| abstract_algebra | M | chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex | `0a4e484168da268ff8287d4eaf7e13f07a6789fd` | `5bbcb4c5e4a479a6cec0582dde10ead4a662566e` |
| abstract_algebra | E | chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex | `0a4e484168da268ff8287d4eaf7e13f07a6789fd` | `5bbcb4c5e4a479a6cec0582dde10ead4a662566e` |
| abstract_algebra | CI | chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex | `24a57daf52e8eaaf41455a461b831ef366dc28f6` | `ebe32d859d5edbd97fec65bb2d9ab9623740fba6` |
| abstract_algebra | PDF | chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex | `24a57daf52e8eaaf41455a461b831ef366dc28f6` | `ebe32d859d5edbd97fec65bb2d9ab9623740fba6` |
| algebraic_geometry | CI | chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex | `0e710805ecbbe1d5130cc1f4b23683f2e65dcab4` | `5da4153f9802f312fe4c2dc03408e3f5863beace` |
| algebraic_geometry | PDF | chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex | `0e710805ecbbe1d5130cc1f4b23683f2e65dcab4` | `5da4153f9802f312fe4c2dc03408e3f5863beace` |
| algebraic_geometry | CI | chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | `686bffdb8beaa1ced08cef374189c581b526ac1c` | `4ec44141b30fb14f5920038d2b1f2737068cef99` |
| algebraic_geometry | PDF | chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | `686bffdb8beaa1ced08cef374189c581b526ac1c` | `4ec44141b30fb14f5920038d2b1f2737068cef99` |
| algebraic_geometry | CI | chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | `f41dfeca18ed712e032b1c87d5374f7d71e3a789` | `ae439f8c70f08db07b339bf94118b71202a7ca52` |
| algebraic_geometry | PDF | chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | `f41dfeca18ed712e032b1c87d5374f7d71e3a789` | `ae439f8c70f08db07b339bf94118b71202a7ca52` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `c275ddf97b469e7d9f60eec379bd8939d68a80e7` | `3e6550eeaff1942188b22827456573dda1904f56` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `c275ddf97b469e7d9f60eec379bd8939d68a80e7` | `3e6550eeaff1942188b22827456573dda1904f56` |
| algebraic_geometry | CI | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `108d7c38ebff3e4a84143a40b49b400b7fd32e33` | `3e6550eeaff1942188b22827456573dda1904f56` |
| algebraic_geometry | PDF | chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | `108d7c38ebff3e4a84143a40b49b400b7fd32e33` | `3e6550eeaff1942188b22827456573dda1904f56` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | `559b2657062a3114bab9407e9d75cbf209070f80` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | `559b2657062a3114bab9407e9d75cbf209070f80` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex | `40e05404d3f68f90cf3baa5c56ca45fa6e854cea` | `1004f3fa268c47cc41c6d64545b593556a28e6b4` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex | `40e05404d3f68f90cf3baa5c56ca45fa6e854cea` | `1004f3fa268c47cc41c6d64545b593556a28e6b4` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex | `1458e32ba9242911759cd7031cba8c9a7a66eb47` | `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex | `1458e32ba9242911759cd7031cba8c9a7a66eb47` | `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex | `e40a0729808cb6dc923f38cf67d4fd88c79e3c6f` | `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex | `e40a0729808cb6dc923f38cf67d4fd88c79e3c6f` | `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` |
| algebraic_geometry | M | chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex | `da30dd342cfb349fcf852615137c720a1429d66f` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| algebraic_geometry | E | chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex | `da30dd342cfb349fcf852615137c720a1429d66f` | `2543a4ed5aa0e07b55215c6471a318ae209b697a` |
| algebraic_geometry_volume_ii | M | chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex | `ab1ff035211aaa78c3aa1112b163e39969a8ebaa` | `5aa20bdc9769ea8718a03cf9e0032174356484ee` |
| algebraic_geometry_volume_ii | E | chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex | `ab1ff035211aaa78c3aa1112b163e39969a8ebaa` | `5aa20bdc9769ea8718a03cf9e0032174356484ee` |
| algebraic_geometry_volume_ii | CI | chapters/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex | `be2c6dc74a77c5958f813b2b8f46c142f45676f7` | `9a550408185710ac8361c158683d2cd7cbcfe3c4` |
| algebraic_geometry_volume_ii | PDF | chapters/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex | `be2c6dc74a77c5958f813b2b8f46c142f45676f7` | `9a550408185710ac8361c158683d2cd7cbcfe3c4` |
| algebraic_geometry_volume_ii | CI | chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | `99497485480622f6a5ba2af3eb9146d916bb6eb6` | `6def4b4e114f9f66318fe819943bca4063ad07af` |
| algebraic_geometry_volume_ii | PDF | chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | `99497485480622f6a5ba2af3eb9146d916bb6eb6` | `6def4b4e114f9f66318fe819943bca4063ad07af` |
| algebraic_geometry_volume_ii | CI | chapters/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex | `1fd41293caa8024a513e6275efa6aa979bbc5403` | `cf28b282a59d8fd69a521ee7f6c4c79951541b5b` |
| algebraic_geometry_volume_ii | PDF | chapters/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex | `1fd41293caa8024a513e6275efa6aa979bbc5403` | `cf28b282a59d8fd69a521ee7f6c4c79951541b5b` |
| algebraic_geometry_volume_ii | CI | chapters/pl/algebraic_geometry/20-grupy-algebraiczne-reduktywnosc-dzialania-przestrzenie-jednorodne.tex | `858838fd5b94ac132e5f94320e3febdce69ae0d0` | `fc65b9d0f923fb72920b8bca571918910ebe99da` |
| algebraic_geometry_volume_ii | PDF | chapters/pl/algebraic_geometry/20-grupy-algebraiczne-reduktywnosc-dzialania-przestrzenie-jednorodne.tex | `858838fd5b94ac132e5f94320e3febdce69ae0d0` | `fc65b9d0f923fb72920b8bca571918910ebe99da` |
| algebraic_geometry_volume_ii | CI | chapters/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex | `a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5` | `a662663f7a7bdba2b60d75cf179a439001e70709` |
| algebraic_geometry_volume_ii | PDF | chapters/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex | `a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5` | `a662663f7a7bdba2b60d75cf179a439001e70709` |
| algebraic_geometry_volume_iii | CI | chapters/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex | `3f5a4c4fac988be73483cbc02412d5048bf4eb41` | `eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31` |
| algebraic_geometry_volume_iii | PDF | chapters/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex | `3f5a4c4fac988be73483cbc02412d5048bf4eb41` | `eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31` |
| algebraic_geometry_volume_iii | CI | chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex | `bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637` | `d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9` |
| algebraic_geometry_volume_iii | PDF | chapters/pl/algebraic_geometry/23-schematy-hilberta-i-quot.tex | `bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637` | `d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9` |
| algebraic_geometry_volume_iii | CI | chapters/pl/algebraic_geometry/24-geometryczna-teoria-niezmiennikow.tex | `615c7407e5321976c1b82251fc647e16899b9c45` | `a882b4e434f2489d6eaab7e4a839c5bb09291572` |
| algebraic_geometry_volume_iii | PDF | chapters/pl/algebraic_geometry/24-geometryczna-teoria-niezmiennikow.tex | `615c7407e5321976c1b82251fc647e16899b9c45` | `a882b4e434f2489d6eaab7e4a839c5bb09291572` |
| algebraic_topology | CI | chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex | `b65c2e76ff1ba6ba165bebde6e67b50be497702b` | `aab968a4e677ea29594378a4d57261ac50772fcf` |
| algebraic_topology | PDF | chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex | `b65c2e76ff1ba6ba165bebde6e67b50be497702b` | `aab968a4e677ea29594378a4d57261ac50772fcf` |
| algebraic_topology | CI | chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex | `7fe6e17003d36e0f5b0ea4e627ddc25063c167ad` | `d473cdd6899b867b9b1708bb5544e8769bea19e6` |
| algebraic_topology | PDF | chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex | `7fe6e17003d36e0f5b0ea4e627ddc25063c167ad` | `d473cdd6899b867b9b1708bb5544e8769bea19e6` |
| algebraic_topology | CI | chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex | `d3a30d018e779224186f6dcbd3ea7877a084ebd4` | `a2932956119eec05f288f98c3c069befe4ba613e` |
| algebraic_topology | PDF | chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex | `adaa2c41ff42e048463350bdeb640555a23fc2ce` | `a2932956119eec05f288f98c3c069befe4ba613e` |
| algebraic_topology | CI | chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex | `dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328` | `e66b4b2cbed0907ba5897c291a5fc731246719e7` |
| algebraic_topology | PDF | chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex | `dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328` | `e66b4b2cbed0907ba5897c291a5fc731246719e7` |
| harmonic_analysis | E | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| harmonic_analysis | CI | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| harmonic_analysis | PDF | chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex | `c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833` | `826fbdd4d28eb7c9869d2461666bb9ebae95723a` |
| harmonic_analysis | E | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| harmonic_analysis | CI | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| harmonic_analysis | PDF | chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex | `7a4b900b869e65a139dd19381435eb8b43f83a66` | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` |
| mathematical_analysis_ii | E | chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex | `e2c393eca3541c8ffcfe522b6210ec6bcfa23289` | `c846bf7f73a59bfed77b980705875842e55d5fc4` |
