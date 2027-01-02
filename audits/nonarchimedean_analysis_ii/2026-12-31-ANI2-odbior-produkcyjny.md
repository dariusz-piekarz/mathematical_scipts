# ANI2 — pełny odbiór produkcyjny (31 XII 2026)

Kandydat końcowy ITER6 ac09f6986ab7b2412276bbf0cf8156659bfca2b6.
42 rozdziały + wprowadzenie (43 kanoniczne źródła).
424 dowody, 100 przykładów, 665 etykiet z wprowadzeniem;
1087/1087 odsyłaczy (832 wewnętrznych, 255 kwalifikowanych,
60 zewnętrznych właścicieli), 96 różnych ścieżek zależności.

Lokalne raporty wszystkich rozdziałów, globalna macierz,
raport korekt matematycznych (ANI2-33: właściwa normalizacja
R-analityczności z dowodami restrykcji, skończonych zer oraz
pierwotnej), rewalidacja konsumentów i terminologii,
aktywacja oraz rewalidacja spisu treści tworzą dowód odbioru.
Są to autorskie krytyczne odczyty DG-01/E3/S3/R3,
nie niezależna recenzja ludzka. Głębokie wyniki
zewnętrzne są jawnie oznaczone w źródłach.

- 42/42 pliki regresyjne PASS: 2 944 447 dokładnych asercji
  i 4418 dodatkowych asercji numerycznych. Struktura 2/2,
  Reader ANI2 3/3, ANI1 3/3; routing 23/23, manifest --check PASS,
  globalne listy kodu 140 preambuł zsynchronizowane.
- Pierwszy pełny kandydat 00c2114e40b33220c3d72e58ef521947abeea48d,
  dedykowany workflow 53030836507 SUCCESS, artefakt 18356802593,
  304 strony. W spisie treści dwa tytuły zbliżały się do
  numerów stron (1,34 i 0,63 pt). Korekta wyłącznie preambuły
  i mastera zwiększa szerokość pola numeru i prawy margines
  spisu. Nie zmieniono rozdziałów, ich matematycznych
  zależności ani manifestu. Raport 2026-12-31-ANI2-rewalidacja-skladu.md.

## Bramki produkcyjne

| Bramka | Workflow | Commit | Wynik |
|---|---:|---|---|
| Dedykowany ANI2 (walidacja, regresje, PDF) | 53031522480 | ac09f69 | SUCCESS |
| Canonical content index and reference checks | 53030835460 | 00c2114 | SUCCESS |
| Algebra books manifest validation | 53030835705 | 00c2114 | SUCCESS |
| Mathematical notation and terminology gate | 53031522471 | ac09f69 | SUCCESS |
| Polish mathematical terminology | 53031522689 | ac09f69 | SUCCESS |
| Sequential compactness terminology | 53031522455 | ac09f69 | SUCCESS |
| Chart terminology — mapa | 53031522468 | ac09f69 | SUCCESS |
| Grading and highest-weight terminology | 53031522666 | ac09f69 | SUCCESS |

8/8 właściwych bramek. Dodatkowo global code listings style
53031522658 SUCCESS dla ac09f69. Canonical i manifest
nie zostały wyzwolone przy zmianie wyłącznie formatowania
spisu i raportu; ich wejścia (źródła rozdziałów, katalog,
manifest, właściciele odsyłaczy) są niezmienione, a dedykowany
workflow ponownie zaliczył manifest i Reader.
Dwie automatyczne bramki algebry spoza zakresu ANI2
na 00c2114 wykazały znaną niespójność AP-05:
test_abstract_algebra_ch13.test_03_balanced_proofs_and_environments
oczekuje 8 dowodów, a aktualne wejście zawiera 11.
Potwierdzono brak zmian tego pliku i testu od stanu przed
korektami ANI2; wynik odtworzono lokalnie. Nie maskowano
ani nie zmieniano niezwiązanej bramki. Dedykowane dla ANI2
i wymienione współdzielone bramki są faktycznie zielone.

## Końcowy PDF

Workflow 53031522480, job 164208859749 SUCCESS.
Artefakt ANI2-PDF 18357891333 (ZIP 1 987 760 bajtów,
SHA256 3e4a959be959ecd0f249783b905e2ed2a0a09e66873615ed55a72cc6f0b688f1).
PDF 304 strony,
SHA256 14c7410621237f0fcb1c8ddb18b066c1d339ae0169ee02c2cec2cf100164982e.
1070 linków wewnętrznych, 1199 nazwanych celów,
235 zakładek (43 zakładki poziomu rozdziału wraz z intro).
Czysty log: brak niezdefiniowanych odsyłaczy,
kolizji nazw, przepełnień, brakujących znaków
i niedozwolonych znaków zakładek. Bez tekstu poza stroną,
błędnych linków i krótkich stron według progu <=10 linii
(poza zamierzoną stroną tytułową). Zakończenia rozdziałów
o mniejszym wypełnieniu zawierają pełny fragment tekstu,
bez pustych stron lub uciętych wzorów.

Wizualnie przejrzano 304/304 strony kandydata 00c2114;
297/304 rastrów końcowych jest identycznych SHA256.
Ponownie obejrzano wszystkie siedem zmienionych stron 2–8.
W spisie nie ma odstępów między ostatnim fragmentem
tekstu a numerem strony mniejszych od 5 pt (dwa
zidentyfikowane miejsca poprawione). Treść i kolejność
rozdziałów zachowana. Pełny końcowy PDF odebrany.

Formalne statusy aktualizujemy przyrostowo tylko dla ANI2.
