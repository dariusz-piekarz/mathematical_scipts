# GMK-37 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 1910250598c5cab42074a26d0a1f77f771fb9705.
## Zakres
Twierdzenie Desargues'a z dowodem przestrzennym, podniesieniem konfiguracji płaskiej i niezależnym dowodem jednorodnym, odwrotność w płaszczyźnie przez dualność oraz w RP^n dla różnych płaszczyzn. Twierdzenie Pappusa z dowodem geometryczno-afinicznym (przeniesienie XY do nieskończoności) i niezależnym rachunkiem współrzędnych jednorodnych; wersja dualna, warunki degeneracji i przypadki idealne. Cztery rysunki.
## Audyty
Dwa niezależne odczyty (matematyka oraz hipotezy/semantyka i geometria ilustracji) PASS; doprecyzowano centrum w podniesieniu, parametry i typy wektorów, wyjątkowe pokrywanie boków, warunki odwrotności, różność par w dualnym Pappusie, realizację przestrzennego rysunku. Dodatkowy odbiór odwrotności przestrzennej PASS. Zmieniono kąt pomiędzy odpowiadającymi sobie bokami na pierwszym rysunku i niezależnie zweryfikowano współliniowość przecięć w rachunku dokładnym. Rozsunięto etykiety, naprawiono surowe qquad.
- 12 000 prób dokładnych w dwóch rodzinach (4654 dopuszczalne konfiguracje Desargues'a i 6000 Pappusa), PASS; zdegenerowane dane pominięto.
- Reader: 37 dokumentów, 1882 obiekty, 643 etykiety, 596/596 odsyłaczy; zero duplikatów, błędów i ostrzeżeń.
Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
- Dodatkowa korekta wyłącznie składu: brakujący backslash w komendzie qquad w GMK-33 (równanie macierzy H). Treść matematyczna bez zmiany.
## SHA256 źródeł
48282e986158d168f67cf48edbb4c20335bf1c95561d259ea0d3d24dda6cf913  33-wyznacznik-pola-i-stozkowe.tex
d384d042ef82804b8c59373fd3408a22ad4066c66edebf4728be1b64968cda6b  37-twierdzenia-desarguesa-i-pappusa.tex
45348dfb9320caa8ed9cc07a89a4d8b52d590dc0eee3a8ec428e4f3757c15bf8  podglad-01-37.tex
cb555f64ad8adf343ec206b61e69750233d6e383083d44f71ab6fd873fe82232  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
375 stron, GMK-37 od s. 369; 868 wewnętrznych linków, 0 błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 369–375 obejrzano, powiększono cztery ilustracje, sprawdzono również poprawioną s. 321. Brak widocznych komend TeX (w tym qquad) i dawnej terminologii.

Plan GMK-44–46 poszerzony na życzenie o składanie, rozkłady na odbicia i parzystość izometrii.
