# GW — odbiór produkcyjny pięciu nowych tomów

Przypięty commit źródłowy: aa75ffa94c0a2f2145829360fdf4bf7cc8aa6353.

87 rozdziałów nowych tomów odebrano po audytach kandydatów; 46 zmieniono wyłącznie w zakresie kwalifikowanych odsyłaczy i ich opisów. PRMO-40: 13 odsyłaczy oraz jedno odwołanie tekstowe; zachowano dowody i pozostałe treści. Kontrola dokładnej delty: audits/graph_and_knot_theory/2026-12-26-GW-kanoniczne-odsylacze.md.

Wszystkie dziewięć przebiegów CI tego commitu zakończono SUCCESS: 51933066268, 51933066285, 51933066346, 51933066339, 51933066340, 51933066316, 51933066351, 51933066333, 51933066322. Poprzedni pełny test aplikacji i Windows 51931251778 SUCCESS; testy kontraktu routerów 51932341697/51932341673 SUCCESS na niezmienionym wejściu.

Indeks produkcyjny (artefakt Reader 17906421547): 1149 dokumentów, 25452 etykiety, 36409 odsyłaczy, zero braków, niejednoznacznych i ostrzeżeń parsera; 371 identycznych historycznych konfliktów. 70/70 wykresów znalezionych i załadowanych, zero błędów. 1388 historycznych aliasów pozostaje. W nowych PDF widoczne kody dawnego GW wyłącznie GW-65 i GW-66 w TGRF, oba mają rzeczywistych residualnych właścicieli.

| Tom | Rozdziały | Strony | Artefakt | SHA-256 PDF |
|---|---:|---:|---:|---|
| graph_theory | 21 | 195 | 17905284354 | `08a3e53f528bcd91cbf779539a8478189167c136ea8cec856e5b9a42aa55ff5f` |
| graph_algorithms | 14 | 133 | 17905963280 | `ee33d2aaf5f68357d5978d315076c348217d736d8a90b69abf0006de8b2466d6` |
| topological_graph_theory | 20 | 216 | 17906009243 | `45edb6105b78ffba24db82412193e5ad93e6c7df8066aecd6761d1854fe4eafd` |
| discrete_geometry | 12 | 109 | 17905929784 | `b957040d729b2bfd748344f4fef46d3a2cec1c46ab6c414fde9ac8ef58132593` |
| knot_theory | 20 | 189 | 17906650856 | `2947f2613885169226b83c3fc08a0f3edc07696ed5faede2e2701ccf4144d70f` |
| graph_and_knot_theory | 16 | 146 | 17906117013 | `10622ef27654467b6005ecf91f4a3eeb7ad52b4b4209f92566bd26664764fead` |
| mathematical_programming | 44 | 266 | 17905904625 | `1ebd9062d806516c7e42c70b841a9e58091fe16f38e5867319791a03140fb717` |

Każdy ZIP zweryfikowano względem digestu CI; każdy pełny PDF skontrolowano pod kątem liczby stron, rozdziałów w spisie, linków, pustych stron, tekstu poza obszarem strony oraz logu LaTeX. Brak wykrytych usterek.

Pozostałość GW: 16 aktywnych jednostek (254 etykiety), 146 stron, zachowana do weryfikacji docelowych właścicieli TD/DG. Techniczne R/CI/PDF potwierdzone; nie nadano nowego M/E3 fragmentom, które wymagają odrębnego audytu. Zachowano wszystkie 65 dawnych źródeł i 70 wykresów (69 nowa seria, jeden w GW-22). Nie usunięto żadnej historycznej etykiety.
