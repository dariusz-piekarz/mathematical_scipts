# GMK-INV01 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 0a7e66aa59f1585aac509d24ebc9c12c9a092c71.
## Zakres
Inwersja okręgowa, konstrukcja syntetyczna, odległości i kąty, obrazy uogólnionych okręgów, kryterium ortogonalności, nierówność Ptolemeusza i zamiana stycznych okręgów na proste równoległe; rzut stereograficzny, sfera Riemanna i CP¹; grupa Möbiusa/anty-Möbiusa, dwustosunek, normalizacja trójek, pełność grupy bez zakładania ciągłości, klasy sprzężenia, stabilizator dysku i półpłaszczyzny oraz PSU(2). Sześć ilustracji.
## Audyty
Dwa niezależne pełne odczyty (matematyka oraz hipotezy/semantyka i ilustracje) — PASS po lokalnych doprecyzowaniach konstrukcji, definicji, znaków, warunków styczności, oznaczeń CP¹, iniekcji i nazw. Osobny odbiór przez oba odczyty dodanej delty PSU(2), również PASS po przywołaniu lematu Schwarza i doprecyzowaniu metryki sferycznej.
- 6000 prób: 2000 inwersja/obrazy okręgów/pochodna, 2000 Möbius/dwustosunek/normalizacja, 2000 stereografia/dysk/metryka — PASS. Testy uzupełniają dowody; nie ponawiano testów na niezmienionych wzorach.
- Reader: 47 dokumentów, 2323 obiekty, 821 etykiet, 727/727 odsyłaczy, zero duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## Plan
Po GMK-46 zmieniono kolejność prac: GMK-INV01, pełna część GMK-EL01–10, później GMK-47–57; orbifoldowa pozostaje osobnym skryptem. W roboczym PDF-ie INV01 dodano jako rozdział 47 po zakończonych rozdziałach; w układzie końcowym część eliptyczna po sferycznej, inwersyjna po hiperbolicznej, atlas na ostatnich stronach. Zachować identyfikatory źródłowe.
## SHA256 źródeł
3a3798f2f81e2c06c74081a6baeb1ec10f8dd807175cfc38b239bb57c971f961  INV01-geometria-inwersyjna-i-mobiusa.tex
8b553bb279d5ae925fec5245a99cc7b3d9ac6d9d9228408ee9d8a2c7eb801615  podglad-01-46-INV01.tex
6af693b24ad9fd0f034e35592181741a116367c384e37b28ca7355a231d0a0d8  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
469 stron, część inwersyjna od s. 457 i rozdział od s. 458 (roboczo nr 47). 1091 linków, zero błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 458–469 i sześć ilustracji obejrzano; brak widocznych komend TeX oraz dawnej terminologii. Rozłożenie końcowego akapitu wyrównać przy finalnej integracji części.
