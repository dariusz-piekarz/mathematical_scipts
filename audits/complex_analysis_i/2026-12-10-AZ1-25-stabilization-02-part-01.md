# AZ1-25 — druga stabilizacja, partia 1/3 (sekcje 1–2)

10.12.2026. Wejście 4bfc67dd9e9d991ed4b98d54b8200aeace506040, AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Przydział AZ I, szkic AZ1-25, plan i raporty. Ponownie pobrano dokumenty §1, DK-01, pilotaż, rejestry i raport domknięcia pierwszej rundy. Odrębny drugi odczyt w. 1–504 po zakończonej pierwszej rundzie, blob 8e0d4ffef53e6a087cfc66c2c046a9a17f108344 bez zmian, 17 grup i 8 dowodów.

| Wiersze | Jednostka | R3 | S3 | Kontrola w drugim odczycie |
|---|---|---|---|---|
| 1–18 | Cel i zakres | PASS | PASS | Nie utożsamia konforemności z bijekcją; przypomnienie biholomorfizmu i odsyłacze do wcześniejszych wyników. |
| 19–35 | Kontekst euklidesowy | PASS | PASS | R-liniowe utożsamienie z C i baza (1,i) ustalają orientację; iloczyn skalarny rzeczywisty, moduł i okrąg jednostkowy jednoznaczne. |
| 36–49 | Kąt skierowany | PASS | PASS | Kolejność argumentów: od u do v, sprzężenie pierwszego, obie długości dodatnie, wartości w S¹. |
| 50–64 | Dobre określenie | PASS | PASS | Wybór argumentów nie jest częścią danych A; okresy 2π, przy |u|=|v| wzór v/u, bez dzielenia przez zero. |
| 65–85 | Konforemność | PASS | PASS | Różniczka Frécheta w punkcie, odwracalność gwarantuje dopuszczalne argumenty A; definicja globalna oddzielna także dla pustego U. |
| 86–92 | Lokalność i orientacja | PASS | PASS | Zachowanie kątów skierowanych, nie tylko nieskierowanych; bez błędnego wniosku o globalnej injekcji. |
| 93–154 | Charakterystyka pochodną | PASS | PASS | Dwie implikacje: mnożenie przez a≠0 daje odwracalność i skrócenie |a|²; odwrotnie a,b≠0, b=ita, t>0, porównanie części rzeczywistych A(1,1+i) wymusza t=1. R-liniowość i Li=iL1 dają C-liniowość na całej C; AZ1-02 zapewnia f'(p)=a. Nie wymaga C¹. |
| 155–168 | Konforemność globalna | PASS | PASS | Kwantyfikacja po wszystkich punktach otwartego U, holomorficzność w sensie AZ1-02; dla pustego zbioru oba warunki puste. |
| 169–211 | Skala i wyznacznik | PASS | PASS | Wzór na iloczyn skalarny dla wszystkich u,v, także zerowych; macierz mnożenia przez a ma właściwe znaki i det |a|²>0. Granica modułu ilorazu wynika z definicji pochodnej. |
| 212–248 | Kąty krzywych | PASS | PASS | Parametry rzeczywiste, oba punkty krzywych równe p, styczne niezerowe; reguła łańcuchowa wymaga tylko różniczkowalności w odpowiednich punktach. Obrazy stycznych niezerowe, orientacja zgodna ze wzrostem parametrów. |
| 249–267 | Obszar i biholomorfizm | PASS | PASS | Obszary niepuste, otwarte i spójne z odziedziczoną topologią; holomorficzność funkcji do obszaru rozumiana w C. |
| 268–349 | Charakterystyka i odwrotność | PASS | PASS | 1→2 z definicji, 2→3 przez lokalną injekcję i holomorficzność, 3→1 przez AZ1-09. Lokalna odwrotność na V0=f(U0)⊂V zgadza się z g dzięki injekcji f; pokrywa każdy w. Wzór g'(w)=1/f'(g(w)) stosowany po ponownym wyborze otoczeń; niezerowość i ciągłość obu odwzorowań. |
| 350–381 | Biholomorfizm na obraz | PASS | PASS | Niepusta otwarta dziedzina ma co najmniej dwa punkty, więc injekcja nie jest stała; twierdzenie o odwzorowaniu otwartym i ciągłość dają obraz otwarty i spójny. Surjekcja po ograniczeniu przeciwdziedziny; brak założenia odwrotności w przesłankach. |
| 382–426 | Lokalny biholomorfizm | PASS | PASS | 1↔2↔3 na holomorficznej f, 3→4 przez wybór niepustego otwartego wypukłego koła i wniosek o obrazie, 4→3 przez injekcję. Nie wyprowadza globalnej injekcji na U. |
| 427–445 | Lokalna/globalna różnowartościowość | PASS | PASS | Okres 2πi wykładniczej obala globalną injekcję przy niezerowej pochodnej; nie dodano nowego przykładu. Konforemność i biholomorfizm rozdzielone terminologicznie. |
| 446–485 | Składanie | PASS | PASS | Dziedziny odwrotnego złożenia i kolejność czynników poprawne, obie tożsamości, reguła łańcuchowa dla f,g oraz odwrotności na otwartych obszarach. |
| 486–504 | Identyczność, odwrotności, grupa | PASS | PASS | Identyczność ma pochodną 1, jest własną odwrotnością; zbiór automorfizmów jednego ustalonego U zamknięty na składanie i odwrotność, łączność dziedziczona ze składania odwzorowań. |

Bez nowych defektów R3/S3 lub DG-01; bez zmian TeX. Sprawdzono 13/13 lokalnych i 18/18 kwalifikowanych wystąpień (11 różnych kwalifikowanych celów) w partii. Zagnieżdżenie środowisk całego szkicu poprawne, 23 etykiet niezmienionych. Bloby sześciu bezpośrednich zależności zgodne z pierwszą rundą: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85; AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65; AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559; AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c. Pełne archiwa, produkcyjny resolver, wykonanie testów i CI/PDF otwarte. Bez nowych przykładów, aktywacji, formalnych awansów i zmian ITER6.

Druga stabilizacja narastająco 17/41 grup, 8/15 dowodów, 2/4 sekcji, 504/1304 wierszy. Pełne rundy nadal 1/2. Następnie druga stabilizacja 2/3 — sekcja 3 (10 grup, 5 dowodów).
