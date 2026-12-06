# AM1 — odbiór techniczny zmienionych bloków (05.12.2026)

CI: [47502745190](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47502745190), commit 2fe764bc68d0eb7fe93990f523367fc4374aa623, job 145620203224, success. Kroki Regression tests, Generate RTPC external labels, Compile book, upload artefaktu i diagnostyki: success. Artefakt 15926155107, mathematical_analysis_i.pdf, 303 strony (PDF). Bramka notacji 47502745130: success. Regresje między skryptami 47502745001: failure w tej migawce; późniejsze zmiany testów nie są tu zaliczone jako PASS.

Porównanie GitHub 2fe764bc...237fa4b2: 10 commitów, 15 zmienionych ścieżek; żadna nie jest rozdziałem AM1, plikiem głównym AM1 ani źródłem RTPC, ani preambułą lub workflow. Aktualne źródła AM1-18 d7729f36ef223841b960698843b81bd1262d8693, AM1-22 e9a72dcd38f3bbfc8cbead917d136d2fdcf82277, AM1-30 06837c07030ae431fb3a766e401654432057fb9e, AM1-33 34cf004e79f95367e2dede975ae88e464025457a zgodne z mapą integracji (z uwzględnieniem poprawki AM1-30). AM1-35 wg mapy followup 51dc9a627d5828616b2618dfccd6af1e3aaa28d1. Na 237fa4b2 walidacja PR 47503538237 skipped, nie traktowana jako PASS. Bramka notacyjna 47503530640 success.

## Rzeczywista kontrola wizualna
Pobrano ZIP z artefaktem 15926155107, rozpakowano PDF i wyrenderowano wskazane strony.
- AM1-18: strony PDF 135–138 (druk 129–132). Wszystkie nowe definicje, wzory momentów i oszacowania czytelne, odsyłacze mają numery. Ostatnia strona zawiera tylko krótką sekcję 18.8 — dużo wolnego miejsca, opcjonalna korekta składu, nie błąd matematyczny.
- AM1-22: PDF 174–177 (druk 168–171), cały blok 22.8 na 174–176; dowody, przykłady, odsyłacze czytelne.
- AM1-30: PDF 228–231 (druk 222–225), cały blok 30.8 i dalsze reprezentacje. Rysunek impulsów n=2,4,6 i podpis widoczne, bez kolizji; wzory i odsyłacze czytelne.
- AM1-33: PDF 248–249 (druk 242–243); odsyłacze do 30.8.1 i 30.8.2 widoczne, wniosek parametryczny zachowany.
- AM1-35: PDF 265,267,275,277–281,284 (druk 259,261,269,271–275,278); sprawdzono wskazane strony z odsyłaczami do 22.8/30.8, wykresy i skład, bez zauważonych kolizji lub ucięć.

Wniosek: kompilacja i celowana kontrola wizualna nowych bloków AM1 PASS; nie oznacza odbioru całych 303 stron ani formalnego E3/DG-01 wszystkich rozdziałów. Nie nadano nowych statusów formalnych. Przed wycofaniem źródła AM2-12 trzeba uzgodnić zależności oraz aktualną regresję między skryptami i rejestry. Nie zmieniono TeX.