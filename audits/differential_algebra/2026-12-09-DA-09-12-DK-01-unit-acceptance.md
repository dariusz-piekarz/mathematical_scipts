# DA-09–12 — domknięcie lokalnych napraw i odczyt brakujących jednostek DK-01

Data 2026-12-09. Gałąź da-r3-s3-09-12-repair-20261209. Kontynuacja [inwentaryzacji](2026-12-09-DA-09-12-R3-S3-coverage-reconciliation.md), która udokumentowała 38/71 jednostek i 24/29 grup. Historyczne E3/DG-01 pozostają zachowane; bez ponawiania historycznych rachunków, stabilizacji lub sceptycznych odbiorów.

## Pięć otwartych grup

| Grupa | R3 | S3 | Wynik |
|---|---|---|---|
| 11-01 | PASS | PASS | Singleton S_a, [a], {a} i {S,a} rozróżnione; argument generowania jest podzbiorem R. |
| 11-02 | PASS | PASS | Zbiór iloczynów U oraz generowany przez niego ideał {U} rozróżnione; w zastosowaniu w dowodzie Ritta–Raudenbuscha U jest skończony. |
| 12-01 | PASS | PASS | Ewaluacja jest homomorfizmem różniczkowych K-algebr z jednoznacznie ustaloną dziedziną i przeciwdziedziną; zdefiniowana przed V i I. |
| 12-03 | PASS | PASS | Jednoznaczność dotyczy zbioru składowych, a nie ich kolejności; ideały znikania są ideałami tych składowych. |
| 12-05 | PASS | PASS | Dodatkowo rozróżniono V_L dla R_z, określono typ g(P) w dowodzie; po poprawce wykonano odczyt zmienionej definicji, tezy i zastosowania własności uniwersalnej. Obrazy idealów znikania są właściwie typowane, przypadek pustych zbiorów nie narusza twierdzenia o ciągłości. |

29/29 pierwotnych grup lokalnie domkniętych. W grupie 12-05 wprowadzono dodatkowe doprecyzowanie i wykonano jeden odczyt po nim; pozostałych czystych odczytów nie powtarzano.

## Uzupełnienie 25 dotąd niepokrytych jednostek oraz 8 oczekujących po korekcie

W tabeli poniżej odnotowano odczyt brakującego pokrycia, a nie ponowny pełny audyt dowodów. W jednostkach wymagających korekty wykonano jeden odczyt ostatnio zmienionej tezy i jej dotkniętego dowodu lub przykładu. Zachowano dowody wcześniejszego odbioru z rejestrów wskazanych w raporcie 02.

| Jednostka | R3 | S3 | Podstawa odczytu |
|---|---|---|---|
| aa:def:kov3-primitive | PASS | PASS | Jawne znaczenie nieprzywiedlności, działanie na dwuwymiarowej przestrzeni zespolonej, warunek rozkładu na dwie proste. |
| aa:uw:kov3-classical | PASS | PASS | E,G,V z poprzedniego twierdzenia, wronskian bazy V w ciele stałych, automorfizmy go ustalają. |
| aa:uw:kov3-sets-cited | PASS | PASS | Oddzielono cytowaną kompletność od bezpośrednio wykazanej poprawności; q=0 poza trzecią gałęzią. |
| aa:prz:kov3-integer-sets | PASS | PASS | q i n z ustalonych danych, dokładna całkowitość zamiast zaokrąglania, indeksy skończone. |
| aa:prz:kov3-rational-degenerate | PASS | PASS | q,w w K; wymierne rozwiązanie wyklucza potrzebę trzeciej gałęzi. |
| aa:prz:kov3-airy | PASS | PASS | q=x, rząd w nieskończoności -1; zastosowanie warunku wstępnego, pozostałe gałęzie przez wcześniejsze rozdziały. |
| da:ex:ranking-two-variables | PASS | PASS | Jawne R=Q{y,z}, kolejność y_1,y_2 i zerowa derywacja Q. |
| da:def:differential-reduced | PASS | PASS | A,f należą do właściwych zbiorów; k dodatni całkowity; stopień zero i przypadek f=0; pusty zbiór autoredukowany. |
| da:lem:autoreduced-finite | PASS | PASS | Autoredukcja z poprzedniej definicji, co najwyżej jeden lider z każdej z m rodzin pochodnych. |
| da:lem:minimal-autoreduced-rank | PASS | PASS | Dobrze uporządkowane rangi i długość ograniczona m; konstrukcja minimum obejmuje pusty zbiór. |
| da:def:characteristic-set | PASS | PASS | Właściwy ideał R nie zawiera niezerowego elementu K, dlatego zakres autoredukcji jest poprawny; pusty zbiór dla ideału zerowego. |
| da:thm:characteristic-reduced-criterion | PASS | PASS | Ustalono uporządkowane A_i i s, typ B w odwrotnej implikacji; argument porównania rang działa również dla pustego początku i przedłużenia. |
| da:cor:characteristic-initial-separant | PASS | PASS | A należy do zbioru charakterystycznego; I_A i S_A są niezerowe w char. 0 i zredukowane. |
| da:def:differential-saturation | PASS | PASS | Jawne H niezerowe w dziedzinie R oraz wykładniki w N_0, zbiór multiplikatywny. |
| da:st:saturation-differential | PASS | PASS | J,H jawnie określone, wzór Leibniza i osobny przypadek N=0; mnożenie przez H bez dzielenia. |
| da:thm:prime-characteristic-saturation | PASS | PASS | p pierwszy różniczkowy, A charakterystyczny, H_A z wcześniejszego twierdzenia; H poza p; reszta zero i uzupełnienie potęg M. |
| da:ex:prime-characteristic-set | PASS | PASS | Jawne R, kolejność zmiennych, formalne t, konwencja klas ilorazowych i powrót do R przed świadectwem przynależności; rachunki zachowane. |
| da:def:radical-differential-generation | PASS | PASS | Odczyt grupy 11-01. |
| da:lem:radical-generation-finite-character | PASS | PASS | S dowolny podzbiór R, skończony F, niepusty łańcuch; argument obejmuje pusty F i skończoną sumę generatorów. |
| da:lem:radical-intersection-products | PASS | PASS | Odczyt grupy 11-02. |
| da:thm:ritt-raudenbusch | PASS | PASS | Odczyt dotkniętego zastosowania grupy 11-02; skończony zbiór U daje sprzeczność. |
| DA-11 uwaga po twierdzeniu Ritta–Raudenbuscha | PASS | PASS | Zakres jednej derywacji i radykalnego generowania, bez twierdzenia o efektywności. |
| da:thm:radical-differential-prime-decomposition | PASS | PASS | Właściwy radykalny ideał, maksymalny kontrprzykład; oba większe ideały pozostają właściwe; skończona niepusta rodzina. |
| da:def:kolchin-zero-set | PASS | PASS | Odczyt grupy 12-01. |
| da:thm:kolchin-galois-connection | PASS | PASS | S⊆R, X⊆L^m, ewaluacja do L, pusty X daje R. |
| da:def:kolchin-topology | PASS | PASS | Jawne L^m, K i wszystkie S⊆R; istnienie topologii wykazane w następnym twierdzeniu. |
| da:thm:kolchin-noetherian | PASS | PASS | Zbiór indeksów Lambda, przypadek pusty, S,T⊆R; skończona baza i stabilizacja przez twierdzenie Ritta–Raudenbuscha. |
| da:thm:kolchin-closure | PASS | PASS | X⊆L^m i domknięcie w topologii nad K, Galois connection gwarantuje najmniejszy zbiór domknięty. |
| da:thm:kolchin-irreducible-prime | PASS | PASS | f,g∈R; X niepusty domknięty, pierwszość odpowiada nieprzywiedlności. |
| da:thm:kolchin-components | PASS | PASS | Odczyt grupy 12-03. |
| da:thm:kolchin-universal-zeros | PASS | PASS | S⊆R, f∈R, każde rozszerzenie E/K i a∈V_E(S); właściwy ideał rozkłada się na pierwsze i punkt generyczny realizuje składnik. |
| da:def:kolchin-coordinate-algebra | PASS | PASS | Odczyt grupy 12-05. |
| da:thm:kolchin-morphism-pullback | PASS | PASS | Odczyt grupy 12-05. |

## Tekst ciągły

- DA-09: odczyt wprowadzenia, warunków efektywności, akapitu po definicji rekurencji i zakończenia. Doprecyzowano P_{-1}, typ p_j, ustalone dane i przypadek d=0. Ostatni zmieniony akapit odczytany; równania są afiniczne w p_j, a nie jednorodne. Zakres klasycznej klasyfikacji bez zmian.
- DA-10: wprowadzenie ustala R, m i uporządkowanie; końcowe ograniczenia metody oddzielają zwykłe i radykalne generowanie. Bez nowych korekt poza wymienionymi jednostkami.
- DA-11: wstęp ustala pierścień i derywację w przykładach; tekst po definicji wynika z twierdzenia o pierwiastniku ideału różniczkowego; zakończenie nie utożsamia dowolnych zbiorów rozwiązań z ideałami radykalnymi.
- DA-12: wstęp ustala R,L/K i m; zakończenie wskazuje przyszły zakres DA-18 i DA-13, nie używa różniczkowego domknięcia jako nieudowodnionej hipotezy bieżących twierdzeń.

## Bloby i kontrola statyczna

| DA | Aktualny blob | Etykiety zachowane | Odsyłacze / cele |
|---|---|---:|---:|
| 09 | e8bbcee99736dec8cb1db24e6c401b70ff72e78e | 25/25 | 38/18 |
| 10 | 8dd3d9ad536941c2a633e160271c5019ab6e0885 | 24/24 | 14/11 |
| 11 | 10859380f039e560248053f9f3d108b0c6d3af4a | 15/15 | 19/13 |
| 12 | 63c72eb69475b99f1151661b3679da75a740fb3e | 18/18 | 19/15 |

82/82 etykiet, brak duplikatów wewnątrz plików, wszystkie środowiska domknięte; 90/90 wystąpień odsyłaczy rozpoznano w odczytanych źródłach DA-01,02,05–12 i AA-12 (z prefiksem AA-). Nie jest to kompilacja ani pełny audyt odsyłaczy między wszystkimi skryptami. Zmiany w tym etapie: 4 zamiany DA-09, 12 DA-10, 7 DA-12 (łącznie 23); DA-11 niezmieniony. Wszystkie 12 jednostek dotkniętych najnowszymi korektami odczytano na blobach końcowych.

## Zależności i status

Historyczne rejestry M/E pozostają bez zmian. DA-02,05–08 oraz AA-12 mają na gałęzi roboczej i ITER6 jednakowe bieżące bloby, choć inne niż w historycznych raportach. DA-10 i DA-11 na ITER6 pozostają w wersjach przed naprawami. Wymaga to jeszcze uzgodnienia istotnych zmian zależności względem historycznych dowodów oraz aktualizacji manifestu, rejestrów i inwentaryzacji przy integracji. Nie nadawano starym przebiegom CI nowych wejść.

Wynik: lokalny odczyt wszystkich 71 formalnych jednostek (49 teorii, 22 przykłady) i zakresów tekstu ciągłego, 29/29 pierwotnych grup. Pełne rozliczenie DK-01 pozostaje otwarte do uzgodnienia konstrukcji w historycznych dowodach na zmienionych zależnościach; nie powtarzać dowodów, jeżeli istotna zależność jest równoważna. Bez integracji, wykonawczego P2/P3, nowego CI i PDF. Następnie uzgodnienie zależności, kompletności konstrukcji i przygotowanie zbiorczego odbioru technicznego.
