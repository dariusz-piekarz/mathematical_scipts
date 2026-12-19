# AA-01 — stabilizacja 2, E i DG-01 (05.12.2026)

Źródło: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex, blob e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e; zależność tematyczna AA-02: 9d6d012c509a7a3317407a92ddfc9506624284f1. Zgodność z pierwszym czystym odczytem potwierdzona. Ponowny pełny odczyt źródła, ze szczególną kontrolą przypadków brzegowych oraz kolejności argumentacji.

## Przykłady i uwagi
- Monoidy: funkcje stałe na niepustym X, brak odwrotności dwustronnej gdy |X|≥2, przypadek jednoelementowy; w N brak rozwiązania 2+x=0. Nie wyciąga się wniosku dla zbioru pustego poza założeniami przykładu.
- Grupy liczbowe: dodatniość jest zachowana przez iloczyn i odwrotność, 1 jest dopuszczalne; całkowita odwrotność 2 niemożliwa. Wszystkie aksjomaty addytywne zweryfikowane.
- S3: przeliczenie złożeń w obu kolejnościach potwierdza nieprzemienność; sześć bijekcji wyczerpuje możliwe obrazy.
- A4: trzy zapisy cykliczne tego samego trójcyklu, dwa cykle na nośnik, trzy podwójne transpozycje; 12 różnych parzystych elementów.
- GL/SL: 2−1=1≠0 nad każdym ciałem, także F2; rozszerzenie blokowe; GL1 i SL1. Kryterium podgrupy poprzedza zastosowanie.
- D4: indeksy modulo 4, orientacja, jednoznaczność izometrii i liczność. Rachunek różnic kwadratów odległości poprawny, obrazy trzech wierzchołków pozostają niewspółliniowe. Postacie normalne zamknięte na mnożenie; wykładniki ujemne redukują się modulo 4.
- Suma i iloczyn podgrup: warunek różnicy w grupie abelowej; n=−2n+3n; HK nie jest domknięty w S3 i nie zawiera odwrotności st.
- Z/12Z: dodawanie niezależne od reprezentantów, dokładnie sześć podgrup z tabeli, generatory 1,5,7,11, rząd [8]=3.
- Uwagi: łączność nie implikuje przemienności; odsyłacz do kontrprzykładu A4 w AA-02 jest zapowiedzią, nie przesłanką dowodu w AA-01. Dowód AA-02 używa normalności indeksu 2 i względnej pierwszości 2 oraz 3.

## Dowody — DG-01
1. Neutralny, odwrotność i skracanie: nie stosuje się przemienności, obie strony równania zachowane.
2. Potęgi: rozłączne przypadki znaków, ujemne i zerowe wykładniki, komutowanie potęg uzasadnione indukcyjnie; nie używa się prawa (gh)^n bez gh=hg.
3. Podgrupa: niepustość niezbędna, neutralny odziedziczony przez skracalność, skończoność daje powtórzenie dodatnich potęg; wykładnik odwrotności może być zerem, e już należy do H.
4. Znak: zmiana sąsiednia nie zmienia łącznego wkładu innych pozycji; liczba inwersji maleje w sortowaniu; n=1 daje identyczność, połowa dopiero dla n≥2.
5. Przecięcia: również pusta rodzina, kryterium podgrupy.
6. Generowanie: oba zawierania, słowo puste i odwrócone słowo; S pusty daje {e}.
7. Rząd: minimalna dodatnia potęga i dzielenie z resztą dla całkowitych wykładników; przy braku dodatniej potęgi równej e brak jakichkolwiek powtórzeń.
8. Klasyfikacja cyklicznych: niezależność reprezentanta i iniekcja wynikają z tego samego iff; surjekcja osobno; d=1 oraz nieskończony rząd.
9. Podgrupy Z: d=0 jedynie dla {0}; dla d>0 minimalność wyklucza dodatnią resztę; jednoznaczność.
10. Podgrupy cykliczne: przeciwobraz przez homomorfizm potęg, surjekcja, n∈kZ wymusza k>0 dla n skończonego; n/k różnych potęg i okres n/k; odwrotna konstrukcja dla każdego dzielnika. Nie wykorzystuje twierdzenia o rzędzie potęgi, które występuje później.
11. Bézout: dodatni element nawet dla jednej liczby zerowej, zbiór kombinacji zamknięty na różnice; dzieli obie liczby i jest podzielny przez każdy dodatni wspólny dzielnik.
12. Rząd potęgi: n'>0, k' może być ujemne lub zerowe; z Bézouta i n'|k'm wynika n'|m; minimalny dodatni m=n'; dla n=1 również k=0 generuje grupę trywialną.

## Dodatkowe kontrole obliczeniowe wykonane w JavaScript
- Multiplikatywność znaku: wszystkie pary w S1–S5, 1+4+36+576+14400=15017 przypadków, 0 błędów.
- Rząd elementu k w Z/nZ dla 1≤n≤60, −2n≤k≤2n: 7380 przypadków, 0 błędów.
- Mnożenie wszystkich 64 par postaci normalnych D4: 0 błędów.
- Wszystkie 924 sześcioczęściowe podzbiory A4: żaden zawierający identyczność nie jest zamknięty na mnożenie.
Są to kontrole modeli, nie dowody twierdzeń ogólnych ani CI repozytorium.

Wniosek: drugi czysty odczyt E i DG-01; bez koniecznych zmian źródła. Stabilizacja 2/2, oddzielne potwierdzenie sceptyczne pozostaje do wykonania. Nie przyznano formalnego E3 lub DG-01; CI i PDF niezweryfikowane. Bez rozszerzania zakresu.
