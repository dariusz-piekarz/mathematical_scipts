# GMK-EL03 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 87c65ccb3e278cac3be9730f90d90a3150937a4c.
## Zakres
Niezdegenerowany trójkąt jako wierzchołki i wybrane najkrótsze boki; klasyfikacja za pomocą znaku podniesionego obwodu, macierzy Grama i jej wyznacznika. Pełne warunki istnienia obu typów (w tym przypadki boków maksymalnej długości); ściągalność i obszar wypukły dla znaku dodatniego, brak kontrakcji i dysku dla ujemnego. Wzory kątowe, cechy BBB/BKB/KBK/KKK ze znakiem i warunkami jego zbędności; przykład identycznych długości i różnych kątów, trójkąty równoramienne i odwrócenie porządku boków i kątów dla obwodu antypodalnego. Dwie ilustracje, w tym rzeczywisty model dyskowy z obwodem przecinającym szew oraz podniesienia na sferę.
## Audyty
Dwa niezależne pełne odczyty (matematyka oraz hipotezy/semantyka i ilustracje). PASS po doprecyzowaniu cyklicznej zmiany i odwrócenia podniesionego obwodu, prostoty pętli, alternatywy topologicznej i oznaczeń. Lokalny odbiór dodanego twierdzenia porównania boków i kątów oraz rysunku podniesień. Zweryfikowano hipotezy wcześniejszych twierdzeń sferycznych i podnoszenie homotopii z AT-04.
- 6000 prób: 2000 kryteria Grama i istnienia, 2000 trójki i kąty, 2000 przypadki maksymalnych boków — PASS.
- Reader: 50 dokumentów, 2443 obiekty, 872 etykiety, 780/780 odsyłaczy, zero duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## Układ
EL03 bezpośrednio po EL02, przed hiperboliczną. Następnie EL04: konstrukcje eliptyczne, środki i symetralne, dwusieczne, prostopadłe, odbicia i warunki jednoznaczności.
## SHA256 źródeł
732cecf3a0cc5d57bcfba79133428d8755179b3da57428ec78f1c9a826399392  EL03-trojkaty-eliptyczne-i-przystawanie.tex
67ca3c2f0f4136a7b5e084752163a21b45803bc885cc18eded6f02982414fecf  podglad-01-46-INV01-EL03.tex
## PDF
498 stron, EL03 (rozdział 23) od s. 220 do 227. 1165 linków, zero błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony nowego rozdziału i dwa rysunki sprawdzono (przykłady na s. 226).
