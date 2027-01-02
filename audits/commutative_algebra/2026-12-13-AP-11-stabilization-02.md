# AP-11 — druga stabilizacja (partia 04, 13.12.2026)

AP-owner; źródło 0d021ec04cc28b1ba958ee50b3c94457f36ed92a, blob ea461bc46df2ee3918db1955a1c3111c77b18405, drafts/pl/commutative_algebra/11-bazy-groebnera-i-twierdzenie-buchbergera.tex. Zgodność z pierwszym czystym odczytem potwierdzona. Odrębny ponowny odczyt pełnego źródła wiersze 1–488, bez zmian. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01 i DK-01 bez zmian względem partii 03.

| Jednostka (prefiks ap:) | R3 | S3 | Kontrola w drugim odczycie |
|---|---|---|---|
| def:monomial-order | PASS | PASS | 14–35: iloraz określony tylko przy podzielności, relacja ścisła i jej domknięcie zwrotne odróżnione |
| lem:lex-order | PASS | PASS | 37–71: niepustość rodziny przy kolejnych minimach, skończona liczba współrzędnych, translacja zachowuje pierwszy indeks różnicy |
| def:leading-data | PASS | PASS | 80–102: wszystkie trzy oznaczenia tylko dla niezerowych wielomianów, współczynnik należy do ciała i jest niezerowy |
| lem:leading-product | PASS | PASS | 104–124: dowolna para poza parą wiodącą daje ściśle mniejszy iloczyn; nie ma kasowania współczynnika wiodącego |
| def:initial-ideal | PASS | PASS | 127–141: dowolny (także nieskończony) zbiór generatorów, sumy skończone, pusta rodzina |
| lem:monomial-membership | PASS | PASS | 143–161: rozwinięcie współczynników i zebranie wyrazów zachowuje warunek podzielności; w odwrotnym kierunku skończony wybór dzielników |
| def:groebner-basis | PASS | PASS | 163–176: G zawarty w I, więc jedno zawieranie ideałów automatyczne, drugie wynika z kryterium podzielności; I=0 |
| thm:groebner-existence | PASS | PASS | 178–196: generatory ideału wiodącego nie muszą być jednomianami, ale ich skończone przedstawienia dają skończony wybór właściwych elementów I |
| thm:multivariate-division | PASS | PASS | 199–264: w obu gałęziach zachowany niezmiennik; LC dzielnika niezerowe; spadek LM nie wymaga spadku stopnia całkowitego; sumowanie redukcji zachowuje ograniczenie każdego q_i g_i; deterministyczność nie oznacza ogólnej jednoznaczności przedstawienia |
| thm:groebner-normal-form | PASS | PASS | 266–291: przynależność r do I tylko przy f w I; dowolne dwie reszty mają różnicę w I również dla f spoza I; żaden jednomian różnicy nie jest redukowalny |
| def:s-polynomial | PASS | PASS | 294–313: maksimum współrzędnych zapewnia NWW względem podzielności, a nie porządku jednomianowego; normalizacja usuwa najwyższy wyraz |
| thm:buchberger-criterion | PASS | PASS | 315–417: ścisłość LM(a_ijk g_k) < L_ij pochodzi z ograniczenia dzielenia oraz LM(S) < L_ij; przy S=0 współczynniki zerowe; minimalne M istnieje bez ograniczenia liczby przedstawień; b_l niezerowe i suma zero, tożsamość z H_1 bez dzielenia przez sumę; L dzieli M, przeniesienie nierówności przez mnożenie, indeksy powtórzone i odwrócone obsłużone; nowe przedstawienie niepuste bo f niezerowy; oba kierunki i s=0 |
| thm:buchberger-algorithm | PASS | PASS | 420–488: dopisywanie tylko r w I, nigdy zero, LM(r) nie należy do J na mocy lematu o przynależności, ścisły wzrost J i ACC; po ostatnim dopisaniu skończona liczba par, kryterium stosuje się do całej końcowej listy; efektywność wymaga działań na reprezentacjach K i porównania porządku, nie zakłada ich dla dowolnego K |

Tekst ciągły 7–12, 73–78: wspólny kontekst i brak nieskończonego spadku sprawdzone. 13/13 R3 i S3, 8/8 dowodów, 2/2 czyste odczyty; nie ma przykładów ani osobnych rachunków o charakterze przykładów. Brak koniecznych poprawek.

Zależności na gałęzi szkicu oraz bieżącej ITER6 ponownie zgodne: AA-11 b8c48771938d580e89fa2ee156f26ee61efec402, AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9; cele aa:def:multi-polynomial, aa:wn:hilbert-finite-vars, aa:tw:noetherian-acc po jednym wystąpieniu. Statyczna kontrola tekstu: 14 unikalnych etykiet, 9 lokalnych ref bez braków, zagnieżdżenie środowisk bez defektów. Odczyt ręczny i skan tekstowy, nie wykonano CLI, produkcyjnego resolvera ani kompilacji.

Następnie odrębny sceptyczny odbiór 13 jednostek i 8 dowodów, aktywacja dopiero po nim oraz uzgodnieniu bazy. Nie zmieniano donorów, mastera, źródła TeX ani rejestrów formalnych. E3/DG-01, CI/PDF i resolver pozostają otwarte. Bez ponawiania AP-10.
