# LIE-26 — domknięcie pierwszej stabilizacji (10.12.2026)

Odczyt dwóch jednostek zmienionych w raporcie 01c; zachowano 39 czystych odczytów, ponieważ od ostatniego raportu źródło i zależności nie uległy zmianie.

| Jednostka / wiersze | R3 | S3 | DG-01 |
|---|---|---|---|
| lie:prop:laurent-derivation-lie 1297–1347 | PASS | PASS | D,E,F mają jawny typ derywacji. Przestrzeń jest podprzestrzenią endomorfizmów, reguła Leibniza dla komutatora wynika ze skasowania dwóch wyrazów mieszanych. Złożenie jest łączne, wszystkie trzy rozwinięcia komutatorów zagnieżdżonych mają poprawne znaki i sumę zero. Domknięcie poprzedza użycie komutatora w dowodzie Jacobiego. |
| lie:prop:virasoro-extension 1757–1826 | PASS | PASS | Struktura W wynika z definicji i stwierdzenia o komutatorze derywacji; nu jest kocyklem dla trywialnego modułu. Zastosowanie LIE-20 nie wymaga skończonego wymiaru. Przekrój s_0 liniowy, pi_V s_0=id, różnica nawiasu i podniesienia nawiasu to i_V(nu); przez iniekcję i_V kocykl równy nu. Centralność, nierozszczepienie i baza z sumy prostej; znak (m-n) oraz składnik centralny zgodne z definicją. |

Bez nowych defektów R3, S3 i DG-01; żadnej zmiany źródła. Pierwsza stabilizacja 5/5 grup, 41/41 jednostek, 20/20 dowodów, 2022/2022 wierszy. Pełne rundy 1/2. Dowody pokrycia: 01a (15 jednostek), 01b (2 ponownie odczytane oraz 5 czystych grupy 3), 01c (5 ponownie odczytanych oraz 12 czystych grup 4–5), niniejszy raport (2). Korekty z poprzednich raportów nie przenoszą czystych odczytów na zmienione jednostki bez odrębnego odczytu. Druga stabilizacja jest odrębnym etapem, dokumentowanym w 02a.

## Migawka i zależności
Właściciel LIE-owner. Migawka 0cb48fb86ba2da82b64ba638dc769d7849853883. Źródło drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex, blob 14e272903e489cd17c496f6e70ac4f75dfcd7bfa (bez zmian).

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b
- drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex: 874dc9a53b47c5ff7da00e20798862e61823222a
- drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex: 3734c30e487ae00a694d1b50faf1248debc34ab4
- drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex: ea3399199936356d087948cc7cd398e89395a12d

11/11 blobów zgodnych. 66/66 ref/eqref, 2/2 atlasref znalezionych w kontrolowanych plikach. 40 unikatowych etykiet, brak kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Brak pełnego resolvera, pełnej kontroli archiwów i checkoutu wykonawczego (P2 otwarte; scan z oryginalnego modułu nie uruchomiono). CI/PDF nie uruchamiano przed odbiorem matematycznym. Bez aktywacji i zmian formalnych rejestrów.
