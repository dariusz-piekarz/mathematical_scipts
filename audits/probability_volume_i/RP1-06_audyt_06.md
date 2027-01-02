# RP1-06 — lokalny audyt 06: sceptyczne potwierdzenie (04.12.2026)

Zakres: cały lokalny kandydat `RP1-06_uzupelnienia.tex`, 638 wierszy, 5 sekcji, 5 definicji, 12 stwierdzeń z dowodami, 5 przykładów, 3 uwagi i argumenty w tekście ciągłym. SHA-256 `9ded27b99de5d56f694a710370ed76908fd3c61662cbd906af6609b62a7f2c0d`, identyczny z raportami 04 i 05. Nie edytowano źródła.

## Aktualność zależności
Drzewo iteracji 6: `d97124ea754f376c2b6a15e728409b467fa10e51`. Odczyt drzewa potwierdził niezmienność następujących plików względem raportu 05:
- RP1-04: `dad56ff4c5655b18f6298a2d47d1f4590b4ff2df`;
- RP1-05: `a0db83ef85dd20a0efc063a381792d21f26ad00e`;
- RP1-06: `fe3d748473ee0d801f9c148735fa3248b554a740`;
- ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`;
- ME-13: `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4`;
- rp-figures.js: `e54c19ddb8d7cc0edcdbf0b9016e947751954a56`.
Bloby AGENTS.md i sześciu dokumentów standardów/planowania niezmienione względem raportu 05; zachowano zasady DG-01, 2+1 i odrębnego E3. Ponownie odczytano odpowiednie fragmenty twierdzeń o splocie, LOTUS, Tonellego, zamianie zmiennych, definicji wariancji oraz gęstości normalnej i chi-kwadrat.

## Próba podważenia wyników
1. Logarytmiczno-normalny: sprawdzono dowolne rzeczywiste r (również ujemne), dowolne przesunięcie środka symetrii, skrajne x<=0 oraz t=0. Rozkład dodatni prawie na pewno i normalność logarytmu zapewniają właściwe modyfikacje na zbiorach zerowych. Pochodna logarytmu gęstości zmienia znak tylko w e^(mu-sigma^2); mediana e^mu, średnia e^(mu+sigma^2/2). Rozbieżność M_X(t) dla t>0 nie przeczy istnieniu momentów. Przykład zachowuje poprawny kierunek nierówności i interpretację.
2. Fishera–Snedecora: sprawdzono zamianę d1 i d2, jakobian qv, normalizację przez funkcję beta, dziedzinę r oraz obie granice r=-d1/2 i r=d2/2 (wykładnik -1 przy odpowiednim końcu całki). Dla d2=2 średnia nie jest skończona, dla d2=4 średnia istnieje, drugi moment nie. W RP1-05 wariancję definiuje się przy skończonym drugim momencie, więc odróżnienie jej od rozszerzonego drugiego momentu centralnego jest zasadne. Dolne ograniczenie ogona wyklucza dodatnie t. Odwrotność i kwadrat Studenta potwierdzają kolejność stopni swobody. Przykład F(2,2) sprawdzony przez elementarną całkę i medianę. Uwaga o rozszerzeniu do rzeczywistych stopni swobody pozostaje zgodna z definicją chi-kwadrat dla nu>0.
3. Weibulla: sprawdzono k<1 (osobliwość gęstości w zerze, lecz brak atomu), k=1 (dokładnie wykładniczy z intensywnością 1/b), k>1. Przy r=-k całka rozbieżna; dla t=1/b przy k=1 funkcja podcałkowa jest stałą 1. Dla k<1 i t>0 wykładnik jest ostatecznie nieujemny, a dla k>1 wykładniczy ogon po podstawieniu zapewnia całkowalność. Intensywność uszkodzeń wynika z różniczkowania dystrybuanty, mianownik jest dodatni. Przykład ma dodatnie prawdopodobieństwo zdarzenia warunkującego i wykazuje brak pamięci przez nierówność.
4. Laplace'a: ponownie sprawdzono obie półproste dystrybuanty, wartość 1/2 w środku, warunek u>max(0,w) w splocie, transformację -V oraz przesunięcie. Granice r=-1 i t=±1/b wyłączone dokładnie z właściwych dziedzin. Wzór na wariancję ma skalę 2b^2, nie b^2. Przykład wykorzystuje brak atomów w ±4.
5. Pareta: sprawdzono x=m, r=alpha (rozbieżność logarytmiczna), alpha=1 i alpha=2 oraz t=0. Gęstość można dowolnie zmienić w m bez zmiany rozkładu; ciągłość dystrybuanty daje brak atomu. Dla 1<alpha<=2 drugi moment centralny jest nieskończony, a wariancja w konwencji RP1-05 nie jest zdefiniowana. W przykładzie warunkowanie jest poprawne dla x>=m i c>=1, a ogon c^-alpha zależy od stosunku progów.

## Kontrola dodatkowa
- PASS: zagnieżdżenie środowisk, bilans klamer, parzystość delimiterów matematycznych; pięć sekcji, dwanaście dowodów, pięć przykładów.
- Osiem różnych celów odsyłaczy: ME-12::thm:tonelli-12, ME-13::thm:change-variables-13, ch:expectation, ch:random-variables, eq:chisq, eq:convolution, eq:lotus, eq:normal. Zachowano wszystkie pięć identyfikatorów wykresów.
- PASS: 86 dodatkowych porównań z SciPy: odwrotność F i kwadrat Studenta (50), szczególny przypadek Weibulla i ogon Laplace'a (18), warunkowy ogon Pareta (12), graniczne istnienie średniej i wariancji F (6). Są to pomocnicze kontrole, nie substytut dowodów. Poprzednie 90 porównań numerycznych pozostaje w dokumentacji.
- Nie wykryto koniecznych poprawek matematycznych, redakcyjnych ani notacyjnych. Przegląd dotyczył całego lokalnego fragmentu; nie jest nowym pełnym audytem całego RP1-06 ani niezależnym recenzenckim audytem ludzkim.

## Decyzja
**2+1 zakończone merytorycznie dla lokalnego kandydata**, na niezmienionym źródle. Nie zmieniano repozytorium i centralnych rejestrów. Nie wykonano kompilacji, CI i kontroli wizualnej PDF, więc nie przyznano formalnego E3. Następny etap: integracja na aktualnym blobie RP1-06, zachowanie etykiet i odsyłaczy, usunięcie zbędnego panelu rp1_06_distributions.html po weryfikacji jego wszystkich odwołań, kontrola zmian integracyjnych oraz CI i PDF. Nie przenosić statusu lokalnego fragmentu automatycznie na cały rozdział.
