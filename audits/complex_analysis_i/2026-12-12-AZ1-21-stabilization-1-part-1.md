# AZ1-21 — pierwsza stabilizacja, partia 1: odczyt z korektami

Odczyt 33b2a0679e7e6ece7f28aeaf6d8dae177b443aaf, blob 46c0232d568fe1475fc61d116493ac657356a878; sekcje 1–2, 10 dowodów i tekst ciągły. Wynik nie jest pełnym czystym odczytem rozdziału.

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| Kontekst, półciągłość, średnia, SH | PASS | poprawiono | zakres średniej na dowolnym otwartym G, topologia przeciwdziedziny, laplasjan przed pierwszym użyciem |
| Porównanie harmoniczne | PASS | poprawiono | jawna przesłanka na brzegu, typ perturbacji i h_n, ograniczenie do otwartej dziedziny; argument maksimum, Lipschitz, Dirichlet i MCT poprawne |
| Mocna zasada maksimum | PASS | PASS lokalnie | globalne maksimum, dodatnia miara łuku, zbiór otwarty i domknięty |
| Harmoniczność obu znaków | PASS | PASS lokalnie | ciągłość i równość średnich |
| Lokalna całkowalność | PASS | PASS lokalnie | nieujemny C-u, wzór biegunowy, Tonelli, propagacja, skończone pokrycie |
| Działania | PASS | PASS lokalnie | współczynniki zerowe, dodatnie, -∞, maksimum |
| Logarytm modułu | PASS | PASS lokalnie | zera i niezerowe otoczenia |
| Malejące granice | PASS | PASS lokalnie | mierzalne nieujemne różnice i MCT, granica -∞ |
| Składanie wypukłe | PASS | PASS lokalnie | ciągłość skończonej funkcji wypukłej na R, prosta podpierająca, przedłużenie w -∞ i całkowalność |
| Dodatnie potęgi | PASS | PASS lokalnie | przypadki składowych zerowych i niezerowych, wykładnicza |
| Regularyzacja supremum | luka uzasadnienia poprawiona | poprawiono | zdefiniowany ogon ciągu, Fatou, jawna kolejność normalizacji, wskazanie pełnej nierówności średniej |

Korekty (10): S3-01 laplasjan before first use; S3-02 topology; S3-03 domain of M; S3-04 boundary premise; S3-05 perturbation type; S3-06 mean on closed domain; S3-07 quantifiers; S3-08 boundary data; S3-09 solution type; S3/R3-10 normalized Fatou. Zachowano wszystkie etykiety, sekcje 3–5 identyczne. Osiem dowodów bez lokalnych zmian, dwa wymagają odczytu po korektach; zależności wspólnego kontekstu także wymagają lokalnej rewalidacji. Nie zalicza się tego jako pełnej czystej stabilizacji sekcji 1–2. Zależności: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf, AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288, ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, ME-13 29a2ddd208d01b7a28d6fb8083b9cc0426d092c4, PDE-14 52e83d128c67c3d18228f7ffaff226cb6e81b941. Cele zweryfikowane bezpośrednio w plikach. Pełne archiwa, rejestry i resolver nadal otwarte. Brak formalnego awansu.
