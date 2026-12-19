# DA-12 — druga stabilizacja teorii i sceptyczny odbiór przykładów

2026-12-08. Szkic e406b578c81391f2b2bf1f3bd7f7bb39e654c82f. DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6; DA-11 600e0f718351243dc29565b7248215cd5553e8e4. Bloby zgodne z pierwszą stabilizacją. TeX niezmieniony; szkic poza aktywnym skryptem.

## Druga stabilizacja teorii (8/8)
1. Odpowiedniość V/I: ewaluacja do L zachowuje jedynkę, więc jądro jest właściwe, a pierwszość nie wymaga surjektywności. Przecięcie jąder może być całym R (X pusty), co jest dozwolone dla radykalnego ideału różniczkowego. Włączenie {S} w jądro wynika z minimalności, nie z odpowiedniości z ideałami w ustalonym L. PASS.
2. Topologia: iloczyn zbiorów generatorów wystarcza do sumy dwóch zbiorów zer bez generowania ideału iloczynowego. Puste S,T i puste przecięcie nie psują aksjomatów. RR stosuje się do {S}, nawet gdy S nie jest ideałem; skończona baza F może być podzbiorem {S}, nie musi być podzbiorem S. DCC dotyczy domkniętych zbiorów, z ACC dla I(X), bez założenia zwykłej noetherowskości R. PASS.
3. Domknięcie: V i I odwracają inkluzje; prawa strona jest domknięta i minimalna także przy X pustym i X=L^m. Nie użyto odwrotnej równości I(V(S))={S}. PASS.
4. Pierwszość: z iloczynu fg znikającego na X otrzymuje się dwa względnie domknięte zbiory pokrywające X. W drugą stronę różne domknięte X_i nie mogą mieć tego samego ideału co X, bo są odzyskiwane przez V(I). Właściwość I(X) wymaga i korzysta z niepustości. PASS.
5. Składowe: minimalny kontrprzykład istnieje z DCC. Jego rozszczepienie na właściwe domknięte części daje sprzeczność, a pusta część ma pusty rozkład. Indukcja dla pokrycia Z skończoną sumą daje zawieranie Z w jednym składniku; po odrzuceniu porównywalnych elementów maksymalność i jednoznaczność są wymuszone. I(X) jest przecięciem nieporównywalnych właściwych pierwszych ideałów różniczkowych; przesłanki twierdzenia o minimalnych pierwszych z DA-11 spełnione. Nie utożsamia się składowych V(S) z minimalnymi pierwszymi nad {S} bez dodatkowej hipotezy o punktach. PASS.
6. Realizacja: p może być zerowy, ale musi być właściwy i różniczkowy; iloraz jest dziedziną z derywacją, a K nie traci żadnego niezerowego elementu. Lokalizacja po wszystkich niezerowych elementach i uniwersalność DA-02 dowodzą dokładnej równości jądra. Brak wymogu realizacji w L. PASS.
7. Zera uniwersalne: dla f poza {S} rozkład jest skończony i niepusty; wybór składnika niewchłaniającego f nie zależy od wspólnego ciała realizacji. Gdy {S}=R, nie ma punktów zerowych w żadnym rozszerzeniu. Gdy S=∅, niezerowe f można wykryć przez realizację ideału zerowego. PASS.
8. Morfizmy: P_i mogą zależeć od pochodnych dowolnego skończonego rzędu i od niekonstantnych współczynników; własność uniwersalna uwzględnia obie sytuacje. Równość ewaluacji na generatorach pociąga równość na wszystkich pochodnych. Przejście na ilorazy wymaga I(Y) w przeciwobrazie I(X), co wynika z obrazu X w Y. Różnice reprezentantów w I(X) pozostają w nim po derywacji. Puste X dopuszczalne dla ciągłości, wyłączone w części o algebrach K. PASS.

## Sceptyczny odbiór przykładów (5/5)
1. Stałe Q(t): przypadki p=0, q stały, p stały i q niestały nie prowadzą do wyjątku. W char. 0 pochodna niezerowego wielomianu dodatniego stopnia ma stopień niższy; gdy q|q' i p|p', obie pochodne muszą być zerowe. Nie ma rozwiązania Da=1 w Q; wszystkie rozwiązania w Q(t) są dokładnie t+c, c∈Q. PASS.
2. Domknięcie {t}: iloraz po y1−1,y2,... nie narzuca żadnej relacji na y0; przestępność t jest niezbędna i zachodzi. t+1 jest innym punktem domknięcia, więc singleton nie jest domknięty. Przy zmianie bazy na L wynik może się zmienić, lecz tekst zachowuje K=Q. PASS.
3. Składowe stałe: w dowolnym rozszerzeniu K oba punkty 0,1 są różne, gdyż char. 0; oba należą do K i są stałe. Jądra ewaluacji są pierwsze, a przecięcie rzeczywiście radykalne; równość z radykalnym ideałem generowanym przez y(y−1) pochodzi z DA-11. PASS.
4. Brak zer w bazie: właściwość [y'−1] potwierdza niezerowy iloraz Q[y0], a nie samo istnienie generatora niejednostkowego. Brak zer w Q nie implikuje ideału jednostkowego generowanego różniczkowo; I_Q(∅)=R, realizacja w Q(t) ma dokładnie wymagane jądro. PASS.
5. Translacja: Db=1 i b∈K są kluczowe, oba warunki podano. b∈X, 0∈Y; odwrotności są różniczkowo-wielomianowe nad K, nie tylko nad L. Podstawienia z↦y−b, y↦z+b zachowują derywację i wszystkie współczynniki, a złożenia są identycznościami na generatorach i całych algebrach. PASS.

## Wykonane niezależne testy symboliczne (Python/SymPy)
- Sześć funkcji wymiernych: 0, 3/7, t, 1/t, (t²+1)/(t−1), t+2/3. Obliczone pochodne klasyfikują dwie stałe, dwa rozwiązania Da=1 i dwa przypadki poza obiema klasami.
- Model jetów rzędu 4: reszta y0³+y0*y1+y2²−y4+2 modulo (y1−1,y2,y3,y4) wynosi y0³+y0+2.
- Eliminacja zmiennej u z ideału u*(y0,...,y4)+(1−u)*(y0−1,y1,...,y4) daje (y0²−y0,y1,y2,y3,y4); obie inkluzje baz Groebnera sprawdzono przez redukcję.
- Dla b=t i Db=1: translacje na jetach rzędu 0–4 są wzajemnie odwrotne na 10/10 generatorach; zgodność z D na rzędach 0–3 w obu kierunkach 8/8.
Testy skończone nie zastępują argumentów ogólnych ani nie dowodzą twierdzeń dla nieskończonego pierścienia.

## Wynik
8/8 dowodów PASS w drugiej stabilizacji; teoria 2/2, przykłady 1+1 (5/5) PASS. Zachowano 18 etykiet; 17/17 odsyłaczy do 14 jednoznacznych celów w DA-12, DA-02, DA-11. Nie zmieniano TeX, brak resetu. Nie uruchomiono CI ani PDF i nie nadano formalnego E3/DG-01. Następnie osobny sceptyczny odbiór teorii.
