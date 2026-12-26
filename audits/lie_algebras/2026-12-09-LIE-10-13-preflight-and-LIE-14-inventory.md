# LIE-10–13 — preflight techniczny i przegląd materiałowy LIE-14 (09.12.2026)

Przypięty odczyt 0a86f57a7d5667890a8b55f415e2f9f0f11a3520. Workflow aa-tg-validation.yml wymaga przed testami i kompilacją zgodności manifestów AA/TG/TR/LIE/DA. Manifest AA be758e73ac44e9020f763c419b8af1db92fa14cd, porównanie rozmiarów wszystkich 26 pozycji z API drzewa: AA-05 46838/48140, 06 32449/35447, 07 91309/96268, 08 29819/33419 (manifest/źródło w bajtach). Pozostałe 22 rozmiary zgodne, co nie dowodzi zgodności SHA-256. Już różnice długości dowodzą blokady; nie przeliczano wszystkich SHA-256 ani innych manifestów. Brak nowego CI. Nie ingerowano w AA.

Bloby 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994; 12 9bc75d67cb910f72920df49aa20a638275be8075; 13 dec2c032ad114e5119a1e1f56224bc9791876515 — 4/4 zgodne z rejestrami M/E i poprzednim odbiorem. Zachowano odbiory merytoryczne, formalne E3/DG-01 oraz CI/PDF otwarte. Pełne wejścia kompilacji sprawdzić po ustąpieniu blokady.

## LIE-14 — przegląd materiałowy

chapters/pl/lie_algebras/14-mianownik-weyla.tex, blob ced646275f08ae3b82af7504ffdc1eef4487bddf. Odczytano 3/3 historyczne raporty audits/abstract_algebra/ch69_iteration_01.md–03.md. Bezpośrednie porównanie całego źródła z blobem historycznym 73550fe9088795bb4735414200fcc0ffde4120e0: 103 wiersze z końcowym pustym, jedyna różnica w pierwszym wierszu, komentarz AA-69 -> AA-53. Pięć dowodów, trzy lematy, jedna definicja, dwa twierdzenia, jeden przykład A1/A2, 8 etykiet, 7 różnych celów ref (inwentaryzacja, nie pełny resolver).

Historyczne DEN-01 (9 układów, 344 elementy W, 52 dodatnie korzenie, 58 regularnych orbit, 22 alternanty osobliwe, 1341 kontroli odbić) i DEN-02 (1190 przedłużeń, 595 usunięć czynników, 335 regularnych niedominujących wag, 9 trywialnych stabilizatorów) PASS według raportu III; zachować jako dowody historyczne, nie powtarzać bez zmiany danych, metod lub istotnych zależności. Historyczny CI 45487432900 i PDF 14963943990, strony fizyczne 429–431, nie zastępują nowego odbioru.

Obszary do audytu naprawczego R3/S3:
- jawnie określić K-skalarność g, h*, Phi, h_i, rzeczywisty model P tensor R, zanurzenie P, iloczyn skalarny i działanie W, wysokość jako R-liniowy funkcjonał; zastąpić historyczne odwołania AA-68/AA-60 stabilnymi odsyłaczami;
- określić indeksy słów w odbiciach, pusty iloczyn, związek ortogonalnego sprzężenia odbicia z układem korzeni;
- w lemacie o orbitach ustalić mu w P, zdefiniować hiperpłaszczyzny i regularność przed użyciem, porównywać całkowite wartości na h_i, ustalić stabilizator i jego sprzężenie;
- wprowadzić ścisłą dominację przed użyciem, jednoznaczne zakresy nu, lambda i rho; wskazać bazę h_i;
- alternanty: określić działanie W na Z[P], znak det_E, skończony nośnik i argument z odbiciem dowolnego korzenia, grupę addytywną antyniezmienników; sprawdzić przypadek zera;
- mianownik: określić wszystkie czynniki w Z[P], uzasadnić brak wkładu do e^rho od niepustych podzbiorów, dodatniość wysokości niezerowej dominującej wagi z LIE-12;
- przykład A1/A2: ustalić model, wagi fundamentalne, dodatnie korzenie, formalne zmienne, działanie odbić i uzasadnienie znaków oraz rozwinięcia, bez dodawania nowego przykładu. Uzgodnić odsyłacze i zależności przed użyciem historycznych dowodów.

Przegląd materiałowy, nie audyt naprawczy ani DK-01. TeX i formalne rejestry bez zmian; brak lokalnego checkoutu, wykonawczego P2, CI/PDF. Następny krok: audyt naprawczy LIE-14 pięciu dowodów, przykładu i jednostek ciągłych. Odbiór techniczny 10–13 odroczony; szkic 18 wstrzymany.
