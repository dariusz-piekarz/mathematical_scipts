# Większy widok wykresów, przekroje normalne i przegląd DG

Baza c5434512e585ca6d2f93ffc5b7ed37e29d342283. Zmiana dotyczy czytnika i dwóch zarejestrowanych ilustracji DG-14; bez edycji rozdziałów i ich kotwic.

## Czytnik i przekroje

- Większa ramka w tekście (np. 620 px zamiast 450 px przy ekranie 320 × 600 oraz 774 px zamiast 520 px przy 1024 × 900). Dostępny tryb „Powiększ wykres” z ramką wykorzystującą obszar okna. Przejście nie przenosi ani nie odtwarza iframe, więc stan kontrolki zostaje. Testowano powrót klawiszem Esc i wariant CSS bez Popover API. Nie rozszerzono uprawnień piaskownicy.
- Wspólny viewer Plotly przeznacza na rysunek pozostałą część ramki po uwzględnieniu faktycznej wysokości parametrów. Przy bardzo niskim oknie panel pozostaje widoczny podczas przewijania. Dotychczasowe zasoby samodzielne nie otrzymały automatycznie nowego układu wewnątrz swoich iframe; dwa objęte zmianą wykresy DG-14 już skalują wysokość do okna.
- DG-14: półprzezroczysta płaszczyzna przechodzi przez wybrany punkt i zawiera normalną; fioletowa krzywa jest przekrojem. Dla sfery, walca, torusa i siodła odczytano brzeg w płaszczyźnie z równania powierzchni. Jest to numeryczny fragment krzywej. Na wykresie krzywizn głównych przekrój jest dokładny dla pokazywanego grafu kwadratowego. Nie utożsamiamy krzywizny przekroju z krzywizną Gaussa: K jest iloczynem dwóch krzywizn głównych. Zakres skali K rozszerzono do [−1,1; 1,1], aby nie obcinać wewnętrznej części torusa (minimum około −1,0667).

## Wynik przeglądu DG

Przy 412 × 650 px uruchomiono 41/41 ilustracji DG i sprawdzono 90 suwaków lub selektorów dla skrajnych wartości albo dostępnych opcji w konfiguracjach domyślnych. Wszystkie wystartowały; w 29 obraz wykresu wykraczał dołem poza ramkę. Nie jest to pełna walidacja matematyczna wszystkich kombinacji przełączników.

1. **Układ do poprawy:** starsze samodzielne wykresy mają stałą wysokość i osobno zajmujące miejsce objaśnienia. Najmniej wygodne są wielopanelowe modele hiperboliczne (DG-13), trójkąty geodezyjne (DG-14) i modele butelki Kleina (DG-19). Na telefonie zalecany jest wybór panelu lub układ pionowy z widocznymi parametrami zamiast mechanicznego zwiększania wysokości.
2. **DG-13, geodezyjne na sferze:** „Kierunek dla antypod” jest aktywny także dla zwykłej pary. Zmiana nie wpływa wtedy na wykres, a wpływa na niego przy antypodach. Wyłączać suwak poza przypadkiem antypodalnym.
3. **DG-13, odwzorowanie wykładnicze sfery:** przycisk „Antypoda” zmienia odczyt na π, ale suwak może pozostać na 1,5. Zsynchronizować suwak z przyciskiem, nie zmieniając modelu.
4. **DG-14, pola Jacobiego:** przy K = 0,1 pierwszy punkt sprzężony leży przy r ≈ 9,935. Wykres go pokazuje, ale suwak r kończy się na 5, więc znacznika nie można tam ustawić. Zsynchronizować z widoczną osią albo dodać przejście do pierwszego punktu.
5. **DG-14, kule geodezyjne:** nagłówek nadal mówi „DG-13”. Na telefonie trzy panele są ciasne. Porównanie ma wartość, lecz skorzysta na wariancie jednopanelowym; wzory pól nie wymagają zmiany.

W sprawdzonej próbce krzywe przekrojów DG-14, porównanie pól kul, wielokąty Gaussa–Bonneta, holonomia i rozwiązania pokazane na wykresie Jacobiego nie wymagają dodatkowej korekty matematycznej poza poprawionym zakresem mapy barw K. Na tym etapie nie modyfikowano pozostałych wymienionych wykresów.

## Odbiór techniczny

- Chromium: 18 prób rzeczywistego mechanizmu Reader (sześć ilustracji: viewer 2D i 3D, kartę z dawniej wymuszoną wysokością, archiwalny HTML, odzyskany srcdoc i DG-14; szerokości 320, 412, 1024 px). Zweryfikowano rozmiar, zachowanie stanu, brak przeładowania, Esc i zamknięcie karty. Osobno krótki ekran 320 × 390 i wariant bez Popover API.
- DG-14: testy geometryczne 180 ustawień przekrojów powierzchni oraz 15 przekrojów kwadratowych. Chromium 360 i 960 px, także rzeczywiste zwiększenie wysokości widoku, zmiana powierzchni i kąta przekroju. Kolory skali pokrywają wszystkie cztery powierzchnie.
- Zakresowe testy rejestracji zasobów, jakości wykresów, RP II–IV i przekrojów DG-14 zaliczone. Nie uruchamiano kompilacji PDF ani pełnego CI.
