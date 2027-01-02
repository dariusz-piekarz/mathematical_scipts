# GMK-43 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: a3b88b706064f95fc241024dedbec35057277de5.
## Zakres
Grupy i stabilizatory w wymiarze n>=2, przestrzeń euklidesowa, afiniczna, podobieństw, sferyczna, eliptyczna, hiperboliczna i rzutowa jako przestrzenie jednorodne. Dowody pełności grup metrycznych, metryka ilorazowa sfery i jej różnica względem zwykłej geometrii rzutowej, odległość hiperboloidy w R^(n+1), krzywizna, stabilizator rzutowy, izotropia i brak metryki Riemanna niezmienniczej względem pełnej grupy podobieństw, afinicznej i rzutowej. Cztery ilustracje.
## Audyty
Dwa niezależne odczyty (matematyka oraz hipotezy/semantyka i ilustracje). PASS po korektach. Uściślono minimalność dróg na sferze, definicję długości drogi w metryce ilorazowej, typ izotropii, normalizację krzywizny przekrojowej przez równanie Gaussa i oznaczenia stabilizatorów. Dodano wiersz podobieństw do podsumowania i poprawiono oznaczenia w ilustracjach.
- 12000 prób: izometrie sferyczne i eliptyczne, Lorentza, stabilizator rzutowy i różniczka — PASS.
- Reader: 43 dokumenty, 2136 obiektów, 746 etykiet, 674/674 odsyłacze, zero duplikatów, błędów i ostrzeżeń.
Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## Uzgodnione rozszerzenie
Najpierw ukończyć GMK-43–47, potem GMK-EL01–10 (eliptyczna) oraz GMK-INV01 (inwersyjna i Möbiusa), na końcu włączyć je w docelowej kolejności. Aktualną numerację źródeł i etykiet zachowujemy do wspólnego odbioru. Osobny roboczy moduł atlasu (diagramy Eulera/Venna i tabele przedmiot, język, mocne strony, ograniczenia) nie jest włączony do aktualnego PDF-u; ma być ostatnim dodatkiem po części Kleina i wszystkich rozszerzeniach. W atlasie znajduje się także krótka uwaga o klasycznej nazwie parabolicznej i rozróżnieniu od geometrii Cartana. 
## SHA256 źródeł
cd0a78bd5d5f7984ed46af0705fb5549f4ff29f823075b5fde9e981f79b69d08  43-geometrie-modelowe-jednorodne.tex
b7f115a9c16ec63ca3f3fd8ad908feed04f691ffc152779fceaed2cf9f4103a9  podglad-01-43.tex
16299bab4149eb7c0129695a174c540f95d175754633fc09cd25fa649edd5d85  plan_geometrii_plaszczyzn_i_kleina.md
605d6bdabfbbc18c9af636e11c25921018e941cb70671a4a733dfd4ceb3f0372  dodatek-mapa-geometrii.tex
## PDF
427 stron, GMK-43 od s. 420; 1000 linków wewnętrznych, 0 błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 420–427 i cztery ilustracje obejrzano. Kontrola całego PDF: brak surowych komend TeX i dawnej terminologii.
