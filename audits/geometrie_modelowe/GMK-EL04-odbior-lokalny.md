# GMK-EL04 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: e5a4bf1dd02d64c544ec6f1b0a3c3ce303be267c.
## Zakres
Środki wybranych minimalnych odcinków, dwie symetralne jako globalny zbiór równoodległości i dwie osie odbić zamieniających punkty, dwusieczne jako zbiór równoodległości od pełnych prostych, prostopadłość przez biegun z wyjątkiem biegunowym, konstrukcja BKB wraz z jednoznacznością wyboru trzeciego boku. Ilustracja symetralnych i dwusiecznych w rzeczywistym modelu stereograficznym.
Korekta EL02 według uwagi użytkownika: przestrzenna półsfera z siatką, widoczną i zasłoniętą częścią geodezyjnej oraz końcami antypodalnymi; towarzyszący dysk stereograficzny przedstawia dokładnie ten sam półokrąg wielki. Podpis odróżnia model reprezentantów w R³ od zanurzenia przestrzeni ilorazowej.
## Weryfikacja
- Dwa niezależne audyty: matematyka (wszystkie dowody i geometria nowej ilustracji 3D) oraz hipotezy/semantyka (wszystkie dowody i obiekty). PASS po usunięciu niejednoznacznego zaimka w przypadku bieguna, doprecyzowaniu typów i normalnych, wyboru łuków BKB. Delta i nowy rysunek EL04 sprawdzone niezależnie.
- 6000 konfiguracji: środki, symetralne, równość odległości, odbicia, dwusieczne, konstrukcja BKB — PASS (w tym przypadki ortogonalne i maksymalne boki).
- Reader: 51 dokumentów, 2459 obiektów, 877 etykiet, 786/786 odsyłaczy, 0 duplikatów, błędów i ostrzeżeń.
- Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## SHA256 źródeł
5fbbddd5a7519ccd004ae6bf6e2fc0c2662d9f1a8ec2b636eb2514a094d507fa  EL02-proste-prostopadlosc-i-model-dyskowy.tex
a8cdbd6bef48e6415f249429b11f47c988131665fbd1b418766c11351866b3cc  EL04-konstrukcje-eliptyczne.tex
a6712babb4d6ad62b5d26f10f76b28897589e7928b036e547669cf464b9c2d4e  podglad-01-46-INV01-EL04.tex
## PDF
501 stron; GMK-EL04 (drukowany rozdział 24) s. 228–230, model przestrzenny (rys. 22.1) s. 213. 1175 linków wewnętrznych, 0 błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony EL04 i obie zmienione ilustracje sprawdzono wizualnie.
Następnie: GMK-EL05 — środki i okręgi związane z trójkątem eliptycznym.
