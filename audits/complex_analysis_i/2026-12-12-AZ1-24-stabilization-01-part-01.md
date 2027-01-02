# AZ1-24 — pierwsza stabilizacja, partia 1: sekcje 1–2

12.12.2026. Aktualne źródło a0473e57cee7ab3d64278ef11914cdaf242cf7de, commit źródła ff9787e9b80556753bc067e488938d04067b06a4. Wiersze 1–995, porównanie bajtowe sekcji 1–2 do 844c84540302ba0b9f2d5d90d3f77d14fb441490: identyczne. Odrębny pełny odczyt po naprawach, bez zmian źródła i bez nadawania formalnego DG-01/E3. Przydział AZ I bez zmian.

| Jednostka | R3 | S3 | Odczyt matematyczny DG-01 |
|---|---|---|---|
| az1:def:logarithmic-energy | PASS | PASS | Dobrze określone jądro na przekątnej; przeliczalna baza daje borelowski produkt; dolna granica −c_K i skończona całka części ujemnej, także K jednopunktowe. |
| az1:thm:energy-logarithmic-potential | PASS | PASS | Przedłużenie miary przez zero jest przeliczalnie addytywne, skończone i regularne; aproksymacja domkniętych przez przecięcie z K; przesunięcie jądra i Tonelli dają poprawny znak oraz równość dla +∞. |
| az1:thm:logarithmic-energy-lsc | PASS | PASS | Ciągłość L_m przy przekątnej, wspólny moduł ciągłości, skończona sieć, zbieżność jednostajna h_j; rozkład różnicy całek produktowych, przejście liminf i MCT po przesunięciu. |
| az1:def:logarithmic-capacity | PASS | PASS | Rodzina zwartych także pusty; V nie jest −∞; cap skończona, równoważność cap>0 i istnienia skończonej energii, brak wyróżnionej miary w przypadku zerowym. |
| az1:thm:equilibrium-measure-existence | PASS | PASS | Skończone infimum, ciąg minimalizujący, podciąg wąsko zbieżny w P(K), półciągłość i dolna granica z infimum. |
| az1:def:mutual-logarithmic-energy | PASS | PASS | Skończona masa produktu i ograniczona część ujemna, symetria z Tonellim po przesunięciu; przypadek miary zerowej. |
| az1:lem:log-kernel-gaussian | PASS | PASS | Całka po [r²,R²] z exp(−ts), zamiana nieujemnych całek i całkowanie 1/s; poprawne przypadki r=R i r=0, singleton miary zero. |
| az1:lem:gaussian-energy-positive | PASS | PASS | Bezwzględna i jednostajna zbieżność szeregu o majorancie exp(4tM²), całkowanie i Fubini, Cauchy–Schwarz; zerowy kwadrat różnic momentów wymusza równość ważonych całek wielomianowych, Stone–Weierstrass i jednoznaczność reprezentacji. |
| az1:thm:mutual-logarithmic-energy-finite | PASS | PASS | Reprezentacja z nieujemnym licznikiem; małe t ograniczone przez R_K²; ogon poprawki całkowalny, energie własne kontrolują ogon Q_t/t; nierówność średniej kontroluje energię wzajemną. |
| az1:def:logarithmic-energy-difference | PASS | PASS | Dwie reprezentacje dają tę samą różnicę całek L_m w obu zmiennych; Fubini i sześć skończonych granic MCT, brak ∞−∞; zgodność z miarą nieujemną przez β=0. |
| az1:thm:logarithmic-energy-positive-zero-mass | PASS | PASS | Równe masy usuwają stałą i poprawkę wykładniczą, nieujemny licznik; ścisła dodatniość dla różnych miar i ciągłość przy t=1 zapewniają dodatnią całkę. |
| az1:thm:equilibrium-measure-uniqueness | PASS | PASS | Średnia dwóch minimizerów probabilistyczna, rozkład produktu sprawdzony na prostokątach; I(τ)=V−I(μ−ν)/4, minimalność i ścisła dodatniość rozstrzygają. |

Tekst ciągły: wprowadzenie K, metryki, miar i χ, Dirac i logarytm rozszerzony, dobrze określoność całek, wąska zbieżność, regularność M_+(K), Q_t i jego ciągłość, całkowalność |L| i przekątna miary zero, miary ze znakiem i niezależność przedstawienia, konwencja μ_K po jednoznaczności. R3/S3 PASS na odczytanym zakresie. Nie znaleziono koniecznej korekty. 8/8 dowodów i 12/12 jednostek numerowanych w partii oraz powyższy tekst ciągły; nie jest to odbiór całego rozdziału.

## Zależności
17/17 wystąpień atlasref do 12 celów zweryfikowano w aktualnych źródłach: AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e, ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c, ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f, ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, AM2-12 c846bf7f73a59bfed77b980705875842e55d5fc4, ME-21 87a497048f3ffde0bffb4898d00dfe6e92eb80be. Sprawdzono rzeczywiste hipotezy stosowanych wyników: skończoność lub sigma-skończoność miar, mierzalność, nieujemność albo bezwzględną całkowalność, zwartość metryczną, podalgebrę rozdzielającą punkty i zawierającą stałe, regularność miar. 12 lokalnych wystąpień ref, cele istnieją w źródle.

Pierwsza stabilizacja: 2/7 sekcji, 8/35 dowodów. Następnie sekcja 3 (6 dowodów, 7 jednostek numerowanych i tekst ciągły), potem 4–7; drugi czysty odczyt i odrębny sceptyczny odbiór nadal otwarte. Brak checkoutu wykonawczego: odczyt API, nie produkcyjny resolver. Bez uruchamiania CI/PDF, aktywacji i zmian ITER6. Pełne archiwa, centralne rejestry i formalne odbiory otwarte.
