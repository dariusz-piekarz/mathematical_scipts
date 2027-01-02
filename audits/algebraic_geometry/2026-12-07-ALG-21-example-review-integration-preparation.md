# ALG-21 — inwentaryzacja E3 i przygotowanie integracji

07.12.2026. Źródło drafts/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex, blob c0ad954dfc8c9e705b68f855520ad86467a6a53b. Odczyt aktualnych AGENTS.md, DG-01, standardu E3, standardów terminologicznych i CI, planów i rejestrów. Zgodność zakresu z zamknięciami 1-12, 2-12, skeptical-07.

## Inwentarz
27 sekcji; 21 definicji, 18 lematów, 15 stwierdzeń, 24 twierdzenia, 10 wniosków, 67 dowodów, 116 etykiet. Zero środowisk przyklad/kontrprzyklad, figure, tikzpicture i listingów. Kontrola tekstu ciągłego oraz wcześniejszych pełnych odczytów: sformułowanie „na przykład” w wierszu 488 dotyczy metody rozwiązania układu liniowego; wiersz 4359 jest odsyłaczem do przykładu w ALG-15, nie odrębnym przykładem w ALG-21. Przypadki szczególne i rachunki w argumentacji (m.in. ranga zero, ściana zerowa, model regularnego stożka, wartościowania, recesja i skalowanie wielościanu) objęto odczytami 2+1. Testy z raportów sceptycznych nie są przykładami opublikowanymi w TeX. Brak wykrytej koniecznej poprawki istniejącego wywodu w tej kontroli.

## Ocena i propozycje
Brak wydzielonych przykładów nie jest automatycznie błędem matematycznym. Jednak ALG-21 nie jest jedynie rozdziałem wprowadzającym i obecny układ nie zapewnia samodzielnych, ręcznie obliczalnych przykładów podstawowych konstrukcji. Nie nadajemy E3 na podstawie pustego zbioru oznaczonych przykładów. Propozycje (niezatwierdzone, zgodne z zakresem wcześniejszego planu):
1. §6: normalizacja krzywej y^2=x^3 przez monoid generowany przez 2,3 (z odsyłaczem do istniejącego przykładu normalności ALG-15, bez powielenia jego ogólnego dowodu).
2. §7: przestrzeń afiniczna, standardowy stożek, monoid i algebra.
3. §10: wachlarze P^1 i P^2 oraz sklejanie map.
4. §14: orbity i ich domknięcia dla P^2.
5. §17: stożek o generatorach (1,0),(1,2), baza Hilberta, wymiar styczny i osobliwość.
6. §22: powierzchnia Hirzebrucha — macierz promieni, Cl i Pic, dane Cartiera.
7. §25: trójkąt kratowy odpowiadający O(d) na P^2, punkty kratowe, sekcje, wachlarz normalny.
8. §27: tetraedr Reeve'a, ścisła wklęsłość i niewystarczające generowanie monoidu w wierzchołku, obfitość bez bardzo obfitej wiązki.

Nowych przykładów nie wprowadzono; wymagają zgody zgodnie z AGENTS.md §3 i standardem E3. Po zgodzie sprawdzić właścicieli i uniknąć dublowania; audyt naprawczy, stabilizacja 2+1 i odbiór dodanych/zmienionych jednostek, z zachowaniem dowodów niezmienionego zakresu. Jeżeli użytkownik zatwierdzi utrzymanie obecnego zakresu, udokumentować jego adekwatność i dalszą decyzję o E3. Formalny E3 otwarty. Brak wpisu ALG-21 w rejestrze przykładów jest zgodny z brakiem kanonicznego rozdziału w katalogu; przy integracji dodać E0 wraz z rzeczywistymi dowodami.

## Przygotowanie integracji (tylko odczyt)
Tom II ma obecnie 10 rozdziałów ALG-11–20. Kanoniczny cel: chapters/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex. Po zamknięciu zakresu merytorycznego zachować identyczny odebrany blob i etykiety, dodać input po ALG-20 do books/pl/algebraic_geometry_volume_ii.tex, odpowiednią pozycję do catalog/books.json, zaktualizować global_library_inventory.json, example_detail_audit.json, global_detail_audit.json oraz plan. Właściwy manifest catalog/algebraic_geometry_volume_ii_manifest.json: generator tools/generate_measure_manifests.py --book ALG-II i --check (aktualny workflow obsługuje ALG-II; wcześniejsza blokada ALG-20 jest historyczna). Zaktualizować application/tests/test_algebraic_geometry_graph.py: wymagany ALG-21 i kwalifikowane krawędzie do rzeczywistych właścicieli, nie osłabiać dotychczasowych asercji. Dedykowany workflow algebraic-geometry-ch21.yml wzorować na ch20 z aktualnymi licznikami, kontrolą etykiet, odsyłaczy i pełnym PDF tomu II; globalny ALG, manifesty, graf i bramki notacji/terminologii/listingów. Zachować szkic do odbioru technicznego. Nie modyfikować tomu I ani zatwierdzonych zależności.

Nie wykonano integracji, testów CI ani kompilacji. Przygotowanie obejmuje weryfikację aktualnych ścieżek, rejestrów i precedensu ALG-20, nie wykonanie bramek. Stan: istniejący materiał matematyczny 2+1 zakończony, E3 otwarty z powodu decyzji o przykładach, DG-01 formalny i odbiór techniczny otwarte.
