# LST-03–05 — piąta partia audytu szczegółowości przykładów

29.11.2026. Zakres E, nie pełny audyt wszystkich dowodów. Odrębny przebieg tego samego asystenta, nie niezależny recenzent zewnętrzny.

## LST-03
Blob 427734979e3540c785008cef655e55f0325c62de bez zmian. Ponowny odczyt 15 przykładów i 8 uwag: przynależność i zawieranie w konstrukcji von Neumanna, przedziały, różnica i różnica symetryczna, zbiory potęgowe, rodziny indeksowane i puste przecięcia, granice mnogościowe oraz paradoks Russella. Brak koniecznych poprawek. Drugi czysty odczyt, 2/3. Mapa zależności zgodna z poprzednim czystym audytem.

## LST-04
Blob 2188fcdb26eb3b281c3c67d7d21b7c0134d3225a → 43bda2580d92a7ce782507ae1f3b63c07c4d7a7a, commit cbd8ff248889e3b893c80b795bea8d92d9bb7c3a. Ponownie sprawdzono 17 przykładów i 6 uwag, kodowanie Kuratowskiego, dziedziny relacji, obrazy, składanie, własności, domknięcia i macierze. W przykładzie transpozycji dopisano konieczne założenie różności u,v,w i wyprowadzono macierz przez odwrócenie par oraz wskazanie wierszy. Nie zaliczamy odczytu jako czystego; 0/3.

## LST-05
Blob 5725745406d3344a76f9e904c8939c6acd9707cb → 581ac4c4921ccc5f55feb286c1b757e88698fc9d, commit 160b7aa6168687796965199be070f3951ad8104d. Pierwszy odczyt 18 przykładów, 5 uwag, tekstu ciągłego i diagramu. 14 lokalnych zmian: weryfikacja aksjomatów relacji pełnej; jawne wielokrotności w kongruencji; opis klasy poziomej i bijekcji ilorazu z R; różność elementów w podziałach; świadek ostrego zawierania klas modulo 4 i 2; obliczenie sumy generowanej i przecięcia relacji; wszystkie klasy osiągalności i liczba 13 par; rachunek nasycenia; wyprowadzenie zgodności operacji a²+b; stałość reszty na klasie i zastosowanie własności uniwersalnej; jawne rachunki na reprezentantach ułamków. Etykiety zachowane. E2, 0/3.

## Walidacja
Wykonano 13/13 grup testów JavaScript (56292 iteracje kontrolne): 512 trójek zbiorów, 4680 przypadków rodzin skończonych, 1 przykład von Neumanna, 201 punktów przedziałowych, 625 czwórek kodowania Kuratowskiego, 64 macierze prostokątne, 4096 trójek składanych relacji, 512 relacji na zbiorze trzyelementowym i enumeracja pięciu równoważności, 25 par równoważności (meet/join), 320 przypadków nasycenia, 15625 przypadków zgodności kongruencji z działaniami, 1407 przypadków faktoryzacji reszty modulo 3, 28224 przypadki dodawania i mnożenia ułamków przy zmianie reprezentantów, także z ujemnymi mianownikami. Testy skończone nie zastępują dowodów ogólnych.

Sprawdzono strukturę środowisk, unikalność etykiet i 38 odsyłaczy (26 lokalnych, 12 zewnętrznych). Diagramy kontrolowano źródłowo; brak renderowania PDF i pełnej kompilacji. Zależności LST-03 zgodne z pierwszym czystym odczytem; dla LST-04 potwierdzono etykiety LST-03,07,25, dla LST-05 LST-04,06. Nie przeprowadzano pełnych audytów rozdziałów zależnych. CI/PDF odroczone; niezależny odbiór niepotwierdzony. Następna partia: LST-03 sceptyczna kontrola, LST-04 i LST-05 pierwsze czyste odczyty.
