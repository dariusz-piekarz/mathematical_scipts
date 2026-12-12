# AT-17 — stabilizacja po poprawkach sceptycznych, odczyt 1/2 (2026-12-06)

Faza: stabilization; clean: true; stabilization: 1/2; blob: adaa2c41ff42e048463350bdeb640555a23fc2ce (1d1c22f). Nie zmieniano źródła. Nie nadawano formalnie E3/DG-01.

## Odczyt zmienionego zakresu
- W. 375–425: przecięcie W z poziomami końcowymi jest dokładnie brzegiem W. Produktowe pasy zapewniają, że przy sklejaniu nie pozostają dodatkowe punkty wewnętrzne na poziomie sklejenia. Spłaszczenie parametru uramowania odbywa się w tej samej wiązce cofniętej z brzegu i zachowuje izomorfizmy włóknowe. Konstrukcja z transwersalnego przeciwobrazu oraz ślad izotopii po spłaszczeniu spełniają warunek.
- W. 439–738: orientacja identyfikacji sfery i pochodna w zerze, gładkie ściągnięcie, odtworzenie ramy, końce produktowe. Kontrola zawieszenia: tau_Y(id smash f)=(f smash id)tau_X, więc po użyciu beta_q tau w lewej konwencji otrzymujemy dokładnie prawą. Dla porównania identyfikacji euklidesowych stopnie zamian to (-1)^(n+k) i (-1)^k. Odbicie nowej współrzędnej można przenieść przez zawieszone odwzorowanie, stąd łączny znak (-1)^n; na poziomie k korekta (-1)^(nk) spełnia warunek zgodności strzałek. W n=0 znak jest dodatni, w n nieparzystym zmienia się przy każdym przejściu. Poziomy po zawieszeniu mają grupy abelowe; dla n=0, k=1 grupa wejściowa także jest abelowa.
- W. 1452–1851: w konstrukcji MSO orientacja przeciwobrazu wynika z porządku styczna–normalna; przy walcu czas jest na początku, co daje -M0 i +M1 na brzegu. Dodanie prostej na końcu normalnej i otoczenia zachowuje orientację M. Symetria smash w odwzorowaniu struktury i identyfikacja sfery źródłowej dają prawą postać zawieszenia bez dodatkowego znaku. Umieszczenie nowej współrzędnej w przestrzeni klasyfikującej nie przestawia uporządkowanej bazy włókna. Izomorfizm wiązek używany do odwzorowania Thoma jest podany jawnie. Sprawdzono także przypadek pustego przeciwobrazu.
- W. 1881–1950: baza gładka bez brzegu i dodatni rząd wiązki; przy N<k transwersalny przeciwobraz jest pusty. Nie stosuje się transwersalności przy punkcie bazowym Thoma.

## Kontrola pozostałego zakresu i zależności
Porównano bloki ze źródłem c3b51e47, które przeszło 2/2 przed poprawkami sceptycznymi: 10 z 12 dowodów, wszystkie 8 przykładów, 1 listing i 2 schematy TikZ są identyczne bajtowo jako bloki tekstu. Weryfikacja ich wcześniejszych wyników i zależności zachowuje aktualność; nie deklarujemy ponownego uruchomienia listingu w tej iteracji. Dwa zmienione dowody (PT uramowany i PT dla MO/MSO) poddano ponownej kontroli merytorycznej, także względem niezmienionych lematów. Sprawdzono bezpośrednio wszystkie 7 blobów zależności DG-03, DG-15–17, DG-19, AT-11 i AT-16: identyczne z rejestrem pierwszego odczytu na c3b51e47. Zachowano wcześniejszą kontrolę 13 celów odsyłaczy.

Aktualne źródło: 2017 wierszy, 12 dowodów, 8 przykładów, 18 unikatowych etykiet, brak brakujących lokalnych ref/eqref, prawidłowe zagnieżdżenie środowisk.

## CI
- Algebraic topology chapters 17-18 TeX audit (47634597423): success
- AT17-DG19 Pontryagin-Thom cobordism and handle audit (47634597451): success
- Algebraic topology GLOBAL audit TOP-00..TOP-30 (47634597487): failure
- Mathematical notation and terminology gate (47634597456): success
Nie wykonano odbioru wizualnego PDF ani globalnego audytu cykliczności. Globalny FAIL nie jest uznawany za odbiór AT. Następnie drugi czysty odczyt i ponowiony odbiór sceptyczny.
