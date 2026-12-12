# ALG-16 — pierwszy czysty odczyt, część 2 (sekcje 5–8)

Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex.
Odczytany blob: 3ac259d44f42fbe94ab05ce1e0bfe186e3431fbe (ten sam co w części 1).
Zakres: 14 dowodów, 5 przykładów, definicje i argumenty poza blokami proof.

## Kontrola
- Szereg Hilberta: baza indukcji bez zmiennych, skończone generowanie anihilatora i ilorazu, przesunięcie K(-1), znak w równaniu (1-t)H_M=H_C-tH_K. Formalny rachunek współczynników i stopień wielomianu, także dla n=0 i modułu zerowego.
- Przykłady: różnica wielomianów dwumianowych daje współczynnik d/(n-1)!; dla krzywych płaskich dT+(3d-d^2)/2. Dla I=(y^2), J=(xy^2,y^3) różnica funkcji Hilberta w stopniu 2, zgodność od stopnia 3.
- Przedstawienie snopa koherentnego: wybór b>=a jest dopuszczalny z twierdzenia Serre'a; macierz jednorodna i dokładność przejścia do snopów. Izomorfizm sekcji dla dużych stopni: jądro A_+-torsyjne znika w wysokich stopniach, surjekcja wynika z zanikania H^1 jądra przedstawienia.
- Filtracja pierwsza i charakterystyka Eulera: maksymalny anihilator jednorodny jest pierwszy; ACC zapewnia zakończenie filtracji. Dodatnie współczynniki wiodące wykluczają redukcję najwyższego stopnia. W kroku indukcyjnym najpierw przypadek dziedziny, następnie addytywność dla dowolnego modułu. Różnica w kolejnych skręceniach i jej zerowanie w dużych stopniach dają równość dla wszystkich m, w tym ujemnych. Przypadek pustego Proj uwzględniony.
- Przykład kohomologiczny: dla d=2 i d=3 odpowiednio h^1=0 i h^1=1; h^0=1 oraz wyższe grupy zerowe, również dla niezredukowanej hiperpowierzchni.
- Wymiar: jednorodna normalizacja przez zmianę liniową nad ciałem nieskończonym, generatory modułowe i oszacowanie wzrostu. Pokrycie D_+(y_i), skończoność rozszerzeń pierścieni map, zachowanie wymiaru przez rozszerzenie całkowite także dla pierścieni niezredukowanych. Przejście do domknięcia algebraicznego zachowuje wymiary składowych i wymiar map przez całkowitość. Różnice skończone dają dodatni całkowity stopień, również w wymiarze zero. Stopień obrazu Veronese'a wynosi e^d.
- Przekroje: uniknięcie właściwych podprzestrzeni związanych z filtracją, w wysokich stopniach injektywność, po przejściu do snopów dokładność. Stopień zachowany, wymiar obniża się o jeden. Schemat zerowymiarowy: skończona suma lokalnych algebr, nilpotentność ideału maksymalnego, ważona długość przez stopnie ciał reszt; iteracja przekrojów. Przykład stożkowej: dwa punkty zredukowane lub jeden podwójny, w obu przypadkach długość 2, niezależnie od charakterystyki.

## Wynik
PASS. Nie stwierdzono koniecznych korekt matematycznych ani redakcyjnych. Bez zmian TeX, nowych przykładów i kompilacji.
Pokrycie pierwszego czystego odczytu: 8/14 sekcji, 23/34 dowodów, 9/14 przykładów. Stabilizacja całego rozdziału 0/2 do zakończenia pełnego czystego odczytu. Następnie sekcje 9–12. Integracja i formalne E3/DG-01 nadal otwarte.
