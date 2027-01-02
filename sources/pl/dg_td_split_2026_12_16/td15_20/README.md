# DG15/16/18–20 → TD — rozliczenie materiałowe

Baza: `b403f9a878a322ae306304c9f08bfca6ed770d44`. Przypisano 138 jednostek, 36 zakresów sekcji, 30 rysunków; 11 pełnych źródeł DG15/16/18–20 i R21–26 jest zachowanych w surowym pakiecie ITER6. Nie usunięto żadnej etykiety, tekstu ani dowodu. To mapa kandydatów, nie audyt matematyczny i nie gotowy kompilowalny tom.

- `register.json`: właściciele każdej jednostki, zakresy, etykiety, źródła i 55 wykrytych jawnych odsyłaczy w przeczytanym korpusie. Odsyłacze rozliczyć przed aktywacją; nie jest to pełny resolver.
- `assembly.json`: 15 roboczych rozdziałów TD, z lokalizatorami istniejących wersji oraz dyspozycjami odsyłaczy. DG17 korzysta z wcześniejszego etapu `dg10_17`.

## Decyzje

- TD01–04: Sard, transwersalność, Whitney, otoczenia tubularne i izotopie. DG zachowuje podstawy lokalne i zupełność metryczną, GT18 teorię węzłów (Wirtinger, Reidemeister, Alexander).
- TD05–07: przecięcia i Morse. AT19/21 zachowują teorię homologiczną, ale nie wolno przenosić do AT dowodu, którego AT już używa przez odsyłacz DG18. TD zachowuje niezależne konstrukcje geometryczne oraz konieczne dowody. GT14 zachowuje grafy Reeba, w tym przypadek nieorientowalny.
- TD08–09: oznaczone brzegi, uchwyty, warunkowy krok Whitney’a, h-kobordyzm (wymiar kobordyzmu). Oddzielić algebraiczne przecięcie od geometrycznego, zachować przypadki kodimensji dwa i przykład torsji przy brzegach sferycznych. Butelka Kleina nie jest materiałem GK.
- TD10–15: kompletne R21–26 jako kandydaci, nie automatycznie odebrane twierdzenia. Pełne teksty dostępne do rozliczenia definicji, dowodów i wyników zewnętrznych.

Bez aktywacji, nowych PASS ani ręcznego uruchamiania CI/PDF. Przed aktywacją: rozliczenie delty właścicieli/dowodów/etykiet, jeden audyt naprawczy, jeden E3/DG-01 i jeden R3/S3 oraz zakresowy odbiór techniczny.
