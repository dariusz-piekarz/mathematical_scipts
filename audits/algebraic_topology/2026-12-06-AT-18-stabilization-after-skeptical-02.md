# AT-18 — stabilizacja po poprawkach sceptycznych, odczyt 2/2 (2026-12-06)

Faza: stabilization; clean: true; stabilization: 2/2; blob: dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328 (b12f9ce). Identyczny blob jak w odczycie 1/2 (4a49639). Drugi odczyt zmienionej jednostki i jej połączeń; bez zmian TeX.

## Kontrola
- Ponownie odczytano konwencję orientacyjną oraz pełny dowód porównawczy (w. 252–295 i 540–820). Orientacja punktu jest wyborem znaku generatora H_0, równoważnym orientacji prostej wyznacznikowej rzędu zero; reguła przepływ-przekrój działa także dla różniczki z pierwszego stopnia.
- Zmiana funkcji przy zachowaniu X zachowuje wszystkie trajektorie i znaki, a dodatnia metryka z kroku 1 skleja się z pierwotną w pobliżu punktów krytycznych. Rozdzielenie wartości i skończona liczba zamian pozwalają wybrać regularne poziomy także dla pustych bloków indeksów.
- Rdzeń i współrdzeń uzyskane z lokalnego dysku oraz kołnierza przepływowego są zwarte i zanurzone bez samoprzecięć. Wybieramy mały dysk w lokalnej rozmaitości przez regularny poziom ograniczenia F; ścisły spadek uniemożliwia ponowne trafienie w ten poziom. Stabilny dysk jest przedłużany wstecz do poziomu a_j, niestabilny naprzód do a_{j-1}; końce niestałych trajektorii i warunek Morse'a–Smale'a wykluczają zatrzymanie wewnątrz bloku indeksu j. Dla j=n współrdzeń jest punktem, dla j=0 rdzeń jest punktem. Dla n=0 obie konstrukcje są punktowe.
- Ponownie sprawdzono względne pary i kierunki odwzorowań kohomologii: N_{j-1} zawiera się w dopełnieniu E_q, zatem klasa Thoma daje funkcjonał na C_j. Otoczenie tubularne można wybrać rozłączne z N_{j-1} przez zwartość obu zbiorów; koorientacja jest przeniesiona z W^u(q). Przecięcie D_p z E_q jest puste dla różnych punktów tego samego indeksu, a dla p=q jest jednym przecięciem dodatnim. Przy j=0 ewaluację daje lokalnie stała funkcja na składowej, z właściwym znakiem.
- Sprawdzono algebraicznie, że L_j A_j=id zapewnia rozszczepienie nad Z, nie tylko iniektywność nad Q. Z równości rang wolnych grup wynika ker L_j=0. Pusty zbiór I_j daje grupę zerową. W najwyższym stopniu j=n argument nie wymaga następnego podpoziomu. Dla k>=1 naturalność ewaluacji na brzegu i reguła orientacyjna dają współczynnik n(p,q), zatem uzyskano rzeczywisty izomorfizm kompleksów nad Z. Nie zastępuje się go porównaniem samych rang; torsja pozostaje zachowana.
- Nie znaleziono nowej konieczności poprawki. Twierdzenie o kontynuacji pozostaje przywołanym wynikiem zewnętrznym.

## Integralność i zachowane wyniki
Porównano bloki ze źródłem 826cfbcdf401673052ab17ffd746f3a87dd2db57: 9/10 dowodów, 4/4 przykładów, 2/2 schematów TikZ, 1/1 listing identyczne. Nie ponawiano E3 niezmienionych przykładów ani wykonania listingu. 1250 wierszy, 13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, prawidłowe zagnieżdżenie środowisk, brak zakazanych wzorców terminologicznych.
Potwierdzono ponownie identyczność czterech blobów zależności:
- DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5
- DG-19 f585f65a9a43c38f3f3397729b31c46b821c45c7
- DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d
- AT-17 adaa2c41ff42e048463350bdeb640555a23fc2ce

Wyniki kontroli 9 celów atlasref i lokalnych zależności dowodowych zachowują aktualność. Nie zmieniano rozdziałów zależnych ani rejestrów formalnych.

## CI na b12f9ce
- AT-17–18 47640689230 PASS.
- AT-18–DG-18 47640689231 PASS.
- Bramka notacyjna 47640689150 PASS.
- Globalny AT 47640689139 FAIL.

Odbiór wizualny PDF i formalne E3/DG-01 pozostają otwarte. Następnie odrębny ponowiony audyt sceptyczny (+1), bez automatycznego zaliczenia na podstawie stabilizacji.
