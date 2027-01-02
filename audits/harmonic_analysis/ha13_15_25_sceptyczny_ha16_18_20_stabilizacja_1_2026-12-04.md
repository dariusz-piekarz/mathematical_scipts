# HA — sceptyczny odbiór 13, 15, 25 oraz pierwszy odczyt 16, 18, 20 (2026-12-04)

## Sceptyczne potwierdzenia

HA-13, blob 7a20667c25aef469f05b0ef871f84c6b2ce504a2. Przypadek d=1: moduł symbolu jest równy 1 na obu półprostych, a nieciągłość nadal zachodzi. W dowolnym d norma operatorowa to kres istotny modułu symbolu, nie wartość w pojedynczym punkcie. Tożsamość sumy R_j² wynika z sumy kwadratów symboli równej −1 p.w.; suma norm kwadratowych wynika z sumy modułów do kwadratu równej 1. Dla testu Gaussa granice −i i i nie zależą od przypisanej wartości symbolu w zerze. Nieciągłość wyklucza zwykłe mnożenie wszystkich dystrybucji temperowanych metodą transpozycji na przestrzeni Schwartza, nie wyklucza szczególnych rozszerzeń na wybrane klasy. Brak nowej luki.

HA-15, blob 5e3a4b0e2429ce34cc1146ccde5ab920bcfefbe5. Sprawdzono obcięcia dokładnie w progach ε=s i ε=s+1: w pierwszym przypadku pominięty punkt końcowy ma miarę zero, w drugim cały nośnik poza ewentualnym punktem końcowym jest wycięty. Po prawej stronie nośnika całkowanie odbywa się po przecięciu [0,1] z y<1+s−ε; zmienna u=1+s−y daje dolny koniec max(s,ε). Znaki obu całek są przeciwne, supremum modułu identyczne. Dodatkowa kontrola słabego typu poza nośnikiem: dla A>0 miara poziomicy na obu półprostych wynosi 2/(exp(πA)−1)≤2/(πA). To potwierdza zgodność przykładu z ograniczeniem słabego typu bez twierdzenia o całej poziomicy. Brak błędu.

HA-25, blob 6577497a7241eed38a42f28498e07ccb90bcce42. Bezpośrednio sprawdzono działanie obu permutacji na 1,2,3; przy konwencji od prawej do lewej iloczyny to (123) i (132). Na Z/5Z tablica splotu to (−2,0,1,2,−1). Dla k=0 suma współczynników wynosi zero zgodnie z iloczynem sum 3·0. Dla pozostałych k wykładnik −5k daje 1 i dokładnie redukuje czwarty składnik. W Parsevalu suma 5+4 Re(ω^(−k)) po pięciu charakterach wynosi 25, więc miara dualna o masie 1/5 daje 5. Gdyby po obu stronach użyto nieznormalizowanej miary liczącej, tożsamość byłaby fałszywa; tekst wyraźnie rozróżnia miary. Brak nowej luki.

Wynik: HA-13, HA-15, HA-25 mają pełne 2+1 na aktualnych blobach. Pozostaje odbiór techniczny.

## Pierwsze czyste odczyty po ostatnich korektach

HA-16, blob 101d554d874e5cceb26bf690ec8acfb074940af0. Przykład znajduje się bezpośrednio po zakończeniu dowodu twierdzenia o wygładzaniu. Normalizacja unitarna Gaussa daje (2a)^(d/2) i (2π)^(-d/2) dla dwóch transformat; mnożnik splotu kompensuje drugi czynnik. Odwrotna transformata ma parametr a+t i amplitudę (a/(a+t))^(d/2). Bezpośrednia całka p-tej potęgi Gaussa daje (4πa/p)^(d/(2p)); stosunek norm ma wykładnik d(1−1/p)/2. Dla p=1 jest 1, dla p=∞ wynika z maksimum w x=0. Pochodna ma czynnik −x_j/(2(a+t)). Przykład zgodny z twierdzeniem.

HA-18, blob 51165d73668ae2ef817451f126598bf39246681e. Przykład jest za dowodem twierdzenia o jądrze Bessela. Podstawienie u=r/(2√t) daje 4J(r)/r, a następnie v=r/(2u) w pochodnej daje J'=-J. Na zwartym podprzedziale r>0 wykładnicza majoranta przy u=0 tłumi u^(-2), a przy nieskończoności działa e^(-u²). Granica r↓0 wynika z dominacji przez e^(-u²). Wzór e^(-r)/(4πr), masa 1 i normalizacja Fouriera są poprawne. Ostrość normy splotu: po przeskalowaniu f_R względny błąd jest ograniczony całką z G_2(y) razy normą różnicy translacji φ; dominacja przez 2||φ||_p G_2 jest całkowalna. Dla p=∞ jednostajna ciągłość φ daje ten sam argument. Sprawdzono także inline świadek ostrości nierówności Heisenberga: f=e^(-|x|²/2) spełnia ∂_j f=−x_j f, a ogólne rozwiązanie z czynnikiem Schwartza w pozostałych współrzędnych ma skończone seminormy przez rozdzielenie czynników. Brak nowej luki.

HA-20, blob af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa. Zapis znikania p.w. poza Q jest zgodny z definicją atomu. Całka atomu wynosi 0, norma kwadratowa 1/2, zatem spełnia dokładnie normalizację (1,2). Wzór Hilberta ma znak zgodny z jądrem 1/(π(x−y)): różnica dwóch całek daje log|x(x−2)/(x−1)²|/(2π). Symetryczne wycięcia znoszą log ε. Osobliwości przy 0,1,2 są lokalnie całkowalne; poza |x|>3 mamy 0<(x−1)^(-2)<1/4 oraz |x−1|≥(2/3)|x|, co daje ogon O(|x|^(-2)). Przykład poprawnie ilustruje skracanie wyrazu 1/x. Zależność HA-12 pozostaje bez zmian.

Wynik: HA-16, HA-18, HA-20 — pierwszy czysty odczyt po zmianach źródeł. Bez dodatkowych zmian w tekstach matematycznych.

## Stan techniczny
Pełny PDF HA (47300006803) oraz integracja DT/HA (47300006818) PASS na commicie 80b540e. Test aplikacji dla tego commitu anulowano w wyniku dalszych pushy. Nie przyznano nowego E3 bez aktualnego potwierdzenia aplikacji, zgodności wejść i kontroli wizualnej.
