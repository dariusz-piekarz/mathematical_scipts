# TOP — teoria wymiaru, uporządkowanie GRTOP i naprawa produkcyjnego CI

Baza `89076fd7afe51142be0ad69f73fde0b6f98832a0`. Zmiany w toku pełnego odbioru.

|Rozdział|Stary blob|Nowy blob|Formalne wyniki|Dowody lokalne|Przykłady|
|---|---|---|---:|---:|---:|
|05| `4877cd39338c808f59de47d8d4778c6263e80f7e` | `d115e560b1312eaf1a9d3a2976988e5ae8435af9` | 19 | 19 | 9 |
|08| `307ab79e3bb2afe311b87c50bed580a024ef5aae` | `3d7115fd6d5e0507220bca7292de578a82894600` | 18 | 18 | 10 |
|14| `0b95d59b23396a0db7262cbfce79aeaec37bc004` | `af51748ef32f763d15193fe8404e500cb032aaec` | 11 | 11 | 5 |
|15| `f7ae2f35a15a0285c6cd9910a24addc7dc4009c8` | `1498caee59bdc49712e117baaf26f3f65f82865f` | 13 | 13 | 3 |
|17| `2753fa1220cb2fe1003f7505978f0619f6ec2798` | `92844a14e81e4043d06a27c52b63983a0d5716bb` | 13 | 13 | 2 |
|18| `81f2bbd76d84f5af3e483944a08b9b403ac8149a` | `f5f157bdaf28912b532b85ec4c90f9a777b4009f` | 11 | 12 | 4 |
|23| `24c25da4155d2217a35652f2bf39b726a3d48238` | `21d9eb1b8d462ee8367f7bf9be2f4d5186ad69e8` | 29 | 29 | 1 |
|24| `a911a22871b6d9addfb5bbe74088d130edef8eaf` | `60fab2173ea10153149a6159f4000d6bdfd0ecce` | 22 | 7 | 5 |

## TOP-23
Uogólniono definicje trzech wymiarów na przestrzenie metryzowalne; zachowano starsze zwarte Hausdorffa i dowody wymiaru kostki. Nowe, rozpisane dowody: równoważność skończonych rozdrobnionych pokryć, aproksymacji bez zer i własności przedłużania do sfer, w tym konstrukcja wypychania z wnętrz ścian sympleksu; przeliczalna suma zbiorów domkniętych przez Baire'a i Tietzego; dziedziczenie przez domknięte podprzestrzenie; równość dim=ind=Ind dla zwartych metryzowalnych (leżenie brzegu w zbiorze zer typowej funkcji i indukcja odwrotna przez sumę brzegów); wymiar zero dla metryzowalnych ośrodkowych; triangulacja produktu przez skumulowane współrzędne i shuffles, oszacowanie dim(X×Y)≤dim X+dim Y dla zwartych metryzowalnych. Pozostaje wzmocnienie pełnej równości i ew. produktu w ogólnej klasie ośrodkowej metryzowalnej, nie deklarujemy tego jako udowodnione.

## TOP-24
Porównano odpowiadające definicje, przesłanki, tezy i dowody w aktualnym GRTOP-02–05. Zachowano wszystkie 41 dawne etykiety, sformułowania i rysunek, dodano jeden nowy wynik. Dokładne pełne dowody duplikatów przeniesione na kanoniczne odsyłacze (GRTOP ma niezależne pełne dowody, nie są to zewnętrzne cytaty):
- `thm:topog24-difference` → `GRTOP-02::grtop:thm:difference`
- `prop:topog24-translations` → `GRTOP-02::grtop:prop:translations`
- `cor:topog24-homogeneous` → `GRTOP-02::grtop:cor:homogeneous`
- `lem:topog24-small-neighborhoods` → `GRTOP-02::grtop:lem:small-neighborhoods`
- `lem:topog24-closure` → `GRTOP-02::grtop:lem:closure`
- `thm:topog24-regular` → `GRTOP-02::grtop:thm:regular`
- `prop:topog24-hom-continuity` → `GRTOP-02::grtop:prop:hom-continuity`
- `thm:topog24-subgroup-closure` → `GRTOP-02::grtop:thm:subgroup-closure`
- `prop:topog24-open-closed` → `GRTOP-02::grtop:prop:open-closed`
- `prop:topog24-centralizers` → `GRTOP-02::grtop:prop:centralizers`
- `thm:topog24-open-quotient` → `GRTOP-03::grtop:prop:otwarta-projekcja-warstw`
- `thm:topog24-coset-action` → `GRTOP-03::grtop:prop:dzialanie-na-warstwach`
- `thm:topog24-coset-hausdorff` → `GRTOP-03::grtop:thm:warstwy-hausdorffa`
- `thm:topog24-isomorphism` → `GRTOP-03::grtop:thm:izomorfizm-topologiczny`
- `thm:topog24-coset-compact` → `GRTOP-04::grtop:thm:zwartosc-warstwy`
Dodatkowo GRTOP-03::grtop:thm:grupa-ilorazowa z lokalnym domkniętość↔T1, GRTOP-04::grtop:thm:skladowa-jedynki i grtop:cor:iloraz-skladowa, GRTOP-05::grtop:thm:birkhoff-kakutani z grtop:lem:metryka-lancuchowa i lokalnym wyjaśnieniem ograniczenia metryki. Zachowane lokalne dowody odrębnych własności, w szczególności homomorfizmów jednostajnie ciągłych i metryki prawostronnie niezmienniczej. Nowe zastosowanie: projekcja na przestrzeń warstw jest doskonała dokładnie przy zwartej podgrupie; w obu kierunkach zwartość, zwartość lokalna i parazwartość. Poprawiono nieaktualną informację o właścicielu miary Haara (GRTOP-07, nie ME-23). Wszystkie kwalifikowane odsyłacze docelowe zweryfikowane testem TOP-24 i odpowiednimi źródłami GRTOP. Nie zmieniano GRTOP.

## Naprawa produkcyjnego CI
Commit bazowy: 6/8 workflow SUCCESS, w tym canonical index 52211942158; FAIL General topology chapter validation 52211942274, job 161457983082, krok 63 (odsyłacz między rozdziałami niewidoczny w samodzielnym PDF TOP-08; produkcyjny skład całości był wykonany); FAIL Mathematical notation and terminology gate 52211942209, job 161457649127, 7 wystąpień embedding-context: 05, 14 i 18. Zastąpiono wyrażenia niejednoznaczne adekwatnymi (kanoniczna inkluzja/zanurzenie, uwzględnianie), nie dopisywano wyjątków do reguł. Lokalne check_math_standards: 0 unresolved / 333 candidates. Międzyrozdziałowe nowe odsyłacze w 08/15/17/18/23/24 zapisano jako atlasref z pełnymi GT-ID i zrozumiałym tekstem w samodzielnym składzie, sprawdzono dokładne docelowe etykiety. Nie usuwano odsyłaczy i nie modyfikowano bramek. Odbiór produkcyjny na nowym SHA oczekuje.

Kontrole lokalne: TOP-23, TOP-24, global audit (26 rozdziałów, 901 etykiet, 325 lokalnych odsyłaczy, 361 lokalnych środowisk dowodu, 27 rysunków), cross dependencies i wszystkie nowe kwalifikowane GT odsyłacze, standardy globalne i chart PASS. Pełny lokalny skład 220 stron/520 linków, jak poprzednio robocza preambuła bez zmian repo. Nowe źródła nadal in_progress; ostatnie formalne wyniki, mapy dowodów, pełny DG-01/E3/S3/R3 i PDF produkcyjny wymagają odbioru.
