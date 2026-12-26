# OP — uzgodnienie odbiorów z rejestrami, 04.12.2026

Odczytano i porównano właściwe raporty końcowych stabilizacji dla wszystkich 28 rozdziałów z aktualnymi blobami. Nie powtarzano pełnych audytów matematycznych. 25 raportów zawiera aktualny blob; trzy różnice sprawdzono porównaniem pełnych źródeł z rewizją odbioru.

- OP02: a7ce24bc127f313968bff80a35602b9d59e9719e → abe7d0d10ea38518242a049a82d5d7543739cc8a. Wyłącznie trzy zmiany słowa „włączenie” na „zawieranie” w dowodzie o porządku i iloczynie rzutów. Tezy, obliczenia i przykłady niezmienione.
- OP04: fc6ce1bb124e2c31fc939cfdd6fb50920599171b → 01e03d32829845fb1d0e9159e8d247d31a56c056. Wyłącznie „Włączenie A” → „Naturalne zanurzenie A” w opisie monotoniczności i współkońcowości. Matematyka i przykłady niezmienione.
- OP16: 264a7787fe2018b8f390fa33059226d0065105c1 → 15155b9d5024f2343a591cb45233bbfbe41aedb4. Wyłącznie redakcja wprowadzenia do macierzy w przykładzie 16.6; obliczenia i hipotezy identyczne.

Porównanie drzew 3c2c787f83097d6b9411347b13644c8f97e86eac i aktualnej gałęzi: 28/28 identycznych blobów OP. CI książki 47332364590 PASS, terminologia 47332364442 PASS, bramka standardów 47332364415 PASS. Aplikacja 47332364499 cancelled. Artefakt 15839204712, 196 stron. Ponownie wyrenderowano i obejrzano wszystkie strony OP02 (PDF 13–18), OP04 (25–32), OP16 (104–109), dodatkowo OP20 (126–133): 28 stron, brak zauważonych kolizji, obciętych wzorów i nierozwiązanych numerów odsyłaczy. Końcowy log nie zawiera dopasowań Overfull, undefined references, Undefined control sequence, multiply-defined labels, Missing character, LaTeX Warning Reference/Citation undefined ani linii rozpoczynających się od !. Dla pozostałych 24 rozdziałów wykorzystano dowody wizualne z raportów odbioru identycznych źródeł, nie deklaruje się ponownego obejrzenia całej książki.

Wniosek: udokumentowane odbiory przykładów, w tym ponowne odczyty i kontrole CI/PDF, uzasadniają przeniesienie E3 dla wszystkich 28 rozdziałów do rejestru przykładów. Różnice redakcyjne w OP02/04/16 nie wymagają ponownego audytu obliczeń. Globalny odbiór aplikacji i CA/SCV nie są częścią tego rozstrzygnięcia.

Rejestr M: należy uzgodnić inwentarz do 28 aktywnych rozdziałów i powiązać dowody wykonanych audytów matematycznych. Odróżnić historyczny odbiór matematyczny od potwierdzenia konkretnego standardu szczegółowości DG-01; tam, gdzie raport nie dokumentuje pokrycia tego standardu, nie przypisywać automatycznie verified. Nie zmieniano źródeł matematycznych.

## Bloby poddane uzgodnieniu

- OP01: c514603e15d4e0665173dffc0adcb73cf3cc0ab7
- OP02: abe7d0d10ea38518242a049a82d5d7543739cc8a
- OP03: 1cef580f04a5ffa42a3daa4572d585e996e306f3
- OP04: 01e03d32829845fb1d0e9159e8d247d31a56c056
- OP05: cd70d1c900fd52d5d98f7c21cd1a4d0c3b4e2798
- OP06: 58e3daebc5e72156b4c5dcaed0331ffeb5b1795d
- OP07: 0d7e7cc5483dd53cfa6a8d3fb3ba2f073f04c906
- OP08: a118ab8a074b927b7c8c75c52cedb2dad4166cd5
- OP09: a7ab69bee92edb2f604e7ecfbd01e1da797587f6
- OP10: 9544b6be77b65cd4072dd9bb5d57aca3f82c59bd
- OP11: ff793d0b3d53ea8c56258a70e54d5f4fd59e875b
- OP12: 4f89bc7e4324359d9d03d7e1ec345203d42bfa0d
- OP13: cdf88b56535c03b14db20fa66ee345f38bc08111
- OP14: 74d3701503c238394121572c240ce714b62f8dad
- OP15: 912d84eca1a2ac64c1f50d8e003ffa6238ba510f
- OP16: 15155b9d5024f2343a591cb45233bbfbe41aedb4
- OP17: d03ff5c2d7309785b9589914806f32ad59757f00
- OP18: 0d6ef5371ec0f486b105d09d45fcb6abc9809bb4
- OP19: 44fb6ebf05913f8f21e75d6af3c781158186a2c2
- OP20: 11e72bf74a7632e6a2fdd7eb1a0f858ef4b320a3
- OP21: 361321f755e6daaecaeb9a49589bc66a1ef8cbdd
- OP22: eb7509c3f16ef35d1fec8aadd17b5fe8f1364756
- OP23: 22f91517bfd43541cc79b2c48fd486043476950d
- OP24: f00f43cac58153bb659eef778ccb0b0735707f70
- OP25: 26aac2c4549fe31d13f05c34edeacf6ce1b0498b
- OP26: b77edbce8fb59257d5b425387a0df0d7495f27e8
- OP27: 65e93a6044b9e9cc12d3bd745c14f79d609b7f0f
- OP28: 0530ba883a8b6cc573e5a4651044a31912105822
