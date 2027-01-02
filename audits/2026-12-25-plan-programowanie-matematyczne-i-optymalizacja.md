# Programowanie matematyczne i optymalizacja (PRMO) — plan skryptu

Data: 2026-12-25. Projekt do rozpoczęcia **po pełnym odbiorze AWY-01–29**. GWY pozostaje osobnym skryptem geometrii wypukłej; AWY pozostaje właścicielem teoretycznej analizy wypukłej i dualności funkcjonalnej. PRMO obejmie modelowanie, teorię programowania skończenie wymiarowego, certyfikaty optymalności oraz konstrukcję, zbieżność i ocenę algorytmów. Nie zastępuje rachunku wariacyjnego, teorii sterowania ani optymalizacji kombinatorycznej w teorii grafów.

Plan zatwierdzony przez Dariusza 2026-12-25, identyfikator PRMO (wolny w obecnych rejestrach). Plan bazowy **44 rozdziały**, orientacyjnie 350–500 stron; liczba i objętość nie są twardym limitem. Trzon ma być podręcznikiem matematycznym, nie zbiorem instrukcji obsługi solverów.

## A. Zagadnienia optymalizacji i fundamenty obliczeniowe

1. **Modele programowania matematycznego.** Zmienne decyzyjne, funkcje celu, ograniczenia równościowe i nierównościowe, zbiory dopuszczalne, lokalne i globalne minima, klasy LP/QP/QCQP/SOCP/SDP/NLP/IP/MILP/MINLP. Epigraf, zmienne pomocnicze, postacie równoważne i relaksacje. Przykłady i kontrprzykłady z rozstrzygalnością, ograniczonością i osiąganiem.
2. **Warunki optymalności, dualność i certyfikaty.** Odsyłacze do pełnych twierdzeń AWY-10–20; zastosowanie do skończenie wymiarowych programów, prymalna i dualna dopuszczalność, komplementarność, luka dualna, certyfikaty niedopuszczalności i nieograniczoności. Warunki dostateczne a konieczne; globalność w przypadku wypukłym.
3. **Uwarunkowanie i dokładność algorytmów.** Normy i rozkłady z LA-15–18, skalowanie, residua, znormalizowane błędy, złożoność arytmetyczna i bitowa, kryteria przerwania, wpływ niedokładności i degeneracji. Rozróżnienie dowodu zbieżności od testu numerycznego.

## B. Programowanie liniowe

4. **Postacie standardowe i geometria programów liniowych.** Równoważne postacie, macierz ograniczeń, bazy i bazowe rozwiązania dopuszczalne, wierzchołki i promienie; użycie GWY-10–12 bez powtarzania twierdzeń o politopach. Przypadek bez wierzchołków i kierunki liniowości.
5. **Twierdzenia alternatywy i dualność liniowa.** Lemat Farkasa, alternatywy Gordanowskie, dualność słaba i silna LP, komplementarność, certyfikaty trzech stanów problemu, ograniczenia znaków i zmienne swobodne.
6. **Metoda simpleks.** Koszty zredukowane, wybór zmiennej wchodzącej i wychodzącej, test ilorazowy, aktualizacja bazy, dowód poprawności; obraz geometryczny i pełny przykład tabelaryczny.
7. **Simpleks w praktyce i przypadki zdegenerowane.** Faza I/II, dualna metoda simpleks, simpleks zrewidowany, reguła Blanda, przeciwdziałanie cyklom, nieograniczoność i niedopuszczalność. Różnice między najgorszym przypadkiem a praktyką.
8. **Wrażliwość i programowanie parametryczne liniowe.** Ceny dualne, stabilność bazy, zakres zmian kosztu i prawej strony, parametryczne funkcje wartości i przykłady wielu aktywnych baz.
9. **Metoda elipsoidalna i złożoność LP.** Separacja jako wyrocznia, geometria aktualizacji elipsoidy, oszacowanie zmniejszenia objętości i założenia bitowe/dotyczące promieni i dokładności; wielomianowość LP bez przypisywania simpleksowi fałszywej gwarancji.
10. **Metody punktu wewnętrznego dla LP.** Bariera logarytmiczna, ścieżka centralna, układ Newtona, prymalno-dualne residua, krok zachowujący dodatniość, algorytmy krótko- i długokrokowe, dowód podstawowej gwarancji zbieżności.

## C. Programowanie wypukłe i stożkowe

11. **Programowanie stożkowe.** Postać kanoniczna, stożki dualne, dopuszczalność, dualność i regularność Slatera, komplementarność stożkowa i zagadnienia certyfikacji. Fundamenty GWY-03/05 i AWY-17–18 wykorzystane jako wyniki, nie powtórzone.
12. **Programowanie kwadratowe (QP).** Wypukłe i niewypukłe formy kwadratowe, układy KKT, eliminacja ograniczeń liniowych, metody aktywnego zbioru; niejednoznaczność i osobne warunki globalnej optymalności.
13. **Programowanie kwadratowe z ograniczeniami kwadratowymi i SOCP.** Stożek drugiego rzędu i obrócony stożek, reprezentacje norm, zapasów i epigrafów kwadratowych, wypukłe QCQP oraz ograniczenia, których nie da się tak zredukować.
14. **Programowanie półokreślone (SDP).** Stożek macierzy dodatnio półokreślonych, LMI, dopełnienie Schura, dualność SDP, komplementarność macierzowa, przykłady relaksacji. LA-16/17 i TS-25 już zawierają teorię macierzową/LMI; tutaj postacie programów i algorytmiczne rozwiązanie.
15. **Metody punktu wewnętrznego dla programów stożkowych.** Funkcje barierowe, samouzgodnione bariery, ścieżki centralne dla stożków, podstawowe gwarancje złożoności; konkretne kroki dla LP/SOCP/SDP, z wyraźnym zakresem udowodnionych twierdzeń.
16. **Programowanie geometryczne i stożki wykładnicze.** Monomiany i posynomiany, transformacja logarytmiczna, log-sum-exp, poprawne warunki dodatniości, reprezentacje wykładnicze i entropijne; związek z AWY-07/11/29.

## D. Algorytmy ciągłe: gładkie, niegładkie i rozszczepienia

17. **Metody gradientowe.** Kierunek największego spadku przy danej normie, krok stały i dobór kroku (Armijo/Wolfe), zbieżność i tempo dla funkcji wypukłych i silnie wypukłych, kryteria stacjonarności dla niewypukłych.
18. **Przyspieszone metody gradientowe.** Przyspieszenie Nesterova, sekwencje oszacowań lub funkcja potencjału, dowody tempa O(1/k²) w odpowiednim modelu, przypadek silnie wypukły, moment a przyspieszenie, podstawowe ograniczenia dolne wyroczni pierwszego rzędu.
19. **Metody Newtona i regionu zaufania.** Model kwadratowy, modyfikowana i tłumiona metoda Newtona, warunki lokalnej zbieżności kwadratowej, globalizacja, problem podregionu zaufania, krok Cauchy'ego; rozróżnienie od metody rozwiązywania równań z innych skryptów.
20. **Metody quasi-Newtona i gradientów sprzężonych.** BFGS, L-BFGS, dodatnia określoność aktualizacji, warunki sieczne; gradienty sprzężone dla SPD i nieliniowe rozszerzenie z ograniczeniami gwarancji. Wykorzystanie LA.
21. **Najmniejsze kwadraty i problemy odwrotne.** Liniowe LS, QR/SVD i pseudoodwrotność (LA), nieliniowa metoda Gaussa–Newtona i Levenberga–Marquardta, regularyzacja Tikhonova, uwarunkowanie, przykłady z regresji bez powtarzania teorii statystycznej RP4.
22. **Metody z ograniczeniami wypukłymi.** Gradient rzutowany, warunkowy gradient Franka–Wolfe'a, luka Franka–Wolfe'a, kroki i oszacowania zbieżności; przykłady simplex/zbiór budżetowy, rzadkie rozwiązania.
23. **Metody współrzędnych i blokowe.** Dokładna i niedokładna minimalizacja współrzędnych, bloki, wybór cykliczny/losowy, oszacowania zbieżności przy odpowiednich założeniach, związek z separowalnością.
24. **Metody subgradientowe, płaszczyzn odcinających i wiązkowe.** Wybór długości kroku, najlepsza wartość funkcji, warunki zbieżności, modele dolne, stabilizacja modeli, różnice w stosunku do metod gładkich.
25. **Metody proksymalne i proksymalno-gradientowe.** Algorytm punktu proksymalnego, forward-backward/ISTA, przyspieszenie FISTA i tempo dla funkcji złożonych, przykłady LASSO i regularizacji niegładkiej; definicje i własności proksymalne tylko przez AWY-23/24.
26. **Rozszczepienia operatorów i ADMM.** Douglas–Rachford, Peaceman–Rachford z ograniczeniami, naprzemienna metoda mnożników, prymalno-dualne residua, dowód zbieżności w podstawowym dwublokowym modelu, nieuprawnione rozszerzenia wieloblokowe.
27. **Algorytmy prymalno-dualne i siodłowe.** Primal-dual hybrid gradient, warunki kroku, ergodyczne luki, ekstragradient i Mirror-Prox jako algorytmy nierówności wariacyjnych; AWY-19/21/22/25/28 dostarczają teorii operatorów, minimaksu i Bregmana.

## E. Programowanie nieliniowe i optymalizacja niewypukła

28. **Nieliniowe programowanie z ograniczeniami: teoria lokalna.** Warunki Fritza Johna i KKT, LICQ/MFCQ, stożki krytyczne, drugiego rzędu warunki konieczne i dostateczne, przypadki degeneracji. AWY-18 pozostaje właścicielem dualności i kwalifikacji wypukłej.
29. **Metody kar i rozszerzonego lagranżjanu.** Kary kwadratowe, dokładne kary niegładkie, dobór parametrów, metoda mnożników, zbieżność przy jawnych hipotezach; odróżnienie kar od barier.
30. **Sekwencyjne programowanie kwadratowe (SQP).** Linearyzacja ograniczeń i model hesjanu lagranżjanu, układ KKT, akceptacja kroku, metody filtrów i funkcji zasługi, lokalne tempo zbieżności.
31. **Nieliniowe metody punktu wewnętrznego.** Bariera z ograniczeniami, prymalno-dualne układy Newtona, globalizacja, niewypukłość macierzy KKT, warunki konwergencji; różnica względem wypukłych stożków.
32. **Optymalizacja niewypukła bez ograniczeń i ze szczególną strukturą.** Punkty stacjonarne, ścisłe siodła, metoda gradientowa i regularizacja kubiczna, różnica funkcji wypukłych (DC), sekwencyjne przybliżenia wypukłe; ograniczenia gwarancji globalnych.
33. **Globalna optymalizacja ciągła.** Relaksacje McCormicka, ograniczenia dolne i górne, rozgałęzianie przestrzenne, funkcje Lipschitzowskie i przedziałowe certyfikaty; wprowadzenie do relaksacji wielomianowych SOS/momentów z odsyłaczem do AP/AG.
34. **Optymalizacja bez pochodnych.** Przeszukiwanie bezpośrednie, metody wzorców i siatki, podstawowe metody modelowe, ograniczenia Neldera–Meada, odróżnienie heurystyk od gwarantowanych certyfikatów.

## F. Programowanie całkowitoliczbowe, dekompozycja i problemy dyskretne

35. **Programowanie całkowitoliczbowe i mieszane (IP/MILP).** Formulacje binarne, implikacje i big-M, alternatywy dla słabych wartości M, relaksacje LP, otoczka rozwiązań całkowitych, luka całkowitoliczbowa.
36. **Metoda podziału i ograniczeń (branch-and-bound).** Wybór węzłów i zmiennych, ograniczenia górne/dolne, propagacja dopuszczalności, poprawność i skończoność pod jawnymi założeniami, rozwiązany przykład plecakowy.
37. **Płaszczyzny odcinające i branch-and-cut.** Nierówności poprawne, cięcia Gomory'ego, zaokrąglenia Chvátala–Gomory'ego, przykłady formulacji idealnych i słabych, kombinacja z podziałem i ograniczeniami.
38. **Programowanie mieszane kwadratowe i nieliniowe (MIQP/MINLP).** Wypukłe podproblemy, zewnętrzna aproksymacja, rozdzielenie modeli wypukłych i niewypukłych, certyfikaty globalne i lokalne, stabilność formulacji.
39. **Dekompozycja i generowanie kolumn.** Dantzig–Wolfe, dual cenowy, generowanie kolumn, dekompozycja Bendersa, cięcia dopuszczalności i optymalności, związek z dualnością LP.
40. **Programowanie sieciowe i kombinatoryczne.** Całkowita unimodularność, poliedry przepływów i przydziałów, relaksacje całkowite, relacja LP do GW-05, GW-38–40 i GW-46–49. Algorytmy grafowe odsyłamy do GW; nowe są formulacje i certyfikaty. Programowanie dynamiczne w zadaniach statycznych jako przykład rozkładu stanowego (TS-19 pozostaje właścicielem dynamicznego sterowania).

## G. Niepewność, wielokryterialność i zastosowania

41. **Programowanie stochastyczne.** Modele jedno- i dwuetapowe, scenariusze, decyzje adaptacyjne, oczekiwana wartość i koszt ryzyka, CVaR, przybliżenie średnią z prób, dekompozycja L-shaped i podstawowe warunki zbieżności; teoria prawdopodobieństwa z RP.
42. **Optymalizacja odporna i z ograniczeniami probabilistycznymi.** Zbiory niepewności, odpowiedniki odporne LP/SOCP, problem min-max, warunki równoważności, ograniczenia szans i ostrożnie wydzielona optymalizacja dystrybucyjnie odporna. Związek TS-24/25 bez powielania sterowania odpornego.
43. **Złożona optymalizacja stochastyczna i wielkoskalowa.** SGD, wariancja gradientu, harmonogramy kroków, mini-batch, redukcja wariancji, losowe współrzędne, oszacowania w wartości oczekiwanej i warunki zbieżności; krótkie porównanie metod adaptacyjnych bez fałszywych gwarancji.
44. **Optymalizacja wielokryterialna i laboratorium modeli.** Dominacja Pareta, skalaryzacja ważona i ε-ograniczenia, ograniczenia skalaryzacji w przypadku niewypukłym. Porównanie klas programów, skalowania i rozwiązań na spójnych przykładach: alokacja zasobów, regresja z regularyzacją, planowanie produkcji i portfel jako model matematyczny bez porad inwestycyjnych. Reprodukowalne eksperymenty, residua, certyfikaty i wykresy zbieżności.

## Granice własności i odsyłacze

- GWY-03–06, 10–13 i 24: stożki, dualność, geometria politopów, elipsoidy. PRMO: geometria jako narzędzie dowodów algorytmicznych.
- AWY-03–14, 15–20, 21–29: funkcje wypukłe, podróżniczki, sprzężenia, warunki kwalifikacji, minimalizatory, dualność, minimaks, operatory i proksymalność. PRMO: skończenie wymiarowe formulacje, algorytmy i tempo zbieżności; nie kopiować dowodów teoretycznych.
- LA-09, 13–18: formy kwadratowe, rzuty, rozkłady, dodatnia określoność, uwarunkowanie. PRMO: wykorzystanie przy rozwiązywaniu układów i problemów optymalizacyjnych.
- GW-05, 37–40, 46–49: skojarzenia, ścieżki, przepływy, matroidy, złożoność i aproksymacja. PRMO: modele LP/MILP, unimodularność, dekompozycja; nie kopiować Dijkstry, A*, Kruskala, przepływów.
- TS-06/07, 15, 19/20, 24/25, 27: LQ i Riccati, programowanie dynamiczne sterowania, MPC, odporność i LMI. PRMO: ogólne algorytmy QP/SDP i modele; TS pozostaje właścicielem dynamiki, regulatorów, HJB i sterowania optymalnego.
- FA (analiza funkcjonalna, wyświetlane przez użytkownika AF), w szczególności FA-13 i FA-26: przestrzenie Hilberta, rzuty oraz zwartość słaba. Korzystać bez powielania teorii. ALG i AP: podstawy algebraiczne dla relaksacji wielomianowych i momentowych.
- FSG-04: funkcjonały wypukłe i rachunek wariacyjny. PRMO nie rozbudowuje odrębnych teorii optymalnego sterowania, rachunku wariacyjnego i optymalizacji na rozmaitościach (ta ostatnia może być późniejszym osobnym rozszerzeniem geometrii różniczkowej).
- RP4-13/14: regresja i modele liniowe/uogólnione. PRMO: numeryczne rozwiązanie zadań, bez przepisywania teorii estymacji.

## Realizacja i standardy audytów

Najpierw zakończyć **AWY-01–29 i jego globalne audyty, rejestry, PDF**. Dopiero potem rozpocząć PRMO-01, bez tworzenia pustych produkcyjnych rozdziałów wcześniej. Dla każdego PRMO: dwa odczyty matematyczne, dwa DG-01, E3/R3/S3, spójność z rzeczywistymi etykietami innych działów, niezależne testy deterministyczne oraz przykłady rozliczające dopuszczalność, residua, lukę dualną, certyfikaty i ograniczenia zbieżności. Nie udawać dowodu głębokiego twierdzenia złożoności, jeśli podawany jest tylko rezultat zewnętrzny. Każde całkowanie z dziedziną, zmienną i miarą; nazwy matematyczne zgodne z polskim standardem Atlasu. Ilustracje statyczne i dynamiczne tylko gdy wyjaśniają mechanizm: simpleks na politopie, ścieżka centralna, gradient/Newton, proksymalny próg, ADMM, branch-and-bound, cięcia, front Pareta. Kumulatywny PDF kontrolny mniej więcej co 5 rozdziałów, ostateczny po pełnym odbiorze. Meldunek zakończenia i rozpoczęcia kolejnego rozdziału, bez oczekiwania na zgodę.
