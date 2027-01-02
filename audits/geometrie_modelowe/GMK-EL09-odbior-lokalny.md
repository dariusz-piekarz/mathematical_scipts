# GMK-EL09 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: a63b39ac5e9b8666ff330c33cc0bf7ec03fd9512.
## Zakres
Proste obwody wielokątów, znak podniesienia i globalna topologia dopełnień obu znaków; jawny przykład antypodalnego czworokąta. Mapy gnomoniczne i triangulacja obszarów zawartych w mapie z rozróżnieniem przekątnych minimalnych i łuków niekoniecznie minimalnych. Wzór na pole z nadmiaru za pomocą triangulacji i globalnie Gaussa–Bonneta. Brak prostokątów nawet bez założenia dodatniego znaku. Lambert, Saccheri i równe przeciwległe boki, konstrukcja foremnych wielokątów, kwadrat, podziały na 4 trójkąty albo 3 kwadraty i konieczne ograniczenia liczby ścian. Trzy ilustracje w rzeczywistym modelu stereograficznym z antypodalnym szwem.
## Weryfikacja
- Dwa niezależne pełne audyty matematyki oraz hipotez/semantyki/kompletności: PASS po doprecyzowaniu obszarów trójkątnych w mapie, spójności domkniętego pasa, iniekcji podniesienia i definicji obwodu.
- 6000 konfiguracji wielokątów foremnych i czworokątów Lamberta/Saccheriego: PASS (wzory długości, kątów, pola).
- Reader: 56 dokumentów, 2616 obiektów, 937 etykiet, 875/875 odsyłaczy, 0 duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## SHA256 źródeł
4278ad5b6f9ae359bbe9155645aafbcec38d1170bdff1e64a1e371ad2d9415b5  EL09-wielokaty-i-czworokaty-eliptyczne.tex
fd7cb7ad5308399b91eb120baad20590deeaa617b1975296c30f29c61d6b4c24  podglad-01-46-INV01-EL09.tex
## PDF
535 stron; GMK-EL09 (drukowany rozdział 29) s. 257–264, ilustracje s. 260, 262–263. 1296 linków wewnętrznych, 0 błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony EL09 sprawdzono, poprawiono czytelność figur Lamberta i Saccheriego oraz położenie ilustracji względem twierdzeń. Odbiór delty i matematyki ilustracji: PASS.
Następnie: GMK-EL10 — okręgi, styczne, czworokąty wpisane i opisane; końcowy audyt części eliptycznej.
