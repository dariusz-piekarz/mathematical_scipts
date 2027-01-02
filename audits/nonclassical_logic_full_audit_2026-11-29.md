# Audyt kontrolny NCL — całość
Data: 2026-11-29. Gałąź: `biblioteka-matematyczna-iteracja-6`.

## Rewizja zwalidowana
- `8d89fc5d28113b411bd1f0a9c7bbb71a371ee840`: [CI NCL 46264467352](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46264467352), 16/16 testów, kompilacja i kontrola logu — sukces.
- [Artefakt 15311343508](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46264467352/artifacts/15311343508), PDF 269 stron, 1748706 bajtów.
- [Wspólny CI logiki 46264438438](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46264438438): sukces na rewizji `370c73f3c74414bd82234d23130c3546dee5e17e` zawierającej ostatnie zmiany matematyczne; późniejszy commit dodał testy NCL.
- Przegląd miniatur wszystkich 269 stron, powiększenia stron pliku 44, 108, 124, 175, 199, 211, 248 i 258. Kontrola bloków tekstowych nie wykazała wychodzenia poza stronę. Log bez trafień dla przepełnionych poziomych pudełek, niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków, błędów poleceń i zakładek.
- Początki rozdziałów w PDF (strony pliku): 8, 51, 71, 94, 128, 156, 191, 204, 229, 249.

## Audyty matematyczne
- 01–02: zasada rozszerzania, dodatnie przekroje, kontrmodele skończonych łańcuchów MV, przypadki brzegowe sekwentów.
- 03–04: IPC, filtracja, kontrmodele, reprezentacja Heytinga, dualność Esakii, Rieger–Nishimura.
- 05–06: dedukcja globalna, siedem operatorów S4, postacie normalne S5, pełność i korespondencja, filtracja i euklidesowość, Sahlqvist.
- 07–08: tablice FDE/LP, odzyskanie konsekwencji klasycznej, residuacja, pełność i eliminacja cięcia Lambeka, rozmiar drzewa dowodu.
- 09–10: zob. raport nonclassical_logic_ch09_ch10_visual_audit_2026-11-29.md.

Audyt matematyczny obejmował ręczne przeglądy wybranych dowodów, a nie formalną weryfikację każdego twierdzenia. Zachowano wskazane w rozdziałach odwołania do zewnętrznych twierdzeń bez pełnych dowodów. Nie dodano ćwiczeń.

## Ostatnia korekta wizualna
Na stronie pliku 44 wykryto nakładanie się prostokątów etykiet -1 i 0 na osi wykresu arytmetyki liczb trójkątnych (ok. 1,24 pt). W rewizji `1109dcb5dd12496c5d1bb3b464417b7c1cc6ccd2` etykietę 0 wyśrodkowano, ujednolicono odstępy od osi i dodano kreski podziałki. Zmiana jest lokalna; wymaga potwierdzenia nowego CI i podglądu zmienionego rysunku. Nie oznaczamy najnowszej rewizji jako ostatecznie zwalidowanej przed tą kontrolą.
Nie scalano z main.

## Potwierdzenie ostatniej korekty
- Rewizja `1109dcb5dd12496c5d1bb3b464417b7c1cc6ccd2`: [NCL CI 46265054477](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46265054477), zakończony sukcesem, 16 testów.
- [Wspólny CI logiki 46265054493](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46265054493) oraz [terminologia 46265054449](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46265054449): sukces.
- [Artefakt 15311543027](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46265054477/artifacts/15311543027): PDF 269 stron, 1748787 bajtów.
- Ponownie wyrenderowano i obejrzano stronę pliku 44 w 180 dpi. Etykiety -1, 0 i 1 są rozdzielone, a kreski podziałki odpowiadają ich pozycjom. Sprawdzono pobrany log: brak przepełnionych poziomych pudełek, niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków, niezdefiniowanych poleceń i zduplikowanych celów hiperłączy.
- Status: etap stabilizacji NCL zamknięty w przyjętym zakresie. Ograniczenia audytu matematycznego opisane powyżej pozostają aktualne. Nie scalano gałęzi z main.
