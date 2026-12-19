# Blok spektralny AL — drugi odczyt stabilizacyjny sekcji 5–7

07.12.2026. Czysty odczyt 3 sekcji, 5 dowodów, definicji i rachunków towarzyszących. Bez zmiany źródła.

Źródło: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob ab6e36514a5dbdd9e61a093b33fde9bee654cdbc. Wszystkie 10 zależności na odczytanym drzewie zgodne z audytem naprawczym oraz aktualnymi formalnymi wpisami E3 i DG-01:
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: 8a6f013ac7452532378293eb6fc01029806e424b
- chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
- chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
- chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex: c075855bcf6add675869b2af83c5b8c16e26f6ca
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex: a46d4d5447752bef389a711697654c8de3bd95e0
- chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex: 171edf2ced4448e5c4c00f9c111edaaa930e51bc
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 55a2b5051fed1a4153523e5d5654a546fde466e1

## Kontrola szczegółowa

- Ky Fan: dla ortonormalnej rodziny wagi są nieujemne i nie większe od 1 przez Bessela, ich suma wynosi k z rozwinięcia w pełnej bazie własnej. W różnicy sum wyrazy z lambda_k znoszą się dzięki tej sumie wag. Argument nie wymaga dodatniego widma. Górna granica jest osiągana na pierwszych k wektorach własnych; dla -T odwrócenie porządku widma daje dolne ekstremum. Ślad kompresji U*AU jest sumą k form kwadratowych, gdy U*U=I_k. Sprawdzono k=1,n oraz pusty układ.
- Minimax dla wartości osobliwych: A*A jest samosprzężona i dodatnio półokreślona, ma rozmiar n×n. Dla k<=min(m,n) pierwiastek z k-tej wartości własnej daje k-tą wartość osobliwą; monotoniczność pierwiastka zachowuje oba poziomy ekstremów, także gdy wynoszą zero. Normy w dziedzinie i przeciwdziedzinie mają prawidłowe wymiary. Brak indeksów w przypadku wymiaru zerowego.
- Suma: z drugiego wzoru minimaksowego wybieramy podprzestrzenie wymiarów n-i+1 i n-j+1, na których odpowiednie ilorazy są ograniczone przez sigma_i(A) i sigma_j(B). Ich przecięcie ma wymiar co najmniej n-k+1 dla k=i+j-1. Nierówność trójkąta daje żądane ograniczenie na wybranej podprzestrzeni. Nie wymaga się odwracalności.
- Iloczyn: U leży w K^r, W w K^n; F:W→K^r/U, x↦Bx+U jest liniowe. Wymiar obrazu jest co najwyżej i-1, stąd wymiar jądra co najmniej n-j+1-(i-1)=n-k+1. Dla x z jądra Bx należy do U, a x do W; dwa oszacowania norm można kolejno zastosować bez dzielenia przez ||Bx||. Dotyczy też Bx=0, macierzy prostokątnych i przypadku k>r, jeśli indeksy w hipotezach są dopuszczalne.
- Von Neumann: SVD daje osobne ortonormalne układy w K^m i K^n, nie zakłada się ich pełności. Sprzężenie i tożsamość śladu iloczynu kolumny z wierszem dają sumę a_i u_i*Bv_i. Wagi alpha_j,beta_j określono przed użyciem; obie sumy wag są <=k przez Bessela, każda waga <=1. Cauchy–Schwarz w C^k i nierówność średniej arytmetycznej i geometrycznej dają ograniczenie sumy częściowej; tożsamość z b_k jest poprawna także przy b_k=0. Teleskopowanie z a_{p+1}=0 zachowuje znak nierówności i prowadzi do żądanej sumy. Osobno rozliczono p=0 i osiągalność przez prostokątne macierze diagonalne.

15 różnych celów odsyłaczy sekcji 5–7 rozwiązanych; 35/35 w całym szkicu, 20 etykiet. Nie ponawiano regresji numerycznych tego zakresu. Druga stabilizacja całego szkicu: 7/7 sekcji, 10/10 dowodów. Odbiór sceptyczny jest osobnym etapem, nie wynika automatycznie z tego odczytu. Bez integracji, CI/PDF i formalnych statusów.
