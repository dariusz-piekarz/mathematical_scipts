# TGRF-16 — grafy ważone i plumbing jako kod operacji

Kandydat nieaktywny, blob `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2`.
Źródłowe bloby GW23 `7a21cc98410d6061680e6df6ea0e0b1daa5e2e27`,
GW25 `09b4a95295613184ab87959843e269ef38584812`,
GW26 `a0b0f05db472c0e9af13fab5e2988b96c54415b9`,
GW27 `ef25ba7ec5688078bee2c18352c4aca89edbca72`.
Pierwsze dwa to dokładne bloby audytów z 25 XII,
w dwóch pozostałych od tamtej pory doprecyzowano
wyłącznie zapis całek na sferach w częściach
symplektycznych wydzielanych do TD4.

Bilans etykiet, bez strat i powieleń:
GW23 30/30, z tego 22 TGRF16, 3 DG4, 5 TD4;
GW25 14/14, z tego 3 TGRF16, 4 DG3, 7 TD4;
GW26 23/23, z tego 6 TGRF16, 17 TD4;
GW27 16/16, z tego 9 TGRF16, 7 TD4.
TGRF16 45 etykiet (40 historycznych i 5 nowych),
27 dowodów, 13 przykładów, 9 zachowanych TikZ.
Wszystkie historyczne dowody rozliczone po
normalizacji zmian kwalifikacji odsyłaczy,
w tym krótszy archiwalny dowód kongruencji GW23
zachowany jako fragment, a w nowym rozdziale
zastąpiony silniejszym dowodem z GW25.

Przekazania przyszłym właścicielom:
- GW23 DG4 włókna osobliwe `7cd1f5e2e44036ed51ea45c37c79600a4de845a6`;
- GW23 TD4 Freedman/Donaldson `bfc66168289377eae7ab21c363ea1c15ad9242b1`;
- GW23 archiwalna kongruencja `4dfcd457bedf760ebe3b9615a3b3ef2ef3dbaaf8`;
- GW25 DG3 kontakt/uchwyty `54ef545f8ca158b717c95bde27f97b74e75eb12a`;
- GW25 TD4 pozostała teoria Kirby'ego `a60d66d63cfade05d50c7ac6e5213d73c4570248`;
- GW26 TD4 wymierna kontrakcja (oryginalny nagłówek
  oraz zachowana cała część operacyjna) `dce67524ef63de67d35a74fc28f685b950924bca`;
- GW27 TD4 uogólniona kontrakcja (analogicznie)
  `f2ec9a8c5a9395832575614c8497b17029b68875`.
Historyczne etykiety rozdziałów ch:tg-rational-blowdown
i ch:tg-rb-general przypisano częściom operacyjnym,
bo odsyła do nich materiał chirurgii oraz egzotycznych
rozmaitości. Części czysto grafowe TGRF16 otrzymały
dwie odrębne lokalne etykiety sekcji.
Nie usuwamy żadnego źródła z aktywnego GW,
dopóki właściciele TD4/DG4/DG3 nie są potwierdzeni
w produkcji.

M1 delty: całkowite odwrócenie bloku unimodularnego
A przez dopełnienia algebraiczne; macierz trójkątna
zmiany bazy P i bezpośrednia kongruencja
Q do A⊕(B-C^T A^{-1} C). Izomorfizm kokerneli
przez P^T, wyznacznik i addytywność sygnatury.
Dla nieosobliwego Q forma splecenia przechodzi
przez odwrotność kongruencji, blok unimodularny
daje tylko wartości całkowite modulo Z.
Nie wymagamy nieosobliwości S dla kongruencji
i kokernu, wymagamy jej dla formy splecenia.

M2: niezależność kolejności dopełnień Schura przez
rozwiązanie Ax+Cy=0, dla każdej kolumny y; eliminacja
kolejnych niezerowych elementów głównych jest
równoważna rozwiązaniu układu i podstawieniu,
więc końcowa macierz jest jednoznaczna. Gdy
elementy główne są ±1, zachodzą całkowite
kongruencje; przy pozostałych mogą wystąpić
ułamki, np. -3/2 dla łańcucha A2. Ani wymierne
dopełnienie, ani całkowita kongruencja
same w sobie nie stanowią dowodu geometrycznej
realizacji operacji. Zachowano historyczne
dowody dotyczące łańcuchów, A/D/E, homologii
i form splecenia brzegu. Rachunki chirurgiczne
pozostają w swojej dziedzinie; nowe treści
wyraźnie nie dowodzą istnienia dowolnych
wypełnień, kontrakcji ani klasyfikacji gładkiej.

DG-01 dwa przejścia: całkowite macierze symetryczne,
wymiary bloków, odwracalność A nad Z lub Q zgodnie
z tezą, warunki nieosobliwości dla parowań modulo Z,
wybór kolejności eliminacji, typy grafów ważonych.
S3/R3/E3: pełne nazwy, polskie elementy główne,
liczba splecenia, uporządkowanie sekcji łańcuchów,
jawne ograniczenia interpretacji geometrycznej;
nowy przykład nieunimodularnego bloku. Brak całek
w TGRF16; doprecyzowane całki zachowano w transferach.
Wszystkie lokalne i kwalifikowane odsyłacze sprawdzone
w istniejących źródłach.

Test test_tgrf16_block_elimination.py — PASS:
500 dokładnych kongruencji blokowych, 2371
dopuszczalnych kolejności eliminacji,
495 równości form splecenia (arytmetyka dokładna).
Regresje GW23 2157, GW25 1562, GW26 1761,
GW27 1433 dokładnych modeli grupowych — PASS.
Audyt historyczny GW23/25/26/27 z 25 XII
obejmuje wszystkie zachowane dowody.

Skład kumulatywny 176 stron,
SHA256 `c7955d902728bda228262de79993e1346669bab0f42558549017ffd87b4e79a9`.
Strony 154–176 sprawdzone wizualnie, w tym 169
w powiększeniu; końcowa zmiana nazwy elementu
głównego potwierdzona w tekście PDF.
Bez ostrzeżeń i przepełnień, 15 łagodnych
underfull (12 odziedziczonych). Bez cząstkowej
wysyłki PDF. W archiwalnych transferach zachowujemy
historyczne białe znaki w źródłach.
W źródle rozdziału usunięto jeden historyczny zwykły spacyjny koniec wiersza, bez zmiany składu.
