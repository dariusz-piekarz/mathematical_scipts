# TG01–21 — globalny audyt notacji i odsyłaczy

Zakres: 21 plików źródłowych w `chapters/pl/galois_theory`, 9559 wierszy w badanym stanie. Sprawdzono definicje, użycie pojęć wspólnych, konwencje symboli i odsyłacze (bez ponawiania historycznych audytów matematycznych). Nie edytowano źródeł.

## Wynik

Globalnie spójne znaczenie rozszerzenia L/K, stopnia [L:K], wielomianu minimalnego m_{α,K}, generowania K(α), normalności, rozdzielczości, Galois, działania grupy, ciał ustalonych L^H, śladu Tr_{L/K}, normy N_{L/K}, pierwiastków z jedynki, Frobeniusa, stopni rozdzielczych i nierozdzielczych. Nie stwierdzono zmiany znaczenia tych pojęć. Poniżej kilka korekt dla jednolitej notacji i samodzielności rozdziałów.

### Konkretne korekty

1. **TG05 w.346–394:** w definicji wyróżnika używa się Δ(f) dla KWADRATU iloczynu różnic, podczas gdy w TG12 w.112 i TG16 w.201 Δ jest samym iloczynem różnic, a wyróżnik to disc(f)=Δ². TG10 w.307–311 ponownie używa Δ jako wyróżnika kwadratowego. Nie ma sprzeczności matematycznej, ponieważ symbole są lokalnie zdefiniowane, ale globalnie warto ujednolicić: w TG05 użyć disc(f) w całej sekcji, w TG10 np. jawnie disc(X²+aX+b)=a²−4b. W TG12/TG16 pozostawić Δ dla iloczynu różnic. Wyróżnik bazy disc_{L/K}(b) w TG04 pozostaje odrębny. Dodać TG12 krótką uwagę, że dla rozdzielczego monicznego f i L=K(α) z f minimalnym disc(f)=disc_{L/K}(1,α,…,α^{n−1}) (TG04 wynik o bazie potęgowej); nie mieszać z wyróżnikiem dowolnej bazy.
2. **TG14 w.288,290,293,301,378; TG15 w.381:** Gal(f/K) jest użyte jako skrót, przy czym formalna definicja z TG02 dotyczy Gal(L/K). W TG14 wprowadzić jawnie „przez Gal(f/K) rozumiemy Gal(L/K), gdzie L jest ciałem rozkładu f nad K”, i w TG15 przypomnieć tę konwencję. Alternatywa: stale pisać Gal(L/K).
3. **TG02 w.391–394, TG03 w.13–22, TG19 w.25–26:** symbol Gal(L/K) pojawia się jako definicja wewnątrz twierdzenia o skończonych rozszerzeniach Galois. Ustalić go ogólnie dla rozszerzenia Galois, także nieskończonego, jako Aut_K(L), a w TG03 gdy mowa o dowolnym rozszerzeniu ciał niekoniecznie Galois użyć jawnie Aut_K(L) albo rozszerzyć konwencję Gal(L/K):=Aut_K(L) na dowolne algebraiczne rozszerzenia, zaznaczając, że równość liczności ze stopniem wymaga skończonego rozszerzenia Galois. TG19 pozostaje zgodne z tym wyborem.
4. **TG13 w.12–44:** oba symbole Res(f,g) i R_{m,n}(f,g) są zdefiniowane; R to właściwa konwencja wypadkowej z czynnikiem (−1)^{mn}, a Res jest surowym wyznacznikiem macierzy w kolejności baz. Brak sprzeczności w dalszym materiale (wyłącznie R w kryterium i we wzorze wyróżnika). Zachować jawne rozróżnienie; jeżeli pożądana jest jedna nazwa globalna, surowy wyznacznik oznaczyć det S, nie Res, co eliminuje możliwość mylnego utożsamienia z wypadkową w innych skryptach. Nie zmieniać znaku w istniejących wzorach.
5. **TG01 w.164, TG13 w.140, TG15 w.211:** „reprezentant/reprezentantem/reprezentantami” → „przedstawiciel/przedstawicielem/przedstawicielami”, według wspólnej konwencji rozdziałów TG17, TG19, TG20.
6. **TG16 w.46,49,99:** użyto pisowni „injektywne/injektywny”, podczas gdy TG05,06,07,08,09,10 używają „iniektywne/iniektywny”. Ujednolicić do „różnowartościowe/różnowartościowy” lub „iniektywne/iniektywny”, preferuję pierwszą zgodnie z TG17–21.
7. Opcjonalna spójność redakcyjna: TG07 definiuje char F∤n jako n·1_F≠0, więc pozostawienie tego skrótu jest poprawne (TG20 jawnie stosuje drugą notację). TG05 formalna definicja rozwiązywalności przez pierwiastniki jest ograniczona do char 0, zaś dodatki TG12/TG14 opisują konkretne wieże w char różnej od 2,3; można dopisać, że tu termin oznacza dokładnie tę samą konstrukcję wieży, ale nie odwołuje się do twierdzenia o rozwiązywalności grup z TG05 w dodatniej charakterystyce.
8. W TG18/TG19 symbol Fr i Fr_p jest zgodny z TG02/TG10, Fr_q oznacza q-potęgowanie. W TG10 funkcja Möbiusa μ(n) jest wyraźnie odróżniona od grupy μ_n(F) TG07/20; nie potrzeba zmian.
9. Normy i ślady: skrócone Tr i N w TG04 przykładach występują po lokalnym ustaleniu rozszerzenia; TG06, TG08 i TG21 stosują pełne indeksy. Konwencja Hilberta 90 w TG06 to b/σ(b), a TG21 wprost pokazuje odpowiadającą formę skalarną i zmianę b↔b^{-1} do wariantu odwrotnego. Zgodne.
10. Lokalnie 1_G, id_L oraz 1 jako identyczność w grupach permutacji znaczą ten sam element neutralny po ustaleniu grupy; nie stwierdzono sprzecznej identyfikacji. Pisownia id różni się typograficznie (operatorname w dawnych, mathrm w nowych), lecz jest czytelna; opcjonalnie standard operatorname lub mathrm przy zachowaniu indeksu, jeśli dziedzina nie wynika z kontekstu.

## Rejestr odsyłaczy

- 273 unikalne definicje etykiet, brak duplikatów.
- 238 wystąpień lokalnych ref/eqref, 120 celów; 238/238 rozwiązanych; 101 wystąpień prowadzi do innego rozdziału TG.
- 32 wystąpienia atlasref, 19 celów unikalnych. Wszystkie cele zweryfikowane bezpośrednio przez odczyt odpowiednich plików na bieżącej ITER6, wraz z SHA źródłowego bloba (poniżej).
- 0 jawnych wystąpień całek (int/iint/oint lub pokrewne polecenia).

- AA-03, blob `11b4178f0c6a9959a97d7f23799c1a45c0f58a95`: `aa:tw:orbita-stabilizator` (PASS)
- AA-05, blob `3adcd987129cf761356b947a37b6439a7ea3cd2e`: `aa:ch:szeregi` (PASS), `aa:lem:solvable-extension` (PASS), `aa:tw:a5-simple` (PASS), `aa:tw:solvable-series` (PASS), `aa:wn:a5-not-solvable` (PASS)
- AA-09, blob `8942c64cfaeb7bff5570e19f5d1052242afff12d`: `aa:tw:crt-ring` (PASS)
- AA-11, blob `b8c48771938d580e89fa2ee156f26ee61efec402`: `aa:tw:eisenstein` (PASS), `aa:tw:rational-root` (PASS)
- AA-17, blob `23424638c09ec72769121d685ce96903039d85da`: `aa:wn:abelian-fg-structure` (PASS)
- AA-19, blob `42d81159d5736ca697d8263f63ca75084b683ef6`: `aa:ch:fields-fractions` (PASS), `aa:tw:field-frobenius` (PASS), `aa:tw:prime-subfield` (PASS)
- AA-20, blob `37e9f93732c701d71863747575da253328a4bdaf`: `aa:tw:fundamental-symmetric` (PASS), `aa:tw:vieta-general` (PASS)
- AM1-15, blob `157d722f4814c0f2406340842e287a1b4643c05e`: `ma1:thm:intermediate-value` (PASS)
- GRTOP-06, blob `914b81d5e595dad88e6aff62144edf0920a1c824`: `grtop:def:uklad-odwrotny-proskonczona` (PASS), `grtop:ex:zp-granica` (PASS), `grtop:thm:charakteryzacja-proskonczonych` (PASS)

Wnioski: brak matematycznych blockerów globalnej notacji. Zaleć korekty 1–3 (jednoznaczność i czytelność), 5–6 (konwencja terminologiczna); 4,7–10 są wyjaśnieniami lub opcjonalnymi harmonizacjami. Odsyłacze 19/19 kwalifikowanych, 120/120 lokalnych celów PASS.
