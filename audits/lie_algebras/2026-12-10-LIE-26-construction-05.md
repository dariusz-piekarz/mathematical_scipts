# LIE-26 — tworzenie grupy 5 i domknięcie szkicu (10.12.2026)

Właściciel LIE-owner. Migawka 93135473404cb8f8242dc10cf7c2530861b7b58e. Źródło `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob wejścia 647bee94e49f7d4b912bc1067b08a752e6bfc464, blob wyniku f67662154c65d32e3b8487280025f808310156c3. Zachowano grupy 1–4; dopisano wiersze 1468–1851, 3 dowody, łącznie 20. Bez nowych przykładów.

## R3/S3 przy tworzeniu

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst CE i delta | PASS lokalny | PASS lokalny | Trywialny lewy moduł, typy przestrzeni, indeksy |
| lie:def:virasoro-cocycle | PASS lokalny | PASS lokalny | Funkcja q, wartości bazowe, istnienie i jednoznaczność formy, skończone sumy |
| lie:prop:virasoro-cocycle | PASS lokalny | PASS lokalny | Naprzemienność, warunek CE, obie możliwości sumy stopni, rozwinięcie części sześciennej i liniowej, niezerowa klasa przez m=1,2 |
| lie:def:virasoro-algebra | PASS lokalny | PASS lokalny | Zewnętrzna suma, pełny wzór nawiasu, typy map, rozróżnienie c_V od c |
| lie:prop:virasoro-extension | PASS lokalny | PASS lokalny | Zastosowanie LIE-20 dla nieskończonego wymiaru, centralność, nierozszczepienie, baza i wszystkie nawiasy |
| lie:thm:witt-h2 | PASS lokalny | PASS lokalny | Pełny algebraiczny funkcjonał, znaki kobrzegu, normalizacja w stopniach niezerowych i w stopniu zero, nośnik, rekurencja, wyjątkowe m=1,-2,-1,0, ujemne indeksy przez antysymetrię, indukcja i jednoznaczność klasy |
| Końcowy zakres klasyfikacji | PASS lokalny | PASS lokalny | Ustalony jednowymiarowy moduł, bez ciągłości i bez nieudowodnionej uniwersalności |

Oceny są autokontrolą przy tworzeniu, nie formalnym DK-01 ani stabilizacją. Zachowano konwencję CE z LIE-19/20 i oznaczenie matematyczne `\mathcal L_m` z grupy 4. Dla podniesień do Virasoro użyto `\mathcal V_m`, aby nie utożsamiać liniowego przekroju z homomorfizmem Liego. Nie rozszerzano uzgodnionego zakresu o teorię reprezentacji.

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

11/11 blobów zgodnych. 61/61 ref/eqref i 2/2 atlasref znalezionych w kontrolowanych plikach. 40 unikatowych etykiet lokalnych bez kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Nie jest to pełny resolver ani pełna kontrola archiwów. Brak checkoutu wykonawczego, pilotaż, CI/PDF/P2 otwarte. Bez aktywacji i zmian rejestrów produkcyjnych.

Szkic 5/5 grup gotowy materiałowo, 1851 wierszy, 20 dowodów. Audyt naprawczy 0/5, stabilizacja 0/2, sceptyczny odbiór otwarty. Następnie audyt naprawczy grup 1–2 (wiersze 1–596 przed korektami), potem grupa 3, następnie 4–5. Kontrolować R3/S3 wszystkich jednostek i fragmentów oraz DG-01; nie przypisywać autokontroli statusu czystej stabilizacji. Integracja LIE-18–25 osobno.
