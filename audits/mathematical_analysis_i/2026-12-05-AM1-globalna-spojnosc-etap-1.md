# AM1 — globalny audyt spójności, etap 1 (otwarty)

05.12.2026. Migawka źródłowa a3dbae15d26af0e5f21bdead34629d3726c38543. Przed zapisem ponownie porównano stan 1dfb49df66ca9f24e0d1276cf6de19ce5fd09819 z CI 65bc79c5b5f884de306f90c45801f17f7250163a w zakresie źródeł i wejść workflow. Nie powtarzano E3/DG-01.

## Potwierdzone
- 37 aktywnych plików TeX, 37 wpisów books.json, zgodna kolejność wejścia books/pl/mathematical_analysis_i.tex. 37/37 blobów zgodnych z global_library_inventory.json na migawce źródłowej.
- CI 47515894189, job 145661237556: rzeczywiście success, wszystkie kroki success. Centralny rejestr miał CI stale dla 37 rozdziałów, w tym 8 nieaktualnych blobów. Uzgodniono CI z dowodem i zachowano historię. PDF stale 37/37 pozostawiono do uzgodnienia z wcześniejszym udokumentowanym odbiorem; nie wykonano nowej kontroli binarnej PDF.
- AM1-18 zawiera sześć etykiet Bernsteina/Weierstrassa migrowanych z AM2-12, w AM2-12 brak ich deklaracji; wszystkie sześć aliasów ma właściwy cel. Stone–Weierstrass pozostaje w AM2-12. Pięć sprawdzonych historycznych odsyłaczy AM2 do AM1 (Rolle, Lagrange, wypukłość, całkowalność funkcji ciągłych, całkowanie przez części) ma prawidłowe aliasy do AM1-22/26/30/31 oraz deklaracje w tych rozdziałach. Nie zmieniano AM2.
- AM1-23 ma jawne wyprzedzające użycie podstawowego twierdzenia rachunku całkowego AM1-30 w dowodzie izomorfizmu C^k. Poprzedni raport integralności potwierdza niezależność dowodu AM1-30; sam odsyłacz nie jest cyklem. W tym kroku odczytano dowód AM1-23.
- AM1-36 używa charakterystyki AC z RTPC-03. Odczytano dowód RTPC-03: korzysta z wyników o wahaniu, ME i GMT, a nie z tej charakterystyki w AM1-36. Wzajemny import AUX AM1/RTPC to zależność składu, nie dowód cyklu logicznego; workflow najpierw tworzy kontekst, potem RTPC, następnie końcowe AM1.

## Otwarte rozbieżności
- Brak katalogu chapter-36 z testem test_*.py dla AM1-36; istnieje sześć katalogów chapter-38–43 zawierających testy arytmetyczne migrowanych tematów Denjoya, Perrona, Riemanna–Stieltjesa, Kurzweila–Stieltjesa i porównań HK. Workflow nadal uruchamia je w zakresie AM1. Nie usuwano testów: najpierw sprawdzić pokrycie po stronie RTPC oraz ewentualne testy Lebesgue'a w innych katalogach.
- PDF stale w rejestrze wymaga uzgodnienia z raportem końcowego odbioru.
- Globalna analiza wszystkich deklaracji i użyć etykiet, odsyłaczy kwalifikowanych, grafu dowodowego z klasyfikacją zapowiedzi oraz duplikatów semantycznych nie jest zakończona. Odczyt wszystkich 37 źródeł w jednej operacji przekroczył limit wywołań; nie deklaruje się PASS globalnego S. Dotychczasowy raport integralności zmienionych fragmentów zachowuje ważność w swoim zakresie.

Brak zmian TeX, AM2, RTPC lub aplikacji. Status globalny: in_progress.
