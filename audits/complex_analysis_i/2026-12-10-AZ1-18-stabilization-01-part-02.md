# AZ1-18 — pierwsza stabilizacja: rewalidacja sekcji 1–2, odczyt sekcji 3–4

10.12.2026. Wejście 2a0ddfe5aebf6ac32c609a5e6cb7ba632227f083, gałąź az1-integration-2026-12-08. AGENTS.md 618c1b2f9e100ef6d42383c81d6e18c3a866d656 oraz dokumenty §1, DK-01, pilotaż, plan i rejestry ponownie pobrano. Szkic 0190169f5db7bc3fc3aed20a4b9c382afffa4a02 zgodny z raportem part-01. Odczyt ręczny i kontrola tekstowa, nie niezależna recenzja.

## Rewalidacja zmienionych jednostek sekcji 1–2

| Jednostka | R3 | S3 | DG-01 i wynik |
|---|---|---|---|
| Konwencje w. 4–62 | PASS: ciągłość na śladzie, pusty łańcuch, przypadek regularnego residuum | PASS: metryka sfery, topologia indukowana, typ funkcji, kontekst całego rozdziału | zgodne z definicjami AZ1-01/05/07/15/16; nazwę metryki cięciwowej zmieniono na kanoniczną „metryka sferyczna”, bez zmiany etykiety, obiektu lub znaczenia; czysty odczyt merytoryczny 1/2 |
| az1:thm:periodic-residue-integral | PASS: przedłużenie istnieje przez AZ1-15, jednoznaczność na C z zasady identyczności dla odwzorowań do sfery, V niepusty otwarty i zawiera okrąg jednostkowy | PASS: typy F_0,F,V,S i zakres t | hipotezy zasady identyczności i wzoru residuowego sprawdzone; 1/2 |
| az1:thm:semicircle-residue-integral | PASS: R>R_0, ślad bez biegunów, skończona suma, niezależna zbieżność | PASS: jawny zakres R w końcowym oszacowaniu | oba znaki oraz zanik łuku, 1/2 |

Nowe konwencje wspólne nie zmieniają poprzednio stosowanych obiektów ani twierdzeń. Dla sześciu czystych jednostek potwierdzono zgodność styków: całka Riemanna i całki niewłaściwe przyjmują te same wartości; łańcuchy w lemacie o półokręgach mają ciągłe jądra na śladach; bieguny i rzędy są niezmienione; przesunięcie zakresu R nie zmienia zastosowania we wniosku wymiernym. Zachowano ich pierwsze czyste odczyty bez powtórzenia rachunków. Sekcje 1–2: 9/9 grup i 4/4 dowodów z pierwszym czystym odczytem.

## Sekcje 3–4

| Jednostka wejściowa | R3 | S3 | DG-01 / wynik |
|---|---|---|---|
| az1:lem:jordan, 496–557 | PASS: a≠0, właściwy znak, zwarte łuki | PASS: typ g, E, M_R, zakres R | nierówność dla całki z AZ1-05 i wklęsłość sinusa, stała π/|a|; 1/2 |
| Uwaga 559–566 | PASS | PASS | zanik łuku nie wystarcza do niezależnej zbieżności; 1/2 |
| az1:thm:oscillatory-rational-integral, 568–679 | PASS: przypadek P=0, różnica stopni co najmniej 1, brak biegunów rzeczywistych | PASS | oszacowanie g i g', całkowanie przez części przy a≠0, obie niezależne granice, hipotezy Jordana i metody półokręgu; 1/2 |
| az1:def:principal-value, 683–742 | defekt zapisu dla k=0: wartość główna określona, ale brak definicji użytego później I() | jawnie określono I() i brak wewnętrznej granicy | naprawiono przypadek pustego zbioru, bez zmiany istniejącej wartości głównej; 0/2 do ponownego odczytu |
| Uwaga 744–754 | PASS | PASS | niezależność promieni i symetryczne obcięcie nieskończoności; styk z dopiskiem I() nie zmienia argumentu; 1/2 |
| az1:lem:indentation, 756–808 | PASS: prosty biegun, holomorficzne przedłużenie i właściwe znaki | PASS | rozwinięcie Taylora, stała A, długość πρ, zanik regularnej części; 1/2 |
| az1:thm:principal-value-residues, 810–968 | poprawiono odwołanie do I() przy k=0 | doprecyzowano zgodność z definicją PV | indeks w biegunach poza osią, przesunięcie punktu na drugą stronę, małe łuki, niezależna granica, znak obu wkładów sprawdzone; 0/2 ze względu na zmianę | 
| Uwaga 970–978 | PASS | PASS | połowa czynnika residuowego pochodzi z granicy łuku, nie ułamkowego indeksu; 1/2 |

Łącznie sekcje 3–4: 6/8 czystych grup, 2/3 czystych dowodów. Sekcje 1–4: 15/17 czystych grup, 6/7 dowodów. Sekcje 1–3 mają pełny pierwszy czysty odczyt, sekcja 4 oczekuje rewalidacji definicji PV i powiązanego twierdzenia. Pełne rundy 0/2; sekcje 5–6 jeszcze nieodczytane w stabilizacji.

Wyjście 09b71ca28d340e642bae0d12be835b8b5eb97652, commit 5cb92d0dd3156c6eb90f2d56f70b80ea634f719e. Trzy lokalne zastąpienia (jedno terminologiczne, dwa powiązane z przypadkiem k=0). 1428 wierszy, pierwsze cztery sekcje do w. 983 odczytane, 14 etykiet, 11 dowodów, 18/18 lokalnych, 49/49 kwalifikowanych wystąpień (34 cele), zgodne zagnieżdżenie środowisk. Zachowano sekwencje wszystkich etykiet i odsyłaczy; sekcja 3 i sekcje 5–6 identyczne tekstowo. Zależności zgodne: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-05 6222a5802e34522ed653c221130382be4ec78243, AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4, AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516, AZ1-16 d1a4fdb4883d3250f72366190751fe294fb2c04e, AM1-09 448446410d5cd31bcf3dd46ed52cbad84ad88065, AM1-32 9f736dcafa5a11cc522c837b39c9fea4cb286eff. Kontrola odsyłaczy tekstowa, nie produkcyjny resolver. Bez nowych przykładów, aktywacji, CI/PDF szkicu, formalnych awansów i zmian ITER6. Archiwa i centralne rejestry otwarte.

Następnie: rewalidacja definicji PV i twierdzenia residuowego, pierwsza stabilizacja sekcji 5–6.
