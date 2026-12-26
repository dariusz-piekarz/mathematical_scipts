# LIE-26 — tworzenie grupy 3 (10.12.2026)

Właściciel LIE-owner. Migawka b4d06082581c9fade433f8023e89d13b89d2b47d. Źródło `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob wejścia 67eff2fdf30ca30890001a0c7dd4e14fb0187db1, blob wyniku b0a86f66b0810b1069d844cc0356b71047d71311. Zachowano grupy 1–2 (bez zmian merytorycznych); dopisano wiersze 597–1148, 6 dowodów, łącznie 13. Bez nowych przykładów.

## R3/S3 przy tworzeniu

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst skończonej teorii korzeni | PASS lokalny | PASS lokalny | Maksymalna toralna, ciało, wagi, baza, trójki, dodatniość, wysokość |
| lie:lem:affine-highest-root | PASS lokalny | PASS lokalny | Maksymalna wysokość, generowanie modułu dołączonego przez słowa obniżające, prostota, jednoznaczność i dodatnie współczynniki, przypadek rank 1 |
| Normalizacja B | PASS lokalny | PASS lokalny | Przeciwne przestrzenie 1D, niezdegenerowane parowanie, niezerowy mianownik, ustalony model |
| H, funkcjonały, indeksy i A | PASS lokalny | PASS lokalny | Zewnętrzna suma, przedłużenie funkcjonałów, delta, h_i, a_ij = alpha_j(H_i) |
| lie:thm:untwisted-affine-matrix | PASS lokalny | PASS lokalny | Gram, całkowitość, znaki, symetryzacja, rząd, dodatnie jądro, spójność bez założenia klasyfikacji, wymiar realizacji |
| lie:thm:affine-loop-generators | PASS lokalny | PASS lokalny | Relacje dla wszystkich indeksów, normalizacja centralna, wszystkie stopnie przez prostotę |
| lie:lem:affine-loop-ideals | PASS lokalny | PASS lokalny | Rozkład wagowy, projekcje wielomianowe na skończonym nośniku, przeciwne stopnie, rozdzielenie wag korzeniowych i zerowej wagi skończonej, niezdegenerowanie B na t |
| lie:thm:untwisted-affine-isomorphism | PASS lokalny | PASS lokalny | Własność uniwersalna i największy ideał, oba zawierania jąder, surjekcja i jednoznaczność |
| lie:cor:untwisted-affine-roots | PASS lokalny | PASS lokalny | Pełna lista wag, krata, wymiary, delta rzeczywiście korzeniem |
| Ograniczenie zakresu | PASS lokalny | PASS lokalny | Bez klasyfikacji wszystkich typów, bez konstrukcji skręconych |

Oceny to autokontrola przy tworzeniu, nie formalne DK-01 ani stabilizacja. W szczególności nie użyto twierdzenia Gabbera–Kaca. Zachowano konwencję A z LIE-25 i znak kocyklu. Zależności:

- `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex`: 00d7ba943406312085218c36b25ec1664bbd7e42
- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex`: 60631c157127233a44827c472ed5f17fa94b1344
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b5b68e3ded6467214fa4012decc77bc2fb960f02
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 503dadfefe755b62e34237a834c4329ce44ce1f1
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: 4914539f93225e5a5af56eb6e6d122787408a420
- `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex`: cd88310719b98fd2386f6784a38ce08e8b934d7b
- `drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex`: 874dc9a53b47c5ff7da00e20798862e61823222a
- `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`: 3734c30e487ae00a694d1b50faf1248debc34ab4
- `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`: ea3399199936356d087948cc7cd398e89395a12d

11/11 blobów zgodnych. 49/49 ref/eqref i 2/2 atlasref znalezionych w kontrolowanych plikach. 23 etykiet lokalnych bez kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Pełny resolver i archiwa, narzędzia pilotażu, CI/PDF/P2 otwarte; brak checkoutu wykonawczego. Nie aktywowano źródła, nie nadano statusów formalnych ani nie zmieniono rejestrów produkcyjnych.

Następnie grupa 4 — algebra Witta, wszystkie derywacje R, baza i nawias oraz działanie na algebrze pętli; potem grupa 5 — Virasoro i H².
