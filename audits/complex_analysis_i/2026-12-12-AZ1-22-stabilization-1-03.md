# AZ1-22 — pierwsza stabilizacja, partia 3: rewalidacja sekcji 4 i odczyt 5

12.12.2026. HEAD 0f2f655464c670690c1ca66aab4b314a999ed2fb; blob 6b4b63db156c87cf28c350b61708ad1b81aa9b87 → 65375e1b1930bc922313aa3760ae3ef62bb366a7; sekcje 1–4 zachowane bajtowo. 1984 wierszy, 13 dowodów, 21 etykiet, 29/29 lokalnych i 60 kwalifikowanych wystąpień (37 różnych celów). Lokalna rewalidacja trzech zmienionych dowodów sekcji 4 bez kolejnych zmian. Siedmiu wcześniej czystych dowodów nie powtarzano. Pierwszy odczyt wszystkich trzech dowodów sekcji 5; 11 lokalnych zastąpień, bez zmiany tez i etykiet.

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| Kontekst Greena i az1:thm:disk-green-complex | PASS | PASS | q_w w kontekście, dziedzina, dodatni argument logarytmu, znak, gładkość, rzeczywistość H, jednoznaczność przez Weyla i Poissona; czysty odczyt |
| Miara długości łuku i jądro Poissona | PASS | PASS | jawna miara jednostkowego okręgu, przeniesienie i normalizacja |
| az1:lem:disk-poisson-log | PASS | PASS | B_E, osobliwości i jawna majoranta, wspólny zbiór wyjątkowy, granica od zewnątrz; czysty odczyt |
| az1:thm:local-poisson-green | PASS | PASS | ograniczenie Radona, większy dysk, borelowskość i skończony reprezentant danych, Tonelli/Fubini na wspólnym zbiorze pełnej miary, całka z Greena i odejmowanie także przy +∞, znak i czynnik; czysty odczyt |
| Kontekst i definicja miary harmonicznej | PASS | defekt | jawny zakres dysku i okręgu jednostkowego; rozróżnienie miary borelowskiej i uzupełnienia zachowane |
| az1:thm:disk-harmonic-measure-properties | PASS | defekt | doprecyzowano wspólną rodzinę zbiorów zerowych, różnice symetryczne zamiast sumy zbiorów zastępowanych, jawny borelowski reprezentant i oszacowania całek; addytywność, regularność i Dirichlet poprawne; ponowny odczyt |
| az1:thm:disk-harmonic-measure-integral | PASS | defekt | jawna skończona różnica reprezentantów części dodatniej i ujemnej, istnienie całki przed tezą, Tonelli dla majoranty i Fubini; ciągłość i średnie poprawne; ponowny odczyt |
| az1:thm:disk-harmonic-measure-green | PASS | defekt | typ n, jawny zakres zastosowania PDE-14 z z≠a, osobny przypadek środkowy zachowany; znak, czynnik 2πr i całkowalność pochodnej poprawne; ponowny odczyt |
| Reprezentacja końcowa | PASS | PASS | skończony reprezentant i zerowa miara Riesza dla harmonicznej, bez zmian; styk z poprzednimi twierdzeniami do odbioru razem z sekcją 5 |

Pierwsza stabilizacja: odczyt 13/13, bezwarunkowo czyste 10/13 (sekcje 1–4), trzy dowody sekcji 5 pozostają do lokalnego czystego odczytu. Wszystkie aktualne bloby zależności zgodne z raportami poprzednimi, dodatkowo PDE-14 52e83d128c67c3d18228f7ffaff226cb6e81b941. 15/15 różnych kwalifikowanych celów sekcji 5 istnieje w źródłach, łącznie 37 różnych celów rozdziału potwierdzonych statycznie. Nie wykonano pełnego skanu archiwów, formalnego DG-01/E3, CI/PDF ani resolvera produkcyjnego. Brak nowych przykładów. Następnie lokalny czysty odczyt sekcji 5 (3 dowody), domknięcie pierwszej stabilizacji, druga stabilizacja sekcji 1–2. Nie powtarzać dziesięciu czystych dowodów w ramach pierwszej stabilizacji.
