# LIE-26 — pierwsza stabilizacja: domknięcie grupy 3 i odczyt grup 4–5 (10.12.2026)

Właściciel LIE-owner. Migawka aed4040f08b26d6e56b4dec04c55aade5a191f15. Źródło drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex, blob przed 292d49653ee926c2ea4f0dcd50af4f7351db00f1, po 14e272903e489cd17c496f6e70ac4f75dfcd7bfa. Odczyt pięciu naprawionych jednostek grupy 3 i pełnych grup 4–5 (1271–2009 wejścia, po naprawach 1271–2022). Grupy 1–3 zachowane bajtowo. Nie powtarzano 22 czystych odczytów z raportów 01a–b.

## Lokalne domknięcie grupy 3

| Jednostka / wiersze wejściowe | R3 | S3 | DG-01 |
|---|---|---|---|
| Kontekst 641–693 | PASS | PASS | Nawias s jawny w definicji wag, model rzeczywisty i baza, dodatniość wymiaru, zgodność nawiasów na obrazach w stopniu zero |
| lie:lem:affine-highest-root 695–782 | PASS | PASS | N_0, ad i złożenia, przypadek k=0, stabilność M, normalizator, prostota i wagi; a_i>=1, jednoznaczność i dominacja z ciągu korzeniowego |
| H, funkcjonały, A 814–843 | PASS | PASS | Izomorfizm toralnej na obraz, rozróżnienie argumentów B i obrazów w H, liniowe przedłużenia i delta, indeksy A |
| lie:thm:untwisted-affine-matrix 845–948 | PASS | PASS | v_i w V dla i od 0 do ell; znaki wpisów, Gram i rank, ortogonalność składowych, dodatni pierwotny wektor i warunki realizacji |
| lie:lem:affine-loop-ideals 1039–1164 | PASS | PASS | Wszystkie typy i m, skończony nośnik, wybór h nad nieskończonym ciałem, jednoelementowy S, ad i id przed wzorem, projekcja wielomianowa i oba niezerowe komutatory do H |

Pierwsza stabilizacja grup 1–3: 27/27 jednostek, 13/13 dowodów, 3/5 grup.

## Grupy 4–5

| Jednostka / wiersze wejściowe | R3 | S3 | DG-01 i wynik |
|---|---|---|---|
| Kontekst i lie:def:laurent-derivation 1274–1295 | PASS | PASS | Powrót do L bez rozszerzenia, formalna pochodna z sekcji 1, ciało i reguła Leibniza |
| lie:prop:laurent-derivation-lie 1297–1346 | PASS | defekt naprawiony | Komutator zdefiniowany na derywacjach, więc ograniczono trójkę D,E,F do tego zbioru; domknięcie już wykazane, trzy rozwinięcia Jacobiego bez zmian. Wymaga czystego odczytu. |
| lie:thm:laurent-all-derivations 1348–1426 | PASS | PASS | Leibniz na bazie, D(1)=0, D(t^-1)=-t^-2 a, obie indukcje, jednoznaczność przez ewaluację w t. Czysty odczyt matematyczny; wyłącznie leksykalna zamiana injektywne na różnowartościowe, bez zmiany znaczenia, wzorów i odsyłaczy. |
| lie:def:witt-algebra 1428–1447 | PASS | PASS | Typ W, L_m kaligraficzne jako derywacje, odróżnienie podprzestrzeni L_m |
| lie:thm:witt-bracket 1449–1500 | PASS | PASS | Baza przez izomorfizm, działanie na t^k, znak (m-n), k=0, m=n, algebraiczna gradacja |
| lie:thm:witt-loop-action 1502–1594 | PASS | PASS | Własność uniwersalna tensora, biliniowość i Leibniz, homomorfizm przez komutator, rho(L_0)=-d_0 |
| Zakończenie 1596–1599 | PASS | PASS | Odróżniono wzór wymiarowy Witta |
| Kontekst CE 1604–1623 | PASS | PASS | Trywialny moduł, pełne kołańcuchy, dziedziny, delta i nawias |
| lie:def:virasoro-cocycle 1625–1649 | PASS | PASS | q na Z, jednoznaczne biliniowe przedłużenie dzięki skończonym sumom |
| lie:prop:virasoro-cocycle 1651–1726 | PASS | PASS | Naprzemienność, znaki CE, warunek sumy stopni, rozwinięcie liniowe i sześcienne, m=1,2 wykluczają kobrzeg |
| lie:def:virasoro-algebra 1728–1754 | PASS | PASS | Składniki wektorowe, nie podalgebry, jawne mapy i osobny element centralny |
| lie:prop:virasoro-extension 1756–1813 | PASS | PASS | Korekta DG-01: źródło struktury Liego W to definicja i stwierdzenie o komutatorze derywacji; dopisano jawny przekrój i rachunek kocyklu. Centralność, nierozszczepienie, baza i wszystkie wzory poprawne. Wymaga czystego odczytu zmienionej jednostki. |
| lie:thm:witt-h2 1815–1999 | PASS | PASS | Znaki a(L_m), a(L_0), phi, nośnik na przeciwnych stopniach, rekurencja z trójki m,1,-m-1, wyjątki 1,-2,-1,0, indukcja dla m>=2, ujemne przez antysymetrię, lambda=2b_2, niezerowa klasa i jednoznaczność; bez założenia ciągłości |
| Ograniczenie zakresu 2001–2009 | PASS | PASS | Klasyfikacja względem ustalonego modułu, bez uniwersalności |

R3: 0 nowych defektów. Jedna naprawa S3 i jedna naprawa DG-01 w dwóch jednostkach, ponadto jedna korekta wyłącznie językowa. W pozostałych 12 jednostkach, w tym 5 dowodach, czysty odczyt zachowany: zmiana leksykalna w twierdzeniu o derywacjach nie zmienia matematyki, a korekty dwóch pozostałych jednostek nie zmieniają stosowanych twierdzeń. Grupy 4–5 jeszcze niezaliczone w całości. Pierwsza stabilizacja 3/5 grup, 39/41 jednostek, 18/20 dowodów. Pełne rundy 0/2. Kolejny krok: czysty odczyt dwóch jednostek (nawias derywacji i rozszerzenie Virasoro), potem domknięcie pierwszej rundy i druga stabilizacja grup 1–2. Bez nowych przykładów.

## Zależności i kontrola statyczna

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
