# ANI3 — Niearchimedesowska analiza funkcjonalna i teoria operatorów

**Plan zatwierdzony 31 XII 2026, 21:00:45 CET, 48 rozdziałów.** Realizacja bezpośrednio po pełnym odbiorze i dostarczeniu ANI2, rozdział za rozdziałem, bez oczekiwania na zgodę między rozdziałami. Bez ćwiczeń; pełne dowody, ze wskazaniem dokładnych hipotez oraz zewnętrznych głębokich wyników, jeśli dowód wykracza poza zakres.

## Granice tomu

- TCN-01–35 pozostaje właścicielem teorii ciał i wartościowań, rozszerzeń, zupełności sferycznej pól, ciał Hahna, Puiseux i Levi-Civity. ANI1-01–06 pozostaje właścicielem podstaw norm ultrametrycznych, sumowalności rodzin i aproksymacji funkcji ciągłych. ANI1-07–32 to skalarny rachunek różniczkowy, szeregi i konkretne bazy interpolacyjne; ANI1-33–38 to topologia, sumowalność i analiza w ciałach dowolnej rangi. Nie powtarzać tych dowodów.
- ANI2-08–19 posiada teorię harmoniczną z zespolonymi wartościami; ANI2-20–29 posiada miary wartościowane, ich szczególne przestrzenie sprzężone, splot, transformatę Amice'a i dystrybucje skończonego rzędu. ANI2-30–42 posiada teorie miary i całkowania nad ciałami Levi-Civity, Hahna i wyższymi ciałami lokalnymi. ANI3 rozwija *ogólne* twierdzenia funkcyjno-operatorowe i ich zastosowania do tych modeli.
- AF-01–22 oraz OP-01–28 to kanoniczna teoria archimedesowska, wykorzystywana do porównań, nie do bezwarunkowego przenoszenia twierdzeń. AWY (analiza wypukła), ALG, AL, AP, KAT i RRC zachowują własne zagadnienia.
- ANI4 otrzyma geometrię afinoidalną, przestrzenie sztywne, przestrzenie Berkovicha i przestrzenie adyczne wraz z teorią snopów. ANI3 obejmuje jedynie funkcjonalne i spektralne podstawy algebr Banacha, nie geometrię. Pełna teoria reprezentacji lokalnie analitycznych i zastosowania arytmetyczne są osobnymi planami.
- Rozdziały 01–40 dotyczą przede wszystkim nietrywialnych rzeczywistych wartości bezwzględnych ultrametrycznych; przypadki wartościowania trywialnego i ciał niezupełnych jawnie wydzielać. Części VI i VII obejmują wartościowania Krulla dowolnej rangi i normy o wartościach w uporządkowanych ciałach. Nie utożsamiać normy porządkowej z ultrametryczną. Wyższa ranga nie pozwala na rzeczywistą skalę zachowującą całą grupę wartości; metryzowalność jednostajności zależy od przeliczalnej współkońcowości grupy wartości (ANI3-45, ANI3-48).

## I. Fundamenty przestrzeni Banacha (01–08)

1. Przestrzenie liniowo-topologiczne nad ciałem wartościowanym: moduły otwarte, ciągłość działań, topologie, przykłady.
2. Przestrzenie lokalnie wypukłe i półnormy ultrametryczne: kraty, funkcjonały Minkowskiego, rodziny półnorm, ograniczoność.
3. Podprzestrzenie, produkty, sumy proste, ilorazy i zupełnienia: seminorma ilorazowa, iloraz przez domkniętą podprzestrzeń, ścisłość odwzorowań.
4. Przestrzenie Banacha, normy ważone oraz c0(I), l∞(I), przestrzenie funkcji ciągłych; związki z ANI1 bez duplikacji twierdzeń.
5. Operatory liniowe ograniczone, normy operatorowe i algebry endomorfizmów: dokładne oszacowania, szereg Neumanna, kontrakcje i perturbacje.
6. Zasada jednostajnej ograniczoności Banacha–Steinhausa: twierdzenie Baire'a, rodziny operatorów i warunki zupełności.
7. Twierdzenia o odwzorowaniu otwartym, odwzorowaniu odwrotnym i domkniętym wykresie: dowody ultrametryczne, warunki Banacha i Frécheta, kontrprzykłady.
8. Zupełność sferyczna przestrzeni i najlepsza aproksymacja: kule zagnieżdżone, podprzestrzenie proksyminalne, nieosiągnięte odległości, konstrukcje nad Cp.

## II. Dualność, geometria norm i bazy (09–16)

9. Twierdzenie Hahna–Banacha w wersji niearchimedesowskiej: dowód jednowymiarowego rozszerzenia przez przecięcia kul i lemat Zorna, zachowanie normy.
10. Ograniczenia twierdzenia Hahna–Banacha: rola zupełności sferycznej, rozszerzenia z kontrolowanym błędem w typie przeliczalnym, banalna przestrzeń sprzężona (dokładne założenia i źródło).
11. Przestrzeń sprzężona i podwójnie sprzężona, anihilatory, norma dualna, odwzorowanie kanoniczne i dualność ilorazów.
12. Oddzielanie za pomocą funkcjonałów, polary, twierdzenie bipolarne w jego właściwej wersji; zamiast kopiowania analizy wypukłej stosować podmoduły pierścienia wartościowania.
13. Topologie słabe i słabe*; twierdzenie Banacha–Alaoglu przy lokalnej zwartości oraz jego ograniczenia, zwartość sferyczna a topologiczna.
14. Układy ortogonalne i t-ortogonalne; procedura ortogonalizacji, bazy w skończonym wymiarze, przestrzenie typu przeliczalnego.
15. Bazy ortogonalne i ortonormalizowalne przestrzenie Banacha, c0(I) z wagami, warunki istnienia, modele nad dyskretnym i gęstym wartościowaniem.
16. Podprzestrzenie dopełnialne, rzuty o kontrolowanej normie, dopełnienia ortogonalne, izometrie i kontrprzykłady do klasycznych twierdzeń geometrycznych.

## III. Przestrzenie sprzężone i topologiczna analiza funkcjonalna (17–24)

17. Dokładna struktura duali c0, l∞ i sum ważonych; parowania szeregowe, nieprzeliczalne zbiory indeksów, refleksywność i nierefleksywność.
18. Przestrzenie C(X,K), twierdzenia reprezentacyjne dla funkcjonałów w zerowymiarowych modelach, operatory rozszerzenia i najlepsza aproksymacja; odsyłacze do ANI1/2.
19. Przestrzenie Frécheta, przedstawienia projektowe przez przestrzenie Banacha, domknięte podprzestrzenie i ilorazy.
20. Granice proste i przestrzenie typu LF/LB, ścisłe i zwarte układy przejściowe, ograniczoność, regularność i zupełność pod właściwymi hipotezami.
21. Przestrzenie beczkowe, bornologiczne i ich własności; twierdzenia o ciągłości i równomiernej ciągłości rodzin.
22. Silna i słaba przestrzeń sprzężona, topologie równomiernej zbieżności, pary dualne, kryteria refleksywności i półrefleksywności.
23. Zbiory zwarte, c-zwarte, typu compactoid i całkowicie ograniczone: precyzyjne definicje i relacje, przykłady nad Qp i Cp.
24. Ciągłe operatory skończonego rzędu i własność aproksymacji przestrzeni, aproksymacja w topologii normy versus na zbiorach compactoid; granice AF-19.

## IV. Operatory, tensory i teoria Fredholma (25–32)

25. Iloczyny tensorowe z normą projektywną i injektywną, iloczyny uzupełnione, własność uniwersalna; jawne hipotezy dotyczące dualności.
26. Operatory compactoid, całkowicie ciągłe i zwarte: rozróżnienia, ideały operatorowe, współrzędne macierzowe przestrzeni c0.
27. Odwzorowania i przestrzenie nuklearne: faktoryzacja, przestrzenie Frécheta, przestrzenie typu zwartego i ich silne przestrzenie sprzężone.
28. Ślad operatora, operatory skończonego rzędu, ciągłość przybliżeń i niezależność bazy w odpowiedniej klasie; tensorowe zestawienie z teorią archimedesowską.
29. Wyznacznik Fredholma dla operatora całkowicie ciągłego: zbieżność wyznaczników skończonych, współczynniki, funkcja całkowita.
30. Alternatywa Fredholma i teoria Riesza–Schaudera: skończone wymiary jądra, domknięcie obrazu, odpowiadające składowe spektralne.
31. Operatory Fredholma i indeks: stabilność, składanie, perturbacje operatorami całkowicie ciągłymi, różnice względem klasycznej teorii.
32. Rozkład na uogólnione przestrzenie własne dla niezerowych wartości własnych; krotność zera wyznacznika Fredholma, wielokąty Newtona i rozkład wg nachyleń w ustalonych warunkach.

## V. Algebry Banacha, widmo i rachunek operatorowy (33–40)

33. Niearchimedesowskie algebry Banacha, jednostka, grupa odwracalnych, radykał, moduły Banacha, algebry ilorazowe.
34. Widmo skalarne, rezolwenta i promień spektralny, wzór spektralny, przykłady pustego widma, rozróżnienie ciała bazowego i jego rozszerzeń.
35. Widmo po rozszerzeniu skalarów i widmo Berkovicha algebry Banacha; niepustość/zwartość i półnormy multiplikatywne. Bez teorii przestrzeni analitycznych (ANI4).
36. Analityczna rezolwenta i rachunek funkcyjny: szeregi operatorowe, homomorfizmy z algebr Gaussa, izolowane części widma pod właściwymi hipotezami.
37. Operatory nieograniczone, domknięcie, rdzenie, sprzężenie na przestrzeniach sprzężonych, szerokie ograniczenia analogii z OP-07–08.
38. Formy biliniowe i hermitowskie nad ciałami ultrametrycznymi, przestrzenie typu Hilberta, anizotropia, sprzężenie i rzuty; brak automatycznej dodatniości oraz twierdzenia spektralnego.
39. Półgrupy operatorów i równania ewolucyjne z parametrem p-adycznym lub w charakterystyce dodatniej: wykładnicza operatorowa, promień zbieżności, przykłady generatorów, przeszkody dla klasycznych półgrup.
40. Funkcjonalne podstawy przestrzeni funkcji lokalnie analitycznych i algebr dystrybucji: granice Banacha, dualność, tensor i splot, restrykcje i zastosowania; ANI2 już posiada teorię momentów.

## VI. Levi-Civita i uporządkowana analiza funkcjonalna (41–44)

41. Normy o wartościach w uporządkowanym ciele rzeczywistym domkniętym; różnica względem norm ultrametrycznych, topologie mocne i słabe, przestrzenie ważone, zupełnienia.
42. Przestrzenie sekwencyjne i funkcyjne nad ciałem Levi-Civity; mocna i słaba sumowalność, dualność i normy operatorów w dokładnych klasach, nieosiąganie odległości.
43. Przestrzenie funkcji całkowalnych L^p nad ciałem Levi-Civity, nierówności Höldera i Minkowskiego, brak zupełności, konstrukcja uzupełnienia w teorii konkretnej miary z ANI2.
44. Iloczyn skalarny i Hilbertowskie uzupełnienie L^2 w teorii Levi-Civity, ortogonalizacja i rzuty tam, gdzie istnieją, słaba reprezentacja klasycznych funkcji; różnice z twierdzeniem Riesza i klasycznym L^2.

## VII. Ciała Hahna, Puiseux i wyższa ranga (45–48)

45. Przestrzenie z wartościowaniem wektorowym o wartościach w uporządkowanych grupach lub odpowiednich zbiorach wartości; normy Krulla, ciągłość, sieci, ilorazy i zupełność bez metryzowalności.
46. Przestrzenie ciągów i rodziny sumowalne w sensie Hahna wektorów, bazy i rzuty, zupełność sferyczna, rozszerzenia funkcjonałów przez kule; oddzielnie założenia o grupie wartości i polu.
47. Operatory oraz algebry z wartościowaniem wyższej rangi, zbieżność sieci operatorów i odwracalność; przykłady ciał Hahna i niezupełnych ciał Puiseux; przeszkody dla rzeczywistego promienia spektralnego oraz Fredholma.
48. Porównanie teorii: Qp, skończone rozszerzenia, Cp, Fq((t)), Puiseux, Levi-Civita, ciała Hahna i wyższe ciała lokalne. Mapa twierdzeń z dokładnymi warunkami, dowodami lub kontrprzykładami: Hahn–Banach, otwarte odwzorowanie, bazy, zwartość, dualność, Fredholm, rachunek spektralny oraz zupełność.

## Źródła wstępnie zweryfikowane

- P. Schneider, *Nonarchimedean Functional Analysis*, Springer 2002, https://www.uni-muenster.de/FB10/u/pschnei/publ/lectnotes/nfa.pdf — normy, dualność, struktura przestrzeni Banacha, odwzorowania nuklearne i przestrzenie lokalnie wypukłe.
- J.-P. Serre, *Endomorphismes complètement continus des espaces de Banach p-adiques*, Publ. Math. IHÉS 12 (1962), 69–85, https://numdam.org/item/PMIHES_1962__12__69_0/ — teoria Fredholma dla przestrzeni typu c(I), właściwe warunki dyskretności w poszczególnych twierdzeniach.
- P. Schneider, J. Teitelbaum, *Locally analytic distributions and p-adic representation theory, with applications to GL_2*, https://arxiv.org/abs/math/9912073 — dualność przestrzeni typu zwartego i dystrybucje lokalnie analityczne; zakres sferycznej zupełności.
- E. Bottazzi, *Spaces of measurable functions on the Levi-Civita field*, https://arxiv.org/abs/1909.10069 — przestrzenie funkcji mierzalnych, porządkowe L^p, niezupełność i uzupełnienia, iloczyn skalarny.
- Zasady widma Banacha w analizie niearchimedesowskiej: B. Conrad, *Several approaches to non-archimedean geometry*, https://math.stanford.edu/~conrad/papers/aws.pdf, §4 — granica ANI3/4, konieczna odrębna weryfikacja pierwotnych twierdzeń spektralnych Berkovicha.
- Uzupełnić źródła dla wyższej rangi i konkretnych twierdzeń w momencie pisania; nie przenosić automatycznie hipotez rangi 1. Każdy cytowany wynik zewnętrzny oznaczyć z dokładnym numerem, wersją, stroną/sekcją i hipotezami.

## Odbiory

Po jednym rozdziale, pełne dowody, DG-01/E3/S3/R3, kontrola terminologii, regresje adekwatne do twierdzeń, bieżące bloby zależności, kontrola PDF. Raport jednocześnie o zakończeniu bieżącego i rozpoczęciu następnego. Po ostatnim rozdziale pełna aktywacja, globalny audyt, produkcyjne CI, Reader, rejestry i PDF.

Stan: ANI2 odebrany produkcyjnie i dostarczony; ANI3-01–48 odebrane lokalnie (48/48). ANI3 odebrany produkcyjnie: 48 rozdziałów i wprowadzenie, 342 strony, 561 dowodów, 118 przykładów, 1448/1448 odsyłaczy i 8/8 CI. Następny ANI4-01.
