# DT-01–03 — E3 i DG-01, kontrola pokrycia (2026-12-04)

Porównano aktualne źródła z blobami z raportów szczegółowych z 29.11.2026. Nie powtarzano w całości wcześniejszych dowodów. Przeczytano 18 jawnych przykładów, uwagi i wybrane argumenty konstrukcyjne; nie oznacza to nowego pełnego audytu 2+1.

| Rozdział | Historyczny blob | Aktualny blob | Jawne przykłady |
|---|---|---|---:|
| DT-01 | 66c910c9b85aa74463487d8909e076d2fdb71152 | 4ffef9134b31be75daf4d26c07d4baf70ab90448 | 5 |
| DT-02 | 2a349f66ee3eba4f902a23190bfec983ef3f0a57 | 22df660b717037c6abeff910cf2d5fd72971acc2 | 5 |
| DT-03 | dbb3190dd2caeeea1664cd17eef0f491f33e4e03 | 332c62d9eccd6b590c69242f6033b953fbb997bd | 8 |

## DT-01
Ewaluacja i pochodne: oszacowanie przez seminormę, przypadek alfa=0. Zbieżność jednostajna: pochodna w zerze wyklucza zbieżność w C-infty. Schwartz: zwarty nośnik, wielomian razy Gauss, kontrprzykład z wagą trzeciego rzędu. Przesunięcia: znikanie na zwartych, Q_1,0 >= 1+n. Funkcjonał całkowy: dodatniość normalizacji, niezmienniczość całki i sprzeczność z ciągłością przedłużenia. Sprawdzono dodatkowo konstrukcję nienormowalności w przypadku rzeczywistym i zespolonym oraz uwagę o oszacowaniu funkcjonałów na S. Różnice względem raportu: wyłącznie sześć zamian terminologii włożenie -> zanurzenie; bez zmian formuł i etykiet.

## DT-02
Dystrybucja zmiennego rzędu: skończoność sumy lokalnej i skalowanie eps^(n-m), niezerowe n!. Sieć: skierowanie indeksów, pochłanianie, brak wspólnego zwartego nośnika ogona. Ucieczka nośników: zbieżność w C-infty i brak w D. Ucieczka do brzegu: oszacowania wszystkich pochodnych oraz seminorma z wagą exp(2/x^2). Ustalony nośnik: Leibniz, zwartość ciągu z granicą, kontrprzykład z drugą pochodną. Sprawdzono też uwagę o ciągłości funkcjonałów i argument niemetryzowalności. Różnice względem raportu: zamiany terminologiczne włożenie -> zanurzenie. Dodatkowo poprawiono „jako mapa” na „jako odwzorowanie” w dowodzie dla pustego K (commit 9997430f88485b7f64a229756b5ea022ae1d8b86; poprzedni blob 641eb73f55994c6fb71fad389a2997d3c8ccc1de). Nie zmieniono matematyki, etykiet ani zakresu. Odczyt nie jest nowym czystym audytem DG-01.

## DT-03
Regularne: oszacowanie lokalne, przykład exp(|x|^2). Punktowe: skalowanie z niezerowym alfa!, bezwzględna ciągłość całki także dla alfa=0. PV: symetryzacja, kontrola przy zerze, wykluczenie reprezentacji regularnej. Równociągłe pochodne delt: lokalna jednostajność rzędu i silna zbieżność. Delty uciekające: wspólny nośnik zbioru ograniczonego. Ciągłość delty: odcinek w kuli, oszacowanie gradientu. Aproksymacja PV: błąd <= pi*eps*p_1, rozbieżność norm L1. Oscylacje: całkowanie przez części, granica lokalnych norm 4/pi. Sprawdzono także uwagę o sieciach i argument zbieżności punktowej ciągu dystrybucji. Różnica względem raportu: jedna zamiana włożenie -> zanurzenie.

## Status
Nie wykryto błędu rachunkowego w 18 jawnych przykładach. Nie dodano przykładów. Odbiór E3 pozostaje otwarty: konieczne domknięcie kontroli pozostałych jednostek nieoznaczonych i zależności międzytomowych, oraz aktualny CI i PDF. Historyczne dowody DG-01 zachować, ale nie utożsamiać tego porównania z nowym 2+1 lub formalnym odbiorem na obecnych wejściach. Nie uruchomiono CI ani nie oglądano aktualnego PDF. Następna partia: DT-04–06; otwarte kontrole DT-01–03 należy domknąć przed formalnym odbiorem.
