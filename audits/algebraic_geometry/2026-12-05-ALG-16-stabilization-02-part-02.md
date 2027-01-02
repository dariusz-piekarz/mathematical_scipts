# ALG-16 — druga stabilizacja merytoryczna, część 2 (sekcje 5–8)

Data: 2026-12-05.
Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex
Odczytany blob: be2c6dc74a77c5958f813b2b8f46c142f45676f7 (identyczny z częścią 1).
Zakres: 14 dowodów, 5 przykładów, definicje i argumenty poza blokami proof.

## Kontrola
- Szereg Hilberta: baza indukcji dla A=k, przypadek M=0, skończoność K i C nad A/(z), dokładny ciąg po przesunięciu (-1), znak składnika -tH_K. Formalne sumowanie dozwolone przez ograniczenie stopni od dołu; mianownik (1-t)^(n+1). Wielomian z odczytu współczynników ma stopień co najwyżej n, także n=0. Addytywność i przesunięcia poprawne.
- Przykłady: różnica dwumianów daje d/(n-1)! i dla n=2 wyraz stały (3d-d²)/2. Dla I=(y²), J=(xy²,y³) niezależnie sprawdzono wymiary w stopniach 0,1,2 oraz bazę x^m,x^(m-1)y od m=3.
- Przedstawienie snopa koherentnego: b>=a można uzyskać przez wybór dostatecznie dużego skręcenia; elementy macierzy mają stopień b-a. Jądro naturalnej mapy sekcji jest A_+-torsyjne i znika powyżej wspólnego progu; surjektywność pochodzi z H¹ jądra przedstawienia. Ujęcie P^0 nie wymaga błędnego utożsamienia ujemnych stopni z sekcjami O(m).
- Filtracja pierwsza i Euler: maksymalny anihilator elementu jednorodnego jest jednorodnym ideałem pierwszym; skończoność filtracji z ACC. W indukcji po stopniu wielomianu dla dziedziny B różnica P_B(T)-P_B(T-1) ma mniejszy stopień albo jest zerowa. Różnica charakterystyki Eulera i P_B jest stała na Z i znika w wysokich stopniach. Następnie addytywność i przesunięcia dają przypadek wszystkich modułów, bez kolistej indukcji. Porównanie kompleksów Čecha zamkniętego podschematu zachowuje kohomologię, w tym ujemne skręcenia. W przykładzie stopni 2 i 3: h^0=1, h^1=0 albo 1; h^q=0 dla q>=2.
- Jednorodna normalizacja: niezerowy wielomian nad nieskończonym k daje wektor i odwracalną zmianę liniową; relacja moniczna zapewnia skończoność, nie wymaga zredukowania. Oszacowania funkcji Hilberta przez wzrost wielomianowy stopnia r-1. Przypadek r=0 daje pusty Proj. Mapy D_+(y_i) pokrywają Proj, ich pierścienie są skończone i całkowite nad pierścieniem wielomianów w r-1 zmiennych; lying over, going up i incomparability zachowują wymiar także przy nilpotentach. Zmiana ciała do domknięcia algebraicznego jest na mapach całkowita i injektywna, zachowuje wymiar i niepustość, a składowe stopniowane zachowują wymiary.
- Stopień: d-krotna różnica skończona jest stałą dodatnią całkowitą; przypadek d=0 uwzględniony. Dla Veronese'a współczynnik wiodący e^d/d!, zatem stopień e^d.
- Przekroje: uniknięcie właściwych podprzestrzeni związanych z filtracją pierwszą, wspólny próg dla czynników wspartych na A_+, injektywność w wysokim stopniu. Przejście do snopów usuwa jądro; różnica wielomianów ma stopień d-1 i zachowuje stopień geometryczny, przekrój jest niepusty. Wymiar zero: skończona suma lokalnych algebr, nilpotentność jedynego ideału pierwszego, filtracja przez jego potęgi, długość ważona stopniem ciała reszt. Przekroje stożkowej V=0 i U=0: dwa punkty proste albo jeden punkt podwójny, długość 2 także w charakterystyce 2.
- Odsyłacze lokalne bez braków; zweryfikowane cele kwalifikowane w aktualnych źródłach: chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex (ab1ff035211aaa78c3aa1112b163e39969a8ebaa); chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex (be582b8847f23a6e6437fe4a190ad61b133ddf24); chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex (686bffdb8beaa1ced08cef374189c581b526ac1c).

## Wynik
PASS. Nie stwierdzono koniecznych poprawek matematycznych ani redakcyjnych. Bez zmian TeX i bez nowych przykładów.
Pokrycie drugiego odczytu merytorycznego: 8/14 sekcji, 23/34 dowodów, 9/14 przykładów.
Stabilizacja merytoryczna całego rozdziału: 1/2. Bieżące przejście dotychczas bez zmian. Następny zakres: sekcje 9–12. Bez kompilacji, integracji i formalnego nadania E3/DG-01.
