# TD4-17 — przygotowanie, część 4 (2026-12-18)

- Właściciel: kontynuacja DG/TD, wyłącznie TD4-17.
- Baza ITER6: `96032679961818dc45c546b921b922de1e83f2c6`; poprzedni blob `26b7dfc283e9b4273bd609d5a08a716e699bfcce`; nowy blob `d785b1b0b9b1f9d50a254651ccd9fcd1569b89ad`.
- Delta: 772 wiersze, 9 jednostek, 7 dowodów, 2 sekcje, 1 przykład; części 1–3 zachowane.
- Razem: 2809 wierszy, 42 jednostki, 27 dowodów, 8 sekcji, 6 przykładów.
- Kontrola przygotowawcza: 43 różnych etykiet, 70/70 lokalnych ref, 22/22 kwalifikowanych wystąpień ref (22 różnych celów), struktura środowisk bez nierównowagi; 24 źródła przypięte do niezmienionych blobów. Cele TD4-16 tymczasowe do aktywacji.

## Zakres
1. Grupa klas odwzorowań torusa zamkniętego i torusa z jednym brzegiem, relacja łańcuchowa, abelianizacja SL(2,Z) i warunek podzielności liczby osobliwości przez 12.
2. Model alternujący, obliczenie samoprzecięcia sekcji i jednospójności.
3. Konstrukcja E(1) z ogólnego pęku kubików po rozdmuchaniu dziewięciu punktów bazowych; węzły, brak włókien rozkładalnych, sekcje, niezmienniki.
4. Konstrukcja E(n) przez zmianę bazy rozgałęzioną nad regularnymi wartościami i identyfikacja z iterowaną sumą wzdłuż regularnych włókien przy jawnych danych sklejenia (nie przy dowolnym skręceniu).
5. Grupa podstawowa, dopełnienie regularnego włókna, Euler, sygnatura, liczby Bettiego, prymitywność klasy włókna i sekcje o samoprzecięciu -n.
6. Wiązka kanoniczna z adjunkcji w modelu dwustopnia (3,n); E(2) jako K3.
7. Identyfikacja modelu alternującego przez twierdzenie Moishezona–Livnégo, nie wyłącznie poprzez równość liczb Bettiego lub obrazów monodromii.

## Zweryfikowane odwołania zewnętrzne
- B. Farb, D. Margalit, *A Primer on Mapping Class Groups*, tw. 2.5, stw. 4.12 i rozdz. 5 (grupy klas odwzorowań, relacja łańcuchowa).
- L. I. Nicolaescu, *An Invitation to Morse Theory*, przykłady 4.5 i 4.15 (pęk kubików i E(1)).
- J.-P. Serre, *Géométrie algébrique et géométrie analytique*, Ann. Inst. Fourier 6 (1956) (porównanie kohomologii).
- A. Degtyarev, N. Salepçi, *Products of pairs of Dehn twists and maximal real Lefschetz fibrations*, Nagoya Math. J. 210 (2013), tw. 4.1 (klasyfikacja z hipotezami).

Kwalifikowane nowe cele:
- `ALG-06::tw:ga6-adjunction`
- `GW-31::lem:tg-park-fiber`
- `ALG-06::st:ga6-blowup-form`
- `TD4-16::def:td4-surface-sum`
- `TD4-16::thm:td4-sum-pi1`
- `TD4-16::thm:td4-sum-chi-sigma`
- `ALG-06::tw:ga6-quartic-k3`
- `TOP-26::thm:kahler-hodge-xiv`
- `ALG-06::sec:ga6-k3`

## Status i wznowienie
Szkic, nie audyt: bez ponawiania poprzednich części, bez formalizacji w rejestrach, aktywacji, CI/PDF i resolvera produkcyjnego. Część 5: transformacje logarytmiczne i powierzchnie Dolgacheva, dane normalne, grupa podstawowa, niezmienniki oraz rozróżnienie gładkiego typu przy pomocy jawnie zweryfikowanego twierdzenia. Dopiero po przygotowaniu całości: jeden audyt naprawczy, jeden E3/DG-01, jeden S3/R3, odbiór techniczny.
