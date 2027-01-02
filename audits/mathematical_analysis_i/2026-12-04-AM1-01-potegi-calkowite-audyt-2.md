# AM1-01 — drugi czysty audyt potęg całkowitych (04.12.2026)

Dokument roboczy: 1b6c1a31f64277f25ac45c86e03a850a919c551b; zależność AM1-01: 0d05f05daecc0ed34a9450af94cae84ca5e6884d; pierwszy raport: 603d1c3f7c1e92ab23d9ec8f08bda7f2b94ed007. Zakres: całość nowego fragmentu przed integracją. Źródła zgodne z pierwszym audytem.

## Ponowny odczyt
- Definicja: odwrotność wymaga niezerowej podstawy; dla wykładnika naturalnego pozostaje wcześniejsza konstrukcja, z 0^0=1. Dowód braku odwrotności 2 w Z obejmuje z<=0 i z>=1. Niezerowość potęg naturalnych wynika z indukcji i braku dzielników zera; odwrotności również są niezerowe.
- Lemat o różnicy: sprawdzono oba przypadki p>=q oraz p<q. Przy p=q iloraz wynosi 1, a przy p<q różnica jest ujemna i stosuje się dokładnie definicję.
- Sześć praw: reprezentacja m=p-q, n=r-s poprawna dla wszystkich znaków. Prawo dodawania korzysta tylko z lematu o różnicy oraz potęg naturalnych; wzór na przeciwny wykładnik i różnicę nie zakładają wyniku o iterowaniu. Iloczyn ma niezerową podstawę, iloraz ma niezerowy mianownik. Dla iterowania indukcja po n naturalnym działa także dla m ujemnego; dla n ujemnego używa już udowodnionej odwrotności. Przypadek podstawy zerowej ograniczono do określonych wyrażeń. Zachowanie potęg przez zanurzenia ciał wynika z zachowania jedynki, mnożenia i odwrotności.
- Parzystość i znak: rozłączność klas wynika z porządku Z oraz minimalności 1; przeciwność zachowuje klasę. Wzory (-1)^(2k) i (-1)^(2k+1) obowiązują również dla k<0 dzięki wcześniejszym prawom. Oddzielono zero, dodatnią i ujemną podstawę. Dodatniość odwrotności liczby dodatniej nie wymaga jeszcze pierwiastków.
- Porządek: w dowodzie wzrostu potęg naturalnych oba mnożniki są dodatnie; ujemny wykładnik odwraca porządek dodatnich podstaw. Dla m<n argument przez k=n-m>0 działa bez ograniczeń znaku wykładnika. Dla podstaw ujemnych cztery przypadki znaku i parzystości dają właściwe kierunki; przejście przez zero dla dodatniego nieparzystego wykładnika jest poprawne. Ujemny nieparzysty wykładnik nie daje monotoniczności na całej dziedzinie. Parzyste wykładniki mają symetryczne wartości i przeciwne kierunki na półosiach. Stały przypadek n=0 i a=1 poprawny.
- DG-01, język i zależności: ponownie przeczytano wszystkie pięć jednostek z dowodami i komentarzami. Nie wykryto koniecznej poprawki; nie potrzeba nowego przykładu ani rysunku w tym fragmencie. Odsyłacze prowadzą do wcześniejszych praw potęg naturalnych i wewnętrznych twierdzeń. Nie wykorzystano późniejszych wyników o pierwiastkach, granicach czy logarytmach.

## Pomocnicza kontrola rachunkowa
Dokładna arytmetyka wymierna (pary BigInt, porównania przez mnożenie krzyżowe), 23 różne podstawy z liczników -4..4 i mianowników 1..4, wykładniki -4..4: 15949 asercji, 0 niepowodzeń. Sprawdzono sześć praw na niezerowych podstawach, znak i parzystość, przypadki 0 i 1, monotoniczność podstaw i wykładników. Kontrola skończona nie jest dowodem ani pełnym CI.

Wynik: drugi czysty audyt, 2/3 (stabilizacja 2/2). Bez zmiany fragmentu i bez integracji. Kolejny etap: oddzielny sceptyczny audyt potwierdzający. E3 całego AM1-01, CI i PDF nadal otwarte. Audyt asystenta, nie niezależna recenzja człowieka.
