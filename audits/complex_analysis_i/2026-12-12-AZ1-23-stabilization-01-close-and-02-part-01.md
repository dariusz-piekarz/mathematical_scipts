# AZ1-23 — domknięcie pierwszej stabilizacji i druga stabilizacja sekcji 1–2

12.12.2026. Wejście 4b6407a905fd73b736031a02d9ebbd5a41835a79; źródło 79c5163c512465e841a72e1fbdaa3bdf4dc3724f. Zakres: celowany odczyt kontekstu dystrybucyjnego i twierdzenia reprezentacyjnego Greena po czterech poprawkach z partii 3; następnie odrębny drugi odczyt całych sekcji 1–2. Bez zmian TeX. Sekcje 1–4 identyczne bajtowo ze źródłem z 1ff6c9a, na którym zakończono pierwszą stabilizację tych sekcji.

## Domknięcie pierwszej stabilizacji
| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst dystrybucyjny | PASS | PASS | V niepusty i otwarty, funkcjonał miary zespolenie liniowy, oszacowanie przez masę i półnormę rzędu 0; w kryterium PDE-07 można wziąć C_F=max(1,ν(V)), także dla miary zerowej, dla pustego F jedyna funkcja testowa jest zerowa. |
| az1:thm:regular-domain-green-representation | PASS | PASS | klasyczne rozwiązanie jest funkcją na domknięciu z ograniczeniem C² na U, warunek brzegowy jawny. Całki modułu logarytmu dla obu miar ograniczone przez 2πA; brak atomów pozwala zmienić jądro na przekątnej. Odejmowanie dopiero po wykazaniu skończoności. Znak -Δ poprawny, konstrukcja u=p+S_U(g-p|_K), Fubini na skończonych borelowskich miarach, przekroje całkowalne i jednoznaczność z Weyla. |

Pierwsza stabilizacja: 14/14 dowodów, 23/23 środowisk teorii, 5/5 sekcji wraz z kontekstem i tekstem ciągłym, na podstawie odczytów częściowych i niniejszego celowanego odczytu. Nie powtarzano zaliczonych jednostek.

## Druga stabilizacja — sekcje 1–2
| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wstęp i konwencje | PASS | PASS | U niepusty, ograniczony i spójny, brzeg zwarty niepusty, metryki i dziedziny funkcji ustalone; SH może przyjąć -∞, ale w rodzinie Perrona wyłącznie funkcje skończone. |
| az1:def:general-dirichlet | PASS | PASS | funkcja ciągła na domknięciu, harmoniczne ograniczenie i dane na brzegu, jednoznaczność AZ1-19 bez zakładania istnienia. |
| az1:def:perron-lower-family | PASS | PASS | ciągłość na domknięciu, SH na U, punktowa nierówność dla każdego punktu brzegu; ekstrema danych skończone. |
| az1:lem:perron-family-bounds | PASS | PASS | m_g należy do rodziny; maksimum większe od M_g musiałoby być wewnętrzne, mocna zasada maksimum i gęstość U prowadzą do sprzeczności na niepustym brzegu. Maksimum v,w ciągłe, SH i zachowuje ograniczenie brzegowe. |
| az1:def:perron-envelope | PASS | PASS | supremum skończone dzięki m_g i M_g; dziedzina U, bez wartości brzegowych. |
| az1:def:perron-harmonic-lift | PASS | PASS | domknięty dysk w U, ciągłe dane na okręgu jednostkowym, afiniczna zmiana zmiennych i skala laplasjanu r^-2, jednoznaczność, zgodność na styku i dziedzina A(U). |
| az1:lem:perron-lift | PASS | PASS | porównanie harmoniczne na B; sklejenie dwóch domkniętych zbiorów; wewnątrz B równość średniej, poza B włącznie z ∂B nierówność przez v≤L_Bv i równość w środku, dla wszystkich dostatecznie małych promieni. Brzeg U niezmieniony. Monotoniczność przez maksimum różnicy rozwiązań. |
| az1:thm:perron-harmonic | PASS | PASS | wybór v_n aproksymujących supremum w a, skończone maksima, dwa ciągi harmoniczne na B; niemalejące i ograniczone w a, Harnack wyklucza rozbieżność do +∞. Granice h,k spełniają h≤k≤P_Ug, równość w a, mocna zasada minimum daje k=h. Dowolność v implikuje P_Ug≤h, dowolność a daje harmoniczność lokalną; brak koła logicznego. |

Druga stabilizacja: 3/14 dowodów, 7/23 środowisk teorii, 2/5 sekcji. Odczyt czysty, bez nowych korekt. Zależności sprawdzone w tym odczycie (zgodne z wcześniejszymi raportami): AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288; AZ1-21 989ee77f4feaa99b345173c047a2871ef1a37d2b; AZ1-22 8fd491133c4462f3b0939d95c2fedd8037502c88; PDE-07 dfd8c662d38147ae1a02d655aafdb2d69e24dc22; ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c; ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f. Sprawdzono 22/22 różnych kwalifikowanych celów bieżącego zakresu w rzeczywistych źródłach. Kontrola statyczna całości 43/43 lokalnych ref, 48 kwalifikowanych wystąpień (32 celów), zbilansowane środowiska. Nie produkcyjny resolver. Następnie druga stabilizacja sekcji 3–4, potem 5. Formalne rejestry, pełna kontrola archiwów, CI/PDF otwarte. Nie jest to niezależna recenzja ludzka.
