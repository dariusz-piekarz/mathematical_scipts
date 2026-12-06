# AL-13–16 — pierwsza stabilizacja ostatnich korekt i rewalidacja zależności AL-14, 06.12.2026

Odczyt źródeł na 6243accfd3fa9b3908753c6e53a238d2399c8567; zgodność czterech blobów potwierdzona ponownie na deea54c2c83fd22377bc5ea60f8d376f3ec6d881. Zakres: wyłącznie 11 jednostek naprawionych w ostatnim raporcie oraz rewalidacja wpływu AL-13. Nie powtarzano wcześniejszych odczytów.

## AL-13 — 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- prz:lin13-prosta: a*a dodatnie dla a niezerowego nad R i C; wzór przez jednostkowy e daje współczynnik (a*v)/(a*a), z licznikiem a*v, nie a^Tv. H jest jądrem funkcjonału a*v; odjęcie rzutu daje rzut na H. 
- cor:lin13-ls-full-rank: m,n nieujemne, y należy do K^m. Niezależność kolumn daje ker A=0, c*A*Ac=||Ac||²>0 dla c niezerowego; odwracalność A*A i rozwiązanie równania normalnego. Dla n=0 jedyny wektor pusty, dla m=0 niezależność wymusza n=0. Wzory mają zgodne rozmiary.
Obie jednostki 1/2, bez nowych korekt. Zachowano pozostałe dowody 2+1. Zależności AL-09 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3, AL-12 171edf2ced4448e5c4c00f9c111edaaa930e51bc i AF-13 a929412e3ed8784163d6fd3101c468d518a836a3 na stanie odczytu.

## AL-14 — bee81195df7b4f31eac0b4a1c75628bf0e68d3d7
Porównano całe źródło AL-13 z poprzednim blobem 48253fcdc3dfc896d2279d3746019ad9760b7327: dokładne odtworzenie nowego tekstu przez dwie lokalne zamiany (licznik współczynnika, jawne m,n,y). Żadne twierdzenie o rzutach, sprzężeniu, jądrach ani obrazach nie zmieniło się. AL-12 i OP-14 (74d3701503c238394121572c240ce714b62f8dad) zgodne na stanie odczytu. Stabilizacja 2/2 zachowana; odrębny sceptyczny odbiór AL-14 jeszcze niewykonany.

## AL-15 — 83c38b8cf477381107a8477e3a0fc84f748dcfb2
- prz:lin15-lu: nad R wyznaczniki 2 i 6-4=2 są niezerowe, a iloczyn L i U daje wiersze (2,1) i (4,3); przekątna U to 2,1. Hipotezy twierdzenia LU spełnione, problem charakterystyki 2 usunięty.
- prop:lin15-svd-rank: przy SVD nad R lub C macierz A*A=V Sigma*Sigma V*, gdzie V* jest odwrotnością V. Ślad A*A to suma kwadratów modułów elementów A, ślad Sigma*Sigma to suma kwadratów p wartości osobliwych; p=min(m,n) z twierdzenia SVD. Dla p=0 suma pusta, także r=0. Nie wykorzystuje lokalnych oznaczeń z innego dowodu.
Obie jednostki 1/2. Pozostałe wcześniejsze korekty pozostają 1/2, nie wykonano ich drugiego odczytu. Rewalidacja zmian AL-13 jak wyżej: twierdzenia o jądrze i obrazie, równaniach normalnych, rzutach i minimalnej normie oraz przykład niepełnego rzędu niezmienione. OP-03 1cef580f04a5ffa42a3daa4572d585e996e306f3 na stanie odczytu.

## AL-16 — f69eea630279c7d78d4b85dea9e5fe9293f66d22
- Wstęp: rozdzielność i T^j T^l=T^(j+l) dają multiplikatywność, także dla V=0 i I_V=0. Wielomiany w T przemieniają się.
- prop:lin16-cyclic-smallest: pierwszy indeks d istnieje dzięki zależności n+1 wektorów i v niezerowemu; podzielenie przez ostatni niezerowy współczynnik przeczy minimalności d; rozpiętość pierwszych d potęg jest niezmiennicza. Dla v=0 d=0.
- prz:lin16-jordan-cyclic: e2, Te2 niezależne w każdej charakterystyce; (T-I)e2=e1 i (T-I)^2=0, moniczny wielomian stopnia 2 jest minimalny przez twierdzenie o bazie cyklicznej. Dla e1 stopień 1.
- prz:lin16-minpoly-vs-charpoly: 2-1=1 w każdym ciele; dla D zerowanie na 1,2 wymusza oba różne czynniki; blok J ma minimalny (t-1)^2, blok (2) ma t-2. Podstawienie blokowe daje zerowanie wtedy i tylko wtedy, gdy oba wielomiany dzielą p, więc iloczyn jest NWW.
- lem:lin16-bezout-kernels: z ap+bq=1 i p(T)q(T)=0 oba składniki trafiają do przeciwnych jąder, przecięcie zerowe; niezmienniczość jąder wielomianów. Również w przypadku czynnika stałego niezerowego.
- prz:lin16-generalized-example: (A-I)x=(x2,0,x3), kwadrat daje (0,0,x3); (A-2I)x=(-x1+x2,-x2,0). Jądra odpowiednio Ke1, Ke1+Ke2, Ke3; suma uogólnionych przestrzeni daje całe C^3.
- rem:lin16-split-essential: R²=-I, R nie jest skalarna; 1 nie zeruje operatora, więc m_R=t²+1. Nad R brak pierwiastków, nad C dwa różne czynniki, kryterium diagonalizacji stosuje się.
Siedem jednostek 1/2, bez nowych korekt. AL-06 c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508 i AL-14 niezmienione na stanie odczytu. Zachowano historyczne dowody pozostałego zakresu.

## Granice
Nie zmieniono źródeł TeX, listingów ani przykładów. Nie uruchomiono testów, CI, kompilacji lub odbioru PDF. Nie zakończono pełnego sceptycznego odczytu AL-14 ani drugiego odczytu pozostałych 24 korekt AL-15. Formalne E3/DG-01 pozostają 12/25. Manifest odroczony do zamknięcia merytorycznego.
