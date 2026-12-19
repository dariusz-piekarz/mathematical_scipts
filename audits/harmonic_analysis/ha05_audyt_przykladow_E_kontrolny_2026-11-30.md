# HA-05 — drugi czysty audyt przykładów E (30.11.2026)

Blob: b6fb8274e1640fdd346d03ef8ac20e5d390ff748; zależności HA-01 (35c71cffd86cc11ba4df694887f9517cbfecc19c) i HA-03 (1a7fa377890d71689fdbe270fa29398d9e6c90a8). Ponownie odczytano oba przykłady i obliczenia tekstowe.

- Brak zbieżności w L∞: dla dowolnej funkcji ciągłej g wybrano punkty po obu stronach skoku poza zbiorem miary zero, przeprowadzono granice do 0 i użyto trójkąta do uzyskania M≥1. Sprawdzono ciągłość średnich Fejéra i funkcji Poissona dla r<1, więc oba wnioski o dolnym ograniczeniu normy L∞ są poprawne.
- Błędy w L²: współczynniki fali prostokątnej i czynnik 8/π² są zgodne z Parsevalem. Ogon szeregu częściowego jest ograniczony całką; dla Fejéra przeliczono osobno część n≤N i ogon n>N, uzyskując 16/(π²N). Dla Poissona rozbicie przy M=floor(1/(1-r)) wraz z 1-r^n≤min(1,n(1-r)) daje stałą 24/π²(1-r); sprawdzono nierówności M≤(1-r)^{-1} i M≥(2(1-r))^{-1}.
- Tekst ciągły: wszystkie użyte referencje do HA-01 i HA-03 są zgodne z obliczeniami.

Drugi czysty odczyt 2/3. Nie stwierdzono żadnego błędu; osobne sceptyczne potwierdzenie i wspólny CI/PDF pozostają wymagane.