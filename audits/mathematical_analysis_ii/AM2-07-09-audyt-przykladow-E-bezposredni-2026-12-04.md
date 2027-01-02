# AM2-07–09 — bezpośredni pełny odbiór przykładów (04.12.2026)

Zakres: 15 formalnych przykładów, nieoznaczone konstrukcje przykładowe, uwagi i rysunki źródłowe. Zgodnie z aktualną procedurą nie powtarzamy stabilizacji przykładów już spełniających E3. Odbiór techniczny i ogólny audyt dowodów są odrębne.

## AM2-07 — 9cf7174cf3f46f2805009b10b2ceb0d3d450fea9

Pięć przykładów formalnych:
- Algebry Banacha operatorów, funkcji ciągłych i splotu w l¹: kompletność z AM2-01, oszacowania podmultiplikatywności, łączność skończonych sum i jednostki o normie 1; wykluczono E=0 i pusty K, kiedy norma jednostki nie byłaby równa 1.
- Przesunięcia R,L w l²: obie mapy ograniczone, LR=I, RL(e1)=0. Jednostronna odwrotność nie daje obustronnej.
- Macierz nilpotentna: U²=0, norma dokładnie 2 na (0,1), odwrotność I+U; dla u=2 odwracalność 1-u nie daje zbieżności Neumanna.
- Eksponenta macierzowa: a²=a, b²=0, ab=b, ba=0; a+b idempotentne. Różnica exp(a)exp(b)−exp(a+b)=b.
- Równanie operatorowe: istnienie i jednoznaczność z odwrotności, ewaluacja ciągła, poprawne oszacowania ogona i reszty, w tym q=0, q=1/2 i N=9, przestrzeń zerowa. Wartość q=1/2 daje 2^(-9)||b||.
Uwaga o zbieżności jednostajnej Neumanna: na ||u||≤r<1 oszacowanie ogona, na otwartej kuli u=t1_A daje nieograniczoną resztę t^(N+1)/(1−t). Pozostałe obliczenia są ogólnymi tożsamościami.
Poprawka poza przykładami: nieaktualne odwołania do AF-31 i AF-15 zastąpiono lokalnym wprowadzeniem do pochodnej Frécheta oraz wskazaniem RTPC-18, etykieta thm:inverse-derivatives15. Commit 173d8605d5b8ac34420929a378fba20b7d052989. Wszystkie środowiska przykładów są identyczne przed i po poprawce. Nie jest to zmiana merytoryczna przykładów.

## AM2-08 — 10d7344d55ab6de4117a21af7d79472ac834a379

Trzy przykłady formalne:
- Potęgi x^n: granica 0 na [0,1), 1 w 1, supremum błędu 1 nieosiągane, na [0,r] dokładnie r^n, również r=0 dla n≥1. Rysunek zaznacza otwarty punkt (1,0) i pełny (1,1).
- Wędrujące maksima: g_n(0)=0, nośnik w [0,2/n] ograniczony do dziedziny, dla x>0 ostatecznie 0, maksimum 1 w 1/n. W szczególności n=1 wykres rośnie liniowo do maksimum na brzegu, n=2 prawy koniec nośnika to 1. Statyczne krzywe i listing stosują właściwe wierzchołki i dyskretne indeksy.
- Górki uciekające: dla zwartego K zawartego w [-M,M] wszystkie górki od n>M+1 znikają na K, globalne supremum 1. Etykieta przykładu w GT-18 zweryfikowana.
Nieoznaczone konstrukcje: funkcje stałe o wartościach w niezupełnej przestrzeni pokazują konieczność zupełności; skończona dziedzina pozwala wziąć maksimum progów; pusta dziedzina nie sprawia problemu. Trzy hipotezy Diniego mają istniejące kontrprzykłady (niezwartość, nieciągła granica, brak monotoniczności).

## AM2-09 — d785519952e7f0f9bfd6059938714aa92bfb5772

Siedem przykładów formalnych:
- Szereg geometryczny: normalna zbieżność na |z|≤r<1, r=0 z konwencją r^0=1, reszta r^(N+1)/(1−r), na całym otwartym kole supremum wyrazów nie zanika.
- Stały naprzemienny szereg: jednostajna zbieżność z Leibniza, harmoniczny szereg modułów rozbieżny.
- Rozłączne trójkąty: c_n jest środkiem I_n, h_n połową długości; na wspólnych końcach wartości 0. Supremum ogona dokładnie 1/(N+1), suma supremów harmoniczna. Współrzędne pięciu trójkątów na obu panelach odpowiadają definicji.
- (1−x)x^n: teleskopowanie S_N=x−x^(N+1); dla x=1 wszystkie wyrazy 0, na [0,1) suma x. Punktowa zbieżność bezwzględna nie daje jednostajnej; supremum reszty 1. Rysunek statyczny i listing mają poprawne wykładniki, wartości brzegowe i dyskretną oś indeksu w skali logarytmicznej.
- Bloki 2k naprzemiennych funkcji v_k/k: indeksy od k(k−1)+1 do k(k+1), suma pełnych bloków 0, norma sumy częściowej ≤1/k. Punktowo co najwyżej jeden blok, lecz suma norm w pełnym bloku w punkcie c_k równa 2, łamie jednostajny warunek Cauchy'ego.
- Dirichlet: 0<δ<π, mianownik 2|sin(x/2)| niezerowy, oszacowanie sum częściowych 1/sin(δ/2), ogona 2/((N+1)sin(δ/2)). W x_p=1/p i p≤n≤2p wszystkie argumenty w [1,2], dodatnie minimum sinusa, suma bloku ≥c/2; końce 0 i 2π dają zero.
- Abel: x^n nierosnący w n dla x∈[0,1], ograniczenie 1, jednostajny szereg stałych z Leibniza; brak zbieżności normalnej, jednostajna reszta ≤1/(N+1).
Nieoznaczone przykłady: funkcje 1/n, u_1(x)=x i pozostałe u_n=0 na R oraz funkcje stałe o wartościach szeregu w c00 poprawnie pokazują ograniczenia kryteriów.

## Wynik

15/15 przykładów spełnia standard E3 merytorycznie. Nie dodano ani nie rozbudowano przykładów. Rysunki sprawdzono w źródłach, nie w finalnym PDF. Bezpośredni odbiór merytoryczny; CI i PDF nadal wymagane. Zależności i ich bloby zapisuje rejestr E.
