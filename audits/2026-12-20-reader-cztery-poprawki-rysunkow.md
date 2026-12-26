# Odbiór czterech poprawek rysunków

Baza 9272a61771cc8c8ee2b5e5d41e2b88e76234912d. Zakres zaakceptowany po przeglądzie jakości; brak nowych wpisów w rejestrze wykresów.

- **RP1-07:** krótsze tytuły i podtytuły, suwak indeksu aktywny tylko dla dwóch zależnych od niego przykładów. Zachowano wszystkie trzy przykłady i wzory.
- **LA-15:** jawne etapy wejście, \(V^\mathsf T\), \(\Sigma\), \(U\). Pokazano kropkowane kierunki wejściowe \(v_1,v_2\) po przejściu od wejścia do kolejnych etapów. Suwak \(U\) dostępny od etapu \(U\), suwak drugiej wartości singularnej od \(\Sigma\); geometria obrazu i wektory końcowe zgodne z tym samym rozkładem.
- **AT-09:** torus i krzywe pozostają, a osobny wykres pokazuje podpisane wkłady \(2\pi am\) i \(2\pi bn\) oraz sumę. Zmiana \(a,b\) przebudowuje słupki bez zmiany toru krzywej; znaki sprawdzono także dla przeciwnych nawinięć i sumy zero.
- **RP4-32:** rysunek 32.1 pokazuje niezależne obserwacje, pary tej samej osoby i klastry zamiast powtórzonego schematu analizy. Pozostawiono rysunek 1.1 oraz rysunek 32.2 o paradoksie Simpsona. Blob źródła przed zmianą 0b99b6f7a70c3797837bf3a43aacb35050fa73da, po zmianie a1654aa6776d3fa28a978da5ab3fcacedf05eab9. Wniosek nie zakłada niezależności obserwacji wewnątrz klastra i nie zmienia wcześniejszych twierdzeń.

**Odbiór:** testy regresji trzech wykresów, rejestracji zasobów, zestawu RP i kontraktu czytnika. Chromium 412 i 1024 px: rzeczywisty mechanizm podglądu, aktywność kontrolek, pełny tytuł RP1-07, podpisane wkłady torusa i obecność obu rysunków TikZ RP4-32. Dwukrotny pdfLaTeX dla RP4-32 z produkcyjną preambułą tomu i kontrola wizualna strony 1; SHA-256 PDF 3e47e99d25dfe6e8e93d27cfcd71fa8967e929ec1e1ca9367d9962c212870a8e. Odsyłacze do pozostałych rozdziałów są poza składem zakresowym. Bez ponawiania pełnych audytów i bez deklaracji wyniku globalnego CI.
