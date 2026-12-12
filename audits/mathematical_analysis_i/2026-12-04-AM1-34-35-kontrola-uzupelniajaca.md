# AM1-34–35 — kontrola uzupełniająca po wcześniejszych poprawkach

Migawka 9d15ba23b1a099c01d4d5e1203adc5f9204bfb7c. Nie zmieniono źródeł TeX.

| Rozdział | Blob | Wynik merytoryczny |
|---|---|---|
| AM1-34 | 2aad88b9c12019f7f642796ebf8730125891ff18 | drugi czysty odczyt treści matematycznej (2/2); osobny sceptyczny odbiór i potwierdzenie zależności pozostają otwarte |
| AM1-35 | 2a1c2ccb96f98816403e0d8bf409d16651a0cdd8 | pierwszy czysty odczyt treści matematycznej po korekcie a=b (1/2), z wykorzystaniem odczytu w bezpośrednio poprzednim kroku |

## AM1-34
Ponownie odczytano 19 sekcji i 27 dowodów, z pominięciem surowych tablic współrzędnych zweryfikowanych numerycznie w poprzednim raporcie (nie powtarzano obliczeń 5208 punktów). Gamma/Beta: oszacowanie obu końców, majoranta u^(p-1) exp(-u/2), dodatniość dzielników i pominięcie ostatniego czynnika w ilorazie wzorów Eulera; Wallis: iloraz J_(2n)/J_(2n+1), Gauss: dodatni pierwiastek. Erf: jednostajność na zwartych przedziałach i orientacja dla x<0. Fresnel: równanie Z'=iZ/(2(a-ib)), niezerowość W, wspólne oszacowanie ogona 2/r i znaki reszt; Si/Ci: pierwotna tłumionego cosinusa, oszacowanie 4/U i znak stałej c0. Niezupełne Gamma/Beta: normalizacje, rekurencja i końce. E1/Dawson: znak reszty i warunek niezerowej pochodnej mianownika. Lambert: dwa monotoniczne ograniczenia, pochodna tylko we wnętrzu. Bessel: rekurencja 4m(m+n)a_m+a_(m-1)=0 oraz majoranty wszystkich pochodnych dla M>=1. K/E: przypadki k=0, k->1 i znak E'. Poligamma: granica H_N-log N, majoranty pochodnych. Ei/Ci: Gamma'(1)=-gamma_E, A+B=(1/2)log(1+a²), kontrola zera i ogona. Dzeta/eta i polilogarytmy: rozróżnienie szeregu i rozszerzenia, zbieżność na x=-1. Jacobi: dn>0 dla k<1, okresy. Airy: trzy klasy reszt i jednoznaczność z Mh²/2<1. Ortogonalność: stopnie i zanik składników brzegowych oraz baza Czebyszewa. Hipergeometryczne: rekurencje także po zakończeniu szeregu, przypadek x=0. Bez koniecznych korekt w sprawdzonym zakresie.

Sprawdzono używane hipotezy twierdzeń AM1-30–32 (redukcja sinusowa, całki potęgowe, Dirichlet, jednostajna zbieżność i różniczkowanie całek). Bloby: AM1-30 9d928a03a44d7771aef8f074f22ba3b216808c1d, AM1-31 9f736dcafa5a11cc522c837b39c9fea4cb286eff, AM1-32 e38a9145ec2f903dbd3f8ac3de9a71d8980b2a2e. Nie przeprowadzono ponownego pełnego audytu wszystkich zależności ani niezależnego odbioru.

## AM1-35
Odczyt 20 środowisk proof oraz argumentów poza nimi: równoważność pokryć półotwartych i otwartych, regularność także dla miary nieskończonej, mierzalność granic, aproksymacja prosta, addytywność i konwencja 0 razy nieskończoność, Beppo Levi, Fatou, zbieżność zmajoryzowana, szeregi, poziomice, całka niewłaściwa, Jordan z a=b, absolutna ciągłość, podstawienie i całkowanie przez części, parametry i zbiory wyjątkowe. Przejrzano dziewięć przykładów: szeregi geometryczne, koncentracja, poziomice x^(-1/2), Dirichlet, potęgi, całka warunkowa, podzbiór nieborelowski zbioru Cantora, odwrócenie orientacji, całka wykładnicza zależna od parametru. Rysunki źródłowo: prosta aproksymacja x² na poziomach j/4 i prostokąty o polu 1 dla m=1,2,4. Bez renderowania PDF.

W aktualnym AM1-29 (f19a65822a1afaf68b2cb40dfa955afd4cb06c30) sprawdzono kryterium elementarne Jordana. W poprzednim kroku na tych samych blobach AM1-35 sprawdzono cele ME-04, ME-06, ME-08, ME-13, ME-14, GMT-02 i RTPC-03, w tym łańcuch AM1-35 -> GMT-02 -> RTPC-02 -> twierdzenie o różniczkowaniu GMT-02 (odrębny wynik, nie cykl dowodu). Pełny audyt zależności i ich aktualności pozostaje otwarty. Bez koniecznych korekt matematycznych w odczytanym zakresie.

## Otwarte
Drugi pełny czysty odczyt AM1-35 i osobne sceptyczne potwierdzenie AM1-34–35; uzgodnienie zależności, CI i końcowy PDF. Nie nadano E3 ani DG-01. Nie dodano przykładów; AM2 bez zmian.
