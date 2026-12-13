# RTPC-17 — stabilizacja delty 2, częściowe rozliczenie (13.12.2026)

Przydział: RTPC-17, wyłącznie odczyt zmienionych jednostek po commicie 49703925ca381a2ed321a955d04dcb5f4c953e8d, blob ba1ae6c5509691c95182ea089fcc7718714a2078. Raport poprzedni: 2026-12-13-RTPC-17-stabilization-delta-01.md. Odczyt źródła po zapisie oraz porównanie trzech jednostek z blobem 55d00f150f60db2927552c07be9aa06f6a511638 — identyczne całe środowiska wraz z dowodem. Nie zmieniano źródeł.

## Lokalny odczyt po ostatnich korektach: 8/8, R3/S3

| Jednostka | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| Kontekst sekcji 1, norma operatorowa | PASS | PASS | K wspólne, przestrzenie unormowane, zamknięta kula zawiera 0, przypadek dziedziny zerowej, zgodność z realnym i zespolonym rachunkiem. |
| prop:chain-fails14 | PASS | PASS | Ciągłość f poza zerem i w zerze, typ krzywej, gładkość i wartość złożenia również w 0; kontrprzykład dotyczy dokładnie Gâteaux w punkcie. |
| ex:quadratic14 | PASS | PASS | Ciągłość B w (0,0), skalowanie argumentów do norm r/2, osobno zerowe wektory, stała 4/r², reguła dwuliniowa i tożsamość kwadratu normy. |
| ex:derivative-noncontinuous14 | PASS | PASS | Dziedzina R, granica w zerze, indeks n≥1, pochodna w punktach niezerowych, ciąg z nieograniczonymi wartościami pochodnej. |
| prop:complex-real14 | PASS | PASS | Ta sama norma po zmianie ciała, pochodna rzeczywista jednoznaczna, warunek A(ih)=iA(h) wystarcza do C-liniowości, reszta bez zmiany. |
| ex:complex-nonholomorphic14 | PASS | PASS | q:C→C, reszta |h|², dla z≠0 kierunek h=z daje niezerowy obraz rzeczywisty, sprzeczność z C-liniowością; w zerze operator zerowy. |
| def:weak-curve-derivative14 | PASS | PASS | Najpierw przestrzenie sprzężone, potem krzywe; rzeczywiste przyrosty, rozdzielanie przez funkcjonały i ewaluacje, brak założenia ciągłości krzywej. |
| prop:bastiani-linear14 | PASS | PASS | F' oznacza ciągłe rzeczywiste funkcjonały; nie zakłada się normowalności ani zupełności; skalarne całkowanie, wspólna ciągłość i rozdzielanie punktów wystarczają do addytywności. |

Jeden czysty lokalny odczyt powyższych zakresów po ostatnich korektach; nie jest to dowód 2+1 całego RTPC-17.

## Dodatkowy celowany odczyt trzech niezmienionych jednostek z partii 6

- rtpc:prop:directional-homogeneity — drugi czysty odczyt lokalny R3/S3: dla ujemnego skalaru podstawienie zmienia stronę granicy, lecz granica jest dwustronna; skalar 0 i zerowe kierunki nie stanowią wyjątków; oszacowanie Lipschitza wymaga obu punktów w tym samym otoczeniu. Nie przenosimy tego wyniku na addytywność. Nie oznaczamy odrębnego sceptycznego potwierdzenia teorii jako wykonanego.
- ex:directional-discontinuous14 — celowane sceptyczne potwierdzenie po czystym odczycie partii 6: odróżniono ustalone kierunki od zakrzywionej drogi, mianownik nie znika poza zerem; dla kierunku z b=0 iloraz jest dokładnie zerowy, a y=x³ wykazuje nieciągłość. Zachowano historyczne sprawdzenie rachunku, bez ponawiania testów liczbowych.
- ex:nonlinear-directional14 — celowane sceptyczne potwierdzenie po czystym odczycie partii 6: dwustronność nie jest mylona z prawostronnością, kierunek zerowy ujęty; q ma jednorodną zależność od kierunku, ale test na e1,e2 wyklucza addytywność, zatem nie spełnia przyjętej definicji Gâteaux. Zachowano historyczne sprawdzenie rachunku.

Lokalne odczyty odnoszą się do wskazanych jednostek, a nie do pełnej ścieżki E3/DG-01. Nie nadawano formalnych statusów ani nie deklarowano pełnej stabilizacji lub sceptycznego odbioru rozdziału. Do rozliczenia pozostają brakujące odczyty zmienionych jednostek i kontrakty zależności historycznych oraz sceptyczny odbiór pozostałego zakresu. CI na commicie 4970392 w toku podczas odczytu; brak aktualnego potwierdzenia PDF. Nie ponawiać odebranej matematyki AM2.
