# ALG-17 — pierwszy odczyt stabilizacyjny, sekcje 9–12

Data: 2026-12-05. Szkic: drafts/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex.

Wejście: 09f1bcd46478dc078f2fb181a03e7ffca82d27dc. Wyjście: c18d96a9dfd128e16349a5e46104fa029b7f51c4 (commit e32852c419fa67848883c84ac171bd4c59157086).

## Zakres i ustalenia
- Sekcja 9 (5 dowodów, 1 przykład): różniczka i homotopia Koszula, dołączenie elementu, kryterium regularności, permutacje, samodualność. Sprawdzono znaki usuwania czynników, przypadek powtórzonego czynnika w homotopii, mapę łączącą oraz znaki c_{i+1}=(-1)^i c_i. W przykładzie zweryfikowano cykl (-y,x) i niemożność bycia brzegiem.
- Sekcja 10 (2 dowody, 1 przykład): przecięcia zupełne w przyjętym sensie ilorazu pierścienia regularnego, CM i wymiar, hiperpowierzchnie. Długość cztery i Ext dla punktu niezredukowanego poprawne. Nie rozszerzano definicji na uzupełnienia.
- Sekcja 11 (6 dowodów, 2 przykłady): S1 i Ass, kryterium zredukowania, przecięcie lokalizacji S2, głębokość normalnej dziedziny, pełne kryterium normalności oraz zastosowanie do CM. Sprawdzono argument z pierwszym anihilatorem i regularnym mianownikiem, całkowity pierścień ułamków, konstrukcję ortogonalnych idempotentów i lokalność. Przykład dwóch płaszczyzn: opis przez pary, R1, dokładny ciąg i obliczenie głębokości przez Ext. Przykład węzła: CM i brak R1.
- Sekcja 12 (2 dowody): zmiana pierścienia dla Ext po redukcji regularnej, niezmienniczość typu. Sprawdzono obliczenie Ext_A(B,M), injektywność Hom_A(B,I), rozszczepienie pierwszego odcinka kompleksu i przesunięcie stopni. Izomorfizmy są zgodne z działaniem pierścienia ilorazowego.

Wprowadzono 29 lokalnych poprawek i uzupełnień: jawne d_0 i przypadek pustego ciągu, rachunek znaku homotopii z powtórzonym czynnikiem, identyfikacja składników i dokładny rachunek samodualności, uzasadnienia niezerowości ilorazów, zakres definicji hiperpowierzchni, jawna definicja normalnego schematu, doprecyzowanie anihilatorów i całkowitego pierścienia ułamków, brakujące oznaczenia K oraz m i ciało reszt, rachunek idempotentów, injektywność i A-liniowość w przykładzie dwóch płaszczyzn, uzasadnienie działania B i wzajemnej odwrotności map Hom oraz odsyłacze.

Zweryfikowano wszystkie dziewięć różnych celów atlasref w tej partii w źródłach ALG-15, ALG-16, CAT-24. Kontrola całego szkicu: 121 unikalnych etykiet, 113 lokalnych odsyłaczy, środowiska begin/end zbilansowane. Nie stwierdzono cyklu w sprawdzonych łańcuchach dowodowych. Bez kompilacji.

## Status
Partia: 15 dowodów i 4 bloki przykładowe, pierwszy odczyt po poprawkach. Narastająco: 12/17 sekcji, 56/70 dowodów, 12/16 bloków przykładowych; 64 lokalne poprawki w pierwszym odczycie. Stabilizacja czysta 0/2. E3/DG-01 formalnie otwarte. Następna partia: sekcje 13–17.
