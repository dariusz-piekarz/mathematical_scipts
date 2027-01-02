# GMK-48 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: a057da05d93a26fe1fab965be6160d3c1bea0832.

## Zakres
Klasyfikacja sprzężenia PGL w dowolnym wymiarze przez rzeczywiste bloki Jordana z dokładnością do wspólnego niezerowego czynnika; siedem typów w RP² i tabela punktów stałych, prostych niezmienniczych i ustalanych punktowo. Stabilizatory zbiorowe/punktowe, działanie na skończonym zbiorze, symetrie ramy. Wspólny punkt stały skończonej grupy euklidesowej i skończone grupy płaskie; sprzęganie skończonej podgrupy PGL do PO przez znormalizowane podniesienia i średni iloczyn skalarny. D_m w geometrii euklidesowej/afinicznej, sferycznej/hiperbolicznej i małych układach eliptycznych; stabilizatory flag, parametryzacja i jednoznaczność stożkowej przez pięć punktów, pełny stabilizator PGL2 przez kwadrat symetryczny, związki z Kleinem; rzutowe stabilizatory trzech, czterech i co najmniej pięciu regularnych wierzchołków, ilorazy antypodalne symetrii podziałów sfery. Cztery ilustracje, tabela porównawcza. Bez klasyfikowania wszystkich grup dyskretnych i bez rozwijania geometrii orbifoldowej.

## Odbiór
- Dwa niezależne pełne audyty: matematyka; hipotezy, precyzja, semantyka, odsyłacze, zakres i ilustracje. PASS po doprecyzowaniu rodzaju przekształcenia w klasyfikacji, warunków małego okręgu, niezdegenerowaności trójki wierzchołków, działania przez różniczkę, flag i składowej dyskowej dopełnienia stożkowej.
- 6000 dodatkowych konfiguracji numerycznych: siedem typów (wymiary jąder dla macierzy i dualnej), pięć punktów stożkowej, Sym², uśrednianie grup, kowariancja wielokątów, flagi — PASS.
- Ponowne wykorzystanie materiału AL-20 (dokładne etykiety źródłowe thm:lin17-jordan, thm:lin17-jordan-uniqueness, chapters/pl/linear_algebra/20-postac-jordana.tex) i wcześniej udowodnionych twierdzeń GMK.
- Reader: 59 dokumentów, 2753 obiekty, 992 etykiety, 955/955 odsyłaczy, 0 duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.

## SHA256 źródeł
688fd5ab1665efe5f262241778b56674a16103f55e128693a38d0f30ce96baec  48-grupy-symetrii-figur-i-przeksztalcenia-rzutowe.tex
78df3ab9dca4c5958249a4e81c8dc881a4d8dd82bf9910e6ebb55428cf28230b  podglad-01-48-INV01-EL10.tex
16ed23b02e23062b9b73f04d9eb21bc0b7937ea195a6f7ed8a10509a7668cdc5  plan_geometrii_plaszczyzn_i_kleina.md

## PDF
565 stron; GMK-48 (drukowany rozdział 59) s. 555–565, ilustracje s. 557, 560, 561 i 563. 1402 linki, 0 błędnych; brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, niezdefiniowanych odsyłaczy i żądań ponownego składu. Wszystkie nowe strony i cztery ilustracje po korekcie etykiet zweryfikowane.
Następnie: GMK-49 — działania i metryki ilorazowe.
