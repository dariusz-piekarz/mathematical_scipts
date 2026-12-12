# AT-17 — ponowiony odbiór sceptyczny (+1), 2026-12-06

Faza: skeptical_review; clean: true; stabilization: 2/2; skeptical: PASS; blob: adaa2c41ff42e048463350bdeb640555a23fc2ce (1d1c22f). Identyczny blob jak w dwóch odczytach stabilization-after-skeptical-01/02. Domknięcie merytoryczne 2+1; bez formalnego nadania E3/DG-01 i bez zmian TeX.

## Próby zakwestionowania argumentów
1. Wartość regularna spoza obrazu oraz k>N: transwersalność przy pustym włóknie jest automatyczna, a niepusty przeciwobraz przy k>N wymagałby niemożliwej surjektywności różniczki normalnej. Kontrakcja do punktu bazowego dla pustego włókna działa w S^k poza q; dla skończonego etapu Thoma poza zerem przez radialną ucieczkę do nieskończoności.
2. Kobordyzm dotykający poziomu końcowego we wnętrzu nie spełnia aktualnej definicji. Przy pustym końcu zwartość i warunek dokładnego przecięcia zapewniają pusty pas. Odwrócenie czasu zachowuje normalną ramę na produktowych końcach, a spłaszczenie jej parametru nie może wprowadzić osobliwego izomorfizmu. W dowodzie z homotopii przeciwobraz jest produktem na całym zachowanym pasie, nie tylko poprzeczny na brzegu.
3. Zawieszenie: naturalność symetrii smash daje dokładne równanie po obu identyfikacjach beta tau. Przy standardowej orientacji dwóch różnych porządków współrzędnych potencjalny znak jest (-1)^n, nie (-1)^k. Odbicie nowego kierunku komutuje z reprezentantem f smash id, więc oba odbicia dają prekompozycję odpowiedniego stopnia. Korekta (-1)^(nk) spełnia równanie przejścia, także dla n nieparzystego. W MSO wybrana orientacja nowej prostej i kolejność styczna–normalna–nowy kierunek nie odwracają M. Przy walcu czas poprzedza współrzędne przestrzenne, więc brzeg ma znaki -M0 i +M1.
4. Torsja w dualności: zwykłe ewaluacje nie wystarczyłyby np. dla generatora H_1 przestrzeni soczewkowej L(p,1), którego dual należy do torsyjnej H^2. Aktualny dowód oblicza rzeczywistą klasę kapową, najpierw w D, następnie przez e_* w Q. Wykorzystuje górną homologię M, a nie wolność H_n(Q). Lokalny rachunek pierwszej ściany daje +1 przy kolejności normalna–styczna (AT-11). Wycięcie z otwartym kołnierzem pozwala uzyskać względny iloczyn kapowy. Dla n=0 działa na każdym punkcie; dla współczynników F2 bez orientacji.
5. Zera przekroju: homotopia ts jest homotopią po zapomnieniu podpory, nie jest błędnie używana jako homotopia par względem dopełnienia M. Cofnięcie względnej klasy Thoma jest określone przez transwersalne s, a lokalna normalizacja jest zgodna z orientacją. Symbol [Z(s)] w PD_Q oznacza obraz klasy fundamentalnej w Q, jak w poprzedzającym twierdzeniu. Niespójna baza: stosowanie argumentu składowo. 
6. Odwrotność MO/MSO: h nie musi być gładkie przy punkcie bazowym. Kompaktowy obraz mieści się w skończonym etapie CW; perturbacja jest ograniczona do gładkiego obszaru i nie tworzy zer w pierścieniu ochronnym. Lokalna linearyzacja w(t v)/t jest gładka przy t=0 w trywializacji, a zmiana trywializacji nie zmienia pionowej pochodnej przy zerze. Jednolite dolne oszacowanie na brzegu rurki umożliwia sklejenie p_epsilon g_t z mapą stałą; radialne powiększanie zachowuje ciągłość przy punkcie bazowym również w parametrze s=0. Homotopia dwóch iniekcji normalnej dotyczy ustalonego rzędu k, po powiększeniu przestrzeni klasyfikującej; nie zakłada dowodzonego izomorfizmu PT.
7. Zakres wniosków: dowód nie zakłada klasyfikacji kobordyzmu przez liczby charakterystyczne. Obliczenie Omega_2^O wykorzystuje klasyfikację powierzchni jako wskazany wynik zewnętrzny. Przykłady z RP4 i RP2×RP2 dają jedynie niezależne klasy, nie deklarują pełnego obliczenia Omega_4^O.

Nie wykryto nowej luki wymagającej zmiany źródła. Nie dodano testowych przypadków do skryptu.

## Integralność i odbiór techniczny
12 dowodów, 8 przykładów, 18 unikatowych etykiet, brak brakujących lokalnych ref/eqref, poprawne zagnieżdżenie środowisk. Wszystkie 7 sprawdzanych zależności DG-03, DG-15–17, DG-19, AT-11, AT-16 zachowuje bloby z obu stabilizacji; wyniki kontroli 13 celów odsyłaczy zachowują aktualność. Nie powtarzano pełnego E3 niezmienionych przykładów i testu listingu.

CI dla 1d1c22f:
- AT-17–18 47634597423 PASS. Potwierdzono z listy kroków jobu 146034693154: złożenie audytu obejmującego 18 rozdziałów zależności, dwukrotna kompilacja LaTeX z bramką odsyłaczy i overfull boxes, upload PDF/logów — wszystkie kroki zakończone sukcesem.
- AT-17–DG-19 47634597451 PASS.
- Bramka notacyjna 47634597456 PASS.
- Globalny AT 47634597487 FAIL.

Kompilacja zakresu zależności potwierdzona, lecz odbiór wizualny PDF nie został przeprowadzony. Globalny audyt cykliczności i formalne nadanie E3/DG-01 pozostają otwarte. Następny krok: odbiór techniczny PDF i aktualizacja formalnych rejestrów po jego pozytywnym wyniku.
