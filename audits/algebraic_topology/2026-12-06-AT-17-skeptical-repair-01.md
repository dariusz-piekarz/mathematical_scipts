# AT-17 — odbiór sceptyczny, poprawki (2026-12-06)

Faza: skeptical_repair; clean: false. Wejście c3b51e4738df9b18ac56b4573463624a5ff3c2b0 (2/2); wyjście adaa2c41ff42e048463350bdeb640555a23fc2ce (1d1c22f). Nie zaliczamy +1 i nie przenosimy dwóch czystych odczytów na zmieniony blob: aktualna stabilizacja 0/2. Zachowujemy historyczne raporty 1/2 i 2/2.

## Ustalenia i poprawki
- Definicja kobordyzmu uramowanego: wymagana dokładna równość przecięcia W z końcowymi poziomami i brzegu W, postać produktowa w całych pasach końcowych i produktowość ram. Poprzedni słabszy warunek prostopadłości przy brzegu nie wykluczał dotykania poziomu końcowego przez punkt wnętrza. Spłaszczenie parametru uramowania na kołnierzu pozwala uzyskać ramę produktową bez utraty odwracalności. Konstrukcje użyte w obu kierunkach PT spełniają wzmocnione warunki.
- Jawne uzgodnienie zawieszenia z AT-16 (definicja Sigma f = id smash f): symetria czynników, identyfikacja beta_q tau, porównanie konwencji euklidesowych. W ustalonym stopniu n zamiana bloków daje różnicę (-1)^n pomiędzy lewym i prawym zawieszeniem sfer; odpowiadające układy są izomorficzne przez (-1)^(nk) na poziomie k. W widmach MO/MSO struktura w lewej konwencji przechodzi przez symetrię czynników do dołączenia nowej normalnej prostej na końcu. Kontrola orientacji styczna–normalna–nowy kierunek. Wybór dodatkowego kierunku w przestrzeni klasyfikującej nie wpływa na kolejność orientacji we włóknie.
- Uściślono orientację identyfikacji sfery w gładkim ściągnięciu, w tym przypadek parzystego k; dopisano dane izomorfizmu wiązki w konstrukcji klasyfikującej oraz orientację regularnego przeciwobrazu w MSO.
- Lemat o aproksymacji dla Thoma: baza bez brzegu, rząd k>=1, dopuszczalny pusty przeciwobraz, w szczególności N<k.
- Nie zmieniano AT-16 ani DG. Odczyt sceptyczny wymaga ponowienia po dwóch czystych odczytach aktualnego źródła.

## Kontrola techniczna
Ponowny odczyt 2017 wierszy: 18 unikatowych etykiet, brak brakujących lokalnych odsyłaczy, zgodne liczności środowisk, 12 dowodów, 8 przykładów. Bramkę notacyjną 47634597456 zakończono sukcesem; CI AT-17–18 (47634597423) i AT-17–DG-19 (47634597451) w toku podczas kontroli; globalny AT (47634597487) FAIL. Nie wykonano odbioru wizualnego PDF.
W tej iteracji niezależnie uruchomiono odtworzony z aktualnego źródła niezmieniony kod Plotly w lokalnym środowisku: HTML 5391218 bajtów, 5 śladów, 31 kroków suwaka, indeksy znaczników 3/4, poprawne normy i bieguny dla wszystkich kroków. Test nie jest odbiorem interakcji w przeglądarce.

Formalne statusy E3/DG-01 pozostają otwarte. Następnie odczyt 1/2 na nowym blobie, 2/2 oraz sceptyczny odbiór.
