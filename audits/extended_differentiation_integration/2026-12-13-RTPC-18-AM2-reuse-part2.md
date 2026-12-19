# RTPC-18 — sekcja 1, lokalna kontrola i uzgodnienie (13.12.2026)

Przydział RTPC-18, kontynuacja partii 1. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualne standardy i rejestry odczytane. AM2-17 nadal blob 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0 (M verified, E3, CI/PDF pass). RTPC-18 wejście 9ce650df298b4ae40a70efd7315231af3c24b03f, wyjście 35f97f817d42cdcfc30eedc21e02e247d5dc17de, commit c4286e8ea3b43dda266bffb81da1bac85bbf607a. Sekcje 2–7 identyczne tekstowo z wejściem.

## Lokalny przegląd 6 jednostek teorii i 1 przykładu

- def:multilinear15: zachowana treść AM2-17 z partii 1, norma maksimum i kwantyfikatory symetrii; zgodność z lokalnymi dowodami.
- prop:multi-banach15: pierwszy lokalny odczyt po zmianie; ciągłość w zerze, skalowanie, przypadek argumentu zerowego, rozwinięcie po podzbiorach, minimalna stała, aksjomaty normy. Dla zupełności granica punktowa istnieje tylko przy zupełnym F; oszacowanie wspólne daje ciągłość, przejście p→∞ w nierówności Cauchy'ego daje zbieżność normową. PASS w odczycie.
- rtpc:cor:symmetric-multilinear-banach: jawny ciąg w podprzestrzeni i granica w przestrzeni ambientowej, oszacowanie ewaluacji i przejście do granicy. Poprawa S3; dowód zachowany.
- lem:currying15: jawna liniowość przyporządkowania z liniowości T i wieloliniowość jego wartości (nie z samego oszacowania); izometria przez iterowane supremum, odwrotność przez ewaluację, ograniczoność i surjektywność. Poprawa szczegółowości, dowód zachowany.
- def:ck15: przejęto punktową rekurencję AM2-17 z lokalną etykietą, dodano pełny kontekst E,F,U,f, ciało, C-liniowość w przypadku zespolonym, L^0, C^0, typ D^m, pierwszy argument jako kierunek ostatniego różniczkowania i zapis h^m. Nie zastępuje pochodnej punktowej założeniem C^m.
- ex:multi-poly15: jawne m i kwantyfikatory, iniekcje numerujące kierunki; przy różniczkowaniu w x nowy przyrost jest pierwszym argumentem, a suma po wszystkich iniekcjach jest niezmiennicza przy renumeracji. Reszta O(||u||²) jednostajna dla kierunków jednostkowych przy ustalonym x; teleskopowa kontrola ciągłości; m=1, j=m oraz dalsze pochodne obsłużone. Usunięto powtórzenie zdania. Przykład niesymetryczny zachowany (AM2 dowodzi wersji symetrycznej).
- rtpc:prop:multilinear-polarization: dodano m, wspólne ciało, typ P i wszystkie argumenty. Lokalny wzór znakowy różny od podzbiorowego AM2: suma po znakach znika, jeżeli choć jedno k_j parzyste; suma k_j=m wymusza wszystkie k_j=1 dla niezerowego wkładu, pozostałe m! wyrazów z czynnikiem 2^m. Dotyczy także C, bo wykorzystuje wieloliniowość, nie półtoraliniowość. Dowód zachowany.

Odczyt po zapisie: 28 etykiet zachowanych, 18 proof, jeden chapter, poprawny stos środowisk; sekcje 2–7 bez zmian. Nie wykonano CLI, resolvera ani CI/PDF. Sekcja 1: pierwszy przegląd/naprawy 6/6 teorii i 1/1 przykładu, nie pełne 2+1 ani 1+1. Dla zmienionych jednostek wymagany kolejny czysty odczyt i odpowiedni sceptyczny odbiór; nie powtarzać audytu AM2. Brak formalnego E3/DG-01. Lokalny plan RTPC nadal nieodnaleziony; punkt wznowienia w raporcie.

Następnie sekcja 2: symetria drugiej i wyższych pochodnych, druga pochodna złożenia, przykład Hessianu; porównać AM2-17 i RTPC-17/19, zachować pełne dowody i etykiety, rozliczyć wyłącznie lokalne różnice. Potem sekcja 3.
