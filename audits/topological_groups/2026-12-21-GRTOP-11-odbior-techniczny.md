# GRTOP-11 — próbny odbiór techniczny

Wejście `59723341fb7f15d28c23cbe02b0b4106a60f1ff2`, szkic 11 `6b96b8695748b9572428a84ba337a5b0e104900c`, master `fc49015ea0fe3252725c39bff571d6e839818549`. Do kopii mastera próbnie włączono 09–11 przed istniejącym indeksem Haara. Źródła i manifesty niezmienione.

Trzy przebiegi pdflatex, 89 stron fizycznych. SHA-256 PDF: `c88f93fb1eb9e59c8b51e1815adfc8f6d74e81ccae7e0399c0e46dd0624759f1`. Końcowy log: brak błędów, nierozwiązanych odsyłaczy i przepełnień; dwa underfull hbox dotyczą istniejącej tabeli w indeksie. Reader: produkcyjny parser na kopii zakresowej rozpoznał 18/18 odsyłaczy, w tym 5 jako external_resolved (TR-01, TR-02, AM2-12, OP-14, ME-20). Odsyłacze zewnętrzne w tym PDF mają istniejące tekstowe etykiety, nie łącza do osobnych plików.

Ogląd renderów 120 dpi, rozdział 11 fizycznie 83–88, druk 82–87, indeks na fizycznej 89. Nie ma ucięć ani nałożeń wzorów. Pozostaje defekt układu: na ostatniej stronie 11 są tylko trzy końcowe wiersze dowodu, a strona 85 drukowana dzieli sformułowanie głównego twierdzenia. W końcowym składzie tomu poprawić łamanie bez zmiany dowodów, a potem obejrzeć dotknięte strony. Nie nadawano formalnego odbioru ani nie uruchamiano produkcyjnego CI. Na polecenie użytkownika praca merytoryczna przechodzi do 12 przed scalaniem.
