# AM1-18 — oszacowania i przybliżanie pi (04.12.2026)

Projekt: SHA-256 46c04689d51d6dfed6c4f1759dca5e42ba666b70b7aadd4154f0afe3284ae194, Git blob b5b9042dad68d3f1e31df9a257f0936f7ed1bbc9. Przeniesiono identyczny blok przed ma1:thm:trig-monotonicity. Nowa etykieta ma1:thm:pi-certified-approximation; 31 dotychczasowych etykiet zachowanych. AM1-18: 7df8819f3e7fa53a3106e9ff5c41877bac89ac0d → a3e954389975eaf19262ffc8edfb0dd940e2fc55.

## Odczyt pierwszy
Hipotezy Leibniza spełnione dla ogona od k≥1; t=0 osobno. Sumy częściowe o indeksach nieparzystych i parzystych ograniczają cos. Ścisłe malenie na [0,2] wynika z dodatniości sin w dowodzie konstrukcji pi, nie z późniejszego twierdzenia. Dokładne wartości C3(3/2)=359/5120 i C4(11/7)=-141183943/232436776320 dają 3<pi<22/7. Algorytm zachowuje otwarty przedział zawierający pi/2. Bez koniecznych poprawek.

## Odczyt drugi
Oszacowania reszty także dla N=0; nie zakłada się malejących modułów od indeksu 0. Certyfikaty znaku wymagają ścisłej nierówności odpowiedniego końca przedziału. Co najmniej jeden z dwóch punktów trójpodziału nie jest zerem cos; jego znak zostanie rozpoznany. Długość maleje w każdym kroku co najmniej o jedną trzecią. Podwojenie końców daje szerokość < epsilon i błąd środka < epsilon/2. Pięć różnych celów odsyłaczy sprawdzono przed miejscem wstawienia. Bez koniecznych poprawek.

## Kontrola (+1)
Przypadek hipotetycznej równości jednego z punktów z zerem nie blokuje drugiego testu. Nie zakłada się niewymierności pi. Początkowa szerokość 1/7, właściwe zachowanie dla tolerancji większej, równej i mniejszej. 808 dokładnych kontroli zagnieżdżenia i szerokości oszacowań dla t=k/50, k=0,...,100, m=1,...,8. Algorytm w arytmetyce Fraction dla tolerancji 10^(-n), n=0,1,2,4,8,12,20,30: 0,1,7,18,37,54,92,140 aktualizacji; maksymalny indeks m: 0,2,2,3,4,5,7,9. Kontrola statyczna nawiasów i środowisk. Bez koniecznych poprawek. Odczyty wykonane w jednej iteracji, nie stanowią niezależnej recenzji ludzkiej.

## Zależności
- 06-ciagi-w-przestrzeniach-metrycznych.tex: f4719cef06416ff93dc5240b54610ffa682e562d
- 10-zbieznosc-warunkowa-i-przestawienia.tex: cb3d4e8d8342734407ff41be85baca9f403d83ae
- 18-funkcje-elementarne.tex: 7df8819f3e7fa53a3106e9ff5c41877bac89ac0d
Poprzedni raport: 2026-12-04-AM1-18-trygonometryczne-integracja.md. E0 bez zmian; formalny odbiór całego rozdziału, CI, PDF i globalna kontrola etykiet nadal otwarte. Nie dodano odrębnych przykładów. Następnie reprezentacje całkowe logarytmu i pi, szereg Leibniza i niewymierność pi po potrzebnych twierdzeniach rachunku całkowego.
