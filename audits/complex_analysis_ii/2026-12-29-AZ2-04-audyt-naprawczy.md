# AZ2-04 — pełny audyt naprawczy (29.12.2026)

Właściciel AZ2-owner. Zakres: wyłącznie `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex`, niniejszy raport i plan lokalny. Baza odczytu `6a9418f5e41c4037688fb8f86ba5208114c5ae01`; rodzic zapisu `29b0c9b83d50829dce42d0a4dd5ec622ce7dc6e4`. Wejście `871312e6d90f8661a7a0ff4b973abe5b741e1f3d` (855 wierszy), wyjście `bf130d9c14699596291f16a9a330520381d504c4` (978 wierszy). Odczyt pełnego rozdziału i kontrola delty: 4/4 sekcje, 3/3 definicje, 5/5 wyników (3 stwierdzenia, lemat, twierdzenie), 6/6 dowodów, 1/1 przykład (obie parzystości oraz dwa konkretne wielomiany). Bez zmian zakresu ani tez.

## Naprawy i sprawdzenie argumentów

| Sekcja | Wynik audytu naprawczego |
|---|---|
| 1 — triangulacje, Euler, rodzaj | Uzupełniono definicję współczynników i rangi. Całkowite twierdzenia porównawcze same nie uzasadniały rachunku nad Q; zastosowano naturalny izomorfizm po zmianie współczynników z TOP-03 i sprawdzono wolność kompleksów. Wykazano skończoność grup całkowitych; w kroku UCT–PD dodano jawny dowód wolności Hom przez zanurzenie w Z^r i kontrakt TOP-02, wraz z zanikiem Ext dla H_0. Odtąd brak torsji i równość wymiaru z rangą wynikają bez dodatkowej klasyfikacji grup. |
| 2 — forma przecięcia i baza symplektyczna | Zweryfikowano konwencję iloczynu kapowego i kubkowego względem PD, unimodularność, znaki I(a,b)=1, I(b,a)=-1 i wzór rzutu na ortogonalny składnik. Doprecyzowano wolność i rangę L', indukcję oraz zastosowanie klasyfikacji: zgodny podział okręgów brzegowych i rachunek komórek dają 2−2h dla h uchwytów. Klasyfikacja i triangulacja są jawnie przyjętymi kontraktami, a klasyfikacja nie jest przesłanką RH. |
| 3 — wzór Riemanna–Hurwitza | Rozliczono pusty przypadek lematu, trywializację nakrycia nad domkniętym sympleksem, zgodność ścian i topologię ilorazową skończonego rozkładu. Uzupełniono najważniejszą lukę techniczną: wspólną mapę celu dla całego włókna buduje się przez ponowne dobranie współrzędnych źródłowych, a brak dodatkowych składowych przeciwobrazu wynika ze zwartości dopełnienia. Wybrano mniejsze dyski z gładkimi brzegami, rozpisano lokalne współrzędne brzegowe oraz dołączenie 2-komórek. Rachunek d−n_q=Σ(e_p−1) i obie postacie RH zgodne; przypadek nierozgałęziony objęty dowodem. |
| 4 — modele hipereliptyczne | Sprawdzono holomorficzne mapy przy prostych zerach, przejścia u=1/z, v=w/z^m, oraz oba przypadki w nieskończoności (n=2m: dwa punkty regularne; n=2m−1: jeden punkt krotności 2). Uściślono kontrakt mapy sfery, otwartość lokalną przed globalną spójnością i właściwość rzutowania; argument zwartości, Hausdorffa i spójności ma poprawną kolejność, bez zakładania globalnego stopnia przed spójnością. Dla n≥3 rodzaj floor((n−1)/2); rozróżniono przypadki rodzaju 1 i ścisłe znaczenie hipereliptyczności (rodzaj ≥2). Dla z^5−1 i z^6−1 suma rozgałęzień 6 daje rodzaj 2. Dopisano uzasadnienie niezwartości samego modelu afinicznego. |

Dodatkowo ujednolicono terminologię, w tym „mapa”, „dzielnik kanoniczny”, „mianownik”, i doprecyzowano lokalne odsyłacze. Nie argumentowano przez RR, algebraizację ani wynik ALG-04.

## Wejścia i kontrola spójności

13/13 wcześniejszych blobów z raportu przygotowania bez zmian. Dodano jeden bezpośredni właściciel TOP-02, blob `251d08b192459f5ffda32a23121a8062f26c78b0`, cel `def:at-wolna-prezentacja` (rzeczywiście zawiera dowód wolności podgrupy wolnej grupy abelowej). Dla tego blobu rejestry zawierają E3, DG-01/verified, CI i PDF PASS; inwentarz ma zachowany wcześniejszy snapshot, nie traktowano go jako bieżącego potwierdzenia. Pozostałe dodatkowe cele to TOP-03::thm:homologia-char-zero, AZ2-01::az2:ex:riemann-sphere oraz AZ1-09::az1:thm:local-power-form. Wszystkie odczytano. Właściciele dowodowi aktywni: 10; trzy AZ2 mają lokalne przekazanie centralne; ALG-04 (E2, starszy blob) służy wyłącznie porównaniu. Rejestry i katalog niezmienione względem przygotowania.

14/14 etykiet zachowanych i unikatowych; 9/9 lokalnych i 32/32 kwalifikowanych wystąpień (31 celów, 14 właścicieli) istnieje w przypiętych źródłach. Parser lexical-0.2: 33 segmenty, 39247/39247 znaków, 0 diagnostyk, self-test 21/21. Terminologia i chart=mapa: 1/1 plik, 0 naruszeń, self-test chart PASS. Skaner standardów: self-test PASS, 0 kandydatów. Statyka nie jest wykonawczym resolverem, audytem E3/DG-01 ani formalnym odbiorem.

Przed zapisem baza przesunęła się do `47ca8e18818d85d2ddfcc3129f280aece118d091`: jeden równoległy commit RP1-19, wyłącznie 2 nowe ścieżki RP1, bez kolizji z wejściami i przydziałem AZ2.
Aktualizacja ref na tym rodzicu została odrzucona; odczytano nową bazę `29b0c9b83d50829dce42d0a4dd5ec622ce7dc6e4`: jeden równoległy commit DG4-14 (4 ścieżki, bez kolizji), zachowano jego zmiany, nie wymuszano zapisu.

## Wznowienie

Audyt naprawczy zakończony. Następnie jeden wspólny E3/DG-01 na blobie `bf130d9c14699596291f16a9a330520381d504c4`, z oddzielnym rozliczeniem obu wyników; dalej wspólny S3/R3 i lokalny odbiór techniczny/przekazanie centralne. Bez nadania formalnych statusów, aktywacji AZ2, zmian AZ2-01–03 lub wspólnych rejestrów. Nie uruchamiano CI/PDF ani wykonawczego resolvera na tym etapie.
