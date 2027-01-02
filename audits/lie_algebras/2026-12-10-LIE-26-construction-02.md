# LIE-26 — tworzenie grupy 2 (10.12.2026)

Właściciel LIE-owner. Migawka 83d940803a985badc27691bb1edca86c1506db7e. Źródło `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob wejścia 63b73f6ca46202baa90f4b2399fa2297e59225c1, blob wyniku 67eff2fdf30ca30890001a0c7dd4e14fb0187db1. Zachowano grupę 1 bajtowo (z wyjątkiem granicy końcowego wiersza); dopisano grupę 2, wiersze 275–596, 4 dowody, łącznie 7. Bez nowych przykładów.

## R3/S3 przy tworzeniu, grupa 2

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst i delta | PASS lokalny | PASS lokalny | Trywialny moduł C, typy przestrzeni CE, zakres L i symbol delta |
| lie:def:loop-cocycle | PASS lokalny | PASS lokalny | Jednoznaczne współczynniki, skończona suma, dziedzina i przeciwdziedzina |
| lie:prop:loop-cocycle i dowód | PASS lokalny | PASS lokalny | Antysymetria, trójliniowość, cykliczność formy, przypadki sumy stopni, polaryzacja i para komutująca, znak kobrzegu |
| lie:def:loop-central-extension | PASS lokalny | PASS lokalny | Zewnętrzna suma prosta, wektor bazowy c, typy i wzory i, pi |
| lie:prop:loop-central-extension i dowód | PASS lokalny | PASS lokalny | Zastosowanie LIE-20 bez hipotezy skończoności wymiaru L, nierozszczepienie, centrum L i centrum rozszerzenia |
| lie:prop:loop-extended-derivation i dowód | PASS lokalny | PASS lokalny | Operator na całym rozszerzeniu, zerowanie na c, zanik sumy składników centralnych |
| lie:def:loop-affine-extension | PASS lokalny | PASS lokalny | Zewnętrzna suma prosta, odróżnienie d od operatorów, pełny wzór nawiasu |
| lie:prop:loop-affine-extension i dowód | PASS lokalny | PASS lokalny | Jacobi w czterech przypadkach, ideał, nawiasy generatorów, centrum przez test stopnia 0 i 1 |
| Końcowe ograniczenie zakresu | PASS lokalny | PASS lokalny | Nie deklarowano uniwersalności ani wymiaru H²; realizacja w grupie 3 |

Oceny są autokontrolą przy tworzeniu, nie formalnym odbiorem. Zachowano znak CE z LIE-19 i znak rozszerzenia z LIE-20. Nie powtarzano dowodu klasyfikacji rozszerzeń. Grupa 1 bez zmian merytorycznych.

## Kontrola statyczna i zależności

- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: 4914539f93225e5a5af56eb6e6d122787408a420
- `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex`: cd88310719b98fd2386f6784a38ce08e8b934d7b
- `drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex`: 874dc9a53b47c5ff7da00e20798862e61823222a
- `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`: 3734c30e487ae00a694d1b50faf1248debc34ab4
- `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`: ea3399199936356d087948cc7cd398e89395a12d

7/7 blobów zgodnych. 24/24 różnych ref/eqref, 2/2 atlasref zlokalizowano w kontrolowanych plikach. 16 unikatowych etykiet lokalnych, brak kolizji z kontrolowanymi zależnościami; stos środowisk i bilans klamer poprawne. Nie jest to pełny resolver ani pełna kontrola archiwów. Brak checkoutu wykonawczego, narzędzia pilotażu, CI/PDF i P2 otwarte. Bez aktywacji i zmian rejestrów produkcyjnych.

Następnie grupa 3 — nieskręcona realizacja afiniczna: normalizacja B, najwyższy korzeń, generatory, realizacja macierzy Cartana, izomorfizm przez największy ideał z LIE-25, przestrzenie korzeniowe i krotności. Audyt naprawczy po ukończeniu pięciu grup.
