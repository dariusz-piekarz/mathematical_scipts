# AZ1-18 — pierwsza stabilizacja, odczyt sekcji 1–2

10.12.2026. Wejście 6d65b8cdf365ae02e9694c329eea34f16adfe69e. AGENTS.md 618c1b2f9e100ef6d42383c81d6e18c3a866d656 oraz dokumenty §1, DK-01, pilotaż, plan i rejestry ponownie pobrano. Szkic fd2c657da0311583d9c0a756263f65c720c4c0b1, w. 1–482; zgodny z raportem naprawczym. Odczyt ręczny, nie niezależna recenzja. W toku odczytu konieczne korekty: nie jest to czysta pełna runda.

| Jednostka wejściowa | R3 | S3 | DG-01 i wynik stabilizacji |
|---|---|---|---|
| Konwencje w. 4–58 | doprecyzowano warunek ciągłości funkcji całkowanej po łańcuchu | jawna metryka sfery i dziedzina funkcji na śladzie | użyto kanonicznego stwierdzenia o zanikaniu residuum zamiast powtarzać argument; ponowny odczyt konieczny, 0/2 |
| Całka zespolona w. 62–72 | PASS | PASS | poprawne całki składowych, liniowość, 1/2 jednostki |
| az1:thm:periodic-residue-integral, w. 74–160 | PASS po uzupełnieniu | PASS | przedłużenie na sferę nie daje samo z siebie jednoznaczności na C; dodano bezpośrednio zasadę identyczności dla odwzorowań do sfery, 0/2 |
| Uwaga w. 162–169 | PASS | PASS | rozróżnienie osobliwości usuwalnej i bieguna, 1/2 jednostki |
| az1:def:complex-improper-line z kontekstem w. 173–221 | PASS | PASS | niezależne granice, porównanie czterech rzeczywistych składowych, symetryczne obcięcie tylko przy zwykłej zbieżności, 1/2 jednostki |
| az1:lem:semicircle-index, w. 223–328 | PASS | PASS | homotopia do okręgu, do stałej, odbicie i znak, przypadki poza śladem; 1/2 jednostki |
| az1:thm:semicircle-residue-integral, w. 330–397 | PASS | uściślono zakres R w oszacowaniu łuku | bez zmiany hipotez, 0/2 zmienionej jednostki |
| az1:cor:rational-line-integral, w. 399–466 | PASS | PASS | przypadek P=0, dolne oszacowanie Q, zbieżność i oba znaki, 1/2 jednostki |
| Uwaga końcowa w. 468–481 | PASS | PASS | reprezentacja względnie pierwsza, 0/1 i rzędy, 1/2 jednostki |

Wynik: 6/9 grup odczytu czystych, 3/9 do ponownego odczytu po korektach; 2/4 dowodów czystych, 2/4 zmienionych jednostek dowodowych (twierdzenia okresowe i metoda półokręgu). Stabilizacja całych sekcji 0/6 i pełnych rund 0/2, nie zaliczamy odczytu zmienionego kontekstu jako czystego. Jednostkowe dowody 1/2 zachować pod warunkiem potwierdzenia zgodności wspólnego kontekstu w ponownym odczycie.

Wyjście 0190169f5db7bc3fc3aed20a4b9c382afffa4a02, commit f4d702e9f165b7bc14f6c9bf292dbba50d2311a7; 1424 wiersze, zakres przeczytany po zmianach w. 1–493. 5 lokalnych zastąpień merytoryczno-redakcyjnych i jedna korekta językowa. Sekcje 3–6 zachowane tekstowo, wspólne konwencje do uwzględnienia. 14 etykiet, 18/18 lokalnych, 49/49 kwalifikowanych wystąpień (34 cele), zagnieżdżenie środowisk poprawne. Zależności AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-05 6222a5802e34522ed653c221130382be4ec78243, AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4, AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516, AZ1-16 d1a4fdb4883d3250f72366190751fe294fb2c04e, AM1-32 9f736dcafa5a11cc522c837b39c9fea4cb286eff, AM1-09 448446410d5cd31bcf3dd46ed52cbad84ad88065 zgodne; dodatkowy jawny odsyłacz AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85. Nie uruchamiano produkcyjnego resolvera ani CI/PDF szkicu, nie dodano przykładów, nie aktywowano rozdziału i nie zmieniono ITER6. Pełne archiwa, centralne rejestry i formalny odbiór otwarte.

Następnie: ponowny odczyt trzech zmienionych grup oraz pierwsza stabilizacja sekcji 3–4.
