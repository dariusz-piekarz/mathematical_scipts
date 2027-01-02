# ALG-19 — audyt sceptyczny

Data: 2026-12-05. Źródło: `drafts/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex`. Blob `982b5d0611103309ef1ae6e5f7df10857cb69952`, identyczny z wersją przyjętą w stabilizacjach 1 i 2 (commity 500ac2c oraz 20d783f).

## Próby podważenia

- Charakterystyka dodatnia: rozróżnienie długości jądra i liczby punktów, faktoryzacja przez Frobeniusa przy zerowej różniczce, wniosek o p-randze i bijekcja na punktach. Warunek doskonałości k w lemacie o różniczkach jest spełniony; por. Stacks 031W.
- Polaryzacje: argument wyznacznikowy wymusza torsyjność bardzo obfitej wiązki na dodatnio wymiarowej pododmianie właściwej, co daje sprzeczność. Główność jest równoważna stopniowi jeden, nie tylko trywialnemu jądru na punktach.
- Dualność: twierdzenie Milne'a AVs 11.1 obejmuje schemat jądra. Alternowanie e_n^lambda na T-punktach także dla n podzielnego przez char(k) potwierdza wprost Edixhoven–van der Geer–Moonen, Abelian Varieties, Corollary 11.22, s. 168 (https://gerard.vdgeer.net/AV.pdf#page=172). To dodatkowe, bezpośrednie źródło dla odbioru DG-01; nie zmieniano tekstu TeX.
- Jakobiany: lokalne równanie grafu z-a epsilon jest regularne, różniczka jest injektywna dzięki brakowi funkcji o pojedynczym biegunie prostym, a nierozgałęzienie i uniwersalna injektywność prowadzą do właściwego monomorfizmu. Wymiar theta uzasadnia włókno wymiaru zero; główność pozostaje odrębnym twierdzeniem. Milne JVs §6 i §12 potwierdzają własność uniwersalną i Torellego. Stacks 0B9R i 0BA0 potwierdzają reprezentowalność i strukturę składowych.
- Analiza zespolona: konwencja antyliniowości w pierwszej zmiennej jest zgodna z H(u,v)=E(u,iv)+iE(u,v); znak dodatniości okresów i całkowitej bazy symplektycznej zgodny z orientacją. Kryterium rzutowości: Milne CM, Proposition 6.1.
- Twierdzenie o sześcianie: Stacks 0BF4 ma wszystkie wymagane założenia, nie wymaga wcześniejszej reprezentowalności Picarda.

## Wynik

W kontrolowanym zakresie nie wykryto błędu wymagającego zmiany źródła. Procedura 2+1 zakończona merytorycznie. Kontrola statyczna: 111 unikalnych etykiet, 45 lokalnych odsyłaczy rozwiązywalnych bez odwołań wprzód, środowiska LaTeX zagnieżdżone poprawnie. 13 celów kwalifikowanych sprawdzono w pierwszej stabilizacji. Rozdział zawiera 17 sekcji, 53 środowiska dowodów i 17 przykładów.

## Granice

Audyt jest sceptycznym odczytem wskazanych argumentów na tle wcześniej przeprowadzonego audytu naprawczego, nie niezależną formalizacją całego rozdziału ani ponownym dowodem wyników zewnętrznych. E3 i DG-01 wymagają odrębnego odbioru; nie wykonywano kompilacji, CI, kontroli PDF, integracji do tomu II ani globalnego audytu zależności. Następnie audyty E3 i DG-01 na tej wersji, z uwzględnieniem udokumentowanego źródła alternowania.
