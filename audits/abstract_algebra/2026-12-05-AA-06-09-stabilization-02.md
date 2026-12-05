# AA-06–09 — druga stabilizacja E i DG-01 (2026-12-05)

Snapshot 7ff965aefb9f1912ce3459a8345370001dc3d006. Wszystkie cztery źródła i zapisane zależności zgodne z pierwszą stabilizacją. Ponowna kontrola matematyczna na pełnych tekstach odczytanych w poprzednim przebiegu, potwierdzonych identycznością blobów; niezależne obliczenia oraz kontrola strukturalna i logów CI. Bez zmian TeX. 

## AA-06
Blob 0abb4bd203091b06cc089a1bcabc85576d687b4f. 11 dowodów, 8 przykładów, 3 uwagi. Sprawdzono włókna mnożenia podgrup, warunki wewnętrznego iloczynu, sprzężenia, rozszczepienie, kwadraty w Q8, argument o jednoznacznej podgrupie rzędu p w Aut(Cq), izomorfizm działań nietrywialnych oraz dowód normalności Sylowów z warunku normalizatora. Indukcja używa właściwej podgrupy K_jP_{j+1}. Niezależnie wyliczono 9261 trójek elementów modelu C7 ⋊ C3 i sprawdzono łączność. Drugi czysty odczyt 2/2.

## AA-07
Blob 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3. 35 dowodów, 7 jawnych przykładów, 10 uwag, przykłady tekstowe. Kontrola algorytmu stosu, normalnego domknięcia, obu odwrotnych map abelianizacji, prawego działania na warstwach, prefiksów drzewa, niezależności krawędzi pozadrzewowych i przykładowych baz. W Banachu–Tarskim: rozłączność A1, A2, B1, B2 także dla e; cztery faktoryzacje macierzy modulo 3, niezerowość iloczynu dla słów zredukowanych, niezmienniczość D, rozdzielający obrót spoza G, składanie z etykietami i wchłonięcie środka. Niezależnie sprawdzono cztery faktoryzacje oraz niezerowość 13120 iloczynów odpowiadających słowom długości 1–8. Drugi czysty odczyt 2/2.

## AA-08
Blob 83742f470da1914f5e7da1b8a8f7bf03bbb17f0f. 12 dowodów, 8 przykładów, 4 uwagi. Ponowna kontrola aksjomatów Z-modułu, torsji i ilorazu, rozkładu przez współczynniki Bézouta i jednoznaczności, skończonych części pierwszych, podzielności Prüfera, niewolności Z[1/2], konstrukcji i jednoznaczności tensora, naturalności oraz jądra mnożenia przez m. W 1600 parach m,n od 1 do 40 niezależnie zweryfikowano indeks mC_n równy gcd(m,n). Drugi czysty odczyt 2/2.

## AA-09
Blob ee2571b14268c5b02146afc91da7cea83eb03fa7. 19 dowodów, 7 przykładów, 2 uwagi. Kontrola formalnych różnic i działań, łączności i rozdzielności, własności uniwersalnej Z, jednostek i charakterystyki, ideałów i dobrze określonego ilorazu (także zerowego), odpowiedniości, pierwszości i maksymalności, konstrukcji współczynników CRT oraz przykładu modulo 12. Niezależnie zweryfikowano 216 par względnie pierwszych moduli 2–20 przez enumerację obrazów. Drugi czysty odczyt 2/2.

## Integracja i odbiór techniczny
- 77 dowodów, 30 jawnych przykładów, 19 uwag; 172 etykiety w AA-06–09. Wszystkie 93 zwykłe odsyłacze mają cele w AA-01–09/AA-18; brak duplikatów etykiet w sprawdzonym zbiorze i błędów zagnieżdżenia. Potwierdzono KAT-14::def:adjunction.
- Obliczenia skończone są kontrolą pomocniczą, nie zastępują dowodów.
- Algebra books validation 47522114133: PASS, 3724 testy OK, manifesty PASS, stabilizacja plików pomocniczych i kompilacja PASS. AA PDF 209 stron, artefakt 15933628100. Bramka terminologiczna 47522114125: PASS, 0 nierozstrzygniętych ze 121 kandydatów.
- Algebra split regression validation 47522114147: FAIL w globalnej suicie narzędzi (5396 testów, 3 porażki tej samej asercji historycznego FA24/DT: oczekuje literalnego |b(f,g)|\\le p(f)p(g), podczas gdy aktualny dowód zawiera pośrednie oszacowanie całką). Nie jest to błąd AA-06–09; nie zmieniano DT ani testów DT w tym audycie.
- Bez oględzin PDF i odrębnego potwierdzenia sceptycznego. E3 i DG-01 pozostają formalnie otwarte. Następnie +1 i odbiór wizualny.
