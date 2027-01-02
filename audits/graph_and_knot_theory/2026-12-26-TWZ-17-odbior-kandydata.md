# TWZ-17 — homologia Floera węzłów

Nieaktywny kandydat, blob `dce854520e5a7adb19560caa05cbc12be4c1ad1b`.
GW-62 (blob `f0143c0c3cec3fb36c60999460aeddb4172bcf20`)
linie 1–1407 z definicją i rachunkiem filtrowanym
tau. Pozostałe linie 1408–1551 z dwiema etykietami
thm:gw62-tau-concordance i prop:gw62-tau-metric
przechodzą do TWZ-19, nie giną; historyczny
plik pozostaje aktywny aż do migracji.
19 historycznych etykiet, 2 nowe, 12 dowodów,
6 przykładów i 2 TikZ. Dodano dualność siatkową
odbicia z rachunkiem obu gradacji i zastosowanie
do prawoskrętnego trójlistnika.

M1: ponownie prześledzono diagramy Heegaarda,
cięcia ciał z uchwytami, łuki w kulach, torusy
w potędze symetrycznej poza przekątną, generatory
i hipotezy dopuszczalności. Analityczna regularność,
skończoność, niezmienniczość i d²=0 są jawnym
twierdzeniem zewnętrznym. Przy n_w=0, mu=1:
M spada o jeden, A nie rośnie; w ilorazie
pozostaje n_z=0. CFK infinity: docelowy
j-n_z-(i-n_w)=A(y), M spada o jeden,
cięcie i<=0 stabilne względem U, iloraz i<0
odtwarza filtrowany hat. Minus HFK odróżniona
od homologii całego filtrowanego kompleksu.
Siatki: cykle o^-1 x, n! stanów, dwa prostokąty
na kierunek. J: porównania narożników różnica
1, wspólne punkty i znaczniki różnica 2 wewnątrz
i zero poza; dopełniający pas sumuje znaki do
zera, normalizacja NW zerowa jako wynik cytowany;
całkowitość A z parzystości n-cyklu.
Dwa puste prostokąty: rozłączne transpozycje,
wspólny indeks (dwa cięcia) lub ten sam indeks
(wąski pas zawierający X). Klasyfikacja cytowana,
krotności pól kontrolują jednomiany. Znaki F2
i wykluczenie pasów dają d². Homotopia U_i+U_j:
pary z jednym X, dwa dopuszczalne pasy;
liniowość nad R pozwala zejść do ilorazów.
C_j: iniektywność U_j na wolnych modułach,
zerowe działanie w H, LES z przesunięciem
(+1,+1) w ostatnim wyrazie. Rozszczepienie
nad ciałem, nie kanoniczne, czynnik W.
Porównanie siatkowe, wykrywanie rodzaju
i włóknistości jawnie jako wyniki zewnętrzne.
Obliczenia n=2,3,5: rangi i Euler z tabel,
trójlistnik lewoskrętny (2,1),(1,0),(0,-1).
Definicja tau: skończoność i wyczerpanie
filtracji, cykl w M=0, równoważność
filtrowana w obie strony. Dwa kompleksy
abstrakcyjne dają różne minimalne poziomy,
nie twierdzimy, że pochodzą od węzłów.

M2: nowy dowód odbicia. Odbicie poziome
odwraca narożniki źródła i celu, zachowuje
pustość, znacznik O/X i transponuje macierz
tilde. Współrzędne odbite bez zawijania:
I(P,P)+I(P*,P*)=n(n-1)/2, 2J pary
stan/znacznik sumuje się do n². M+M*=2-n.
Punkt na y=n o kolumnie u przeniesiony
na y=0 zmienia I o n-1-2u, 2J o n-2u,
czyli M o -1. Dla obu rodzin znaczników
M+M*=1-n, więc A+A*=1-n. Dualność
skończonych przestrzeni, odbicie Poincarego,
odjęcie czynnika W przez skrócenie
niezerowego wielomianu Laurenta w dziedzinie
całkowitej daje przeciwne stopnie hat.
Nie stwierdzono kanoniczności izomorfizmu
uzyskanego z równości wymiarów.
Weryfikacja historycznych obliczeń przez
oddzielny program PASS.

DG-01 dwa przejścia: parametry g,n,i,j,m,a
i indeksy modułów, pierścień F[U_1,...,U_n],
gradacje i filtracja, znaki i dziedziny
względem torusa, geometryczne hipotezy zewnętrzne,
odróżnienie ilorazu od podkompleksu,
wkład punktu na brzegu i w środku komórki,
skończoność Poincarego i dziedzina całkowita.
E3/R3/S3: brak niezdefiniowanych odsyłaczy;
pozostawiono 19 etykiet, dwie przenoszone
do TWZ-19, dwa nowe wyniki. Poprawiono
„nie jest na ogół”, połączenie łuków,
tytuł sekcji tau, rozbito za długi przykład.
W siatce trójlistnika znaczniki O/X były
zasłonięte przez składnię koloru w TikZ;
ustawiono jawnie kolor tekstu zamiast
koloru całego węzła graficznego.
Nie ma całek.
Testy: historyczny 3480 grup stanowych,
ważona d², gradacje, cięcia i homotopie PASS.
Nowy test: 38 siatek, 17444 odbite prostokąty,
relacje gradacji i rangi hat PASS.
Podgląd 154 strony, SHA256
b2ba8e2cf75f25c922643cb322dde95cacda818a45bf2e34a99be2ba384ab28a.
Brak ostrzeżeń, błędów i overfull. Przejrzano render
142–153 przed finalną korektą; strony 142–150
i 152 są identyczne rastrowo, poprawione 151,153
i końcowa 154 ponownie przejrzane, oba rysunki
czytelne, znaczniki O/X widoczne. Nie zwracano
częściowego PDF.
