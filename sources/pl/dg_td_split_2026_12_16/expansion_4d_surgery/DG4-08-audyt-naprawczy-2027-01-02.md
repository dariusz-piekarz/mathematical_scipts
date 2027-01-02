# DG4-08 — audyt naprawczy, etap 119 (02.01.2027)

- Migawka odczytu: `d95205e789fdd636793e8dbf918bddff3a24a70e` (źródła zależności przypięte do tej migawki); podstawa zapisu po sprawdzeniu zmian równoległych.
- Kandydat istniejący, wejście `b0a59202372a419ed869e2b4fe341b055310c229` (573 wiersze); wyjście `87595724cc85968fc43330763141b5556e262947` (783 wiersze).
- Rozliczenie wcześniejszego złożenia: [etap 104](DG4-08-R34-R28-zlozenie-2027-01-01.md), etap 105 (fizyczne cele DG4-05). Audyt dotyczy istniejącego rozdziału, nie tworzenia nowego. Właściciel szczegółowego indeksu ASD pozostaje DG4-08, ogólnego wzoru lokalnego i sygnatury DG4-05, pakietu analitycznego dla diagonalizacji TD4-07.
- Niezależna decyzja użytkownika: [plan DG-13](../../../../docs/pl/plan_geometrii_i_topologii_rozniczkowej.md); commit `c9277295dcaa643f468e6b088b60a66277da192a`. Ogólna teoria koneksji głównych po DG-10–12 i przed DG-14; DG4-07 zamrożony, późniejsze przeadresowanie dopiero po odbiorze DG-13, bez tworzenia fikcyjnych etykiet.

## Odczyt naprawczy

| Wejściowy zakres | Rozliczenie i naprawa |
|---|---|
| 1–23 (kontekst, moduli) | Ujednolicono terminologię z DG4-07: koneksja, wiązka sprzężona, cofnięcie, jednospójność. Jawna wiązka stowarzyszona i działanie cechowania; wykazano równoważność redukowalności z istnieniem równoległej podwiązki liniowej, rozróżniono centrum i stabilizator. |
| 24–67 (operator deformacji) | Typ różniczki i sprzężenia, metryka algebry Liego i L², różniczkowanie krzywej cechowań, warunek Coulomba jako ortogonalność do kierunków cechowania. Fredholmowskie uzupełnienia i regularność eliptyczna jawnie przyjęte jako zewnętrzne fakty; oczekiwany wymiar różny od faktycznej gładkości. |
| 68–183 (symbol, identyfikacja indeksowa) | Dodatnia kobaza, znak kontrakcji, rangi 12, symbol jako operacja tensorowa z identycznością. Uzupełniono test normalizacji hermitowskiej identyfikacji Clifforda. **Istotna luka:** sam równy symbol nie wystarcza do zastosowania lematu DG4-05 o lokalnym indeksie. Wskazano globalny stopniowany moduł form, `Spin(4)`-ekwiwariancję, działanie centralnego znaku i zgodną koneksję hermitowską z koneksji Levi-Civity i A. Operator Diraca z tą koneksją ma zadany symbol; różnica rzędu zero jest zwartym zaburzeniem na H¹→L². Dopiero do tego operatora stosujemy lokalny wzór indeksowy DG4-05 i argument superśladu, również bez struktury spinowej. |
| 185–259 (klasy i znaki) | W niespinowym przypadku charakter lokalnych półspinorów jest formalnym wyrażeniem Chern–Weila, nie charakterem nieistniejącej globalnej wiązki. Wskazano formalne pierwiastki, jawnie wyliczono c₂ kompleksyfikacji ad P ze składników wag. Poprzedni rachunek stopnia cztery, znak chiralii i wzór liczbowy pozostają niezmienione. |
| 261–309 (kompleks, przykład S⁴) | d_A⁺d_A=[F_A⁺,·] jest zerem dla każdej ASD, także redukowalnej; wykazano równoważność H⁰=0 i nieredukowalności dla SU(2). Zanik H² jest wystarczającym warunkiem regularności w lokalnym przekroju, nie koniecznym warunkiem wszelkiej gładkości. W przykładzie płaskim rozróżniono jeden skalarny składnik i trzy rzeczywiste składniki ad P, typ pary sprzężonej i zanik harmonicznych form. |
| 311–384 (od indeksu do regularności) | Typ kompleksu i dokładność ciągu symboli, laplasjany, harmoniczni przedstawiciele i jawne rozłożenie kojądra przez ortogonalność. Wskazano argument surjektywności na przekroju Coulomba, przy H²=0 i zewnętrznych twierdzeniach o przekroju/Sobolewie. Zachowanie indeksu i zgodność po perturbacji są przedmiotem pakietu, nie wnioskiem z dowolnej perturbacji. |
| 386–450 (redukcje) | Istnienie linii o zadanym c₁, brak torsji, przejście od klasyfikacji topologicznej do gładkiej i kanoniczna trywializacja wyznacznika. Konstrukcja unitarnej koneksji o harmonicznej krzywiźnie z dokładnej różnicy, wyczerpanie wszystkich redukcji nieperturbowanych i jednoznaczność modulo cechowanie oraz znak. Wykazano skończoność licznika. Stabilizator dokładnie U(1) przy k=1; rozkład diagonalny/pozadiagonalny i działanie z wagą ±2. Jawny iloraz sfery i stożka przez fazę, ale model analityczny po perturbacji pozostaje zewnętrzny. |
| 452–497 (bąblowanie) | Wykazano słabą zbieżność miar energii euklidesowego modelu do masy 8π² w punkcie przez podstawienie y=λz i zbieżność zdominowaną, bez deklarowania globalnej rodziny ASD z samego modelu. Płaska granica resztkowa na jednospójnym X jest jednoznaczna przez transport równoległy, a warstwa X jest jedyną możliwą; realizacja i kołnierz wymagają twierdzenia o wklejaniu. |
| 499–573 (tabela, źródła) | Tabela i odsyłacze do prac zachowane; odróżniono zwartość nadkrytycznych Lᵖ od koncentracji w krytycznym L². Pakiet regularności, usuwania osobliwości, zwartości, kołnierza i orientacji pozostaje zewnętrzny; nie przypisano twierdzeniom nowych dowodów. |

56 lokalnych operacji redakcyjnych (w tym zamiany terminologiczne; nie 56 odrębnych defektów), pełny odczyt naprawczy. Bez nowych formalnych twierdzeń, przykładów i rysunków, bez ponawiania zaakceptowanych rachunków w osobnym DG4-07 lub DG4-05. Następny odczyt E3/DG-01 musi skontrolować dowód i nowo uzupełnione argumenty, następnie DK-01 (S3/R3). Nie jest to formalny odbiór.

## Sprawdzenia delty

88 dokładnych asercji symbolicznych (SymPy, bez tolerancji numerycznej): normalizacja hermitowska obu identyfikacji, projekcja chiralii i równość symbolu na parach wektorów bazy, norma i dokładność symbolu dla dziewięciu niezerowych kowektorów, znoszenie centralnego znaku, działanie diagonalnych faz na składowych sprzężonych, tożsamość kwadratu różniczki kowariantnej dla formalnych macierzy oraz dokładne przeskalowanie gęstości BPST (bez powtarzania odebranej całki energii). PASS. Kontrole te są pomocnicze, nie zastępują dowodów.

10/10 etykiet zachowanych unikatowo; 6/6 lokalnych i 19/19 kwalifikowanych wystąpień z zachowanymi multizbiorami. 1/1 twierdzenie, 1/1 proof, 1/1 przykład, 1/1 tabela zachowane; brak TikZ. Bilans nawiasów i stos środowisk PASS. Izolowane funkcje skanerów standardów, terminologii i map (self-test w dwóch dostępnych skanerach): 0 naruszeń. Kontrola `qquad` i whitespace PASS. Nie uruchomiono produkcyjnego resolvera ani właściwego CI/PDF.

## Zależności

| Cel kwalifikowany | Blob źródła | Stan |
|---|---|---|
| `DG4-07::def:donaldson-asd` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `DG4-07::eq:donaldson-c2` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `TOP-11::ch:przeciecia-dualnosc-klasy` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` | etykieta w fizycznym źródle |
| `TD4-07::thm:donaldson-moduli-packet` | `9806ce8fa982dc658671823d89bfcf7762fab04a` | etykieta w fizycznym źródle |
| `DG4-01::sec:hodge-four-manifolds` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | etykieta w fizycznym źródle |
| `DG4-07::prz:donaldson-bpst` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `DG4-04::ch:dg4-spinc` | `cdd650cc49491876114c22e086c9ba656504ceb3` | etykieta w fizycznym źródle |
| `DG4-01::sec:hodge-four-manifolds` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | etykieta w fizycznym źródle |
| `DG4-05::lem:hodge-local-index` | `7a068fc896348b25129a25b09a16d33fa66d7b47` | etykieta w fizycznym źródle |
| `DG4-05::eq:hodge-twisted-dirac-index` | `7a068fc896348b25129a25b09a16d33fa66d7b47` | etykieta w fizycznym źródle |
| `DG4-05::thm:hodge-signature-index` | `7a068fc896348b25129a25b09a16d33fa66d7b47` | etykieta w fizycznym źródle |
| `DG-14::prop:euler-identification-26` | `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwalne R27, etykieta obecna; resolver otwarty |
| `DG4-07::prz:donaldson-bpst` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `DG4-07::prz:donaldson-bpst` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `TD4-07::thm:donaldson-moduli-packet` | `9806ce8fa982dc658671823d89bfcf7762fab04a` | etykieta w fizycznym źródle |
| `TOP-13::thm:BG-general-v6` | `baa937f791cd4c54ee310d1b652bb2758e280c6f` | etykieta w fizycznym źródle |
| `TD4-07::thm:donaldson-moduli-packet` | `9806ce8fa982dc658671823d89bfcf7762fab04a` | etykieta w fizycznym źródle |
| `DG4-07::prop:donaldson-energy` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |
| `DG4-07::prz:donaldson-bpst` | `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` | etykieta w fizycznym źródle |

8/8 unikatowych blobów zależności rozliczonych, 18/19 wystąpień fizycznych i 1 archiwalne. Zmiany od etapu złożenia: DG4-05 i DG4-07 mają aktualne kandydaty po odbiorach izolowanych, więc skontrolowano wykorzystane sformułowania na aktualnych wejściach. Zależność archiwalna DG-14 nadal otwarta centralnie, nie podmieniono jej bez istniejącego celu.

3/3 znanych przychodzących odsyłaczy źródłowo: dwa wystąpienia TD4-07 (blob `9806ce8fa982dc658671823d89bfcf7762fab04a`, cel `eq:donaldson-expected-dimension`) i jedno DG4-05 (blob `7a068fc896348b25129a25b09a16d33fa66d7b47`, cel `thm:hodge-asd-index`). Bez zmian w tych rozdziałach ani w mapie etapu 98.

**Następnie: etap 120 — jeden wspólny E3/DG-01 DG4-08**, a po nim S3/R3 i izolowany odbiór techniczny. Formalne bramki, produkcyjny resolver, CI/PDF oraz aktywacja pozostają otwarte. Nie publikowano PDF i nie zmieniano formalnych rejestrów.
