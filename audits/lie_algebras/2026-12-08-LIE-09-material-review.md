# LIE-09 — przegląd materiałowy i uzgodnienie dowodów historycznych (08.12.2026)

Odczyt 85db4bfb447252e1b5f55f431cf0dc84297560a4. Źródło chapters/pl/lie_algebras/09-podalgebry-cartana-i-rozklad-fittinga.tex, blob fe879b6eb9566dd507d7417b6c2efdc505bfc47c. Odczytano wszystkie cztery raporty AA-64 (ch64_iteration_01–04). Bezpośrednie porównanie źródła z blobem historycznie odebranym 2f1f871510b451467ab3df21a465e4c4a05995e4 potwierdziło identyczność poza pierwszym komentarzem numeracyjnym. 5 dowodów, 2 przykłady, 9 etykiet. Zachowano historyczne wyniki: CI 45412771873 139/139, PDF 410 stron (407–410 fizyczne); 162 modele i 990 kontroli potęg, 108 różnic jądro/Fitting; 14 modeli sl_n; 125 tożsamości Jacobiego, 100 przypadków generycznych, 25 szczególnych, 125 stabilizacji w modelu pięciowymiarowym; 1244/1244 macierzy w niezależnej kontroli Python. Są to dowody historyczne, nie nowo wykonane testy.

## Inwentaryzacja i cele audytu naprawczego

1. aa:lem:lie-fitting — doprecyzować indeks początkowy k=0 oraz przypadek dim V=0; jawnie wskazać stabilizację obrazów i niezależność wyboru m.
2. aa:lem:lie-fitting-subalgebra — wskazać iterowany wzór Leibniza (obowiązuje także w dodatniej charakterystyce); doprecyzować liniowość, relację z dolnym szeregiem centralnym i założenie o zawieraniu x.
3. aa:tw:cartan-generic-fitting — uzasadnić rozwiązalność podalgebry nilpotentnej, niepustość otwartego zbioru generycznego także przy c=0, przejście od przeciętej flagi do nilpotentności i wyraźnie zaznaczyć, że U/c jest ilorazem przestrzeni wektorowych, nie musi być ilorazem algebr Liego. Wymaga sprawdzenia hipotez Engela dla całego obrazu reprezentacji.
4. aa:tw:cartan-toral-equivalence — doprecyzować komutowanie operatorów S,N przez relację [s,n]=0; odwracalność na niezerowych przestrzeniach własnych; maksymalność toralna przez maksymalizację wymiaru przy warunku zawierania Ks. Wyraźnie oddzielić przypadek g=0 lub potwierdzić, że wszystkie użyte twierdzenia go obejmują.
5. aa:cor:cartan-conjugacy-full — sprawdzić, że zależy od LIE-08 dopiero po równoważności definicji, oraz przypadek zerowy.
6. Przykłady sl2, Heisenberga — sprawdzić jądra, normalizatory, półprostotę sl2 i zakres tezy; zachować niezmienione rachunki i historyczne regresje.
7. Wprowadzenie i końcowa uwaga nadal zawierają tekstowe oznaczenia AA-59 i AA-63. Zastąpić aktualnymi odsyłaczami do twierdzeń/rozdziałów, bez zmian etykiet.

13 różnych celów ref: pięć lokalnych (aa:lem:lie-fitting, aa:lem:lie-fitting-subalgebra, aa:tw:cartan-generic-fitting, aa:tw:cartan-toral-equivalence, aa:prz:lie-fitting-sl2), osiem zewnętrznych. Odczytano deklaracje wszystkich ośmiu z LIE-02 (2), LIE-04 (3), LIE-08 (3); zgodne hipotezy i kierunki zależności. Bezpośrednie bloby: fcf00aa41c4eb011088e651b45d6ccfa54215125, 3e2a5f60f2b4a3abffeff8e221013125df8563a9, c99722dfcdc570c0ab5cd510a81f5022ef14cf40. Nie stwierdzono potrzeby nowego rozdziału ani rozszerzenia do ogólnej sprzężoności Cartana w niepółprostych algebrach. Nie nadano jeszcze statusu naprawy, stabilizacji ani formalnego E3/DG-01; TeX niezmieniony. Następnie audyt naprawczy, celowany w opisane miejsca.

