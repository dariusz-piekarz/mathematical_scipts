# TD4-17 — przygotowanie, część 1 (17.12.2026)

- Właściciel: kontynuacja DG/TD, wyłączny zakres przygotowania TD4-17.
- Baza zapisu: `942d5f671005860826ff3ad1677e472f37a96d1a`; rozpoznanie przypięte do `c77b1c429b1b64b81fd6d5a71cc6c7b658e8ff1e`, porównanie dwóch kolejnych commitów bez zmiany rozpoznanych źródeł i plików planu.
- Źródło nieaktywne: `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex`.
- Blob: `0bbb92c12aafde9e29d1db6bb2fadf9a3ed3b412`.
- Zakres: 3 sekcje, 726 wierszy, 13 jednostek, 9 dowodów, jeden przykład, 14 etykiet.

## Przygotowana treść

1. Dodatni lokalny model uv; skończoność wartości krytycznych, właściwość części regularnej i zastosowanie twierdzenia Ehresmanna. Wersja z różnymi wartościami krytycznymi, bez hipotezy względnej minimalności ani sekcji.
2. Transport jako klasa izotopii; niezależność od rozszczepienia dp, homotopie dróg, konwencja mnożenia oraz działanie na homologii i kohomologii.
3. Pierścień z bidysku, dysk zanikający (u, ū), jawne odwzorowanie ilorazowe oraz właściwa submersja dopełnienia bidysku nad dyskiem z brzegiem sztucznym. Sklejenie na dwóch rozłącznych kołnierzach.
4. Dodatni skręt Dehna wraz z jego dobrym określeniem. Jawny transport na pierścieniu, zgodność orientacji dθ∧ds, sklejenie z trywializacją dopełnienia, porównanie z transportem poziomym; zastrzeżenie o modelu achiralnym.
5. Wzór na H₁ z uzasadnieniem znaku, przypadki rozdzielający i nierozdzielający, macierze torusa i (AB)^6=I na homologii; rozróżnienie grup klas odwzorowań i homologii.

## Zależności i sprawdzenia podczas przygotowania

- 20 blobów rozpoznania sprawdzono na przypiętej podstawie; porównanie późniejszej delty nie wykazało zmian żadnego z tych plików.
- TOP-26::thm:at-ehresmann; TOP-26::thm:picard-lefschetz-xiv (konwencja I(δ,z)); ALG-10::prz:ga10-node. Wszystkie trzy etykiety odnalezione w odpowiednich przypiętych źródłach.
- Źródło zewnętrzne definicji: D. Auroux, *Mapping class group factorizations and symplectic 4-manifolds: Some open problems*, §1. Lokalna monodromia została wyprowadzona jawnie, nie założona jako nowe twierdzenie zewnętrzne.
- Kontrole konstrukcyjne: 14/14 lokalnych odsyłaczy rozpoznano, brak powtórzonych etykiet, zgodne nawiasy i środowiska; konsekwentna terminologia „rozwłóknienie”. Nie stanowi to odbioru E3/DG-01 ani S3/R3.

## Otwarte i następny krok

Przygotowanie części 2: drogi wyróżnione, faktoryzacje monodromii, relacje nad sferą, ruchy Hurwitza, model uchwytu o względnym obramowaniu −1. Następnie Euler i grupa podstawowa, rozwłóknienia rodzaju jeden, E(n), transformacje logarytmiczne i powierzchnie Dolgacheva zgodnie z rozpoznaniem TD4-17. Zweryfikować źródła zewnętrzne przed użyciem nowych wyników. Po całym rozdziale jeden audyt naprawczy, jeden E3/DG-01, jeden S3/R3 i odbiór techniczny. Nie uruchomiono CI/PDF ani resolvera, nie zmieniono katalogów ani formalnych rejestrów.
