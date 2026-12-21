# GLR-01–13 — wspólny odbiór lokalny

Podstawa treści: `655aaf9428eaf393db8fb8fbf0fa2aabd8aeb3b3`; zależności użyte z ITER6: `0dee0269524601a5f3e3007bafe823ff86f0023f`. To odbiór roboczego skryptu jako całości, nie formalny wpis produkcyjny i nie aktywacja w Readerze. Nie ponawiano jednostek bez zmian: wykorzystano odczyty rozdziałowe, rewizję szczegółowości GLR-01–10 i odczyt językowy GLR-01–11. Odczyt wspólny sprawdzał połączenia między wynikami, orientację działań i spójność założeń.

## Rozstrzygnięcia

- GLR-03 używa nawiasu i formy Maurera–Cartana z GLR-02. GLR-04 dopiero na podstawie lokalnego BCH konstruuje podgrupy immersyjne; GLR-05 korzysta z podgrup domkniętych. Żaden z tych dowodów nie zakłada ilorazu skonstruowanego później. W GLR-06 nakrycia są jeszcze wynikiem topologicznym, a GLR-07 używa nakryć i twierdzenia o podgrupie immersyjnej. Lie III odsyła do Ado, nie zakłada wiernej reprezentacji grupy całkującej.
- GLR-08 oddziela rozkład półprosty na nakryciu jednospójnym od centralnego ilorazu dla ogólnej grupy spójnej. GLR-09 wymaga spójności grupy zwartej w twierdzeniach o torusach i wyraźnie rozróżnia kratę okresów od danych algebry. Geodezyjny wzór z GLR-09 używa metryki obustronnie niezmienniczej; GLR-11 nie przenosi go na dowolną metrykę na G/H.
- GLR-11 używa reprezentacji całego H, a nie samej algebry, gdy stabilizator jest niespójny. GLR-12 stosuje lewy iloraz i prawe działanie; wzór odwracania łączy go z konwencją G/H. Sprawdzono zgodność funkcji modularnej z GRTOP-07. GLR-13 ustala orientację przed wyborem dwóch przestrzeni form, a jądro projekcji Spin(c) na SO(4) i jądro charakteru wyznacznikowego są rozdzielone.
- Dwie zmiany w odbiorze: GLR-08 — wyłącznie łamanie przykładu U(2); GLR-12 — uzasadnienie równości konwencji modularnej z odsyłaczem GRTOP-07. Nie dodawano ilustracji ani nowego zakresu. Rozkłady Cartana i Iwasawy w GLR-10 pozostają w zakresie zadeklarowanych grup macierzowych; brak ogólnego dowodu nie jest pokryciem ogólnego przypadku.

## Źródła GLR po korektach

- GLR-01: `24697547984b31f8c57c03cd5b16fa3584fc66d5` — `drafts/pl/lie_groups/01-grupy-liego-i-podstawowe-grupy-macierzowe.tex`
- GLR-02: `8b9f98e276e7aef59fe8e8ccc00998165bf55ed4` — `drafts/pl/lie_groups/02-pola-lewoniezmiennicze-i-algebra-liego-grupy.tex`
- GLR-03: `03e36f8238eab00d64c5dbcf4309ccbcaa6cba0a` — `drafts/pl/lie_groups/03-podgrupy-jednoparametrowe-i-odwzorowanie-wykladnicze.tex`
- GLR-04: `1a02a53f186ffd09d56733974963a4e357116b25` — `drafts/pl/lie_groups/04-podgrupy-domkniete-i-immersyjne.tex`
- GLR-05: `6432448eef14be27ef6b7b78a3d23b21d45a6467` — `drafts/pl/lie_groups/05-dzialania-gladkie-i-przestrzenie-jednorodne.tex`
- GLR-06: `47856b8dfc9a29062eaf70e9ed28cac47c49310c` — `drafts/pl/lie_groups/06-nakrycia-grupowe-i-ilorazy-centralne.tex`
- GLR-07: `b052c653cf538c211b85ff16e63a112e433e1f69` — `drafts/pl/lie_groups/07-calkowanie-homomorfizmow-i-algebr-liego.tex`
- GLR-08: `5176b82e3675029415250bfc4c19cab79f781114` — `drafts/pl/lie_groups/08-grupy-nilpotentne-rozwiazalne-i-rozklad-leviego.tex`
- GLR-09: `5f7ff3c04190092febf0d266b93f78f8d621f8dd` — `drafts/pl/lie_groups/09-zwarte-grupy-liego-maksymalne-torusy-i-grupa-weyla.tex`
- GLR-10: `3f518e050c2ece7e27d6aa293053f6197d662b79` — `drafts/pl/lie_groups/10-rozklady-polarne-cartana-i-iwasawy.tex`
- GLR-11: `9f2319439aa28ae164f0adc7e654b6a92c36482c` — `drafts/pl/lie_groups/11-izotropia-i-metryki-niezmiennicze.tex`
- GLR-12: `ae6bf129928c91f1029884bff1a6cb034556c143` — `drafts/pl/lie_groups/12-podgrupy-dyskretne-i-kraty.tex`
- GLR-13: `32994a9ae1a4277e0556465337785e7994e9667e` — `drafts/pl/lie_groups/13-grupy-strukturalne-w-wymiarach-3-i-4.tex`

## Zewnętrzne źródła

- AL-06: `f2365d6008aaa8954edd5170d0934cf9e7ba8b5c` — `chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex`
- AL-12: `b54051914767b60af4d130374d73bcf0132fc5c7` — `chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex`
- AL-15: `ebba5da8f3de2f328104ad2d69475c065b7b9af1` — `chapters/pl/linear_algebra/15-rozklady-macierzy.tex`
- AL-27: `a9707a48758aed713e8fb96018e9d0701cd6ee62` — `chapters/pl/linear_algebra/27-grupy-pin-spin-i-spinory.tex`
- AT-02: `251d08b192459f5ffda32a23121a8062f26c78b0` — `chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex`
- AT-04: `2f9c415001ae94d1a5b61d542f3aa7733f178f40` — `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`
- DG-01: `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` — `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex`
- DG-02: `022574d4c9f8e5d5a2f8aa8f3a4bc0212d1f76b3` — `chapters/pl/differential_geometry_and_topology/02-pola-wektorowe-przeplywy-i-pochodna-liego.tex`
- DG-10: `fd6563b1969cfbedf9fd9d0635786e2fec6c9661` — `chapters/pl/differential_geometry_and_topology/10-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex`
- DG-12: `f48e3bf423b972633da5ea1c541e955cacf11a0c` — `chapters/pl/differential_geometry_and_topology/12-koneksje-i-transport-rownolegly.tex`
- DG-13: `f5709468c5d9b0cf15dd436f8feacd606f147a33` — `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex`
- DG-14: `9c37b778ec2f2723b6fee36def1ee5a7afc9af15` — `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex`
- LIE-01: `67d72215e00f3b20eb84e56bc9b530651f6e9a57` — `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex`
- LIE-20: `874dc9a53b47c5ff7da00e20798862e61823222a` — `chapters/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex`
- LIE-21: `30750381649f75e60a4021df88bd50b8494d25b1` — `chapters/pl/lie_algebras/21-twierdzenie-ado.tex`
- GRTOP-07: `fc8b306d0c970d7c572534cb7703c98de491eb0a` — `chapters/pl/topological_groups/07-miara-haara-na-grupach-lokalnie-zwartych.tex`

## Odbiór techniczny

- Izolowany Reader: **100/100** odsyłaczy, 60 wewnętrznych i 40 zewnętrznych. Wszystkie 16 rzeczywistych źródeł zewnętrznych odpowiada plikom z przypiętego ITER6. Kontrola 92 etykiet: bez duplikatów i bez odsyłaczy do późniejszych rozdziałów.
- Kontrola terminologii: 13 plików, 0 naruszeń. Lokalny wieloprzebiegowy skład: **55 stron**, 13 zakładek rozdziałów, bez błędów, ostrzeżeń ani przepełnionych wierszy. Obejrzano rozkład stron, a po korektach ponownie strony 33–34 i 49–50; przykład U(2) jest w całości na fizycznej stronie 34.
- PDF SHA-256: `6a930fbf734d8d8918b02d70ce42002d8512d200dc1aa8976b96911f976a75c2`.
- **Otwarte:** aktywacja skryptu w produkcyjnym katalogu i Readerze, formalne rejestry oraz zakresowe CI dla kandydata integracji. Te etapy nie zostały zaliczone w tym odbiorze. Nie scalano do ITER6.
