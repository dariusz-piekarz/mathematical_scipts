# OP — odbiór techniczny po korektach DG-01 (2026-12-04)

- CI książki OP: 47355778529, job 145119775778 PASS (regresje OP28, kompilacja, kontrola logu, upload). Rewizja 2e2644c012131ec647ee3e075f7668196134ad35.
- PDF: artefakt 15853176387, 196 stron. Poprzedni odebrany artefakt 15839204712, również 196 stron.
- Porównanie renderów PyMuPDF (1 px/pt, wszystkie 196 stron): 192 identyczne; różnią się wyłącznie strony PDF 66, 124, 135, 136. Spis treści identyczny. Cztery zmienione strony obejrzano przy 1,5 px/pt; korekty widoczne, bez nowych usterek składu. Nie powtarzano kontroli identycznych stron.
- Terminologia: 47355778157 PASS. Globalna bramka 47355778166 FAIL wyłącznie z powodu AM1-25:160 (embedding-context, „włączamy”); poprawiono na „rozpatrujemy” w 951aa0774e18ac03e82fd16ccf7c07d96f3693e6; bramka 47357061318 PASS, terminologia 47357061281 PASS.
- Porównanie drzewa: wszystkie 28 źródeł OP identyczne między rewizją CI OP i rewizją bramki PASS; na moment kontroli 31 plików (28 rozdziałów, plik książki, preambuła, test OP28) zgodnych z rewizją CI.
- Aplikacja anulowana (47355778345, 47357061255); dodatkowy test migracyjny 47357061231 FAIL (test_canonical_label_owners, chapter 25), poza zakresem OP; nie naprawiono.
- Odbiór techniczny książki OP oraz E3 po trzech korektach potwierdzony. Nie ponawiano dowodów ani przykładów. Formalny DG-01, zewnętrzne twierdzenia, CA/SCV i regresja aplikacji pozostają otwarte. Nie testowano klikalności odsyłaczy w aplikacji.
