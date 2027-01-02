# TGRF-18 — grafy Cayleya i teoria Bassa–Serre'a

Kandydat nieaktywny, blob `56af5f3dfe78ba68b44b86f51dffa1c22988b2c1`.
20 zachowanych etykiet GW17, 6 nowych; 16 dowodów,
7 przykładów, 2 TikZ. Historyczny blob GW17
`3d232d093e29061f03f802bb71cac73def24cc61` różni się
od odebranego `2b1c7b21ab621c136cfaa8591ef5563a8b02b6f5`
tylko etykietą twierdzenia o drzewie Cayleya grupy wolnej.
Przeniesiono całą treść, uzupełniono wprowadzenie i poprawiono
pisownię iniektywności; TGRF02 nie zawiera etykiet GW17.

M1: ponownie sprawdzono dowody historyczne (metryka słowna,
równoważność metryk dla skończonych generatorów, działanie
swobodne na drzewie, postać normalna drogi, twierdzenie
Bassa–Serre'a i konstrukcja drzewa klas bocznych).
W podziale barycentrycznym nie występują inwersje.
Skończona otoczka orbity w drzewie jest niezmiennicza;
usuwanie liści prowadzi do wierzchołka lub krawędzi,
której końce są ustalone przy braku inwersji.
Każda skończona podgrupa stabilizuje więc wierzchołek,
a stabilizatory są sprzężeniami grup wierzchołkowych.

M2: niezależna weryfikacja nowej konstrukcji skończonego
ilorazu. Wspólny rozmiar N podzielny przez rzędy grup
wierzchołkowych pozwala osadzić je przez kopie działania
regularnego. Ograniczenia do grupy krawędziowej są
swobodnymi działaniami na N punktach, stąd istnieje
przeplatająca bijekcja. Wzdłuż maksymalnego drzewa
sprzęgamy kolejno reprezentacje wierzchołków od korzenia,
bez naruszania już ustalonych relacji. Dla pozostałych
krawędzi przeplatające permutacje reprezentują generatory
stabilne zgodnie z kierunkiem relacji. Jądro reprezentacji
jest normalne, nie przecina żadnego sprzężenia grupy
wierzchołkowej i działa swobodnie. Liczby orbit to liczby
klas bocznych w skończonym obrazie, nie ilorazy grup
przez dowolne podgrupy. Nieorientowane krawędzie liczone
raz; spójny graf ilorazowy daje wzór na rząd grupy wolnej.
Przykład C2*C3: 5 wierzchołków, 6 krawędzi, rząd 2.

DG-01 dwa przejścia: osobno sprawdzono działania z i bez
inwersji, niepustą skończoną orbitę i jej otoczkę,
skończoność grafu i grup wierzchołkowych, iniekcje grup
krawędziowych, normalność jądra, skończone indeksy,
typy klas bocznych, spójność ilorazu oraz rachunek
liczby nieorientowanych krawędzi.
E3/R3/S3: pełne nazwy, rozdzielono działanie grupy od
reprezentacji permutacyjnej, zachowano notację metryki
słownej i lokalne odsyłacze, bez kolizji z TGRF02.
Brak całek.

Testy PASS:
- historyczny test GW17: 4596 porównań metryk słownych,
  2400 postaci normalnych, 1011 wierzchołków drzew;
- test_tgrf18_finite_graph_groups.py: 250 modeli
  skończonych cyklicznych grafów grup, 771 relacji
  krawędziowych oraz model C2*C3.

Skład kumulatywny 195 stron, SHA256
`929ac46a338d11ea0753673e468feb4ce00ad20418f8bf207afa5b3e7aa43901`.
Wizualnie sprawdzono strony PDF 182–195 (cały rozdział);
15 odziedziczonych łagodnych underfull, brak ostrzeżeń
i przepełnień. Bez cząstkowej wysyłki PDF.
