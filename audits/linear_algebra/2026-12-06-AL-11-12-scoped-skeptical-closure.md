# AL-11–12 — odrębny lokalny sceptyczny odbiór, 06.12.2026

Odczyt aktualnych źródeł po [drugiej lokalnej stabilizacji](2026-12-06-AL-11-12-scoped-stabilization-02.md). Zakres dziewięciu korekt, bez powtarzania pozostałych zaliczonych jednostek. Porównano aktualne AGENTS.md, standardy DG-01/E3 oraz plan lokalny.

## AL-11 — ce18ca718b03e5169c2f6720b5026a0aec1012af

- thm:lin11-tensorowa-uniwersalna: sprawdzono, że rozszerzenie równości obu nawiasowań z tensorów prostych na dowolne elementy nie wymaga skończonego wymiaru (skończone sumy jednorodne i rozpiętość). Dla czynnika w stopniu zero liniowość mnożenia daje wszystkie trzy położenia skalara. W stopniu zero homomorfizm zachowujący jedynkę jest jednoznaczny.
- prz:lin11-sym2: w charakterystyce 2 dwa wyrazy mieszane znikają w sumie, lecz e1e2 jest niezerowym elementem bazy z poprzedniego twierdzenia o potęgach symetrycznych; nie utożsamia się sumy z pojedynczym jednomianem.
- thm:lin11-zew-baza: baza dualna poprzedza D_I; delta Kroneckera zdefiniowana już we wstępie rozdziału. Dla różnych rosnących krotek tej samej długości istnieje indeks z pierwszej spoza drugiej, więc wiersz zerowy. Dla identycznych krotek macierz jednostkowa. Funkcjonały rozdzielają współczynniki także nad F2; argument nie używa 1/k!. Dla k>n rozpiętość pustej rodziny daje przestrzeń zerową; k=0 i n=0 objęte osobno.
- thm:lin11-formy-alt: pierwszy izomorfizm wynika z własności uniwersalnej dla dowolnego V i osobnej ewaluacji na 1_K przy k=0. Drugi wymaga skończonego wymiaru; wyznacznik naprzemienny zarówno w wierszach, jak i w kolumnach. Ewaluacja bazy na krotkach bazowych identyfikuje bazę form, nie tylko daje oszacowanie wymiaru; brak dzielenia przez k!.
- cor:lin11-shuffle (teza): Sh(p,q) zdefiniowano przed wzorem, S_0 i znak zdefiniowano wcześniej. Gdy jeden blok jest pusty, drugi jest jedynym rosnącym uporządkowaniem wszystkich indeksów, więc znak wynosi 1 i pozostaje mnożenie przez skalar.
- cor:lin11-shuffle (dowód): rozkład pi=sigma∘(mu⊕nu) sprawdzony przez pozycje w posortowanych listach; permutacja blokowa zachowuje każdy blok i nie ma międzyblokowych inwersji. Kierunek złożenia i indeksy w obu wyznacznikach są zgodne. Rozdzielenie sum po mu,nu nie wprowadza współczynnika p!q!; dwuliniowość pozwala przejść od prostych form do ogólnych. Argument obejmuje również stopnie przekraczające wymiar.

## AL-12 — 171edf2ced4448e5c4c00f9c111edaaa930e51bc

- prz:lin12-nie-dwuliniowa: b(i,i)=-1 i b(i,1)=i różne od sprzężenia b(1,i), więc osobno wykazano brak dodatniości i hermitowskości. h(z,w)=sprzężenie(z)w ma właściwą konwencję liniowości; odsyłacz do wcześniejszego standardowego iloczynu uzasadnia aksjomaty.
- def:lin12-ortonormalna: delta z wartościami w K poprzedza warunek, skończone kombinacje i liniowość drugiego argumentu pozwalają wyodrębnić współczynnik bez sprzężenia; rodzina pusta spełnia warunek.
- prop:lin12-norma-izometrii: q_V i q_W określono przed użyciem. Sprawdzono znak zespolonej polaryzacji dla konwencji liniowości w drugim argumencie (dla h(u,v)=i różnica q(u+iv)-q(u-iv)=-4); liniowość U nad właściwym ciałem zapewnia zgodność argumentów polaryzacji. Iniektywność przez dodatnią określoność, nie założenie o wymiarze, surjektywności ani zupełności.

## Wynik

9/9 lokalnych korekt — czysty odczyt sceptyczny. Aktualne bloby AL-01–12 i tematycznych zależności AA-18 (be03b5ffdaef6e8833da46e147799df82b0c322c), DG-03 (206cda331f391b2ae8f46fe23e27796c3f6ac14d), FA-13 (a929412e3ed8784163d6fd3101c468d518a836a3) zgodne z wcześniejszymi dowodami. AL-09–10 zachowują wcześniejszy odbiór 2+1; AL-11–12 zamknięte merytorycznie w połączeniu z poprzednimi odczytami. Nie zmieniano TeX, przykładów, rysunków ani testów. Brak lokalnego checkoutu i dostępu do wykonania generatora manifestu, bramek i kompilacji w tym środowisku: techniczny odbiór AL-09–12 pozostaje otwarty. Formalne E3/DG-01 8/25; nie nadano nowych statusów.
