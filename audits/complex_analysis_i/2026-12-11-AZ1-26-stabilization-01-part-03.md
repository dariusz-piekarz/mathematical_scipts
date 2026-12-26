# AZ1-26 — pierwsza stabilizacja 3/3 i domknięcie rundy

11.12.2026. Wejście 6ec46986228540bfcfd938e54f0d9d15289e2380, blob 39f3eac7553a2c262bbd8e58e89503203e320c42. Odrębny odczyt zmienionej jednostki i bezpośredniego styku geodezyjnych (w. 882–993), następnie całej sekcji 5 (w. 1008–1213). Bez zmian TeX. Porównanie z blobem po naprawach f9832ecccabbd729c6cd0f473efa73ba0836d395 potwierdziło jedyną zmienioną linię 896. Poprzednie czyste odczyty zachowano bez powtórzeń.

| Wiersze | Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| 882–915 | Geodezyjne i ich obrazy | PASS | PASS | Chwila przejścia przez zero t=0 jawna; dane początkowe eta/2 wyczerpują jednostkową sferę w T_0; jednoznaczność i opis ortogonalnych okręgów zgodne z DG-13. |
| 917–993 | Parametryzacja | PASS | PASS | Izometria riemannowska z równości Schwarza–Picka i polaryzacji; zachowanie koneksji, prędkości i odległości; 1-pq>0; nieparzystość tanh, dane (0,v) oraz eta=2v, odwrócenie varphi_a. Poprawka w. 896 nie zmienia dowodu. |
| 1008–1021 | Kontekst dysku | PASS | PASS | R rzeczywiste dodatnie; obszar ograniczony, jawne domknięcie i brzeg. |
| 1022–1044 | Teza Borela–Carathéodory'ego | PASS | PASS | Skończone M_R, r w [0,R), brak założenia ciągłości na brzegu, poprawne oba współczynniki. |
| 1045–1063 | Maksima, A i g | PASS | PASS | Zwartość dysku wewnętrznego, ciągłość, A>=0, g(a)=0 i Re g<=A. |
| 1064–1079 | A=0 | PASS | PASS | Hipotezy odwzorowania otwartego, sprzeczność z dodatnim delta/2, g=0. |
| 1080–1111 | A>0 i h | PASS | PASS | Niezerowość mianownika, holomorficzność, różnica kwadratów modułów, maksimum wewnętrzne sprzeczne z h(a)=0. |
| 1112–1129 | Normalizacja | PASS | PASS | Afiniczne odwzorowanie dysków, H:D→D, H(0)=0, podstawienie (z-a)/R. |
| 1130–1150 | Oszacowanie g | PASS | PASS | 1+h nie znika, t/(1-t) rosnąca, r<R, przypadek r=0. |
| 1151–1169 | Oszacowanie f | PASS | PASS | Oba przypadki A, nierówność trójkąta, nieujemny współczynnik i -Re f(a)<=|f(a)|, bez założenia M_R>=0. |
| 1170–1183 | Wniosek brzegowy | PASS | PASS | Hipotezy ciągłości i holomorficzności, r=0 dopuszczalne, maksimum na okręgu. |
| 1184–1213 | Dowód wniosku | PASS | PASS | Niepusty zwarty okrąg; exp holomorficzna i ciągła; zasada maksimum na brzegu, moduł exp, monotoniczność rzeczywistej exp, M_R<=B i skończoność. |

## Zależności i domknięcie

Wszystkie 10 bezpośrednich blobów zgodne z raportami naprawczymi oraz poprzednimi odczytami: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65, AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559, AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c, AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344, DG-11 e7bc28c89740e9e183277abbfdd16862397def6c, DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87, DG-14 733cfb374101c82466412d60486491dfbe409581. W bieżącej partii 3/3 lokalnych i 12/12 kwalifikowanych wystąpień (10 celów) rozpoznano. Statyka całego rozdziału narastająco 14 lokalnych i 43 kwalifikowane wystąpienia, 21 etykiet, 13 dowodów. Standardy i cztery rejestry zgodne blobami z poprzednim etapem.

Pierwsza runda kompletna: 41/41 grup, 13/13 dowodów, 5/5 sekcji, 1213/1213 wierszy. R3/S3 osobno PASS na aktualnym materiale z lokalną rewalidacją jedynej poprawki. Pełne rundy 1/2. Przypadki graniczne w tekście sekcji 3 zachowują pierwszy czysty odczyt E3 1+1. Bez nowych przykładów, zmian TeX, aktywacji, awansów formalnych, CI/PDF i ITER6. Pełne archiwa, centralne rejestry i produkcyjny resolver pozostają otwarte. Następnie druga stabilizacja 1/3 — sekcje 1–3, 21 grup, pięć dowodów.
