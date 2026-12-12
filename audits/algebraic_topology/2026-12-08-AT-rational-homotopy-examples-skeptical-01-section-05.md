# AT — wymierna teoria homotopii: sceptyczny odbiór przykładów sekcji 5

08.12.2026. Blob d3af05b8e25ae7e2b247713717daf9050738f673, po pierwszym niezależnym odbiorze wszystkich 7 przykładów. Zakres: wyłącznie cztery przykłady sekcji 5. Bez zmian TeX.

## Próby zakwestionowania wyników

| Przykład | Wynik |
|---|---|
| ex:at-rat-odd-sphere | PASS. Nie wystarczy wyliczyć wymiarów kohomologii: trzeba skonstruować quasi-izomorfizm. Wybrany nieparzysty kocykl a ma a²=0 już w A_PL, nie tylko w kohomologii, dlatego podstawienie x→a jest dozwolone. Generator ma stopień m, różniczka zero. m=1 jest wyłączone przez jednospójność. Niezależna kontrola za pomocą zaakceptowanego modelu Liego: generator u stopnia m−1 jest parzysty, [u,u]=0, więc po przesunięciu występuje tylko π_m⊗Q. Nie wynika stąd zanik torsji integralnej. |
| ex:at-rat-even-sphere | PASS. Samo h²=0 w kohomologii nie oznacza a²=0 w A_PL; lemat potęgowy zapewnia b z db=a². Bez generatora y model wielomianowy miałby błędną kohomologię. Mapa x^ky→x^{k+2} jest iniektywna na Q[x]y, a jej obraz to dokładnie (x²); brak dodatkowych klas. Generator y mimo niezerowej koróżniczki daje funkcjonał na przestrzeni generatorów w stopniu 2m−1. Kontrola przez model Liego: |u|=m−1 nieparzysty, niezależne u,[u,u] mają stopnie m−1,2m−2; po przesunięciu m,2m−1. Dla m=2 stopnie 2,3 są różne. |
| ex:at-rat-projective | PASS. Komórki parzyste same nie wystarczają do wyprowadzenia pierścienia kohomologii; przykład powołuje osobne twierdzenie Hatchera 3.19 o mnożeniu. Nie używa CP^∞ zamiast CP^k. Przypadek k=0 jest jawnie wyłączony z formuły minimalnej, ponieważ dy=x byłoby liniowe. Dodatkowa kontrola topologiczna (rachunek niezależny od modelu, nie nowy materiał TeX): klasyczne rozwłóknienie S¹→S^{2k+1}→CP^k dla k≥1 daje z długiego ciągu π₂(CP^k)≅Z i π_n(CP^k)≅π_n(S^{2k+1}) dla n≥3, gdyż wyższe grupy S¹ znikają, a π₁ i π₂ sfery całkowitej są zerowe. Po tensorowaniu z Q zgodność dokładnie w stopniach 2 i 2k+1. W k=1 zgodność z S², w k=0 model punktu. Zachowano wcześniejszy odbiór źródłowy, bez nowej kwerendy. |
| ex:at-rat-s2-product | PASS. Dodatkowa kontrola bez odwołania do Künnetha: niech R=Q[x1,x2], f=x1²,g=x2². Element ma postać A+B y1+C y2+E y1y2, A,B,C,E∈R. D tego elementu to Bf+Cg+E(f y2−g y1). Warunek cyklu wymusza E=0, a Bf+Cg=0. Ponieważ f,g są względnie pierwsze w R, istnieje T∈R z B=−Tg,C=Tf. Składowa B y1+C y2 jest wtedy D(T y1y2). Brzegi w R tworzą (f,g), więc H*=R/(f,g) i x1x2 nie znika; brak ukrytych klas z y1,y2. Wymiar generatorów w stopniu 2 i 3 wynosi 2, w pozostałych 0. Niezależnie π_n produktu jest produktem π_n czynników, a tensorowanie zachowuje skończone sumy proste. |

Wszystkie cztery próby odrzucenia wyniku zakończone PASS. Nie stwierdzono potrzeby korekty. Użyto argumentów ogólnych i kontroli krzyżowej przez modele Liego, długi ciąg homotopii oraz bezpośrednie obliczenie cykli i brzegów w algebrze produktu, zamiast powtarzać skończony test macierzowy poprzedniego odbioru.

## Wynik

Pierwszy niezależny odbiór 7/7; sceptyczny 4/7 przykładów. Teoria 2+1 pozostaje aktualna 29/29 jednostek, 13/13 dowodów, 7/7 sekcji. Zachowano 43 unikalne etykiety, 13 dowodów i 7 przykładów. Bez zmian TeX, CI, PDF, integracji i globalnej kontroli zależności. E3 i DG-01 formalnie otwarte. Następnie sceptyczny odbiór trzech przykładów sekcji 6–7.
