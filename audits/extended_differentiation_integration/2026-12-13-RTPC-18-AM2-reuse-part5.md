# RTPC-18 — sekcja 4: szereg Neumanna i odwracanie (13.12.2026)

Kontynuacja przydziału partii 4, wyłącznie sekcja 4. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, standardy DG-01, DK-01, CI, E3, terminologia, plan globalny, inwentaryzacja i trzy rejestry audytowe odczytane. Lokalny plan RTPC nadal nieodnaleziony; punkt wznowienia w raporcie.

Wejście 4ce5ce2f5af636ce583cc9c09604ebdcbaa06793, wyjście 28d3d7db774bb26661d5ef3174fb06192043d73f, commity 248e6562a22ed31e2c6720c7451a359ea7211aad i 23ea875265a2c3776cf24935239342da114cc684.

## Pochodzenie i pierwszy odczyt

- AM2-07, blob 13e140daaaa524211beae9b4283cf534bfff0951: DG-01 verified na zgodnym blobie, raport rejestru potwierdza DK-01 i odbiór techniczny. Kanoniczny właściciel ogólnego szeregu Neumanna i zaburzeń odwrotności w algebrze Banacha. AM2-21, 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4: DG-01 verified, E3 na zgodnym blobie; stosuje AM2-07 i odsyła do RTPC-18 w twierdzeniu o funkcji odwrotnej. OP-09, a7ab69bee92edb2f604e7ecfbd01e1da797587f6: odsyła do AM2-07, E3 zgodne, M in_progress, nie nadano mu DG-01. FA-11, cb593cb1da27f83de06925d4bd3b02a64386f88d: cor:bounded-inverse11 — zweryfikowano źródłowo treść i deklarację; nie awansowano statusów FA.

- lem:neumann15 ← ma2:thm:neumann: zachowany lokalny dowód z pełnym oszacowaniem sum częściowych i reszty, uzupełniono typy, indeksy, q=0, T^0 i E={0}. Zupełność L(E) z prop:multi-banach15, mnożenie ciągłe, obustronna odwrotność po przejściu do granicy. R3/S3: uzupełnione w pierwszym odczycie, czysta stabilizacja otwarta.
- prop:inverse-operator15 ← ma2:thm:inverse-perturbation, ma2:cor:inverse-linear: zachowanie kolejności czynników w nieprzemiennej algebrze, oszacowania normy i różnicy odwrotności, reszta po N=1, ograniczoność liniowej części. Definicja GL(E), jednoznaczność i ograniczona odwrotność z FA-11. Jawny przypadek E={0}, bez dzielenia przez zerową normę. Uogólniono na oba ciała, zgodnie z istniejącą sekcją 7, nie utożsamiając pochodnej rzeczywistej i zespolonej. Gładkość wykazana przez ciągłe odwzorowanie dwuliniowe Psi(P,Q)H=-PHQ, ciągłość pochodnej i indukcję C^m → C^(m+1). R3/S3: uzupełnione w pierwszym odczycie, czysta stabilizacja otwarta. Nie kopiowano zwrotnych odsyłaczy jako dowodów.

Zachowano wszystkie 28 etykiet w tej samej kolejności, 18 proof i poprawne środowiska; sekcje 1–3 oraz 5–7 identyczne tekstowo z wejściem. AM2 pozostaje bez zmian, historyczne odbiory zachowane. Nowe kwalifikowane cele ma2:def:normed-algebra, ma2:thm:inverse-perturbation, ma2:cor:inverse-linear, cor:bounded-inverse11 odpowiadają deklaracjom źródłowym; brak uruchomienia produkcyjnego resolvera. Nie wykonano CLI/CI/PDF, nie zmieniono formalnych statusów ani nie dodano przykładów.

Pierwszy odczyt sekcji 4: 2/2 oznaczonych jednostek teorii i wprowadzenia pojęć. Łącznie 18/27 jednostek RTPC-18 po pierwszym przeglądzie. Nie jest to pełne 2+1.

Następnie sekcja 5 — twierdzenie o funkcji odwrotnej, oszacowania lokalne, wersja C^m, przykład Hilberta. Przejąć AM2-21 bez kopiowania zwrotnych odsyłaczy; zachować pełny dowód RTPC i rozliczyć rzeczywiste różnice.
