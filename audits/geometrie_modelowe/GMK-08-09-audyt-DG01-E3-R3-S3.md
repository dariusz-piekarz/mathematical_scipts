# GMK: odbiór sekcji 8.1–9.6
Baza draft/geometrie-modelowe: 3fcf3fcbb558db75a03433a5d7ae45999ffc9183. Data 22.12.2026.
Każdą sekcję przejrzano w pełnych odrębnych odczytach DG-01/E3 oraz R3/S3, z naprawą i lokalną rewalidacją zmienionych jednostek. Zakres obejmuje tekst, figury i przykłady; prostych przykładów nie rozbudowywano bez potrzeby. Statusy merytoryczne, nie produkcyjne CI.

| Sekcja | DG-01 | E3 | R3 | S3 | Pokrycie i naprawy |
|---|---|---|---|---|---|
| 8.1 | PASS | PASS | PASS | PASS | Ceva wewnętrzna, przecięcia i rozcięcia przez półpłaszczyzny, dodatnie proporcje pól, odwrotność i jednoznaczność stosunku; figura. |
| 8.2 | PASS | PASS | PASS | PASS | Długości skierowane, ogólny zakres lematu pomocniczego, Menelaos ze znakami, przypadek równoległy, odwrotność, figura. |
| 8.3 | PASS | PASS | PASS | PASS | Pełna Ceva, współczynniki afiniczne, niezależność od początku, kierunki i równoległość różnych prostych, przykład. |
| 8.4 | PASS | PASS | PASS | PASS | Środkowe, dwusieczne, symediany; proporcje, odróżnienie prostej od półprostej, współpękowość. |
| 8.5 | PASS | PASS | PASS | PASS | Jednokładność, prosta Eulera i okrąg dziewięciu punktów; punkty pokrywające się; współczynnik a skala, rysunek. |
| 9.1 | PASS | PASS | PASS | PASS | Wielokąt prosty, Jordan i sektory, wypukłość, podpory, przecięcie przekątnych, liczba przekątnych; dwa panele. |
| 9.2 | PASS | PASS | PASS | PASS | Triangulacja prostych wielokątów, parzystość, wierzchołki współliniowe, wewnętrzność i rozłączność przekątnych, wachlarz, suma kątów (również >180 stopni) i pól; ilustracje. |
| 9.3 | PASS | PASS | PASS | PASS | Równoległobok, prostokąt, romb, deltoid i trapez, odcinek środkowy, równoramienność, przypadki zerowych rzutów, wszystkie rysunki (poprawiona symetria rombu). |
| 9.4 | PASS | PASS | PASS | PASS | Pole przez przekątne także z kątem półpełnym, jednakowe boki nie wyznaczają pola, Varignon, afiniczne uzasadnienie niezdegenerowania, oba rysunki. |
| 9.5 | PASS | PASS | PASS | PASS | Foremność, orientacja, obrót, okręgi wspólnego środka, promienie i pole, konstrukcja na okręgu, dwa przykłady i figura. |
| 9.6 | PASS | PASS | PASS | PASS | Wzór Gaussa: determinant, orientacja względna do układu, incydencje, znoszenie przekątnych i cykl brzegu; przeliczony przykład i figura. |

Bloby po odbiorze treści: GMK-08 b9230e53a68348727bdb5051c709053c231bcc58; GMK-09 43b54ed15895e68e662b17db65236fe2b7da5d64. Odbiory delty: 8.1 910fbe8c…, 8.2 fa0b3520…, 8.3 23d9d4ec…, 8.4 cb2bc86a…, 8.5 b9230e53…; 9.1 007b2e12…, 9.2 dffaa20e…, 9.3 06029260…, 9.4 62b13aa8…, 9.5 94b489af…, 9.6 43b54ed1…. Kolejne edycje sekcji nie zmieniają wcześniej odebranych jednostek.

## Odbiór techniczny lokalny
Po odbiorze treści przesunięto wyłącznie układ sekcji i podpisy rysunku równoległoboku/rombu, aby usunąć strony z samą ilustracją i zbyt blisko położone napisy. Końcowe bloby GMK-08: 9707599c979fb3742a047c5e9657b484f576d815, GMK-09: e2059918c4bd3d1ffcd20993b0998c7a19f34f2e. Sześć przebiegów wynikało z dwóch prób korekty typografii i aktualizacji spisu treści (bez zmian merytorycznych); końcowy tom 622 strony, 1493 linki wewnętrzne, 0 błędnych celów, 461 zakładek; brak ostrzeżeń LaTeX, błędów i przepełnień. Render stron 87–108 sprawdzony po korekcie; strona 93 zawiera teraz dowód i ilustrację, 108 pełny przykład i ilustrację, poprawiony podpis figury 9.4. SHA-256 PDF: a330a112264bb0047e14dc681473478ab55fb38185c5f7485905843e49df751a. Nie uruchamiano produkcyjnego CI, nie scalano na ITER6.
