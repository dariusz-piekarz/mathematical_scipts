# AL-13–16 — AL-13 odczyt naprawczy i uzgodnienie wcześniejszych audytów, 06.12.2026

Przydział AL-13–16, aktualne standardy i plan sprawdzone. Odczyt na 0d95cee9c40e2f5045ee2bb575a1fa449ac198cf. Bez rozszerzania zakresu.

## AL-13 — ortogonalność i rzuty

Blob 667e439d8792bb6b55a2c0ceabb278fa7fe83533 → 48253fcdc3dfc896d2279d3746019ad9760b7327. Historyczne dwa czyste audyty 02/03 z 22.11.2026 dotyczą cc5d09ff605ccf8bb7572ec56d4cc1f690edf3af; porównano całe źródła. Różnice przed niniejszą korektą: makro atlasref, techniczny tytuł sekcji, dwie wizualizacje i odsyłacz FA-13. Pozostałe źródło zgodne z historycznym blobem. Zachowano dowody wcześniejszych odczytów niezmienionych jednostek, z zastrzeżeniem aktualnych zależności.

Odczytano 15 dowodów, 6 przykładów, dwa akapity z listingami, schemat i uwagi.
- Dopełnienia: przecięcie jąder, dodatnia określoność, odwrócenie zawierania, addytywność; rozkład dla skończenie wymiarowego U, jednoznaczność, podwójne dopełnienie, U=0. Rzut, idempotencja, obraz, jądro, niezależność bazy, minimum i kontrakcja.
- Sprzężenie: funkcjonał F_w liniowy w v, Riesza dla skończonego V, sprzężenie równości, liniowość w w, jednoznaczność, wzór macierzowy; rachunek sprzężeń, jądra i obrazy. P²=P=P*; równości z macierzą Grama i przypadek r=0.
- Najmniejsze kwadraty: p w im A, istnienie przeciwobrazu, ortogonalność reszty, równania normalne, zbiór rozwiązań x0+ker A, m=0/n=0. Jedyny minimalizator normy przez rozkład ortogonalny. Złożenia rzutów i dopełnienie przecięcia tylko w skończonym wymiarze.
- Przykłady: rzut na prostą/hiperpłaszczyznę, idempotent nieortogonalny, macierz zespolona (B*B=2, reszty ortogonalne), regresja (a=7/6,b=1/2, reszta i norma²=1/6), niepełny rząd (x_min=(1/10,1/10)), nieprzemienne rzuty. Schemat: (2.8,1.4)·(-.75,1.5)=0. Dwie wizualizacje: norma wektora, zakres suwaka, ortogonalność u2 i warunek degeneracji, odróżnienie tolerancji numerycznej od równości matematycznej. Kod obu listingów zachowano bajtowo, nie wykonywano go ani nie odbierano renderów.
- Uzupełnienia: wstęp: A*; prop:lin13-dopelnienia; thm:lin13-rozklad; prz:lin13-prosta: rachunek; prz:lin13-prosta: hiperpłaszczyzna; wizualizacja rzutu: kąty; wizualizacja rzutu: norma i zakres suwaka; wizualizacja Grama–Schmidta; prz:lin13-oblique; prz:lin13-oblique: iloczyn; prz:lin13-complex-projection; thm:lin13-normal-equations: odwrotność; prz:lin13-regression; prz:lin13-regression: rozwiązanie; prz:lin13-rank-deficient. Łącznie 15 lokalnych zmian. Nie dodano nowych przykładów.
- 34 etykiety zachowane w identycznej kolejności; środowiska poprawnie zagnieżdżone. Przed korektą sprawdzono 15 różnych celów ref (AL-09, AL-12 i lokalne); nowe odsyłacze wskazują istniejące lokalne twierdzenia. AL-09 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3, AL-12 171edf2ced4448e5c4c00f9c111edaaa930e51bc. FA-13 thm:projection-convex13 istnieje, wymaga przestrzeni Hilberta, zbioru domkniętego, niepustego i wypukłego; odsyłacz tematyczny, nie przesłanka dowodów AL.

Odczyt naprawczy, nie czysty: dotknięty zakres 0/2. Formalne E3/DG-01 nie nadane.

## Uzgodnienie AL-14–16 (nie odbiór)

| Rozdział | Historyczny blob 2/2 | Bieżący blob | Różnice |
|---|---|---|---|
| AL-14 | 8216c60505324854e2339928bb9be562724e1db2 | 55315dd98593584d2a002ac253c0caf29512d136 | makro atlasref, odsyłacz OP-14, jedna wizualizacja |
| AL-15 | 5a17f877bf3639cebc33ca95c202aca4498bd6c9 | 6d00c264adda00c12637e36a59872c74961d190c | makro atlasref, odsyłacz OP-03, dwie wizualizacje |
| AL-16 | 4f8da3c4b87b87ee8f8e6f7c7504637485c6e09a | 4f8da3c4b87b87ee8f8e6f7c7504637485c6e09a | identyczny blob |

Porównano całe źródła AL-14/15 z historycznymi blobami na poziomie linii; poza wymienionymi dopiskami brak różnic. AL-14: 17 dowodów, 10 przykładów, 43 etykiety; AL-15: 13 dowodów, 7 przykładów, 40 etykiet; AL-16: 12 dowodów, 5 przykładów, 30 etykiet. Historyczne raporty re_audit_from_ch12/14_iteration_02_2026-11-22.md, 15_iteration_03_2026-11-22.md i 16_iteration_02_2026-11-22.md potwierdzają 2/2 dla wskazanych historycznych wersji. Nie deklarowano nowego odczytu merytorycznego AL-14–16; konieczne sprawdzenie nowych fragmentów i rzeczywistych zależności (w tym zmian AL-09–13), kryteriów DG-01/E3 oraz brakującego sceptycznego potwierdzenia. Rejestry formalne tych trzech rozdziałów bez zmian.

## Następny etap

Lokalna stabilizacja AL-13 i audyt AL-14, potem AL-15 i brakujące kontrole AL-16. Manifest wymaga odświeżenia po korektach; nie uruchamiano lokalnie testów, generatora ani kompilacji, nie odbierano PDF. Formalne E3/DG-01 12/25.
