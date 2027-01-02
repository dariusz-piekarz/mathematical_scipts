# ANI4 — odbiór produkcyjny

Kandydat: ITER6 1a0350a9a2386c6d51f51f23036d2468c757df19.
56 rozdziałów i wprowadzenie, 992 jednostki w macierzach,
605 dowodów, 155 przykładów. Pełny zakres planu ANI4,
lokalne raporty DG-01/S3/R3/E3, globalny odczyt spójności,
1303/1303 odsyłaczy (1127 wewnętrznych, 176 kwalifikowanych,
52 zewnętrznych właścicieli). 56/56 regresji,
8 716 268 dokładnych asercji. Regresje nie zastępują dowodów.
Autorski krytyczny odbiór, nie niezależna recenzja ludzka.
Globalna macierz i raport 2027-01-01-ANI4-globalny.md
zachowują dowody, zależności i historię lokalnych odbiorów.

Pierwsza aktywacja 69147e1: dedykowana kompilacja sukces,
Chart oraz canonical niezaliczone. Naprawiono pełną odmianę
terminologii map, a na 7db958b wszystkie siedem wywołanych
bramek zakończyły się sukcesem, wraz z już zaliczonym
manifestem algebraicznym. Z 422-stronicznego artefaktu
usunięto dwie samotne końcówki (spis treści i ANI4-23);
nowa kompilacja 1a0350a skraca tom o dwie strony.
Zmiany składu nie zmieniły twierdzeń ani dowodów.

## Bramki produkcyjne

| Bramka | Workflow | Commit | Wynik |
|---|---:|---|---|
| Dedykowany ANI4 (manifest, Reader, regresje, PDF) | 53175438967 | 1a0350a | SUCCESS |
| Canonical content index and reference checks | 53175438979 | 1a0350a | SUCCESS |
| Algebra books manifest validation | 53174295385 | 69147e1 | SUCCESS |
| Mathematical notation and terminology gate | 53175438986 | 1a0350a | SUCCESS |
| Polish mathematical terminology | 53175439465 | 1a0350a | SUCCESS |
| Sequential compactness terminology | 53175438962 | 1a0350a | SUCCESS |
| Chart terminology — mapa | 53175439046 | 1a0350a | SUCCESS |
| Grading and highest-weight terminology | 53175439068 | 1a0350a | SUCCESS |

8/8 właściwych bramek. Manifest algebraiczny na wcześniejszym
commicie zachowuje ważność, bo od 69147e1 nie zmieniono jego
wejść; korekty dotyczą wyłącznie ANI4. Lokalnie routing 23/23,
Reader ANI1–3 9/9 i ANI4 3/3, test struktury 2/2,
synchronizacja stylu kodu 144 preambuł PASS.
Dedykowany workflow ponownie zaliczył regresje, manifest
i Reader. Nie utożsamiamy wyników automatycznych bramek
innych treści z odbiorem ANI4.

## Końcowy PDF

Workflow 53175438967, job 164666863145 SUCCESS.
Artefakt ANI4-PDF 18414994728 (ZIP 2 675 680 bajtów,
SHA256 059968dc30d0784a5c163744aa61824290d2b2769d8b60326fcb84f14c124813).
PDF 420 stron, SHA256
c7cd5b73a6aa6e6c16bcb124e9318c87887c9fb98042f0f0d9c25238e042fdac.
1440 linków wewnętrznych, 145 URI, 1883 nazwane cele,
313 zakładek (57 na poziomie rozdziału wraz z wprowadzeniem).
Czysty log: brak niezdefiniowanych odsyłaczy, kolizji nazw,
przepełnień, brakujących znaków i niedozwolonych znaków
zakładek. Brak tekstu poza stroną, błędnych linków,
stron o <=10 liniach poza zamierzoną stroną tytułową.

Wizualnie przejrzano 420/420 stron końcowego kandydata
(35 arkuszy po 12 stron). Poprawiono osierocony wiersz
spisu i koniec rozdziału 23; ograniczenie GAGA mieści się
na stronie PDF 172. Spis treści 2–10, poprawne numery
i odstępy; najmniejsza zmierzona odległość właściwego
tytułu od numeru strony 69,09 pt. Brak uciętych fragmentów.
Pełny końcowy PDF odebrany.

Formalne statusy aktualizujemy przyrostowo tylko dla ANI4.
