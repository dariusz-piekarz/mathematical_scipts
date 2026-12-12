# AT — konsolidacja, etap 4: C03/C07 oraz lokalny odbiór uzupełnień

Stan wejścia b8dc0acbb3574f9f15da18f3ead1c9e3736b7dd4. Commit TeX a9bc14191096e43359e753dc9f482f0280b43841 na at-17-renumbering-staging.

## Zmiany
- C03: AT-04,06,07,10 — dziesięć lokalnych zmian dotyczących liczby Lebesgue'a i sklejania na skończonych pokryciach domkniętych. Odsyłacze prowadzą do lem:at-liczba-lebesguea i GT-03::thm:topog-sklejanie-domkniete; nie stosowano twierdzenia o pokryciu domkniętym do sklejania po otwartym pokryciu.
- C07: w AT-16 nowa etykieta cor:at-stable-degree przy istniejącym dowodzie zerowego stabilnego pnia sfer. AT-17 odsyła do niej przy obliczeniu grupy współczynników i przy wyprowadzeniu pierwszej różniczki ciągu spektralnego Atiyaha–Hirzebrucha. AT-16 określa wskazanie AT-17 jako porównanie zakresów, nie przesłankę dowodu. Dwa wcześniejsze odsyłacze AT-17 do dokładnej pary AT-12 zachowano. Wdrożenie C07 kompletne; odbiór globalny nadal otwarty.

## Lokalny odczyt matematyczny
- AT-04: argument liczby Lebesgue'a poprawny dla niepustej zwartej przestrzeni metrycznej (przypadek pusty trywialny); sklejanie przy podnoszeniu wykorzystuje skończone domknięte przedziały/prostokąty.
- AT-14: kryterium Lucasa modulo 2 wynika z iloczynu czynników (1+t^{2^j}) i jednoznaczności zapisu dwójkowego. Dalsza redukcja współczynnika przez bit na pozycji r poprawna dla wskazanego zakresu j i 2^r>max(a,b). Lokalny odbiór tego uzupełnienia pozytywny, nie obejmuje pełnego twierdzenia o operacjach Steenroda ani czterech wejść symplicjalnych.
- AT-15: przejście od homologii skończonych podkompleksów do kohomologii nad F_2 jest poprawne dzięki dokładności dualizacji przestrzeni wektorowych oraz własności uniwersalnej granicy prostej. AT-13 (dowód klasy Eulera, wiersze 1659–1725 w odczytanej wersji) uzasadnia słabą topologię modelu komórkowego Thoma również dla nieskończonej bazy; część topologiczna nie używa orientacji. Nie przenosimy argumentu na dowolne współczynniki. Lokalny odbiór tego uzupełnienia pozytywny; pełna weryfikacja łańcucha AT-11/13/15 nadal otwarta.
- AT-30: diagram Bocksteina komutuje (redukcja 2a modulo 4 zależy wyłącznie od a modulo 2); naturalność daje rho_2 beta=beta_2, dokładność beta rho_2=0, więc (Sq^1)^2=0. Lokalny odbiór matematyczny C14 pozytywny; skład diagramu w PDF pozostaje niepotwierdzony.
- AT-16/17: stopień zachowywany przez zawieszenie identyfikuje pi_0 widma sferycznego z Z z generatorem danym przez identyczność; stąd działanie liczby incydencji na współczynniki widma przez mnożenie przez tę liczbę.

## Kontrola techniczna
GitHub compare: 6 plików, 17 dodanych i 14 usuniętych wierszy. Zachowano wszystkie 153 wcześniejsze etykiety, dodano jedną. Nie zmieniano rejestrów E3/DG-01. Nie wykonano globalnego resolvera, CI, PDF ani scalenia.

Stan wdrożenia: C01/C02/C07/C08/C14 — 5/15. C03/C04/C05/C06 — częściowe (C03 wymaga końcowego skanu miejsc użycia; C04 lokalny stopień, triangulacja i normalizacja c_1; C05 pełny łańcuch Thoma; C06 pełne wejścia symplicjalne). C09–13/C15 otwarte. Nie utożsamiać lokalnego odbioru z pełnym audytem. Następnie domknąć C03–C06, potem C09–C13; na końcu C15 i uzgodnienie zmian równoległych.
