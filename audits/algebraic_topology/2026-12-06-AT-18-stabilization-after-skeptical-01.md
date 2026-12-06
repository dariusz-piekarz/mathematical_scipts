# AT-18 — stabilizacja po poprawkach sceptycznych, odczyt 1/2 (2026-12-06)

Faza: stabilization; clean: true; stabilization: 1/2; blob: dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328 (b12f9ce). Ponowna kontrola zmienionego zakresu, bez zmian TeX i bez nadawania formalnych E3/DG-01.

## Zmieniony zakres
- Konwencja orientacji w wymiarze zero: wybór znaku generatora H_0({p};Z) jest orientacją prostej wyznacznikowej wedge^0 V=R. Wzór na orientację jądra dokładnego ciągu należy interpretować przez proste wyznacznikowe; dla celu o indeksie 0 odwrócenie znaku generatora odwraca odpowiednie znaki trajektorii. Jest to zgodne z funkcjonałem stopnia zero w dowodzie porównawczym.
- Konstrukcja rdzeni: ograniczenie hesjanu do niestabilnej przestrzeni stycznej jest ujemnie określone, więc F(p)-F ma lokalne niezdegenerowane minimum na W^u(p). Mały dysk z regularnym brzegiem leży powyżej a_{k-1} i poniżej a_k. Każda niestała trajektoria opuszczająca p przechodzi przez jego brzeg dokładnie raz i osiąga a_{k-1}, gdyż jej koniec ma mniejszy indeks. Ścisły spadek i jednoznaczność przepływu wykluczają samoprzecięcia, a gładki czas trafienia na zwartej sferze daje zwarty dysk z kołnierzem. Symetryczny argument działa dla współrdzeni. Przy j=n współrdzeń jest punktem we wnętrzu M; przy j=0 rdzeń jest zorientowanym punktem. Dla n=0 obie konstrukcje są punktowe.
- Względna klasa Thoma: E_q omija N_{j-1}, normalna wiązka jest koorientowana przez W^u(q), a przy brzegu jej włókna są zgodne z kołnierzem przepływowym. Wycięcie w parze (N_j,N_j bez E_q) oraz cofnięcie do (N_j,N_{j-1}) są we właściwym kierunku. Rdzenie tego samego indeksu przecinają E_q tylko dla p=q, w samym q ze znakiem dodatnim. Dla j=0 pełnowymiarowy dysk E_q z całym brzegiem na brzegu N_0 jest składową otwartą i domkniętą; funkcja lokalnie stała o znaku orientacji q daje właściwą ewaluację bez użycia twierdzenia Thoma dla rzędu 0.
- Baza całkowita: L_j A_j=id wynika z ewaluacji Kroneckera. Dla dowolnego x w C_j mamy x=A_j L_j x+(x-A_j L_j x), gdzie drugi składnik leży w ker L_j; przecięcie składników jest zerowe. Ponieważ C_j jest wolna rangi |I_j|, drugi składnik jest wolny rangi 0. Nie zakłada się pierwotności rdzeni przed dowodem, a samo porównanie rang nie zastępuje rozszczepienia. Dotyczy także najwyższego stopnia i pustego zbioru generatorów. Naturalność ewaluacji i orientacja przepływ-przekrój identyfikują różniczki nad Z; torsja nie ginie w tym kroku.
- Sprawdzono współdziałanie zmienionej jednostki z niezmienionym dowodem d²=0 i z przykładem RP2. Nie jest potrzebne nowe założenie o orientowalności M ani użycie twierdzenia o kontynuacji.

## Zachowany zakres i zależności
Porównano bloki ze źródłem 826cfbcdf401673052ab17ffd746f3a87dd2db57: 9/10 dowodów identycznych (zmieniony tylko dowód 9), 4/4 przykładów, 2/2 schematów TikZ i 1/1 listing identyczne. Zachowano wcześniejsze wyniki kontroli tych jednostek; testu listingu i przeglądarki nie ponawiano.
Potwierdzono bloby:
- DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5
- DG-19 f585f65a9a43c38f3f3397729b31c46b821c45c7
- DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d
- AT-17 adaa2c41ff42e048463350bdeb640555a23fc2ce

Sprawdzono ponownie istnienie 9 celów atlasref w DG-18 i DG-19. Wyniki lokalnej kontroli cykliczności zachowują aktualność; nie wykonano globalnego audytu. 1250 wierszy, 13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, prawidłowe zagnieżdżenie środowisk, zakazane wzorce terminologiczne nie występują.

## CI na b12f9ce
- AT-17–18 47640689230 PASS.
- AT-18–DG-18 47640689231 PASS.
- Bramka notacyjna 47640689150 PASS.
- Globalny AT 47640689139 FAIL.

Odbiór wizualny PDF pozostaje otwarty. Nie zmieniano innych rozdziałów ani rejestrów formalnych. Następnie drugi niezależny odczyt zmienionego zakresu i ponowiony audyt sceptyczny.
