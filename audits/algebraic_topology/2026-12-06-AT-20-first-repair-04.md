# AT-20 — ponowny odczyt naprawczy, część 4 (2026-12-06)

Źródło 218fa92caf6be83bcfb836bf893e69c3f2adfaa6 -> e2416a735a120ab66dfbed284515b6afbf9f0e0c, commit 27243472fe784f42904bc769341df22f7887c0d4. Aktualny AGENTS.md i rejestry odczytane. Nie znaleziono odrębnego planu lokalnego w dotychczasowym zakresie rozpoznania. Odczyt po częściach 01–03 nadal naprawczy, nie zalicza stabilizacji.

## Usterki i poprawki
- Przypomniano przed użyciem oznaczenia punktów krytycznych, indeksu, lokalnych rozmaitości, warunku Morse'a--Smale'a i klas trajektorii. Definicje zbiorów granicznych przesunięto przed ich użycie; dopisano dowód równości z przecięciem domknięć i jawne wyprowadzenie równania energii.
- Torus z metryką indukowaną: uzasadniono diagonalną macierz metryki i sposób uzyskania ujemnego gradientu.
- Zwartość z łamaniem: usunięto odwróconą kolejność maksimum/minimum na lokalnych rozmaitościach. Zastosowano lokalną postać Morse'a na obu rozmaitościach, jawny wybór poziomów skrajnych i kontrolę dodatnich wymiarów. Uporządkowano dodatkowe przekroje. Sprawdzono poprzedni argument dodatniego spadku energii przy przejściu między rozłącznymi otoczeniami równopoziomowych punktów.
- Uzupełniono istniejące pojęcie kompaktyfikacji: różnowartościowe kodowanie przez regularne poziomice, metryzowalność, domknięcie w zwartym iloczynie, zbieżność w lokalnych gałęziach i zgodność topologii z ilorazem gładkim; przypadek pusty przy niewłaściwej kolejności wartości. Nie jest to nowy przykład ani rozszerzenie tematyczne.
- Sklejanie: zgodność parametru T z rysunkiem (czas przejścia, nie 2T); drugi napis nie utożsamia całej przestrzeni z jedną składową. Porównano orientacje AT-18 i DG-18: przepływ, jądro na przekroju, normalna w tej samej kolejności. Rachunek znaków torusa zgodny z tą konwencją. Nie przeprowadzano niezależnego audytu całego dowodu DG-18 ani monografii Schwarza.
- Warunkowy krok analityczny nie jest używany do dowodu sklejania ani d²=0.

## Zależności i kontrola źródła
AT-18 dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328; DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5. Sprawdzono 26 wystąpień ref/eqref/atlasref w AT-20; nierozwiązane w odczytanych źródłach: 0. Wszystkie 12 etykiet zachowane; pary środowisk sprawdzono przed zapisem. Nie zmieniano innych rozdziałów. CI/PDF, wykonanie listingu i pełny audyt zależności pośrednich pozostają otwarte. Brak lokalnego checkoutu. E2, DG-01 w toku, 0/2. Następnie pełna pierwsza stabilizacja po odczycie aktualnego źródła; ewentualne dalsze naprawy zerują odczyt.
