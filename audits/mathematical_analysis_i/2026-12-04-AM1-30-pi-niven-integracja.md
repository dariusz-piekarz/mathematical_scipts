# AM1-30 — niewymierność pi metodą Nivena (04.12.2026)

Projekt v3: SHA-256 df2e77410eaa63846f16dc4c45cc051b290f861c49e93ba845f75d20db6c6a38; Git blob 6c776101681a5744ad52b51ddeb0be2ea81a24b2. Przeniesiono identyczny blok jako końcową sekcję po dotychczasowych metodach całkowania. Zachowano wszystkie 16 etykiet, dodano ma1:thm:pi-irrational. AM1-30: 2e9702ef84386b7a667f7bb7ba8e69327872aaa3 → 9d928a03a44d7771aef8f074f22ba3b216808c1d.

## Korekty przed stabilizacją
W v2 dodano odsyłacz do własności Archimedesa. W v3 ograniczono stwierdzenie o gładkości na R do sinusa i cosinusa, zamiast nieprecyzyjnego sformułowania o wszystkich funkcjach trygonometrycznych; jawnie rozdzielono uzasadnienie nieujemności sinusa i ograniczenia z góry przez 1. Po korekcie ponowiono trzy odczyty v3.

## Odczyt pierwszy
Hipoteza pi=a/b z dodatnimi całkowitymi a,b; względna pierwszość niepotrzebna. Rozwinięcie wielomianu przez wybór czynników daje całkowite c_k. Pochodne w 0: poza n..2n zerowe, w odpowiednim rzędzie współczynnik mnoży się przez (n+k)!/n!, iloczyn liczb całkowitych. Symetria f(pi-t)=f(t) z b*pi=a; reguła łańcuchowa daje znak (-1)^j na końcu. Dwukrotne całkowanie przez części dotyczy gładkich funkcji na przedziale zwartym, znaki wyrazów brzegowych sprawdzone. Rekurencja kończy się przy zerowej pochodnej rzędu 2n+2. Dodatniość całki wynika z dolnego progu na podprzedziale, a oszacowanie przez pi*(a*pi)^n/n! dąży do zera. Bez koniecznych poprawek.

## Odczyt drugi
Kontrola niezależnym rachunkiem: dla F=sum_{j=0}^n (-1)^j f^(2j) zachodzi F+F''=f. Pochodna F' sin - F cos jest równa f sin, a wartości na końcach dają F(pi)+F(0), zgodnie z rekurencją całkową. Zweryfikowano rzędy pochodnych, końcowy znak, hipotezy całkowalności, stałą K=a*pi niezależną od n i wybór M>2K; dla n=M iloczyn pusty. Sprzeczność 0<I_n<1 i I_n całkowita. Bez koniecznych poprawek.

## Kontrola (+1)
Przypadki n=1, j=0, j=n, j=2n, j>2n; symetria na całej R i brak potrzeby nieskracalności a/b. Całka Riemanna na [0,pi], nie niewłaściwa. Dodatniość integrandu w punkcie wraz z ciągłością daje ścisłe oszacowanie całki, nie tylko nieujemność. Nie użyto niewymierności pi przed dowodem. 14 różnych odsyłaczy i brak kolizji nowej etykiety w siedmiu sprawdzonych źródłach. Nawiasy i środowiska sprawdzone statycznie. 384 rodziny wielomianów (a=1..8, b=1..6, n=1..8): 4608 dokładnych kontroli całkowitości i symetrii wartości pochodnych w 0 i a/b oraz 384 kontrole F+F''=f w arytmetyce Fraction. Testy dotyczą hipotetycznej wymiernej wartości końca, nie przypisują pi wartości wymiernej. Nie zastępują dowodu. Bez koniecznych poprawek. Odczyty wykonane przez asystenta, nie stanowią niezależnej recenzji ludzkiej.

## Zależności i status
- 03-ciala-uporzadkowane-i-zupelnosc.tex: 605063206c9afbd7f28583d7be827f38d2f81607
- 06-ciagi-w-przestrzeniach-metrycznych.tex: f4719cef06416ff93dc5240b54610ffa682e562d
- 18-funkcje-elementarne.tex: a3e954389975eaf19262ffc8edfb0dd940e2fc55
- 20-pochodna.tex: 2390cd4ae30bb3a6fc18a35ab60379330c4c03e0
- 22-pochodne-wyzsze.tex: 3860a39c65ec7455f8224889f80dc16692b51035
- 29-calka-riemanna.tex: 9fe15097f06161228d2cc617658b7dd28885ba5e
- 30-metody-calkowania.tex: 2e9702ef84386b7a667f7bb7ba8e69327872aaa3
Wersja v3 zgodna bajtowo z przeniesionym blokiem, bez zmian pozostałej treści. E0 bez zmian, nie dodano odrębnych przykładów. Pełny odbiór DG-01 i E3, globalna kontrola etykiet, CI i PDF nadal otwarte. Następnie uzgodnienie istniejących wyników o długości okręgu i wzorze Wallisa oraz krótkie wskazanie zewnętrznego wyniku o przestępności e i pi z wiarygodnym źródłem.
