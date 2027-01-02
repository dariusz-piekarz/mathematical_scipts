# DA-16 — sceptyczny odbiór teorii

2026-12-09. Szkic `drafts/pl/differential_algebra/16-parametryczna-teoria-picarda-vessiota.tex`, blob `802f57a78ffbad94f51fadbb774472b01feaa982`, 5 sekcji, 13 etykiet (w tym rozdział), 17 różnych celów odsyłaczy. Odrębny odczyt po dwóch stabilizacjach, których wyniki zachowano: [partia 01](2026-12-09-DA-16-stabilization-02-part-01.md), [odzyskana partia 02](2026-12-09-DA-16-stabilization-02-part-02.md). Odczytano AGENTS, lokalny plan, właściwe fragmenty standardów, rejestry oraz źródła pięciu zależności. Nie powtarzano stabilizacji ani odbiorów DA-01–15. Poniżej zakres sceptycznej kontroli merytorycznej, nie formalny awans rejestrów.

| Grupa | R3 | S3 | Próba podważenia i wynik |
|---|---|---|---|
| Wstęp i kontekst sekcji 1 | PASS | PASS | Charakterystyka zero, m,n dodatnie, odróżnione rodziny Delta i Pi oraz zakres rozszerzeń; macierze i działanie derywacji określone. |
| da:def:ppv-constants | PASS | PASS | E=K i dowolne rozszerzenie; nie utożsamia się wspólnych stałych ze stałymi D_0. |
| da:st:ppv-constant-field | PASS | PASS | Bez komutowania nie można ograniczać Pi do E^D_0; komutowanie jawnie założone, podciało i przecięcie poprawne. |
| da:def:ppv-parameter-closed | PASS | PASS | F niezależne od K, rozszerzenie z komutującymi derywacjami, skończona liczba warunków i zmiennych; poprawna ewaluacja z DA-14. |
| Tekst po definicji domknięcia | PASS | PASS | Iloczyn nierówności w ciele, w tym v=0; domknięcie dotyczy C_0, nie K. |
| da:def:ppv-extension | PASS | PASS | Warunek stałych dotyczy D_0; generowanie wszystkimi derywacjami, nie tylko algebraiczne; niepusta rodzina podciał, odwrotności automorfizmów zachowują derywacje. |
| da:st:ppv-matrix-representation | PASS | PASS | Sprawdzono stronę mnożenia, kolejność składania, jądro i zmianę macierzy fundamentalnej; P jest w C_0 zawartym w K, nawet gdy D_i P nie znika. |
| Tekst sekcji 3: topologia i grupa | PASS | PASS | Przecięcia i sumy skończone również dla pustych zbiorów; pochodne odwrotności wyznacznika usuwane przez potęgi niezerowego wyznacznika; sprzężenie przez P jest homeomorfizmem także dla niestałych parametrycznie wpisów P. |
| da:thm:ppv-fundamental i uwaga źródłowa | PASS | PASS | Hipotezy C_0 różniczkowo domknięte, stałe D_0; odpowiedniość tylko dla domkniętych podgrup; normalność, stabilność F i surjekcja ograniczenia. Wynik przytoczony jawnie, korzystano z wcześniejszej weryfikacji Cassidy–Singera 3.5 i 9.5, bez deklarowania własnego dowodu. |
| da:lem:ppv-algebraic-constants | PASS | PASS | Przedłużenia na skończone algebraiczne L komutują przez jednoznaczność przedłużenia derywacji zerowej; dla C użyto separowalności wielomianu minimalnego, nie założono algebraicznej domkniętości C z góry. |
| da:thm:ppv-pv-comparison | PASS | PASS | L zachowywane przez D_0, brak nowych stałych, kryterium PV przytoczone zewnętrznie. Ograniczenie automorfizmu jest na L surjektywne przez użycie sigma^{-1}; r jest injekcją, bez twierdzenia o surjekcji r. Domknięcie S jest grupą przez osobną ciągłość translacji i odwracania; ciała stałe podgrup porównano właściwą odpowiedniością klasyczną, L^{r(G)}=K. |
| Tekst po porównaniu PV/PPV | PASS | PASS | Nie wyciąga się nieuzasadnionej surjekcji ani zachowywania L przez Pi; wyłącznie równania algebraiczne, nie wszystkie różniczkowe. |
| da:def:ppv-complete-integrability | PASS | PASS | Warunek dla każdej pary, również dwóch parametrycznych, nie tylko (0,i); znaki zgodne z D_i V=A_iV. |
| da:st:ppv-compatibility | PASS | PASS | Mnożenie z prawej przez V^{-1}, równość w rozszerzeniu implikuje równość w K, wymagane komutowanie wszystkich przedłużeń. |
| da:thm:ppv-constant-groups | PASS | PASS | D_0 B_i=0 ze znaku kompatybilności; sprzężenie operatorów T_i przez U dowodzi warunków dla B_i. Na R_X skonstruowano derywacje, lokalizacja DA-02 spełnia hipotezy; komutatory zerują się na generatorach ciała Q. det X jest niezerowy, Q jest tylko rozszerzeniem z Pi, nie musi być PPV. Różniczkowe domknięcie daje P odwracalną, V=UP. W drugą stronę A_i są G-niezmiennicze dzięki stałości M_sigma, więc w K na mocy PPV. Zejście równań z C_0 do C używa skończenie wymiarowej przestrzeni współczynników i niezależności liniowej; nie zakłada skończonego stopnia C_0/C. |
| Tekst po charakterystyce | PASS | PASS | Sprzężoność z grupą stałych nie jest równoznaczna ze stałością obrazu w każdej reprezentacji fundamentalnej. |
| da:cor:ppv-parameter-constant-coefficients | PASS | PASS | A_i=0 dla i>0, sprawdzono pary mieszane, parametryczne i diagonalne; zastosowanie charakterystyki z obowiązującymi hipotezami. |

Wynik lokalnego sceptycznego odczytu: 17/17 grup teorii, bez koniecznych zmian TeX; R3/S3 w odczytanym zakresie PASS. Nie stwierdzono błędów matematycznych. Nie oznacza to niezależnej recenzji ludzkiej ani formalnego DG-01. Brak nowych przykładów; zgoda na ich dodanie oraz odbiór przykładów pozostają osobne. Pełny grep archiwów nie został wykonany (wyszukiwanie konektora obejmuje domyślną gałąź; brak pełnego drzewa roboczego); kanoniczne wskazane zależności sprawdzono bezpośrednio. Formalne DK-01/E3/DG-01, integracja, CI/PDF i uzgodnienie rejestrów niezaliczone. Globalny routing odrębny. 

## Zależności (wszystkie 5 zgodne z wcześniejszym raportem)

- DA-01: `c0d502ae1e1295121ed1b18bbe9ee745d37f6886`
- DA-02: `7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539`
- DA-05: `727df7ec9ed0345022bdb511849dd683b7688179`
- DA-12: `145a959374721b5f81ff33cd1ec6c51665337f76`
- DA-14: `582c2304bcf8d70dad3f10eec2190fd030b99969`

Pełne ścieżki zależności w raporcie partii 01. DA-owner zachowany.
