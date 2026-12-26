# AGRF-09 — odbiór kandydata: minimalne drzewa rozpinające i DSU

Źródło kandydata `c972dbbf7cdffb2b67cd17a8163606f12d9b737e`;
historyczne GW-39 `88f49c35e00ffeaa9151e691cc5d5b5e2e949f51`.
Zachowano wszystkie 16 historycznych dowodów, 6 przykładów,
2 TikZ i 32 etykiety; dodano dwie podsekcje DSU, dwa
dowody i wykonywalny listing. Razem 18 dowodów, 36 etykiet.
Jedyny historyczny odsyłacz w dowodzie LCA zmieniono na
właściwego lokalnego właściciela AGRF-06, ponadto
dwa odsyłacze zewnętrzne do GW-02 i GW-47 kwalifikowane.
11 różnych lokalnych celów i kwalifikowane odsyłacze PASS.
Po normalizacji zmiany odsyłacza wszystkie stare
dowody dosłownie zgodne; przykłady i obrazy identyczne.

Podstawa historyczna: `2026-12-24-GW-39-rozbudowa-i-audyty.md`,
M1/M2, DG-01/1/2, R3/S3/E3 i globalny odbiór GW.
M1 delty: ranga korzenia floor(log2 size), zamrożenie
przy przyłączeniu, ścisły wzrost rang na krawędziach,
zachowanie przy kompresji. Rozłączne świadectwa klas
o tej samej randze z laminarności i co najmniej
podwojenia rozmiaru; oszacowanie n/2^k.
Bloki rang z granicami b_{i+1}=2^{b_i}, rozliczenie
krawędzi między blokami i ostatniej krawędzi na
operację, pozostałych przez ścisły wzrost rangi
rodzica. Każdy blok generuje O(n) kosztu; łączny
samodzielnie udowodniony wynik O((n+q)(1+log* n)).
Nie deklarujemy dowodu silniejszego twierdzenia
z odwrotnością funkcji Ackermanna.

M2: rangi zamrożone po utracie korzenia, świadectwa
wcześniejszych korzeni nie mogą zawierać się w
późniejszych o tej samej randze, brak opłaty
wewnątrz bloku zero, n=1, q=0, ostatnia krawędź
nie generuje pozornego wzrostu rangi rodzica.
Przy pełnej kompresji wszystkie obciążone wierzchołki
są niekorzeniami, więc ich rangi końcowe rozliczają
cały przebieg. Koszt dwóch find na union. Kod DSU
zwraca informację o rzeczywistym połączeniu,
rozmiary niekorzeni nieużywane.
DG-01 dwa przejścia: n>=1 w analizie rang, pusta
inicjalizacja kodu, zakres identyfikatorów, q,
konwencja log*, typ rodziców i koszt RAM, źródła
odsyłaczy. E3/R3/S3: zachowane przykłady i ilustracje,
pełne nazwy, nie modyfikowano dowodów MST,
polska terminologia i spójna notacja. Brak całek.

Test `test_agrf09_dsu.py` wykonuje dokładny listing:
9000 stanów mieszanych operacji i walidacja względem
niezależnych zbiorów, rang, rodziców i liczności
klas rang; pusta struktura PASS. Ponowiono historyczne
modele: 4166 małych +1000 większych grafów Borůvki,
48114 zapytań o maksimum na ścieżce; 4166 małych
+490 większych grafów MST, 128 scalanych struktur DSU,
57 pudełek zaburzeń/255 wierzchołków, certyfikat
i własności cyklu/przekroju — PASS.

Zachowane ilustracje interaktywne:
gw_39_prim.html przy thm:tg-mst-prim, gw_39_kruskal_archive.html
przy thm:tg-mst-kruskal; rejestracja po pełnej migracji.
Podgląd 83 strony kumulacyjnie; SHA256
`e1eae156ad9059bc42e3eb6878b64cb014ca1dd5adae8e9b8e07892c5a07d763`.
Nowe strony, listing i oba rysunki sprawdzone wizualnie.
Bez przepełnień i ostrzeżeń; pięć łagodnych underfull
z zachowanej treści, nie utrudniają czytania.
