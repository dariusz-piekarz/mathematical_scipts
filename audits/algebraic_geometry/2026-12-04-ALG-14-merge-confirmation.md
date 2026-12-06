# ALG-14 — sceptyczny audyt potwierdzający scalenie (DG-01 + E3)

04.12.2026. Aktualne źródło robocze: drafts/pl/algebraic_geometry/14-kohomologia-snopow.tex, blob ab1ff035211aaa78c3aa1112b163e39969a8ebaa, commit db51729d8edb5262531aef99c5175ffaf8b4296e. Zakres: siedem jednostek dodanych podczas scalenia i ich punkty styku z wcześniejszym materiałem. Dwie odrębne czyste stabilizacje: 2026-12-04-ALG-14-merge-stabilization-01.md i 2026-12-04-ALG-14-merge-stabilization-02.md. Historyczne pokrycie 2+1 pozostałego materiału zachowane na podstawie udokumentowanego porównania, nie deklarujemy trzeciego nowego pełnego odczytu wszystkich 35 dowodów.

## Próby zakwestionowania wyników

- Kubika: przypadek niegładki, nierozkładalność niewymagana, również wielomian z powtórzonym czynnikiem. Dehomogenizacja nie anuluje wielomianu jednorodnego danego stopnia. Mnożenie przez F zachowuje iniektywność, ponieważ pierścień współrzędnych otwartego jest dziedziną niezależnie od własności ilorazu. Długi ciąg daje H^1(O_C)=k także dla schematu nieredukowalnego lub niezredukowanego; próg skręcenia wynosi 1.
- Nilpotenty: argument rozłącznych zakresów wykładników nie wymaga dziedziny; baza Laurenta jest wolna nad A. Dwie klasy pozostają po niepłaskiej redukcji. Monomorfizm (ε)→A rzeczywiście traci iniektywność po tensorze z k.
- Podwojony początek: sprawdzono odrębnie quasi-zwartość przekątnej i brak domkniętości jej obrazu. Obliczenie Čech nie wymaga rozdzieloności, lecz acykliczności otwartych i przecięcia, które są afiniczne. Nieskończenie wymiarowa H^1 nie przeczy koherencji wyższych obrazów dla morfizmów właściwych, gdyż morfizm nie jest rozdzielony.
- Rodzina na P¹: t jest współrzędną na U_0, więc macierz przejścia i jej odwrotna mają właściwą orientację. Dla s≠0 nad ciałem oraz nad dziedziną k[s] jedynym rozwiązaniem warunku sb=0 jest b=0. Włókno s=0 ma dokładnie jedną niezależną sekcję. Płaskość p i lokalna wolność E nie zapewniają stałości H^0.
- Parowanie: sprawdzono przypadek charakterystyki dwa (znak znika, a suma dwóch składników nadal jest zerowa), stopnie skrajne, naturalność ewaluacji i zgodność z dokładnym ciągiem dualnym. Wzór na łączniki wynika z reguły Leibniza i różniczkowania podniesień, a nie z założonej doskonałości parowania.
- Dualność P^n: prześledzono zależności do twierdzenia o generowaniu, skończoności, rachunku skręceń i porównania Čecha. Nie korzystają z ogólnej dualności. Ślad jest zdefiniowany względem ustalonych współrzędnych; n=0 rozpatrzono oddzielnie. Indukcja jest jednoczesna dla wszystkich snopów lokalnie wolnych: surjektywność w stopniu q uzyskuje się przed iniektywnością; użycie jej dla jądra jest zatem legalne. Ogólna dualność właściwa pozostaje jawnie cytowana, nie zaliczamy jej dowodu do dowodów własnych.
- Punkt na P²: sprawdzono przypadek char(k)=2, pierwszość ideału (x) i lokalną dokładność Koszula na pozostałych standardowych otwartych. Hom(F,ω) znika, ale globalne Ext^2(F,ω)=k z dwóch długich ciągów, niezależnie od ogólnej dualności. Nie utożsamiamy Ext ze snopem Hom.

## Dodatkowa kontrola obliczeniowa

Eliminacja Gaussa nad F_2, F_3, F_5, F_7 na jawnych macierzach skończonych ograniczeń kompleksu Laurenta, z pełnym zakresem wykładników obrazu:
- 102 specjalizacje rodziny macierzy przejścia (wszystkie s w każdym z czterech ciał, stopnie wielomianów 1–6). Wymiar jądra 1 dla s=0, 0 dla s≠0.
- 24 ograniczenia kompleksu O(-3) nad liczbami dualnymi, rozpisane w bazie 1,ε nad ciałem reszt (cztery ciała, stopnie 1–6). Pełny rząd kolumn i czterowymiarowe kojądro nad ciałem.
Wszystkie PASS. Są to skończone kontrole pomocnicze, nie zastępują dowodów.

## Niezmienność i wynik

Wszystkie osiem blobów zależności zgodne z pierwszą i drugą stabilizacją, 38 różnych zewnętrznych celów istnieje. Sześć dokumentów standardów niezmienionych. 69 unikalnych etykiet, 131 poprawnych odsyłaczy lokalnych. Brak nowych usterek wymagających zmian; bez zmian TeX i bez dodawania przykładów.

Stabilizacja zmienionego zakresu 2/2, sceptyczne potwierdzenie 1/1; procedura 2+1 zmienionego zakresu 3/3. Wcześniejszy audyt niezmienionego materiału pozostaje udokumentowany. Aktualny CI szkicu 47366476636 i globalna bramka standardów 47366476279: SUCCESS. Bez ponawiania identycznego CI. Odbiór wizualny aktualnego PDF (artefakt 15857346046), integracja do aktywnego tomu II, końcowa kompilacja tomu i rejestry otwarte. Nie przyznano formalnego DG-01 ani E3 przed spełnieniem tych warunków.

Następnie odbiór PDF szkicu, integracja ALG-14, sprawdzenie CI/PDF tomu II i rejestrów; po zamknięciu ALG-14 przejście do ALG-01–10 z łącznymi audytami DG-01 i E3.
