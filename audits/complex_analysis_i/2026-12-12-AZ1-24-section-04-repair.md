# AZ1-24 — audyt naprawczy sekcji 4

12.12.2026. Wejście 61585836cbacaf981dd4b11c249c9f1320c3f923, stary blob 794adbcb45538d87f9ffee5db3f21dca01996fb8, nowy f7dc3556d4602bc556e653d9bd75de629fa72213. Sekcje 1–3 bajtowo identyczne. Odczyt AGENTS kandydata i ITER6 oraz standardów. Pięć bezpośrednich zależności (AZ1-21/22, ME-08/20/22) zgodnych z poprzednim raportem; nowe cele odsyłaczy do definicji potencjału i półciągłości istnieją w AZ1-22. Bez produkcyjnego resolvera.

## Poprawki
1. S3-01: wspólny kontekst i dyski
2. S3-02: typ i definicja potencjału
3. DG-03: odsyłacz do półciągłości
4. R3/DG-04: wszystkie warunki ograniczenia funkcji subharmonicznej
5. R3/S3-05: ograniczenie i przedłużenie miar
6. S3-06: przestrzeń i znaczenie skupienia
7. R3/S3-07: typ, mierzalność i nieujemność funkcji
8. DG/R3-08: jawna zależność całki przesuniętej od potencjału
9. R3-09: istnienie promienia
10. DG-10: wspólny zwarty nośnik
11. S3-11: zakres R
12. R3/S3-12: kolejność kwantyfikatorów i lokalny świadek
13. DG-13: zawieranie nadzbioru
14. S3-14: dziedzina i przeciwdziedzina obciętej energii
15. R3/DG-15: istnienie minimizera obciętej energii
16. R3/S3/DG-16: wariacja z Diracem i rozkład produktu
17. DG-17: przypadek przekątnej
18. S3-18: niezależne indeksy i typ miary
19. S3-19: zgodność indeksu w definicji
20. R3/DG-20: przeliczalna addytywność skonstruowanej miary
21. S3-21: jawny typ funkcji
22. S3-22: zgodność indeksu w nierówności miar
23. S3-23: zgodność indeksu w oszacowaniu
24. DG-24: jawne oszacowanie sumy
25. DG-25: jawne zastosowanie wcześniejszego lematu
26. S3-26: typ ciągu zbiorów
27. S3-27: jawne hipotezy w końcowym zastosowaniu

## Odczyt jednostek i dowodów
- az1:def:polar-set: R3 bez błędu; lokalny świadek subharmoniczny na dysku, zakaz identycznego −∞, zbiór pusty i dziedziczność, nie wymaga borelowskości. S3 doprecyzowano wspólny kontekst i dyski.
- az1:lem:potential-singular-set-zero-capacity (1/6): R3/S3 doprecyzowano ograniczenie funkcji subharmonicznej, ograniczenie i przedłużenie miar, typ potencjału. Z=przecięcie otwartych podpoziomic; dla zwartego F dodatniej pojemności miara równowagi daje W≤V(F), wzajemna energia symetryczna nawet dla +∞; jedna całka nieskończona, druga ograniczona z obu stron na H i skończona. Sprzeczność. Przypadek miary zerowej Z pusty.
- az1:lem:polar-sum-potentials (2/6): R3/S3 doprecyzowano skupienie i przesuniętą funkcję całkowaną, wykazano związek jej całki z potencjałem. Wagi ściśle dodatnie, suma mas ≤1, przeliczalna addytywność przez nieujemne sumy, regularność przez ME-20 i zwartość H; brak odejmowania dwóch nieskończoności.
- az1:thm:polar-local-potential (3/6): R3/S3 doprecyzowano wybór s_a i zawieranie domkniętych dysków. Lokalny rozkład Riesza na dysku o domknięciu w dziedzinie świadka, część harmoniczna rzeczywista, podpokrycie przeliczalne dzięki bazie, działa też dla nieborelowskich E. Suma miar na wspólnym zwartym H; przypadek pusty i skończone podpokrycie obsłużone.
- az1:thm:polar-countable-union (4/6): R3/S3 doprecyzowano zależność świadka od R, kolejność kwantyfikatorów i zawieranie borelowskiego nadzbioru. Każdy punkt E ma lokalny dysk i jeden potencjał z odpowiedniej sumy, zbiór Z suma borelowskich zbiorów pojemności zero. Bez założenia globalnego świadka dla nieograniczonego E.
- az1:thm:zero-capacity-compact-potential (5/6): R3/S3 doprecyzowano typ I_m, istnienie minimizera przez ciąg minimalizujący i ME-22, wariację z Diracem wraz z pełnym rozkładem produktu, konstrukcję miary i osobne indeksy. Dla v_m ograniczonego podciąg wąski i MCT dają skończoną energię, sprzeczność z cap(K)=0; stąd v_m→∞. Wariacja z Diracem używa tylko ograniczonego jądra, nie zakłada jego dodatniej określoności. Po wyborze v_nj≥2^j suma ważona ma masę 1 i W(z)+c_K≥N dla dowolnego N, również dla singletonu; poza K jądro ciągłe ograniczone. Z=K, polarność z pierwszego lematu. Brak błędu zasadniczego.
- az1:thm:polar-sigma-compact-capacity-zero (6/6): R3 bez błędu; borelowskość sumy zwartych, obie implikacje z wcześniejszych wyników i przypadek pusty. S3 doprecyzowano typ ciągu i końcowy kontekst Frostmana. Nie rozszerzono twierdzenia na ogólne zbiory borelowskie.
- Tekst ciągły: każda domknięta część C jest sumą zwartych przecięć z dyskami, wyjątek Frostmana jest przeliczalną sumą zwartych podpoziomic o pojemności zero, a zatem polarny; znaki zgodne z AZ1-22. R3 bez błędu, S3 uzupełniono hipotezę cap(K)>0.

Audyt naprawczy 6/6 dowodów, 7/7 jednostek numerowanych oraz tekst ciągły, 27 lokalnych grup poprawek. Zachowano 31 etykiet; 39 atlasref (23 celów), 41 lokalnych ref; kontrola statyczna składni i etykiet PASS. Nie zaliczono czystych odczytów, DK-01/E3/DG-01, kompilacji ani globalnej integracji. Bez nowych przykładów, bez aktywacji i zmian ITER6. Historia archiwalna otwarta. Następnie sekcja 5 — średnica transfinitywna, konfiguracje Fekete'a i równość z pojemnością logarytmiczną.
