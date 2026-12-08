# AZ1-03 — sceptyczny odbiór przykładów

Wejście 1ec8d89244e1e3f4b299d20652cf7275d3379001, źródło drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex, blob fd13d048fb4b02671de502a11d63c3d855d746af bez zmian. ITER6 d60167508e4423ed72fe30af01f5f0aa13b3bcc8. AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a, AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70, AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c i AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 zgodne z odbiorem 2/2. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5, DG-01 d29b6d25830368620e2779e0f0fdc0c4eae4e36c.

Cztery jednostki, pierwszy odczyt w examples-stabilization-01; historyczne rachunki na zgodnym materiale zachowane. Odrębna próba podważenia dziedzin, przypadków brzegowych i interpretacji wyników, bez ponawiania obliczeń od podstaw.

| Jednostka | Kontrola sceptyczna | R3 | S3 |
|---:|---|---|---|
| 8 | Wybór x=0 nie zmienia zakresu funkcji, y→+∞ wystarcza do nieograniczoności na C; nie jest to teza o ograniczoności na R | PASS | PASS |
| 16 | z,w i zw poza cięciem; suma argumentów może wyjść poza (-π,π), a granice ±π oznaczałyby wyłączony iloczyn. Oba kierunki kryterium równości i różnica 2πi poprawne | PASS | PASS |
| 23 | n=1, z=0 oraz indeksy 0,…,n−1 obsłużone; z=0 nie jest argumentem Log, lecz osobnym przypadkiem równania pierwiastkowego. Dla α=i i z=1 wykładniki −2kπ są rzeczywiste i różne | PASS | PASS |
| 24 | Wartości główne: z i z² w D, przy ponownym potęgowaniu wybierany jest Log liczby z², nie 2Log z; wynik różny od z, co wystarcza jako kontrprzykład | PASS | PASS |

4/4 po 1+1, bez nowych poprawek. Trzy formalne przykłady oraz kontrprzykład w uwadze. Rysunki są ilustracjami dziedzin; odbiór PDF osobno. Brak formalnego E3 do odbioru technicznego i rejestracji. Nie dodano ani nie przeliczano przykładów.
