# LIE-26 — pierwsza stabilizacja, grupy 1–2, odczyt z lokalnymi naprawami (10.12.2026)

Właściciel LIE-owner. Migawka 4080b7727fde55083992e263f5c26e81ba888355. Źródło `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob przed 967d90852c56efe49bf5c263d4c24cba178e0b8e, po 4749d394bdb88758740d4eb39ba2ec4fced35c9c. Odczyt wierszy 1–635 wejścia, po naprawach 1–636, 17 jednostek i 7 dowodów. Grupy 3–5 zachowane dokładnie. Odczyt wykonany po zakończeniu audytu naprawczego, nie jest w całości czystą stabilizacją.

| Jednostka / wiersze wejściowe | R3 | S3 | Wynik DG-01 i stabilizacji |
|---|---|---|---|
| Kontekst 5–18 | PASS | PASS | Ciało, prostota i nawias, zgodność z definicją; czysty |
| Laurent 23–61 | PASS | defekt naprawiony | Symbol liczności pojawiał się przed wyjaśnieniem; przeniesiono definicję przed pierwsze użycie i określono konwencję nieskończonego zbioru. Skończoność iloczynu i jego dwuliniowość poprawne. Wymaga czystego odczytu tej jednostki. |
| lie:def:loop-algebra 63–81 | PASS | PASS | Dziedzina tensorowa, C-liniowość, brak dopełnienia, nawias skonstruowany poniżej; czysty |
| lie:prop:loop-bracket 83–167 | PASS | PASS | Funkcjonały współczynnikowe P_j na wszystkich tensorach przez własność uniwersalną; jednoznaczność także zera; biliniowość i Jacobi przez dodawanie wykładników; czysty |
| lie:prop:loop-grading 169–197 | PASS | PASS | Iniekcja przez P_m, algebraiczna suma prosta, zachowanie nawiasu, stopień zero; czysty |
| Formalna pochodna 199–209 | PASS | PASS | Przeciwdziedzina R, ujemne potęgi, stałe, skończony nośnik; czysty |
| lie:prop:loop-degree-derivation 211–259 | PASS | defekt naprawiony | W tezie dopisano jawne typy i kwantyfikatory x i f. Derywacja: współczynnik m+n, rozpiętość, równanie (n-m)x_n=0, niezerowe przestrzenie własne. Wymaga czystego odczytu jednostki wraz z dowodem. |
| Forma B 261–297 | PASS | PASS | Prostota implikuje półprostotę, reprezentacja dołączona skończonego wymiaru, niezerowa wielokrotność formy, niezmienniczość; czysty |
| Kontekst CE 302–318 | PASS | PASS | L, trywialny moduł, iloraz, delta i definicja centrum; czysty |
| lie:def:loop-cocycle 320–341 | PASS | PASS | Dwa skończone nośniki i jednoznaczność; wzór dla tensorów jednorodnych; czysty |
| lie:prop:loop-cocycle 343–418 | PASS | PASS | Zmiana m na -m i symetria, trzy cykliczne wartości B, czynnik 2(m+n+p)delta; dla pary komutującej x⊗t i x⊗t^-1 wartość B(x,x) niezerowa, każdy kobrzeg zerowy; czysty |
| lie:def:loop-central-extension 420–439 | PASS | PASS | Suma prosta jako przestrzeń, nie jako podalgebra, typy i oraz pi; czysty |
| lie:prop:loop-central-extension 441–491 | PASS | PASS | Zastosowanie klasyfikacji bez ograniczenia wymiaru, centralność jądra, centrum L zerowe przez test stopniem zero, centrum rozszerzenia dokładnie Cc; czysty |
| lie:prop:loop-extended-derivation 493–530 | PASS | PASS | Zanik centralnego składnika przez (m+n)m delta, reguła Leibniza dla dowolnych u,v i skalarów; czysty |
| lie:def:loop-affine-extension 532–552 | PASS | PASS | Jawny nowy składnik Cd i nawias, d odróżniony od operatorów; czysty |
| lie:prop:loop-affine-extension 554–628 | PASS | PASS | Trójliniowość i antysymetria J, wszystkie 4 przypadki liczby argumentów d, ideał, centrum testami stopnia 0 i 1; czysty |
| Ograniczenie zakresu 630–635 | PASS | PASS | Brak nieudowodnionej uniwersalności i tezy o wymiarze H²(L,C); czysty |

Dwa defekty S3 w 3 miejscach; R3 bez nowych defektów. Zmiany nie modyfikują reguł działania, hipotez matematycznych, obliczeń ani etykiet. Pozostałe 15 jednostek (6 dowodów) sprawdzone czysto i zachowane na nowym blobie: każda niezmieniona, dodana konwencja liczności zgodna z dotychczasowym użyciem, jawne typy tensora potwierdzają istniejący zakres, bez zmiany zastosowań. Nie zaliczono całej grupy 1: Laurent i derywacja stopnia czekają na osobny czysty odczyt. Grupa 2 czysta (9/9 jednostek, 4 dowody). Pierwsza stabilizacja 1/5 grup, 15/41 jednostek, 6/20 dowodów. Pełne rundy 0/2. Audyt naprawczy całego rozdziału wykonany wcześniej, lokalne poprawki w tej rundzie odnotowane osobno.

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

11/11 blobów zgodnych. 66/66 ref/eqref, 2/2 atlasref znalezionych w kontrolowanych plikach. 40 unikatowych etykiet, brak kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Brak pełnego resolvera, pełnej kontroli archiwów i checkoutu wykonawczego (P2 pozostaje otwarte; scan z oryginalnego modułu nie uruchomiono). CI/PDF nie uruchamiano przed odbiorem matematycznym. Bez aktywacji i zmian formalnych rejestrów.

Następnie czysty odczyt tylko dwóch poprawionych jednostek (Laurent i derywacja stopnia), z zachowaniem 15 czystych odczytów, oraz pierwsza stabilizacja grupy 3. Potem grupy 4–5.
