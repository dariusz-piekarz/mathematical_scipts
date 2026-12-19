# AT-18 — drugi czysty odczyt stabilizacyjny (2026-12-06)

Faza: stabilization; clean: true; stabilization: 2/2; blob: 826cfbcdf401673052ab17ffd746f3a87dd2db57 (5633286). Ponowny odczyt wszystkich 1198 wierszy. Źródło identyczne jak w stabilization-01 (74b6452); bez zmian TeX i formalnego nadania E3/DG-01.

## Niezależny odczyt
- Lemat Morse'a: sprawdzono rozwinięcie całkowe wzdłuż odcinka, dopełnienie Schura i różniczkę podstawienia w zerze, także przy indeksie 0 lub n. Gładkość pierwiastka w otoczeniu I wynika z jednostajnej zbieżności odpowiednich szeregów pochodnych na mniejszych kulach. Dla n=0 wszystkie lokalne wzory są puste.
- Przepływ: na przecięciu różnych rozmaitości stabilnej i niestabilnej pole nie znika, więc różnica indeksów jest dodatnia. Regularny poziom trafiany dokładnie raz daje globalny iloczyn i gładką odwrotność, nie tylko lokalny opis ilorazu. Koherentna orientacja normalnej wiązki na kontraktywnej rozmaitości stabilnej i orientacja jądra dają znak w konwencji przepływ-przekrój. Zmiana orientacji generatora zmienia odpowiedni wiersz lub kolumnę macierzy. Dla różnicy indeksów 1 nie ma przełamań; dla 2 każde przełamanie ma jeden punkt pośredni. Wspólny czynnik orientacyjny z DG-18 wystarcza do dowodu d²=0, bez potrzeby jego wartości liczbowej.
- Uchwyt i kilka punktów o wspólnej wartości: sprawdzono nierówności H_i, właściwą ścianę na dolnym poziomie, rozłączność modeli, możliwość wspólnego małego epsilon i metryki euklidesowej w tych mapach. Na pozostałych ścianach ujemny gradient jest skierowany do środka. Po zaokrągleniu pozostały obszar regularny daje kołnierz; przy całkowicie zamkniętej składowej nie potrzeba kołnierza. Wycięcie działa również dla pustej części przyczepiającej.
- Uporządkowanie wartości: perturbacje odcinające stałe blisko zer nie zmieniają indeksów. Zamieniane są jedynie sąsiednie inwersje, między którymi brak odpowiedniej trajektorii. Zachowanie X i realizacja go przez dodatnią metrykę dla nowej funkcji zachowuje rozmaitości, orientacje i wszystkie liczby incydencji; nie jest to argument z kontynuacji.
- Kompleks filtracji: dla każdego indeksu grupy względne skoncentrowane w jednym stopniu i wolne; długie ciągi trójek działają także przy pustym bloku. Iniektywność H_k(N_k) -> C_k i H_{k-1}(N_{k-1}) -> C_{k-1} wynika z zaniku homologii poprzedniego stopnia filtracji w odpowiednio wysokim wymiarze. Iloraz przez obraz homomorfizmu brzegowego następnej pary jest H_k(N_{k+1}); wyższe etapy już nie zmieniają tej grupy. Skrajne stopnie k=0,n i pusta rozmaitość nie wymagają odwoływania się do nieistniejącego poziomu.
- Rdzenie i współrdzenie: na lokalnych sferach można wybrać regularne ślady blisko punktów krytycznych i przedłużać je przepływem. Każda niestała trajektoria opuszczająca punkt indeksu k kończy się przy indeksie niższym, więc osiąga poziom a_{k-1}; argument dla współrdzenia jest odwrotny. Jednoznaczność przepływu i ścisły spadek wykluczają samoprzecięcia przedłużonego kołnierza. Dla współrdzenia E_q w N_{k-1} normalne włókna są koorientowane i zgodne z brzegiem, a E_q omija N_{k-2}. Wycięcie i naturalność kohomologii par umożliwiają ewaluację u_q na względnych rdzeniach. Wartości Kroneckera oraz wolność i równość rang dowodzą, że rdzenie są bazą nad Z: ewaluacje dają rozszczepienie, a dopełniający składnik jest wolny rangi 0. Nie zastępujemy tego argumentu równością rang nad Q. Ograniczenie na brzeg mierzy podpisane przecięcia, których znak jest znakiem trajektorii; w kowymiarze 0 klasa jest lokalnie stałą funkcją na składowej. Kontynuacja nie jest użyta do tego dowodu i pozostaje wynikiem zewnętrznym.
- Nierówności: lokalizacja przez niezerowe liczby całkowite jest dokładna; r_k oznacza rangę różniczki po przejściu do Q, więc m_k-b_k=r_k+r_{k+1}. Teleskopowanie i podstawienie t=-1 dają odpowiednio silne nierówności i charakterystykę Eulera. Przypadek n=0 daje Q(t)=0.

## E3 i integralność
Ponownie odczytano cztery przykłady: sfera (w n=1 dwa przeciwne znaki), torus (produktowy przepływ i transwersalność), okrąg z czterema ekstremami (macierz różniczki ma obraz prymitywny i jądro generowane sumą maksimum), RP2 (ilorazy współrzędnych, oba znaki przy p2 -> p1 są równe, torsja Z/2). Sprawdzono cztery wartości krytyczne wysokości torusa i kolejność typów podpoziomów. Listing oraz dwa schematy niezmienione; zachowano wcześniejszy test wykonania i danych 61 kroków, nie uruchamiano ponownie i nie testowano przeglądarki.
13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, prawidłowe zagnieżdżenie środowisk, 10 dowodów, 4 przykłady, 2 schematy, 1 listing.
Sprawdzono bezpośrednio identyczność wszystkich czterech blobów zależności:
- DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5
- DG-19 f585f65a9a43c38f3f3397729b31c46b821c45c7
- DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d
- AT-17 adaa2c41ff42e048463350bdeb640555a23fc2ce

Wyniki wcześniejszej kontroli 9 celów atlasref i lokalnych zależności dowodowych zachowują aktualność. Nie powtarzano audytów rozdziałów zależnych.

## CI na 5633286
- Algebraic topology GLOBAL audit TOP-00..TOP-30 (47637842559): failure
- Mathematical notation and terminology gate (47637842626): success
- Algebraic topology chapters 17-18 TeX audit (47637842622): success
- AT18-DG18 comparative Morse homology, handle and Reeb graph audit (47637842645): success

Odbiór wizualny PDF, globalny audyt cykliczności i formalne E3/DG-01 pozostają otwarte. Następnie odrębny odczyt sceptyczny (+1), bez automatycznego zaliczenia na podstawie dwóch stabilizacji.
