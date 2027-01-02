# AP-05 — pierwsza stabilizacja, partia 4

AP-owner; zakres wyłącznie nieaktywny szkic. Punkt wejścia b3e04eeb835d179e25e942470e7893040e32d87f, AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan a08036c624513f18b5f4d27242c1f63dc280202c. Odczyt standardów z poprzedniego etapu potwierdzony zgodnością blobów; źródło 8a4f881ac7ab0caa52d9d5620815ed098635ccf1, 542 wiersze. Poprzedni raport 4e7933d317f42795288f316319c0aee03f2bb74b. Pierwszy odrębny odczyt po naprawach; bez zmian TeX. Poniżej PASS lokalny, nie formalny DG-01.

| Jednostka / zakres | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| 9–25 kontekst | PASS | PASS | Unitarny moduł nad zerowym pierścieniem jest zerowy; jedyny ideał R=(0); indeksowane rodziny współrzędnych nie wymagają różnych wartości. |
| 26–38 definicja skończonej prezentacji | PASS | PASS | r,s nieujemne, A i p są homomorfizmami o jawnych typach; dokładność to surjektywność i równość obrazu z jądrem, bez injektywności A. |
| 40–62 macierz prezentacji | PASS | PASS | Kolumny określone przez obrazy standardowej rodziny; mnożenie odpowiada działaniu na wszystkich kolumnach, także dla pustego modułu; generowanie jądra odpowiada dokładności. |
| 63–70 kontekst noetherowski | PASS | PASS | Oba pojęcia wskazane przed użyciem, cele w AP-03. |
| 71–97 historyczne twierdzenie AA-13 | zachowany PASS | zachowany PASS | Blok identyczny z ca00bd4; rozliczenie zmienionej zależności wykonane w partii 3, bez kolejnego audytu. |
| 99–117 historyczny przykład AA-13 | zachowany PASS | zachowany PASS | Identyczny blok; poprzedni lokalny odczyt uzupełnienia w partii 3; bez ponawiania rachunku. |
| 119–150 wyznaczniki | PASS | PASS | S_n i znak zdefiniowane, definicja wielomianowa nad R; n=0 ma jeden pusty iloczyn. Wieloliniowość z rozdzielności, zamiana wierszy z przeindeksowania, parowanie permutacji z identycznymi wierszami działa również w charakterystyce 2. |
| 152–177 ap:def:determinantal-ideals | PASS | PASS | Podmacierze o uporządkowanych indeksach, k całkowite; trzy rozłączne zakresy pokrywają wszystkie indeksy, puste wymiary wykluczają dodatnie minory. |
| 179–205 ap:lem:minor-chain | PASS | PASS | Dwa przypadki natychmiastowe i zakres 1<=k<min(a,b); grupowanie permutacji względem sigma(1)=j, j-1 inwersji; podminory są minorami B, wszystkie składniki należą do D_k. |
| 207–260 ap:lem:minor-product | PASS | PASS | BC ma a wierszy i c kolumn; każdy wiersz ograniczony do J jest kombinacją wierszy C. Wieloliniowość daje b^k składników; powtórzenia znikają, b=0 daje pustą sumę, k>b brak różnych indeksów. Dla k<=b grupowanie po K i permutacjach daje dokładnie det B_{I,K}; każdy iloczyn leży w obu ideałach. |
| 262–284 ap:cor:minor-invariant | PASS | PASS | GL_d, I_d i odwrotność określone; dla U i V właściwych rozmiarów dwa zastosowania inkluzji, następnie U^{-1}, V^{-1}; również d=0. |
| 286–289 motywacja | PASS | PASS | Ustalenie tej samej surjekcji, nie założenie równoważności dowolnych prezentacji. |
| 290–314 ap:lem:minor-fixed-surjection | PASS | PASS | A:R^s->R^r i B:R^u->R^r o tym samym obrazie. Wybór przeciwobrazów kolumn daje C:u x s oraz E:s x u, A=BC i B=AE; inkluzje przeciwne. Gdy s=0 lub u=0, wspólny obraz jest zerowy, mnożenie przez puste macierze prawidłowe. |
| 316–371 ap:lem:minor-identity-block | PASS | PASS | H ma (r+t) x (s+t). q=k+t: jeśli q<=0 oba R, jeśli k<=0<q minor jednostkowy, jeśli k>min(r,s) oba zero. Pozostałe: rozszerzenie minoru wszystkimi indeksami I_t; przy d!=e każdy składnik zawiera zero, przy d=e permutacje zachowują oba bloki (znak iloczynu), drugi wyznacznik 0 lub 1. q-d>=k, więc D_{q-d} zawiera się w D_k. Dwie inkluzje obejmują t=0. |
| 373–430 ap:lem:minor-add-generators | PASS | PASS | C:r x t, p_C jest homomorfizmem na R^r+R^t i surjekcją. A_C:(s+t)->(r+t) ma obraz w jądrze; dla (x,y) w jądrze istnieje z z Az=x+Cy, więc A_C(z,y)=(x,y). U i odwrotność są kwadratowe rozmiaru r+t, oba iloczyny jednostkowe, UA_C=diag(A,I_t). Z wcześniejszych dwóch lematów wynika przesunięcie indeksu. |
| 433–511 ap:thm:fitting-independence | PASS | PASS | Dwie prezentacje tego samego M; pC=q, qE=p przez skończony wybór przeciwobrazów. A_C:(s+u)->(r+u), B_E:(v+r)->(u+r). P zamienia bloki i jest odwracalny; pi P=pi', zatem obrazy A_C i PB_E to ker pi. Stała surjekcja daje równe D_h, P nie zmienia ideałów, h=r+u-i jest tym samym indeksem po obu stabilizacjach. Nie użyto PID, noetherowskości ani założenia r=u. |
| 513–525 ap:def:fitting-ideals | PASS | PASS | Dowolny i>=0 i skończona prezentacja, poprzednie twierdzenie zapewnia niezależność; D_{r-i} istnieje także dla indeksu ujemnego. |
| 527–541 własności w tekście | PASS | PASS | Indeks r-i maleje przy wzroście i, więc ideały rosną; i>=r daje R. M=0 ma pustą prezentację; s=0 wymusza izomorfizm p i D_k=(0) dla k>0. Kwadratowa macierz daje pojedynczy wyznacznik; r=0 zgodny z konwencją. |

16 nowych zakresów (w tym 7 nowych proof) — pierwszy czysty odczyt R3/S3 16/16, 2 historyczne zakresy rozliczone przez identyczność i dowody partii 3. Wszystkie 19 miejsc napraw z partii 3 objęte tym odczytem. Nieprzejrzany zakres w pierwszej stabilizacji: brak. Nie stwierdzono potrzeby nowej korekty.

## Zależności

Porównano z raportem partii 3: 5/5 identycznych blobów:
- AA-13 ca00bd4408ffab1bc6a388b72d408a49b68c25e4;
- AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07;
- AA-17 23424638c09ec72769121d685ce96903039d85da;
- AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9;
- AL-06 f2365d6008aaa8954edd5170d0934cf9e7ba8b5c.

7/7 atlasref ma dokładnie jeden fizyczny cel w odczytanych źródłach, 12/12 lokalnych ref istnieje, 13 etykiet unikatowych w szkicu, środowiska poprawnie zagnieżdżone. AL-06 przywołano dla znaków permutacji i wzoru, a argument nad pierścieniem przeprowadzono w AP-05. Kontrola statyczna nie jest produkcyjnym resolverem. Brak checkoutu, wykonania walidatorów, CI i PDF. Nie zmieniano aktywnych źródeł, czterech rejestrów ani formalnych statusów. Pierwsza stabilizacja 7/7 nowych dowodów; druga 0/7; sceptyczny 0/7. Następnie drugi pełny odrębny odczyt nowych jednostek na zgodnym blobie i zależnościach. AP-01–04 pozostaje odrębnym zadaniem integracyjnym.
