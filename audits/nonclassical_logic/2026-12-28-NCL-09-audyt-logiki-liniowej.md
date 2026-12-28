# NCL-09 — logika liniowa: odbiór źródłowy

- Wejście: `a6aab0cf8258241feba82c0492670677bd2f6ae0`.
- Wyjście: `7c4417d36e8ffbd39ea253cc93f9c30fe58c0496`.
- Przeczytano wszystkie 32 pierwotne dowody wraz z deklarowanym zewnętrznym twierdzeniem o sieciach; po uzupełnieniach 36 dowodów, 11 przykładów.
- M: sprawdzono negację, identyczność w MLL/MALL z eksponentami, bilans atomowy, wszystkie przypadki eliminacji cięcia w MLL i MALL, pełną eliminację cięcia z eksponentami w tym pomocniczą indukcję wielocięcia, poprawność i pełność semantyki kategorialnej IMLL, gwiazdkowo-autonomiczną poprawność MLL i pełnego rachunku, komonadę, komonoidy i promocję.
- Uzupełnienia: explicite przenoszenie cięcia przez niegłówne wystąpienia w MLL; dobrze ufundowana główna indukcja dla eksponentów i zachowanie wszystkich krotności przy kontrakcji; brak naturalnego usuwania wektorów; pełny dowód kontrawariantnej równoważności dualności i naturalności podwójnej dualizacji; liczbowy warunek sieci; dowód sekwencjalizacji przez rozcinający tensor, wszystkie przypadki bazowe i indukcyjne oraz zachowanie kryterium w obu składowych. Jedyny zewnętrzny wkład do ostatniego dowodu oznaczono precyzyjnie: lemat o rozcinającym tensorze, O. Laurent (2026), Mathematical Structures in Computer Science 36, e36, lemat 21, DOI 10.1017/S0960129526100723 (przypadek bez jednostki i cięcia). Jego treść i zgodność modelu grafu zweryfikowano z publikacją. Nie twierdzimy, że udowodniono ten lemat w rozdziale.
- DG-01: typy ewaluacji i transpozycji, kolejność i symetrie tensorów, dwukrotna dualność, zakres semantyki kategorii przestrzeni wektorowych vs skończenie wymiarowe, ograniczenia deklarowanych pełności, puste konteksty, określenie wyróżnionego wystąpienia, bok promocji.
- E3/S3/R3: poprawiono stary odsyłacz CAT-19–21 na aktualny KAT, mapy liniowe na odwzorowania liniowe, różnowartościowość i formę indukcji. 35/35 odsyłaczy rozstrzygnięte, 64 etykiety, parser bez ostrzeżeń; standardy 0/329 usterek, terminologia 0 naruszeń.
- Kontrole uzupełniające: sieci, przełączenia i rozcinanie, zachowanie krotności wielocięcia; 36/36 testów NCL.
- Odbiór lokalny źródła: PASS; globalny techniczny i PDF po domknięciu tomu.
