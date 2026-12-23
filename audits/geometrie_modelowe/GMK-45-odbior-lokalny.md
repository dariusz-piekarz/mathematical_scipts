# GMK-45 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 52b3090d11b6e299dc1991ed3662b5d0a26755c6.
## Zakres
Klasyfikacja izometrii S² i Sⁿ (n≥2), orientacja, punkty stałe i antypodalne, postać liniowa, wzór Rodriguesa, składanie obrotów i odbić, minimalna liczba odbić, klasy sprzężenia oraz grupy symetrii brył platońskich. Trzy ilustracje.
## Audyty
Dwa niezależne odczyty: matematyka oraz hipotezy/semantyka. Po poprawkach: doprecyzowano orientację i typy izometrii, znaki kątów, dowody pięciokąta sąsiadów i kompletności ścian dwudziestościanu przez wzór Eulera oraz dualność wypukłą i regularność dwunastościanu.
- 6000 prób: wzór Rodriguesa, składanie odbić, orientacja, rangi, grupa dwudziestościanu; dodatkowo jawne wyliczenie 120 różnych macierzy, w tym 60 o dodatnim wyznaczniku — PASS.
- Reader: 45 dokumentów, 2221 obiektów, 780 etykiet, 692/692 odsyłaczy, zero duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## Plan
Zgodnie z decyzją autora dodano GMK-48–57: izometrie eliptyczne, geometrie ilorazowe, jednorodne, symetryczne oraz Cayleya–Kleina. Geometria orbifoldowa pozostaje osobnym skryptem. Następnie udostępnić atlas na końcu PDF, opracować GMK-EL01–10 i GMK-INV01; w wersji finalnej atlas pozostaje ostatni.
## SHA256 źródeł
61c5fef99d32aa39bcf7aaca998ca7064dbab5718659c35a31c05a69eef61373  45-klasyfikacja-izometrii-sferycznych.tex
db5d78bf4e8974b8d067445508170b9348fa29c8cc201a71b35b7145c97632e6  podglad-01-45.tex
f71f214b82bd87fce938df2774900deba9c6efdb5622f6dbc328bed16d3cacd9  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
446 stron, GMK-45 od s. 438; 1034 linki, zero błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 438–446 i trzy ilustracje sprawdzono. Kontrola całego PDF: brak surowych komend TeX i dawnej terminologii.
