# AT-35 — druga stabilizacja sekcji 7 i zamknięcie 2/2 teorii

Data 09.12.2026. Baza 05be9ceb17eb7afe7971472ef86d4dbd4b0d15d7, blob wejściowy i wyjściowy 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f, identyczny z blobem po pierwszej stabilizacji i czystym odczycie U62. Odrębny drugi odczyt 19 jednostek teoretycznych i 3 dowodów, bez zmian.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| U53 | PASS | PASS | Skończoność G, rzeczywiste reprezentacje, rozróżnienie wymiaru i działania. |
| U54 | PASS | PASS | Ortogonalność określona przez homomorfizm do O(V), topologia jednopunktowego uzwarcenia, punkt bazowy stały, przypadek V=0. |
| U55 | PASS | PASS | Uśrednienie formy dodatnio określonej po skończonym G, zmiana indeksu przez prawą translację gh; automorfizmy i ich odwrotności zachowują zwartość, więc przedłużenia do sfer są homeomorfizmami. |
| U56 | PASS | PASS | V^H domknięte jako przecięcie jąder; zbiory zwarte w podprzestrzeni i ich obrazy dają tę samą topologię w nieskończoności. Mapa produktu sfer jest ciągła przez przeciwobrazy dopełnień zwartych zbiorów, jej jedyne nietrywialne włókno to zwijany klin. Ciągła bijekcja ilorazu zwartego na Hausdorffa, ekwiwariancja. |
| U57 | PASS | PASS | Wielościan zawiera zero we wnętrzu dzięki dodatnim i ujemnym wektorom bazy V oraz biegunom ostatniej współrzędnej. Stereografia i rzut promieniowy są ekwiwariantne. Łańcuch ścian o różnych wymiarach eliminuje nietrywialne permutacje wierzchołków sympleksu przez stabilizator; orbity komórek i biegun spełniają warunki punktowanego G-CW. |
| U58 | PASS | PASS | Relacje grupy Grothendiecka, różnice rzeczywistych reprezentacji; tensor z działaniem diagonalnym respektuje relacje i jedynkę. |
| U59 | PASS | PASS | Wymiary punktów stałych niezmiennicze przy izomorfizmach i addytywne względem sumy prostej; nie utożsamiono homomorfizmu addytywnego z pierścieniowym. |
| U60 | PASS | PASS | Algebraiczna suma ortogonalna z przeliczalnymi krotnościami, brak uzupełnienia, rozróżnienie uniwersum trywialnego i kompletnego. |
| U61 | PASS | PASS | Suma dwóch podprzestrzeni daje wspólny większy indeks; niezmiennicze dopełnienia dzięki ortogonalności działania. |
| U62 | PASS | PASS | j jest liniowe, zmiana indeksu k=hg daje ekwiwariancję, ortonormalność bazy i izometrie g^{-1} dają zachowanie normy. Rozkład regularnej przez indukcję po wymiarze. Dla dowolnej nieprzywiedlnej L niezerowa składowa j w rozkładzie skończonej sumy kopii regularnej jest izomorfizmem przez nieprzywiedlność jądra/obrazu; stąd każdy typ występuje w jednej kopii regularnej i nieskończenie często w uniwersum. Poprawka z pierwszej stabilizacji działa. |
| U63 | PASS | PASS | Punkt bazowy stały i komórka zerowa; homotopie punktowane; lokalna skończoność skończonego czynnika daje zwykłą topologię CW produktu. Orbity produktu i zwinięcie podkompleksu zachowują G-CW, także dla nieskończonego X. |
| U64 | PASS | PASS | Indeksowanie przez skończone podreprezentacje, jawne mapy przejścia przez ortogonalne dopełnienia. Dla trzech indeksów rozkład dopełnienia jako sumy dwóch ortogonalnych składników daje zgodność przejść, a dla równego indeksu S^0 działa identycznościowo. |
| U65 | PASS | PASS | Kategoria właściwych G-widm i jej monoidalny iloczyn pochodny; równoważności zawieszeń reprezentacyjnych, ciągi kofibracji, porównanie klas dla skończonych kompleksów. Odróżniono model uniwersum trywialnego od równoważności wykrywanych tylko po zapomnieniu działania. |
| U66 | PASS | PASS | Wirtualny stopień jako różnica, jawne wybory odwrotnych funktorów. Typy grup morfizmów, X_+, homologia całkowicie gradowana i pochodny smash widm. |
| U67 | PASS | PASS | Relacja Grothendiecka przez wspólną dodatkową reprezentację T, izomorfizm sfer i skrócenie zawieszeń równoważnościami; nie twierdzi się kanoniczności bez dodatkowych wyborów. Dodawanie stopni nie jest mnożeniem RO(G). |
| U68 | PASS | PASS | Przeniesienie zawieszenia U daje stopień alpha-[U]; HEP na orbitach komórek z wartościami w punktach stałych i ciągłość przez kryterium CW. Kontrawariantny Hom z trójkąta daje mapę łączącą do stopnia alpha+1; poprawna kolejność przesunięć. |
| U69 | PASS | PASS | Na Fin_G restrykcja przez prekompozycję z f_+, transfer przez prekompozycję ze stabilnym transferem w przeciwnym kierunku. Widmo HB skoncentrowane w stopniu 0, porównanie kohomologii przez system kontrawariantny i homologii przez kowariantny; dla orbity indukcja i koindukcja zgodne. Rozróżniono wynik zewnętrzny od jego komórkowego objaśnienia. |
| U70 | PASS | PASS | A(G) identyfikuje się z pierścieniem endomorfizmów jednostki, mnożenie przez składanie, dodawanie w kategorii addytywnej. |
| U71 | PASS | PASS | Zachowano uzgodniony zakres; bez rozbudowy o modele widm, lokalizację, Smitha, K-teorię i grupy zwarte Liego. |

19/19 jednostek, 3/3 dowodów, R3/S3 PASS. Druga stabilizacja całego rozdziału 64/64 (100%): sekcje 1–2 14, 3–4 17, 5–6 14, 7 19; dowody 5+7+6+3=21. Pierwsza stabilizacja 64/64 pozostaje zachowana na podstawie czystego odczytu U62. Przykłady 7 pozostają w osobnej ścieżce 1+1.

Zależności: zgodne bloby AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-17 d473cdd6899b867b9b1708bb5544e8769bea19e6, TR-01 031002259955bbe840587aacf0f72c8e103183a7; wszystkie pięć kwalifikowanych celów sekcji 7 niezmienione. AT-16 (wzmianka kontekstowa) d49c5eaebe647487cccafeac2e1d8c40863e930e. Zachowano zapisane dowody źródłowe Greenlees–May, Hill i Belmont–Quigley–Vogeli z pierwszej stabilizacji, bez deklarowania nowego pobrania PDF. Pełny odczyt May I.4 i globalny skan archiwów nadal otwarte.

Kontrola statyczna źródła: 7 sekcji, 21 dowodów, 7 przykładów, 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska. Bez checkoutu, wykonawczego P2, CI/PDF, aktywacji i formalnych awansów. Następnie odrębny sceptyczny odbiór teorii, począwszy od sekcji 1–2; osobny odbiór przykładów 1+1.
