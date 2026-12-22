# GMK-49–51 — ogólna geometria Kleina i końcowa synteza, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 8543360aa34b85e2e75b8cfb34796803428bd5f1.

## Zakres i decyzja o układzie
Na życzenie autora, po uzupełnieniu GMK-43 (drukowany rozdział 54), rozwinięcie ogólnej teorii otrzymuje własne rozdziały 60–62. Wcześniejsza numeracja pozostaje zachowana. Pełny plan geometrii ilorazowych i orbifoldów nie jest tu realizowany; zachowano jego przyszły zakres.
- GMK-49: pseudometryka/metryka orbit, rozdzielanie, topologia ilorazowa, zupełność, właściwość, submersja Riemannowska, gładkie ilorazy swobodnych właściwych działań, poziome podniesienia, odległość wewnętrzna i orbitalna, metryka z grupy, rozwłóknienie Hopfa z pełnym wyprowadzeniem metryki Fubiniego–Study'ego i odległości, CP¹, Grassmanniany rzeczywiste i zespolone. Dwa schematy.
- GMK-50: koneksja kanoniczna przez ekwiwariantne funkcje na grupie i poziome podniesienia; pełna korespondencja Nomizu dla reduktywnego G/H, wyprowadzenie torsji i krzywizny, Levi-Civita i metryczność, geodezyjne jednorodne, naturalna reduktywność, kontrprzykład dla ogólnej metryki, biinvariantna metryka grupowa i trzy znaki krzywizny klasycznych modeli. Schemat algebraiczny.
- GMK-51: globalne symetrie, jednoznaczność, jednorodność, zupełność i równoległy tensor krzywizny; pary symetryczne, inwolucja, rozkład algebry, geodezyjne wykładnicze, modele klasyczne i CP^m, przestrzeń dodatnio określonych macierzy z wyznacznikiem 1 i jawnym rachunkiem koneksji, krzywizny i rzędu. Absolut Cayleya–Kleina, formy i pełne grupy, zespolony absolut dodatni, przypadek paraboliczny z kwadryką kierunków, wspólne wzory metryczne i jawna granica płaska. Dwa schematy.

## Odbiór
- Dwa niezależne pełne audyty matematyki oraz hipotez, semantyki, odsyłaczy, figur i planu każdego z trzech rozdziałów. PASS po lokalnych doprecyzowaniach. W szczególności uzupełniono hipotezy domkniętych orbit i spójności, zgodność map CP i ilorazu Hopfa, obie mapy CP¹, precyzję danych Grassmannianu, warunek Levi-Civity przy naturalnej reduktywności, kontrprzykład SO(3), jawne uzasadnienie geodezyjnych CK w R^n, rachunki SPD oraz jednoznaczny zakres zachowywania absolutu.
- Próby numeryczne: 6000 konfiguracji dla GMK-49 (metryki orbit, Hopf, Grassmann), 6000 dla GMK-50 (Levi-Civita, torsja, metryczność i krzywizna), 6000 dla GMK-51 (metryka CK, granica płaska, SPD, symetrie) — wszystkie PASS. Testy nie zastępują dowodów.
- Reader: 62 dokumenty, 2851 obiektów, 1029 etykiet, 990/990 odsyłaczy, 0 błędów, duplikatów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.

## SHA256 źródeł
6a856eeb6cecc2bfd8a1e3f54ba21cb2f3a4e8ba7d98bf5003302224c7e0fe21  43-geometrie-modelowe-jednorodne.tex
df672a33a13ab0c424bfe8dc110e81b18f595149c191984b85c7c50e15f415c6  49-metryki-ilorazowe-submersje-i-przestrzenie-jednorodne.tex
a4b1cfec1cb12bd87d87d356a9cbd7c7f9de6f561275c39853d522899184b274  50-koneksje-niezmiennicze-na-przestrzeniach-jednorodnych.tex
80bbb9e07479718f2d4062f10327eb70e968b024ed2be0342684122d0247bc64  51-przestrzenie-symetryczne-i-geometrie-cayleya-kleina.tex
3626885827f46b1107415ae2436af11da81586a4a41a4914902f8eae12766697  podglad-01-51-INV01-EL10.tex
2178675c76e7105d7b51d84ed5ca80c253e24b36e238a50753d7c19acc03164d  plan_geometrii_plaszczyzn_i_kleina.md

## PDF
593 strony. Rozdział 60 (GMK-49) s. 570–577, 61 (GMK-50) s. 578–583, 62 (GMK-51) s. 584–593. Ilustracje s. 571, 573, 583, 585 i 592. 1462 linki, 0 błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, niezdefiniowanych odsyłaczy i żądań ponownego składu. Wszystkie nowe strony i pięć ilustracji sprawdzono w składzie.
Następnie: końcowy atlas geometrii oraz odbiór spójności całego tomu.
