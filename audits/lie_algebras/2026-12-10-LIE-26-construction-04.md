# LIE-26 — tworzenie grupy 4 (10.12.2026)

Właściciel LIE-owner. Migawka a50194a17112934902e62ab1965393a66c159318. Źródło `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob wejścia b0a86f66b0810b1069d844cc0356b71047d71311, blob wyniku 647bee94e49f7d4b912bc1067b08a752e6bfc464. Zachowano grupy 1–3; dopisano wiersze 1149–1467, 4 dowody, łącznie 17. Bez nowych przykładów.

## R3/S3 przy tworzeniu

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst i lie:def:laurent-derivation | PASS lokalny | PASS lokalny | Ustalony R, liniowość nad C, dziedzina i przeciwdziedzina, reguła Leibniza |
| lie:prop:laurent-derivation-lie | PASS lokalny | PASS lokalny | Podprzestrzeń, zamknięcie komutatora, pełne rozwinięcie Jacobiego |
| lie:thm:laurent-all-derivations | PASS lokalny | PASS lokalny | Leibniz dla wszystkich wykładników, D(1)=0, D(t^{-1}), indukcja w obu kierunkach, jednoznaczność i liniowość |
| lie:def:witt-algebra | PASS lokalny | PASS lokalny | Der_C(R) z nawiasem, rozróżnienie elementów Witta i składowych pętlowych |
| lie:thm:witt-bracket | PASS lokalny | PASS lokalny | Baza bez dopełnienia, rachunek na wszystkich potęgach, przypadki m=n i k=0, gradacja |
| lie:thm:witt-loop-action | PASS lokalny | PASS lokalny | Własność uniwersalna tensora, derywacja nawiasu, liniowość, zachowanie komutatora, znak rho(L_0)=-d_0 |
| Zakończenie sekcji | PASS lokalny | PASS lokalny | Odróżnienie algebry Witta od wzoru wymiarowego Witta |

Oceny są autokontrolą przy tworzeniu, nie formalnym DK-01 ani stabilizacją. Świadomie przyjęto oznaczenie matematyczne `\mathcal L_m` zamiast `L_m`, aby nie kolidowało z oznaczeniem składowej pętlowej z grupy 1. Utrzymać tę konwencję w grupie 5. Nie rozszerzano działania na rozszerzenie centralne pętli, poza uzgodnionym zakresem.

## Zależności i kontrola statyczna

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

11/11 blobów zgodnych. 54/54 ref/eqref i 2/2 atlasref znalezionych w kontrolowanych plikach. 31 unikatowych etykiet lokalnych bez kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Nie jest to pełny resolver ani pełna kontrola archiwów. Brak checkoutu wykonawczego, pilotaż, CI/PDF/P2 otwarte. Bez aktywacji i zmian rejestrów produkcyjnych.

Następnie grupa 5 — algebra Virasoro, kocykl, niezerowa klasa i pełny dowód H²(W,C)=C, ze znakami CE z LIE-19/20 i oznaczeniem matematycznym `\mathcal L_m`. Następnie audyt naprawczy pięciu grup.
