# GMK-38 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: cdce804407d9f3c62a65e8d5730dff5f3b68c3b6.
## Zakres
Dwustosunek czterech parami różnych punktów, definicja wyznacznikowa w prostej dowolnej przestrzeni rzutowej i cztery przypadki punktu idealnego. Niezmienniczość perspektywy, normalizacja trzech punktów, zupełność, sześć wartości przy permutacjach, separacja, dwustosunek pęku i wzór sinusowy. Czwórka harmoniczna, jedyność, inwolucja, wzór afiniczny i konstrukcja incydencyjna z czworokąta zupełnego z dowodem. Pięć ilustracji.
Uzupełnienie GMK-31: bezpośredni odsyłacz od twierdzenia 31.22 do uogólnienia 34.13 w wymiarze n>=2 i kontrprzykład dla n=1 (x^3).
## Audyty
Dwa niezależne odczyty (matematyka oraz hipotezy/semantyka i rysunki) PASS. Doprecyzowano klasy permutacji i regularne działanie podgrupy czteroelementowej, warunki bijektywnego rzutowania, definicję czworokąta zupełnego, jednoznaczność przecięć i typy reprezentantów. Rozsunięto etykiety, przeniesiono ilustrację konstrukcji w sąsiedztwo twierdzenia, aby uniknąć strony wyłącznie z rysunkiem.
- 12 000 prób dokładnych w trzech rodzinach (3773 dopuszczalne przekształcenia liniowe, 4000 permutacji czwórek, 4000 sprzężeń harmonicznych): PASS.
- Reader: 38 dokumentów, 1928 obiektów, 661 etykiet, 611/611 odsyłaczy; zero duplikatów, błędów i ostrzeżeń.
Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
Ujednolicono notację miary Lebesgue'a w GMK-33 i GMK-34 według GMK-07: `\lambda_1,\lambda_2,\lambda_n`; pole P(E)=lambda_2(c(E)) i objętość V_n(E)=lambda_n(c(E)) w ustalonej ramie. Dodatkowo jawna identyfikacja współrzędnościowa w dowodzie 33.2. Tylko notacja, nie zmiana treści matematycznej.
## SHA256 źródeł
ccac0fe8555b47b9e1f1afe5bddfd64ce267488dcf3a2efe5844982fca4029e8  31-przestrzen-afiniczna-i-przeksztalcenia.tex
143ce309e312489e76c16b7d44c4b45a5fa42106ca256d3cdcb63e863002d0db  33-wyznacznik-pola-i-stozkowe.tex
f6dc6b1877de713e84a4ab86e99f76a0b5bcd00a98fb46faadce5d357ed8a831  34-figury-i-przeksztalcenia-afiniczne.tex
28496e3b2ce63b20aa891b793aee80cbfcda85e422faad0e0f26bb45d9f1932a  38-dwustosunek-i-czworka-harmoniczna.tex
538ae3f0d015ea14fd6a468fe5f8ee84a1dcd03ee882e072cd6c4d7efddb428a  podglad-01-38.tex
167ee0ca022127659f70c30592dcc426b140d94f2ebde1a5e52880c08c9bcf64  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
383 strony, GMK-38 od s. 376, 889 wewnętrznych linków, 0 błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 376–383 obejrzano, powiększono rysunki, skontrolowano także s. 306, 318–319, 343. Brak widocznych komend TeX i dawnej terminologii.
