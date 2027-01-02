# GMK-EL01 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 6ff157a0c42c956efb9cce1c4f6bd2dd22c97fa5.
## Zakres
Punkty eliptyczne i iloraz antypodalny, model domkniętej półsfery, odległość sferyczna i eliptyczna w dowolnym wymiarze, topologia ilorazowa, zwartość i zupełność, nakrycie dwukrotne oraz podnoszenie dróg z zachowaniem długości. Istnienie odcinków minimalnych i dokładnie dwa dla reprezentantów ortogonalnych, zbiór cięcia. Riemannowska metryka w mapie afinicznej, kąty oraz lokalna krzywizna. Cztery rysunki (pierwszy przeniesiony z GMK-43, trzy nowe).
## Audyty
Dwa niezależne pełne odczyty (matematyka oraz hipotezy/semantyka i ilustracje). PASS po doprecyzowaniu długości metrycznej vs Riemannowskiej, parametryzacji, lokalnej stałości znaku, drugiej przeliczalności, oznaczenia q i krzywizny. Skrócona sekcja GMK-43 zachowuje wcześniejsze etykiety definicji, twierdzenia i grupy; etykieta przeniesionego rysunku zachowana. Pełność grupy izometrii eliptycznych pozostaje w części Kleina.
- 6000 prób: 2000 metryka/znaki, 2000 geodezyjne/nakrycie, 2000 mapa/metryka Riemanna — PASS.
- Reader: 48 dokumentów, 2369 obiektów, 841 etykiet, 746/746 odsyłaczy, zero duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## Układ
Na życzenie autora każdy rozdział nowej części eliptycznej włączany od razu we właściwe miejsce, po geometrii sferycznej i przed hiperboliczną. Identyfikatory źródłowe GMK-EL01–10 oraz dotychczasowe GMK pozostają stabilne; automatyczna numeracja w PDF aktualizuje się po każdej partii.
## SHA256 źródeł
dcd7515fc3dcb023454f7d98d8a4c760273de7403db80f217d056188e323b47e  EL01-przestrzen-i-metryka-eliptyczna.tex
d353ef6c77eeffb7091f59cd4f9f071800d0b577a8ead0fc17bf7a3e026d6398  43-geometrie-modelowe-jednorodne.tex
a3fbb12eeeac359c55d506e6aeeec5d5970998c144e351a59b16d64f76ba138d  podglad-01-46-INV01-EL01.tex
a42bf17cc9f9c5e765641175e7a868fb51fa33245298e67cf8d9ddb3bfc71244  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
482 strony, GMK-EL01 (rozdział 21) od s. 204 do s. 211. 1118 linków, zero błędnych, brak widocznych komend TeX oraz dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 204–211 i cztery ilustracje obejrzano. Program Kleina zachowuje teraz skrócone przypomnienie i dokładne odsyłacze do EL01.
