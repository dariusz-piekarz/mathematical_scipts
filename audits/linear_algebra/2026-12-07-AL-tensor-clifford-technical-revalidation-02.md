# AL — odbiór CI, PDF i lokalna rewalidacja AL-24 (07.12.2026)

Migawka b6a6edb7461a4bebf5ba120bbb385f661ebdd35c. CI na commicie 12e071aa25298330b6c60bb44d68fb14b18cbd46: 47834789016 PASS; job 146682705788. Notacja 47834788962 PASS; terminologia 47834788905 PASS. Walidacja 34 rozdziałów AL/TS, 424 dowodów, 1173 etykiet, odsyłacze zwykłe, testy matematyczne, stabilizacja plików pomocniczych, brak ostrzeżeń w końcowych logach, manifesty PASS. Ogólny walidator repozytorium rzeczywiście wypisał "Validation passed: imports, 20 archived source baselines, chapter assets and catalog"; nie utożsamiać tego z odrębnym pełnym resolverem kwalifikowanych odsyłaczy aplikacji.

Artefakt 16066062125 pobrano i rozpakowano. AL 306 stron, TS 75 stron (końcowy log). SHA Git pięciu źródeł z artefaktu identyczne z aktualnymi:
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: d248c1b2b36bbb3c6fe25e72c6f4793144ccc636
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: ff1ca39cbd4b715c610635abe9ed8768206656d4
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 0ebdd22af0b85d4b0f3449e257394c70258283eb
- chapters/pl/linear_algebra/23-algebry-clifforda.tex: df790bb444afeefd295c86ff1d45bcb579f80a4f
- chapters/pl/linear_algebra/24-grupy-pin-spin-i-spinory.tex: 04c9d6f300ef87b458047456aecf0b555806b35d
Wizualna kontrola renderów 15 fizycznych stron PDF AL: 110–112, 116–117, 131, 181–184, 248–252. Nowe twierdzenia, wzory, tabela Clifforda i otaczające fragmenty mieszczą się na stronach, brak widocznych problemów składu na przeglądanych renderach. Nie oznacza to ponownego wizualnego audytu wszystkich 306 stron.

AL-24: blob bez zmian. Pierwotne źródło AL-23 z commitu 01510d57d5fb8012c055b9f9b0b57299eae3bdd1 (blob 6d90013dd6c66d347e5ae2ac78b4c1a194aa979e) po pominięciu końcowych białych znaków jest dokładnym prefiksem zintegrowanego AL-23. Zachowano wszystkie 11 starych etykiet. Odczyt siedmiu wystąpień odsyłaczy z AL-24 do starych etykiet AL-23: ch:lin30-clifford (1), thm:lin30-cliff-baza (4), eq:lin30-cliff-orto (2). Odsyłacze nadal dotyczą niezmienionego materiału, w tym bazy, reprezentacji zewnętrznej i relacji antykomutacji w ujemnej konwencji euklidesowej. Nowa definicja Cl_{0,n} tę konwencję zachowuje. Lokalna rewalidacja tej zależności PASS, bez ponawiania dowodów AL-24. Pełny resolver i pozostałe zależności nie były w tej partii osobno odbierane.

Formalne E3/DG-01 dla zmienionych rozdziałów nadal do zamknięcia po rozliczeniu pozostałych zależności i rejestrów. Brak zmian TeX. Przykładów nie przeliczano.
