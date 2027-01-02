# AZ1-03 — pierwszy czysty odczyt przykładów (1+1)

Wejście f3b20940731ae737f9f8277af99bf91e89425ff6. Źródło drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex fd13d048fb4b02671de502a11d63c3d855d746af, bez zmian. ITER6 fa54776bfd3f24057870474cfd83c2dfcd9e5a81. AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a, AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70, AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c, AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 — wszystkie zgodne z poprzednim odbiorem. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5, DG-01 d29b6d25830368620e2779e0f0fdc0c4eae4e36c.

Odczytano historyczny raport docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne-audyt.md i porównano wszystkie cztery jednostki obliczeniowe z archiwum 521e6759d66da03ec403c7adf3875abc88ba1a58. Trzy formalne przykłady (8,16,23) i kontrprzykład w uwadze (24). 8,16,24 są identyczne bajtowo; 23 ma jawne z∈D oraz zaktualizowany odsyłacz do AM1-19, bez zmiany danych ani wyników. Standard przykładów 93d9f8a1f030db2f7466b9d3707b2744a610987e. Zachowano dowody historycznych obliczeń z raportu 2/2; nie przeliczano ich ponownie od podstaw.

| Jednostka | Kontrola kompletności, szczegółowości i brzegów | R3 | S3 |
|---|---|---|---|
| 8 | x,y rzeczywiste; wzory dodawania i definicje; wybór osi urojonej i granice sinh,cosh pokazują brak ograniczoności sin i cos na C, nie przeczą ograniczoności na R; argument odtwarzalny | PASS | PASS |
| 16 | z=w w D, iloczyn także w D; obie wartości log głównego z przedziału argumentu; rozbieżność modulo 2πi; oba kierunki kryterium równości, końce ±π wykluczone przez zw∈D | PASS | PASS |
| 23 | n≥1 całkowite, z∈D, gałąź pierwiastka określona; n=1 i z=0 nie powodują wyjątków; AM1-19 gwarantuje wszystkie n różnych rozwiązań; dla α=i i z=1 indeks k∈Z daje nieskończony zbiór różnych dodatnich liczb | PASS | PASS |
| 24 | Zagnieżdżona potęga dla wartości głównych, z i z² należą do D, wynik nie równy z; dane i sposób wyboru podane, obliczenie krótkie i odtwarzalne z definicji P oraz Log; nie używa potęgi poza dziedziną | PASS | PASS |

4/4 jednostek przykładowych z pierwszym czystym odczytem na aktualnym blobie, 4/4 historyczne rachunki wykorzystane. Kontrprzykład w uwadze jest czwartą jednostką E3, a nie dodatkowym formalnym środowiskiem przyklad. Rysunki 19 i 38 przedstawiają dziedziny (nie odrębne zadania rachunkowe); źródła zachowane, odbiór wizualny PDF osobno. Nie wykryto koniecznych poprawek, nie dodano przykładów. Bez formalnego E3, bez CI/PDF. Następnie odrębny sceptyczny odczyt 4/4, bez ponawiania historycznych obliczeń.
