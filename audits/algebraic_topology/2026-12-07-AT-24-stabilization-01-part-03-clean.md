# AT-24 — pierwsza czysta stabilizacja sekcji 11–12 (2026-12-07)

Źródło: chapters/pl/algebraic_topology/24-homologia-przeciec-snopy-perwersyjne-i-twierdzenie-o-rozkladzi.tex; blob 50091c60c3a259936128d6bc1036b5f267a73b31. Odczytano aktualny AGENTS.md, DG-01, standardy E i CI, terminologię, plan globalny, rejestry oraz raporty poprzednich odczytów. Plan lokalny AT nadal niezlokalizowany.

## Sekcja 11
- Hipotezy względnego mocnego twierdzenia Lefschetza są zgodne z wersją rzutową: gładka czystowymiarowa dziedzina, współczynniki Q i klasa pierwszego Cherna wiązki względnie obfitej.
- Uzupełnienie z poprzedniego odczytu jest poprawne: Hom(Q_Y,F) identyfikuje się z Γ(Y,F), bo morfizm jest określony przez obraz globalnej sekcji 1, a sekcja dowolnego snopu wyznacza taki morfizm lokalnie. Pochodna identyfikacja daje H²(Y;Q)=Hom_D(Q_Y,Q_Y[2]); przesunięcie o d i Rf_* daje K→K[2]. Iteracja z przesunięciami prowadzi do K→K[2r]. Dla r=0 jest to identyczność, dla r>0 kohomologia perwersyjna stopnia −r obiektu K[2r] jest kohomologią stopnia r obiektu K. Przyjęty wynik głęboki jest oddzielony od konstrukcji morfizmu.
- W przykładzie projekcji P¹×P¹→P¹ sprawdzono adekwatność rozpisania rozwiązania i zastosowanie uzupełnionej identyfikacji: klasa globalna daje przez adjunkcję morfizm Q_base[−2]→Rf_*Q_Y; jednostka daje drugą składową. Izomorfizmy na wszystkich kiełkach uzasadniają quasi-izomorfizm, bez powoływania się na BBD. Przesunięcia, względna bardzo obfitość i działanie na generatorach uzasadniają wszystkie r, w tym r=0 i r≥2. Wykorzystano udokumentowane rachunki z raportu repair-03-sections-11-13; nie przeliczano ich od podstaw. Przykład spełnia pierwszy czysty odczyt według 1+1; następna faza sceptyczna.

## Sekcja 12
- Schemat odróżnia homologię łańcuchową od hiperkohomologii IC z przesunięciem i−d, nie utożsamia zwykłych snopów i kompleksów pochodnych. Hipotezy zredukowania, czystego wymiaru, środkowej perwersyjności oraz właściwego algebraicznego f pozwalają zastosować konstruktybilność obrazu pochodnego. Przyjęte wyniki głębokie są oznaczone jawnie.
- Zgodność zakresu dalszego rozdziału AT-25 potwierdzona na niezmienionym blobie 14aa700228c15c3ce9bf4589a5fe8ed423e1a0e7. Nie przeprowadzano audytu AT-25.

Wynik: PASS, bez koniecznych korekt. Pierwsza stabilizacja całego AT-24 13/13, wszystkie dziewięć jawnych przykładów i rachunki pełniące ich funkcję pokryte pierwszymi odczytami z poprzednich raportów i niniejszego; odbiór sceptyczny pozostaje otwarty. TeX niezmieniony; CI, PDF, pełny resolver, archiwa i pełne zależności pozostają otwarte. Nie nadano E3 ani DG-01.
