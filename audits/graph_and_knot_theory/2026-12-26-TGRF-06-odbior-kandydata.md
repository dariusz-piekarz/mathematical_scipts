# TGRF-06 — grafy na powierzchniach i układy rotacji

Kandydat nieaktywny, źródło `435b0966bc2f8f59f67b7334ce5bdc35b8d56160`.
GW-11 historyczny `c889f5956d9414a5aa875f9975e1e525b65dbb4f`.
Dokładne wydzielenie trzech sekcji do TGRF-07:
`5199d79a7a6c653c1bccdc395bc0ca6851f28ba2`.
Z 25 historycznych etykiet 6 w TGRF-06, 19 w wydzielonej części,
bez kolizji. Zachowano wszystkie 16 historycznych dowodów:
3 w bieżącym rozdziale (jeden doprecyzowano dla g=0)
i 13 w wydzielonym fragmencie. Dodano 4 dowody.
Razem 7 dowodów, 6 przykładów, 2 TikZ, 14 etykiet.
Komórkowość z TGRF-04, a klasyfikacja powierzchni
jawnie jako znany wynik topologii, nie ukryte założenie.

M1 delty: konstrukcja pasów przez dokładne parowanie końców,
dwa skojarzenia na 4m końcach, dopuszczalne równoległe
krawędzie; izolowany dysk osobno. Zgodność orientacji
sklejanych boków daje tabelę znaków. Każdy cykl multigrafu
to składowa brzegu; kołnierze przy okręgu także dla
powierzchni nieorientowalnej. Charakterystyka Eulera
z addytywności przy sklejaniu dysków, pasów i pokryw.
Odtworzenie zanurzenia z jego otoczenia przez homeomorfizmy
dysków i pasów oraz radialne przedłużenie na pokrywy.
Znaki zmieniają się przy odwróceniu lokalnej orientacji
dokładnie jednokrotnego końca; pętle zachowują znak.
Warunek cyklowy konieczny przez iloczyn i wystarczający
przez ścieżki drzewa rozpinającego. Orientacja N iff orientacja
powierzchni po zakryciu dyskami. Oszacowanie 3f/4f<=2m
także dla pasów skręconych; obchód długości dwa wymaga
stopnia jeden obu końców. Pozytywny certyfikat planarności
w modelu indeksowanych półkrawędzi.

M2: sprawdzono alternatywnie parowanie brzegu przez
sumę skojarzeń i zgodność ze zwykłymi orbitami sigma alpha;
ujemna pętla wymusza nieorientowalność. Dwie pętle
dają torus lub butelkę Kleina zgodnie z liczbą okręgów;
jawne obchody K5 i K3,3 dla płaszczyzny rzutowej sprawdzone
od wskazanych końców, odpowiednio 6 i 4 ściany.
Sprawdzono minimalność rodzaju i rozróżnienie obchodu
od prostego cyklu, konstrukcję dla m=0, konieczność
spójności w kryterium sferycznym. Żadna sprawdzalność
certyfikatu nie jest utożsamiona z jego wyszukiwaniem.

DG-01 dwa przejścia: dziedziny i przeciwdziedziny znaków,
lokalne orientacje, rozłączne odcinki, spójność i zamkniętość
powierzchni, wyjątek pustego zbioru półkrawędzi,
hipotezy prostoty i n>=3. Sześć różnych lokalnych
celów odsyłaczy rozwiązuje się. E3/R3/S3: pełne nazwy,
nowa ilustracja parowania dla jednego elementu pętlowego,
nie udaje zanurzenia w płaszczyźnie. Brak całek.
Historyczny audyt `2026-12-24-GW-11-rozbudowa-i-audyty.md`.

Test `test_tgrf06_signed_rotations.py`: 8 jawnych modeli,
5000 losowych spójnych multigrafów ze znakami,
niezależny DSU do obliczania brzegu, wyczerpujące
sprawdzenie orientacji dysków, niezmienniczość względem
odwracania orientacji, zgodność ze zwykłymi rotacjami;
7858 wyczerpujących układów dla pięciu grafów — PASS.
GW11 historyczny: 350 ważonych rotacji, 969 orbit ścian,
22 dwudzielne grafy dualne, 2907 wzorów metrycznych,
2100 modeli grupowych rozkładu drzewo–kodrzewo — PASS.
Regresje historyczne: 715 grafów, 5784 układy rotacji,
715 grafów dualnych, także modele Tutte'a, planarności
zewnętrznej i pięciokolorowania — PASS.

Skład kumulatywny 58 stron,
SHA256 `1d623cc5d079ff7442aaf2d5333616079ac46f69b5cc3070615b472652da9728`.
Wizualnie strony 51–58, ostatnie dwie w pełnym powiększeniu.
Bez przepełnień i ostrzeżeń; pięć łagodnych underfull
(cztery odziedziczone). Bez cząstkowej wysyłki PDF.
