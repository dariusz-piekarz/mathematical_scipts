# RTPC-17 — odczyt stabilizacyjny delty 1 (13.12.2026)

Przydział: RTPC-17, kontynuacja po partii 6. Baza b22e6dc1e11eefbe194ea7a29eb35425e558dce0; wejściowy blob 55d00f150f60db2927552c07be9aa06f6a511638, po lokalnych korektach ba1ae6c5509691c95182ea089fcc7718714a2078. Odczyt standardów AGENTS, DK-01, DG-01 i E3 oraz raportów partii 1–6. Zachowano wszystkie etykiety, odsyłacze i środowiska; brak nowych jednostek. Nie zmieniano AM2 ani innych rozdziałów.

## Rozliczenie historycznej stabilizacji

AF-14: audits/functional_analysis/14-audyt-24.md oraz 14-audyt-25.md dokumentują odrębne czyste odczyty 1/2 i 2/2 na blobie 49b8c98236e924281d4b7ee756bbe6213025f165 (15 dowodów, 10 przykładów, 36 etykiet). Nie potwierdzono odrębnego sceptycznego odczytu. Bezpośrednio pobrano blob i zestawiono środowiska wraz z dołączonymi dowodami: 37 historycznych, 47 bieżących środowisk teoretycznych/przykładowych/uwag, 24 dowody i 11 przykładów. Porównanie po usunięciu deklaracji label i normalizacji białych znaków wykazało tekstową zgodność 8 etykietowanych jednostek: def:directional14, def:gateaux14, rem:completeness14, rem:quantifiers14, prop:chain-fails14, thm:l1-gateaux14, ex:quadratic14, ex:derivative-noncontinuous14. Nie oznacza to automatycznej zgodności kontekstu; trzy ostatnie z tej listy z wyjątkiem thm:l1-gateaux14 wymagają lokalnych uzupełnień opisanych niżej (prop:chain-fails14, ex:quadratic14, ex:derivative-noncontinuous14). Nie ponawiać historycznych obliczeń bez przyczyny. Cztery bloki AM2-15 mają odrębny dowód przejęcia z partii 1, kolejne adaptacje z partii 2–4 wymagają odczytu tylko delty i zgodności kontraktów.

## Odczyt po partii 6

- rtpc:prop:directional-homogeneity: R3/S3 czysty — jawny kontekst i kwantyfikacja, przypadek skalaru 0, przyrosty z otoczenia Lipschitza; granica daje oszacowanie bez addytywności.
- ex:directional-discontinuous14: R3/S3 czysty — dziedzina, dodatni mianownik poza zerem, granice w kierunkach, nieciągłość po krzywej; zachowano historyczne rachunki.
- ex:nonlinear-directional14: R3/S3 czysty — obie granice jednostronne, kierunek 0, jawny iloraz q i odróżnienie jednorodności od addytywności; zachowano historyczny rachunek.
- Norma operatorowa: konieczna lokalna korekta kontekstu, by notacja L(E,F) obejmowała również późniejszy zespolony przypadek Hilberta, z rozróżnieniem ciała skalarów; warunek E=0 zachowany.

## Dalsze konieczne korekty wykryte w odczycie (nie jest to pełny czysty odczyt)

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| prop:chain-fails14 | dopowiedzenie ciągłości f poza zerem | typ krzywej | jawny niezerowy mianownik i gładka krzywa |
| ex:quadratic14 | brak weryfikacji oszacowania wymaganego przez regułę dwuliniową | typ Phi i kierunków | lokalne oszacowanie przez skalowanie obu argumentów, identyczności i wzór reszty |
| ex:derivative-noncontinuous14 | rachunek zachowany | typ funkcji, indeks ciągu | jawne f:R→R i n≥1 |
| prop:complex-real14 | rachunek zachowany | podmiot f | doprecyzowanie zdania |
| ex:complex-nonholomorphic14 | jawne uzasadnienie reszty | typ q:C→C | rozwinięcie kwadratu modułu, bez zmiany wyniku |
| def:weak-curve-derivative14 | definicje zachowane | Y' przed pierwszym użyciem | uporządkowanie definicji |
| prop:bastiani-linear14 | dowód zachowany | F' w kontekście nienormowalnym | jawne ciągłe funkcjonały R-liniowe |

Przejrzano bieżącą treść sekcji 1–9, ze szczególnym uwzględnieniem kwantyfikatorów, lokalności reszt i normy operatorowej, założeń o zupełności (całki Riemanna vs. oszacowanie przez Hahna–Banacha), twierdzenia Banacha–Steinhausa, rozróżnienia topologii słabej i słabej gwiazdkowej oraz braku jednostajności po kierunku w przykładzie Bastianiego. Nie przypisano pełnego pokrycia DK-01 ani czystego sceptycznego odbioru: konieczne korekty zerują wyłącznie dotknięte zakresy, a kontrola zgodności zależności i dowodów historycznych na poziomie jednostek pozostaje do rozliczenia. Trzy czyste lokalne odczyty partii 6 pozostają udokumentowane (jednostki bez dalszych zmian). Następnie odczyt po powyższych korektach i uzupełnienie brakującej stabilizacji, odrębny sceptyczny odbiór, aktualne CI/PDF. Nie otwierać odebranych rachunków AM2.
