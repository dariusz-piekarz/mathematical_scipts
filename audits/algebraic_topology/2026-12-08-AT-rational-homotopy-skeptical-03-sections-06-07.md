# AT — wymierna teoria homotopii: sceptyczny odbiór sekcji 6–7

08.12.2026. Blob d3af05b8e25ae7e2b247713717daf9050738f673; sekcje 6–7 identyczne bajtowo z ba3f671d5cf25d4dab31b492f084ffebedbafd6d. Zakres: teoria; przykłady 1+1 osobno.

| Jednostka | Próba zakwestionowania i wynik |
|---|---|
| def:at-rat-dgl | PASS: antysymetria nie narzuca zerowania samonawiasu w stopniu nieparzystym, a w parzystym wymaga odwracalności 2. Dodatnia gradacja i L_0=0 są zgodne z przesunięciem stopni homotopii. |
| lem:at-rat-lie-homology | PASS: nawias dowolnych brzegów z dowolnymi elementami nie musi być brzegiem, ale dowód używa cyklu w drugim argumencie. Obie zmiany reprezentanta można przeprowadzić kolejno, bo d²=0. Znaki poprawne również w stopniu 1. |
| def:at-rat-free-lie | PASS: konstrukcję formalnych słów rozumie się modulo relacje Liego i ich konsekwencje w nawiasach; podstawianie respektuje je. Minimalność jest warunkiem o części liniowej różniczki, nie warunkiem d=0. |
| fact:at-rat-quillen-model | PASS: sprawdzono ponownie FHT §24, przykład 1, stw. 24.1 i wzór 24.2. Definicja modelu przez C*(L)→A_PL ma właściwy kierunek; skończony typ umożliwia użycie funktora CE i modeli. Istnienie oraz jednoznaczność minimalnego wolnego modelu nie oznaczają jednoznaczności wszystkich modeli jako algebr. Izomorfizm H(L) z wymierną homotopią pętli zachowuje nawias przy odpowiedniej konwencji znaków; tekst nie wyprowadza integralnego współczynnika kwadratu Whiteheada. |
| lem:at-rat-one-lie-generator | PASS: próba przeniesienia zwykłej antysymetrii na stopień nieparzysty byłaby błędna. Jacobi daje 3[u,[u,u]]=0, odwracalność 3 jest zapewniona przez Q. Niezerowość [u,u] ma niezależne świadectwo w dwuwymiarowej algebrze testowej, której wszystkie potrójne nawiasy są zerowe. Dodatnie j zapewnia różne stopnie j i 2j. |
| def:at-rat-relative | PASS: rozkładalność w ilorazie nie wyklucza liniowego wyrazu pochodzącego z bazy przed ilorazem. Argument o niższych stopniach wymaga W^{<2}=0 i dotyczy modelu włókna, nie arbitralnej koróżniczki całkowitej. Dobry porządek jest jawny. |
| lem:at-rat-fibre-quotient | PASS: nawet jeśli D(w) zawiera generator bazowy liniowo, D(ab) pozostaje w ideale I dla a dodatniego stopnia w bazie. Augmentacja jest surjektywna, jej jądro jest dokładnie I; D²=0 przechodzi na iloraz. Nie zakłada się, że podalgebra ΛW jest zachowana przez D. |
| fact:at-rat-fibration-model | PASS: ponownie sprawdzono FHT stw. 15.5 i wniosek s.198–199. Jednospójność bazy oraz skończony typ co najmniej jednej z bazy i włókna wystarczają do zastosowania; tekst zakłada mocniejsze warunki. Ścisłe cofnięcia w diagramie wynikają z wyboru względnego modelu złożenia i faktoryzacji przez augmentację; minimalność włókna i jego H¹=0 zapewniają brak generatorów stopnia 1. Nie utożsamia się minimalności względnej z całkowitą. |
| rem:at-rat-limits | PASS: usunięcie torsji nie oznacza odtworzenia całej teorii integralnej, a przypadek niejednospójny wymaga dodatkowych hipotez. Formalność i zanik nawiasu nie są równoważne; S² stanowi poprawny kontrprzykład. |

Ponowna weryfikacja źródłowa: Félix, Halperin, Thomas, Rational Homotopy Theory (2001), https://djvu.online/file/de1o1UEQ3Qp4m, §24 (s.322–326, przykład 1, stw.24.1, wzór 24.2) oraz stw.15.5 z wnioskiem (s.198–199). Pozostałe źródłowe odbiory zachowano z wcześniejszych etapów. Konwencja znaku Samelsona–Whiteheada nie jest ustalana, ponieważ wykorzystywana jest niezerowość.

Wynik: 9/9 jednostek teorii, 3/3 dowodów, 2/2 sekcji. Bez zmian TeX. Pierwsza i druga stabilizacja oraz sceptyczny odbiór całej teorii 29/29 jednostek, 13/13 dowodów, 7/7 sekcji. Lokalna korekta lematu o kohomologii przeszła wcześniej pełne 2+1. Zachowano wszystkie 43 unikalne etykiety, 13 dowodów, 7 przykładów, poprawne zagnieżdżenie środowisk. Odbiór przykładów 1+1 pozostaje otwarty (0/7), formalne E3 i DG-01 niezamknięte do końcowego uzgodnienia rejestrów i odbioru przykładów. Nie uruchomiono CI ani PDF, nie integrowano kandydata z aktywnym katalogiem i nie wykonywano globalnego audytu zależności.

Następnie: niezależny pierwszy odbiór rachunkowy przykładów sekcji 5 (cztery przykłady), później sekcji 6–7 (trzy przykłady).
