# AT-34 — pierwsze odczytanie stabilizacyjne sekcji 5–6 (nieczyste)

Właściciel AT-34, gałąź at-34-draft-staging, wyłącznie sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex. Wejście 169b8c0f4b11b0e26b1267b1e696e6542883fe8a, blob 3b95974cdb7154de2af3c7aed2ab76e0d9ccc2c1, po poprawkach be6ad8b2a893ecaf196c5759f9661eb9b4793a93. ITER6 5ec78e1382de87aaebc0cceadf931c8be75effbd: brak równoległego AT-34 w sprawdzanych ścieżkach; AGENTS.md i dokumenty DK-01/pilotażu bez zmian. Bloby KAT-23, KAT-24, AT-12, AT-13, AT-33 zgodne. Odczytano KAT-24 cat:lem:total-acyclic (9cde627131db132316eaf3b358343638bbdfbed8), KAT-23 cat:ex:enough-projectives-mod, cat:thm:enough-injectives-mod (de7fcd06f5b70959f6e1a20e8a56da4feb2bf598; lokalizacja i tezy), AT-12 thm:serre-general-v6 (de5f8ed4ad6ecc3835f94fc97daeb4fb86141844; pełna teza i dowód). Wcześniejszy odczyt Weibela 6.8.2–6.8.3 zachowano; nie wykonywano nowego odczytu PDF. Dwie istotne luki: transponowanie kompleksów podwójnych przy zastosowaniu lematu obejmującego wprost tylko jedną oś (dodano sprawdzenie znaków), oraz odsyłacz do Serre'a bez ograniczenia wymiaru bazy i typu włókien (jawnie ograniczono zakres). LHS nadal wynik zewnętrzny, nie pełny dowód Grothendiecka.

## Mapa odczytu (linie wejścia)
ID | Linie | Jednostka | R3 | S3 | Uzasadnienie
---|---|---|---|---|---|---
U24 | 1039–1046 | Kontekst sekcji 5 | PASS | defekt | Jawny zakres H,G,R,S,M i stopni.
U25 | 1048–1103 | Restrykcja i porównanie rezolucji | PASS | PASS | Rozkład warstw, wolność po ograniczeniu, równoważenie, naturalne porównania; zachowano tekst, wpływ U24 do uzgodnienia.
U26 | 1105–1134 | Indukcja i koindukcja | PASS | defekt | Typy modułów i działania poprawne; doprecyzowano kwantyfikację.
U27 | 1136–1188 | Sprzężenia | PASS | defekt | Obie ewaluacje, odwrotności, płaskość i rzutowość poprawne; naturalność w A,B.
U28 | 1190–1236 | Shapiro | PASS | defekt | Tensor i Hom zachowują relacje, różniczki i naturalność; wskazano H i A.
U29 | 1238–1262 | Ind/Coind przy skończonym indeksie | defekt | defekt | Poprawny wzór izomorfizmu, brak uzasadnienia ogólnego braku izomorfizmu przy nieskończonym indeksie; kontrprzypadek i typ A.
U30 | 1264–1346 | Transfer | PASS | defekt | Permutacje warstw, niezależność reprezentantów, równoważenie, oba złożenia i naturalność poprawne; typy operatorów.
U31 | 1348–1361 | Anihilacja przez rząd grupy | PASS | defekt | Podgrupa trywialna; jawny moduł.
U32 | 1363–1370 | Kontekst sekcji 6 | PASS | defekt | Zakres N,K,π,M oraz P,Q.
U33 | 1372–1438 | Działanie ilorazu | PASS | defekt | Normalność, faktoryzacja działania, naturalność i stopień 0 poprawne; typy argumentów.
U34 | 1440–1482 | Rozkład funktorów | PASS | defekt | Dokładność inflacji i oba sprzężenia poprawne; typ B.
U35 | 1484–1513 | LHS (wynik zewnętrzny) | PASS | defekt | Wersje zgodne z wcześniej sprawdzonym Weibel 6.8.2; typ różniczek i naturalność.
U36 | 1515–1631 | Hipotezy i kompleksy podwójne | defekt | defekt | Lemat KAT-24 wprost obejmuje wiersze hom. i kolumny kohom.; potrzebna transpozycja z (-1)^ij. Właściwe odsyłacze istnienia rezolucji i typy.
U37 | 1633–1678 | Mapy brzegowe | PASS | defekt | Inflacja, koinflacja i restrykcja poprawne; typy faktoryzacji i konflikt q.
U38 | 1680–1768 | Ciągi pięciowyrazowe | PASS | defekt | Możliwe różniczki i filtracje poprawne; jawny kontekst.
U39 | 1770–1802 | Kontekst Serre'a | defekt | defekt | AT-12 ma hipotezę skończeniewymiarowej bazy; nie stosować ogólnie. Słaby typ włókna i typ π0.

Odczytano 16 jednostek, 7 dowodów; 1 jednostka bez zmian (U25), 15 z poprawkami, w tym U29/U36/U39 z defektem R3. Kontrola U25 dotyczy wejścia, po zmianie kontekstu U24 wymaga uzgodnienia wpływu. Oceny dotyczą wejścia, nie automatycznego PASS po poprawkach. Kontrprzypadek w U29 wymaga osobnego odbioru rachunków/przykładów 1+1 w zakresie nowego argumentu; nie dodano osobnego środowiska przykładu.

## Poprawki (27 podmian)
1. U24: jawny zakres wspólnego kontekstu.
2. U26: wskazanie ustalonego kontekstu.
3. U26: kwantyfikacja koindukcji.
4. U27: określenie naturalności.
5. U28: zakres lematu Shapiro.
6. U29: jawny moduł współczynników.
7. U29: uzasadnienie twierdzenia o braku izomorfizmu w ogólności przez kontrprzypadek.
8. U30: jawny stopień i odsyłacz do map.
9. U30: typy operatorów kohomologicznych i rezolucje.
10. U30: typ operatora homologicznego; pozostały zapis U oznacza rodzinę U_n.
11. U30: konwencja rodzin operatorów.
12. U31: hipoteza współczynników.
13. U32: jawny kontekst całej sekcji i rezolucje.
14. U33: typy działania na Hom.
15. U33: zakres działania na tensorach.
16. U34: typ obiektu inflacji.
17. U35: zakres stron, typy różniczek i naturalność.
18. U36: właściwe twierdzenia o istnieniu rezolucji oraz dokładność funktorów złożenia.
19. U36: związanie P.
20. U36: jawna transpozycja totalizacji z kontrolą znaków; lemat źródłowy obejmuje wiersze.
21. U36: transpozycja w wersji kołańcuchowej.
22. U37: ustalenie obu stopni.
23. U37: jawny typ restrykcji brzegowej.
24. U37: typ faktoryzacji i usunięcie konfliktu q jako stopnia i łańcucha.
25. U38: jawne dziedziczenie hipotez.
26. U39: poprawne typy niskich stopni ciągu homotopii.
27. U39: ograniczenie AT-12 do rzeczywistych hipotez; słaba równoważność i jawny status LHS.

Zachowano wszystkie 51 etykiet i 22 dowody, sekcje 1–4 i 7 identyczne znakowo. Bez wykonawczego CLI, formalnego manifestu P2, CI/PDF, integracji i statusów rejestrowych. Następnie ukierunkowany odczyt 15 zmienionych jednostek i uzgodnienie kontekstu U25, w szczególności transpozycji i zależności Serre'a; potem sekcja 7. DK-01 i odbiór rachunków otwarte.
