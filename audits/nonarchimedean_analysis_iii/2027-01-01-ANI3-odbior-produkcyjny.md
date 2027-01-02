# ANI3 — pełny odbiór produkcyjny (1 I 2027)

Kandydat końcowy ITER6 703876182faaff08e81a57765e6eaf13c892ed85.
48 rozdziałów i wprowadzenie (49 kanonicznych źródeł);
561 pełnych dowodów, 118 przykładów, 841 etykiet,
1448/1448 odsyłaczy (1307 wewnętrznych, 141 kwalifikowanych,
57 zewnętrznych właścicieli), 101 różnych ścieżek zależności.

Lokalne raporty wszystkich rozdziałów, globalna macierz,
raport korekt terminologicznych i spójności oraz
rewalidacja składu dokumentują zakres DG-01/E3/S3/R3.
Są to autorskie krytyczne odczyty, nie niezależna
recenzja ludzka. Głębokie twierdzenia zewnętrzne
jawnie oznaczono w źródłach.

- 48/48 regresji PASS: 3 487 739 dokładnych asercji.
  Struktura 2/2; Reader ANI3 3/3, ANI2 3/3, ANI1 3/3.
  Routing 23/23, manifest --check PASS, styl kodu PASS.
- Pierwszy pełny kandydat 436ebd0eb57e8e78ac8d3a3a539cfa8839a477c0,
  dedykowany workflow 53129064045 SUCCESS, artefakt 18396718611,
  342 strony. Jedyna stwierdzona usterka składu: na stronie PDF 75
  sam akapit bibliografii. Poprawiono łamanie bez zmiany matematyki,
  etykiet, odsyłaczy, przykładu lub dowodu. Nowe bloby, macierz
  i manifest odnotowano w 2027-01-01-ANI3-rewalidacja-skladu.md.

## Bramki produkcyjne

| Bramka | Workflow | Commit | Wynik |
|---|---:|---|---|
| Dedykowany ANI3 (walidacja, regresje, PDF) | 53129637335 | 7038761 | SUCCESS |
| Canonical content index and reference checks | 53129637327 | 7038761 | SUCCESS |
| Algebra books manifest validation | 53129063875 | 436ebd0 | SUCCESS |
| Mathematical notation and terminology gate | 53129637290 | 7038761 | SUCCESS |
| Polish mathematical terminology | 53129637292 | 7038761 | SUCCESS |
| Sequential compactness terminology | 53129637674 | 7038761 | SUCCESS |
| Chart terminology — mapa | 53129637381 | 7038761 | SUCCESS |
| Grading and highest-weight terminology | 53129637306 | 7038761 | SUCCESS |

8/8 właściwych bramek. Dodatkowo Global code listings style
53129063611 SUCCESS na 436ebd0, router 1/3 53129064459,
2/3 53129064499, 3/3 53129064490 i scoped request contract
53129064458 SUCCESS na 436ebd0. Te wspólne wejścia
pozostały niezmienione w korekcie ANI3-11, więc nie
uruchamiano ich ponownie; dedykowany workflow ponownie
zaliczył manifest i Reader. Linear and control theory
manifest 53129637640 SUCCESS na 7038761.
Nie utożsamiamy wyników automatycznych bramek innych tomów
z odbiorem ANI3.

## Końcowy PDF

Workflow 53129637335, job 164522979033 SUCCESS.
Artefakt ANI3-PDF 18397043195 (ZIP 2 236 109 bajtów,
SHA256 0e28047f9aa881e1b4fe958ebfef6ec67bf3e610607d26081704b1aff205fa2c).
PDF 342 strony, SHA256
ecad62e0e502380e754596a6b9b105e994cdb48f98667ab13e6c2d74f2cdf891.
1609 linków wewnętrznych, 72 URI, 1531 nazwanych celów,
300 zakładek (49 zakładek poziomu rozdziału wraz z intro).
Czysty log: brak niezdefiniowanych odsyłaczy, kolizji nazw,
przepełnień, brakujących znaków i niedozwolonych znaków
zakładek. Brak tekstu poza stroną, błędnych linków,
stron o <=10 liniach poza zamierzoną stroną tytułową.

Wizualnie przejrzano 342/342 strony kandydata 436ebd0.
Po korekcie porównano rastry SHA256 wszystkich 342 stron:
340/342 identyczne; strony PDF 74 i 75 ponownie obejrzano.
Ostatnie stwierdzenie rozdziału 11 wraz z dowodem
i bibliografią mieści się na stronie 75; brak uciętych
fragmentów. Spis treści pozostał identyczny; najmniejsza
zmierzona odległość właściwego tytułu od numeru strony
18,82 pt. Pełny końcowy PDF odebrany.

Formalne statusy aktualizujemy przyrostowo tylko dla ANI3.
