# DA-15 — pierwszy odczyt zmienionych kontekstów i przykłady

2026-12-09. Właściciel DA. Wejście: szkic 7ec4985fff71419e4ad6057ca3cdc62dd4017500 z raportu R3/S3. Wyjście: 68f4a565ea99e467941d753903d0d2c4e0a5c01f (commity 77441c5b7389034ae3fd4aeeef532bc668c4f8ac i a9f59a551841fb8a7c464a4021864d67760d32e0). Pierwszy odczyt całego zakresu kontekstowego ujawnił dalsze defekty; 22 zamiany (18+4). Nie zalicza się tego odczytu jako czystej stabilizacji całej teorii.

| Jednostka | R3 | S3 | Wynik odczytu i zakres |
|---|---|---|---|
| da:def:differential-module | naprawa | naprawa | Typ N, W, element m, ograniczenie operatora i izomorfizm różniczkowy; odczyt po zmianie otwarty. |
| da:st:differential-module-matrix | PASS | naprawa | Współrzędne x,z w K^n; odczyt po zmianie otwarty. |
| da:st:differential-modules-abelian | PASS | naprawa | Kwantyfikator m i jawne kojądro N/im H; odczyt po zmianie otwarty. |
| da:st:differential-modules-tensor | PASS | PASS | Blok twierdzenia i dowodu identyczny; zachowano dowód 2+1 oraz odczyt sformułowania, bez ponawiania dowodu. |
| da:lem:horizontal-independence | PASS | naprawa | M dowolny w nierówności wymiarów; odczyt po zmianie otwarty. |
| da:lem:trivial-subquotients | PASS | PASS | W nad E, projekcja wybierająca d współrzędnych, d=0,n; bez korekt. |
| da:thm:solution-functor | PASS | naprawa | Kwantyfikacja modułów, pozioma baza nad E; odczyt zmienionego kontekstu otwarty. |
| da:thm:pv-solution-equivariance | PASS | naprawa kontekstu | W sekcji ustalona baza, hipotezy PV oraz najmniejsza podkategoria z zerem; dowód bez zmian, odczyt zależnego kontekstu otwarty. |
| da:def:neutral-tannakian | PASS | naprawa | Rozdzielono ogólne ciało C od ciała stałych; typy funktora i składowych w tekście po definicji. |
| da:thm:tannakian-reconstruction | PASS | PASS w sformułowaniu | Cytowany wynik bez zmian, zmieniony kontekst ogólny przed twierdzeniem wymaga odczytu. |
| da:thm:pv-tannakian-equivalence | naprawa uzasadnienia | naprawa | Jawna abelowość i sztywność podkategorii, monoidalność F, sprzężenie składowej automorfizmu przez 1⊗i i dowód niezależności, naturalności oraz zgodności tensorowej. |

Tekst ciągły: E ustalone, M dowolny przy rozszerzeniu skalarów; jawne a∈E, m∈M. Sekcja PV: baza M, C algebraicznie domknięte tylko lokalnie, najmniejsza pełna podkategoria zawierająca jednostkę i zero. Sekcja tannakowska: zakres dowolnego C do rekonstrukcji włącznie, obiekty i morfizmy ω_S, kwantyfikatory X,Y i typ S→S'. Zmienione miejsca wymagają czystej stabilizacji, nie pełnego ponownego audytu niezmienionych dowodów.

## Celowany odczyt końcowej odpowiedniości po poprawce

Na blobie 68f4a565ea99e467941d753903d0d2c4e0a5c01f odczytano zmieniony dowód. Warunek C_E=C i domknięcie na podmoduły/ilorazy zapewniają, że ograniczenie funktora jest dokładne; jądro i kojądro są obiektami podkategorii, a dualność i jednostka pozostają w niej. Istotna małość wynika z reprezentantów w postaci macierzy. Monoidalność wynika z G-ekwiwariantności izomorfizmów ω_E; istotna surjektywność nadal jest wyraźnie cytowana, nie wyprowadzana z pełnej wierności. W przenoszeniu η składowe są S-liniowymi automorfizmami, bo i jest izomorfizmem także po rozszerzeniu skalarów. Dla i,i' pełna wierność podnosi (i')^{-1}i do izomorfizmu; naturalność daje równe sprzężenia. Podobnie podnosi j^{-1}qi, bez założenia odwracalności q. Izomorfizm dla iloczynu tensorowego ma właściwy kierunek: F(N⊗P)→F(N)⊗F(P)→V⊗W. Dla jednostki używa się izomorfizmu jednostki monoidalnej. Pierwszy celowany odczyt tej poprawki czysty; drugi i sceptyczny pozostają otwarte. Nie powtarzano stabilnego dowodu tensorowego ani kontroli zewnętrznych cytowań.

## Przykłady — pierwszy czysty odczyt po naprawach (3/3)

| Jednostka | R3 | S3 | Wynik rachunkowy i szczegółowość |
|---|---|---|---|
| da:ex:rank-one-tensor | PASS | PASS | Na generatorze tensora współczynnik -(a+b), na bazie funkcjonałów +a. Dla izomorfizmu H mamy ∇_b(he_b)=(Dh-bh)e_b i H∇_a(e_a)=-ah e_b; warunek konieczny i wystarczający dzięki K-liniowości H i Leibnizowi. Dla h=x^{-1}, Dh/h=-1/x=b-a. |
| da:ex:nonsplit-differential-extension | PASS | PASS | ∇(ue_1+ve_2)=(Du-v/x)e_1+Dv e_2; włączenie i rzut są morfizmami, obraz pierwszej to jądro drugiej, rzut surjektywny. Przeciwobraz 1 ma postać e_2+fe_1, poziomość wymaga Df=1/x. W pochodnej szeregu Laurenta wyraz x^{-1} mógłby pochodzić tylko z k=0, lecz współczynnik jest zerowy. Rozszerzenie nierozszczepialne. |
| da:ex:determinant-tensor | PASS | PASS | W ilorazie tensorowym dwa wyrazy z różniczkowaniem powtórzonych czynników mają przeciwne znaki, pozostałe znikają. n=1 uwzględnione. Na wektorze najwyższej potęgi pozostają wyłącznie -a_ii, zatem -tr A. Dla tr A=0 baza pozioma; E/K PV z C_E=C i U odwracalną, Abel daje D(det U)=0, więc det U∈C×. Z det(σU)=det U det M_σ=det U otrzymujemy det M_σ=1. Bez nieuprawnionej równości G=SL_n(C). |

Odczyt po zapisie bez kolejnych zmian przykładów. Rachunki sprawdzone w tym zakresie; następny odrębny sceptyczny odbiór ma użyć tych dowodów bez powtarzania obliczeń. Brak formalnego E3.

## Kontrola techniczna zakresowa

Na migawce 788391069945527286ce92c6078671efb8858029: 15/15 etykiet, 23/23 wystąpień odsyłaczy zachowane, zagnieżdżenie środowisk poprawne, blok tensorowy identyczny; 6/6 blobów zależności DA-01/05 i KAT-19–22 identycznych z raportem wznowienia. Pierwszy zapis rozwinięcia końcowego dowodu zderzył się z równoległym commitem LIE-20 (409); po sprawdzeniu niezmienionego blobu i planu DA zapis ponowiono pomyślnie. Brak lokalnego checkoutu i wykonawczego P2/P3, CI/PDF, integracji oraz formalnego awansu. Aktywne rejestry nie zawierają szkicu DA-15; nie przypisuje się mu statusów DA-01–14.

Następnie: czysty odczyt pozostałych zmienionych jednostek i kontekstów, drugi odczyt końcowej odpowiedniości, sceptyczny odbiór trzech przykładów, następnie domknięcie teorii i przygotowanie integracji.
