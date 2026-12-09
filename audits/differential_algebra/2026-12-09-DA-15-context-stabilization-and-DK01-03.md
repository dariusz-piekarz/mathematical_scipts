# DA-15 — druga stabilizacja kontekstów, sceptyczny odbiór odpowiedniości i uzgodnienie DK-01

2026-12-09. Właściciel DA. Migawka wejściowa 3615e79916fc5abf110f34956e31654c426e3b06. Szkic drafts/pl/differential_algebra/15-moduly-rozniczkowe-i-kategorie-tannakowskie.tex, blob e23f444d28c6ed9d90f05a902e1a615f4c69bfd8, bez zmian źródłowych w tej rundzie. Zgodne bloby 6/6 zależności DA-01/05 i KAT-19–22; AGENTS, standardy, globalny plan, inwentaryzacja i oba rejestry zgodne z poprzednim odczytem. Przydział DA-owner zachowany.

## Druga czysta stabilizacja zmienionych kontekstów i pokrycie DK-01

Łączymy odrębny odczyt aktualnych zmienionych sformułowań i ich zastosowań z wcześniejszym udokumentowanym pokryciem dowodów. Nie powtarzamy odebranych rachunków ani niezmienionych dowodów. Zakres wierszy dotyczy powyższego blobu. PASS R3/S3 oznacza wynik kontroli merytorycznej, nie formalny awans rejestru.

| Jednostka (wiersze) | R3 | S3 | Kontrola |
|---|---|---|---|
| da:def:differential-module (17–38) | PASS | PASS | M,N skończenie wymiarowe nad K, addytywny operator z Leibnizem, morfizm K-liniowy, ograniczenie do stabilnej W, rząd i trywialność także n=0. |
| da:st:differential-module-matrix (39–73) | PASS | PASS | A dla ustalonej bazy M, B dla nowych współrzędnych, A_N dla N; H ma rozmiar m×n. Równość operatorów dotyczy x∈K^n, a nie współrzędnych po zmianie bazy; macierze puste zgodne. Drugi odczyt po naprawie notacji. |
| da:st:differential-modules-abelian (85–115) | PASS | PASS | C=ker D, stabilność jąder i obrazów, iloraz M/W z indukowanym operatorem, kojądro jako N/im H (nie M/im H); pełna zgodność typów z kryterium abelowości. |
| da:st:differential-modules-tensor (117–212) | PASS | PASS | Kwantyfikatory M,N,m,n,ℓ i jednoznaczność; dokładność i C-liniowość w obu zmiennych, kanoniczne End(1). Dowód 2+1 zachowany, obecnie odczytano sformułowanie i jego zastosowanie w odpowiedniości. |
| da:lem:horizontal-independence (227–246) | PASS | PASS | V nad E, dowolna rodzina pozioma nad C_E; skończona zależność nad E; wniosek dotyczy dowolnego M nad K dzięki wymiarowi E⊗_K M. |
| da:lem:trivial-subquotients (248–272) | PASS | PASS | W⊂E^n, D współrzędnych, d=0,n, projekcja W→E^d; baza pozioma i iloraz. Zachowano wcześniejszy dowód; sprawdzono kontekst użycia w T_E. |
| da:thm:solution-functor (274–364) | PASS | PASS | E/K różniczkowe z C_E=C, obiekty T_E i działanie na H, pozioma baza nad E, przestrzeń rozwiązań nad C. Dokładność dotyczy ciągów w T_E; ranga nad C i E zgodna, tensorowy izomorfizm nad C. |
| da:thm:pv-solution-equivariance (418–488) | PASS | PASS | N w generowanej podkategorii, a∈E, v∈N, σ automorfizm E/K; półliniowość na N_E odróżniona od C-liniowości na ω_E(N). Morfizmy reprezentacji C-liniowe i ekwiwariantne; argument zejścia z E używa E^G=K. Drugi odczyt doprecyzowanego sformułowania. |
| da:def:neutral-tannakian (491–508) | PASS | PASS | Dowolne C w lokalnym zakresie, istotna małość, C-liniowość i abelowość, sztywna symetryczna struktura, kanoniczna identyfikacja algebry endomorfizmów jednostki, wierny dokładny silny funktor monoidalny. |
| da:thm:tannakian-reconstruction (541–560) | PASS | PASS | T nad dowolnym C z wybranym ω; reprezentowalność na przemiennych C-algebrach z jedynką, reprezentacje na skończenie wymiarowych V; wynik zewnętrzny jawnie oznaczony. |
| da:thm:pv-tannakian-equivalence (562–658) | PASS | PASS | Hipotezy K,D,C,M,E ponownie jawne; odróżnienie G(C) i funktora G; pełny sceptyczny odbiór poniżej. |
| da:ex:rank-one-tensor (661–681) | PASS | PASS | Zachowany odbiór 1+1 z raportu 02, typy a,b,h i baza; brak nowych zmian. |
| da:ex:nonsplit-differential-extension (683–708) | PASS | PASS | Zachowany odbiór 1+1, K=C(x), dokładność i brak różniczkowej sekcji nad K. |
| da:ex:determinant-tensor (710–748) | PASS | PASS | Zachowany odbiór 1+1, n≥1, tr A=0, dodatkowe warunki PV, wniosek G⊂SL_n(C), nie równość. |

### Tekst ciągły i konstrukcje poza środowiskami

| Wiersze | R3 | S3 | Zakres |
|---|---|---|---|
| 1–16 | PASS | PASS | Motywacja, jedna derywacja, globalny K,D,C i jawny zakres dodatkowych hipotez. |
| 75–84 | PASS | PASS | D_K i wcześniejsze definicje KAT. |
| 214–226 | PASS | PASS | Ustalone E/K, dowolny M, E⊗_K M i operator na a⊗m, C_E i ω_E; zgodność z relacją równoważącą. |
| 366–387 | PASS | PASS | C algebraicznie domknięte lokalnie, M dodatniego rzędu i baza, E PV, najmniejsza podkategoria z jednostką i zerem, G i jego osadzenie w GL_n(C). |
| 388–416 | PASS | PASS | Macierz zmiennych X, algebra współrzędnych B i iniektywne ewaluacje B oraz B⊗B; morfizmy mnożenia, odwrotności, jednostki i funktor punktów na C-algebrach z jedynką. Rozróżnienie grupy punktów i schematu. |
| 510–539 | PASS | PASS | Lokalny zakres ogólnego C, T, ω i dowolnego S; ω_S na obiektach i morfizmach; afiniczny schemat grupowy, GL(V), automorfizmy tensorowe i naturalność przy zmianie S. |
| 750–757 | PASS | PASS | Granice zakresu, jawne odesłanie parametrycznej PV do DA-16; brak nowych tez. |

Pokrycie DK-01: 14/14 jednostek, 7/7 sekcji wraz z tekstem ciągłym, wszystkie 8 bloków dowodowych przez połączenie raportów na zgodnych źródłach i odczyt zmienionych fragmentów; brak nierozliczonego zakresu R3/S3 w aktualnym odczycie. Druga stabilizacja kontekstów czysta. Pozostaje odrębny sceptyczny odczyt zmienionych sformułowań teorii poza już odebranymi dowodami i przykładami; nie nadajemy jeszcze formalnych statusów.

## Sceptyczny odbiór końcowej odpowiedniości (2+1)

PASS na niezmienionym blobie. Próby podważenia:
- Czy pełna podkategoria zawiera jądra i kojądra własnych morfizmów? Tak, bo są podmodułami obiektu źródłowego i ilorazami docelowego, a domknięcie na izomorfizmy zapewnia ich reprezentantów. Biprodukt i zero wynikają ze skończonych sum; jednostka jest generatorem.
- Czy sztywność i End(1)=C przenoszą się na podkategorię? Tak: pełność zapewnia te same morfizmy, w tym ewaluację i koewaluację; obiekty dualne, tensory i jednostka pozostają w podkategorii. Nie wymaga się, by K=C.
- Czy pełna wierność wystarcza do równoważności? Nie. Tekst nie stosuje takiej implikacji: istotna surjektywność jest jawnie cytowanym wynikiem zewnętrznym dla klasycznej PV i właściwego funktora rozwiązań. Zachowano wcześniej sprawdzone cytowania, bez ponawiania ich kontroli.
- Czy przeniesienie automorfizmu wymaga płaskości S, algebraicznej domkniętości S lub odwracalności q? Nie. Izomorfizmy i,j zachowują odwrotności po rozszerzeniu skalarów; pełna wierność podnosi j^{-1}qi jako morfizm, niekoniecznie izomorfizm. Dla i,i' podniesienie jest izomorfizmem. Sprzężenie przez 1⊗i jest S-liniowe i niezależne od wyboru.
- Czy tensorowa zgodność wynika tylko z naturalności? Nie: tekst używa także izomorfizmu monoidalnego F oraz warunku tensorowego η, wraz z jednostką. Dwa kierunki transportu są odwrotne przez naturalność, zachowują składanie przez sprzężenie i są naturalne względem S→S'.
- Czy wniosek dotyczy jedynie C-punktów? Nie. Identyfikacja działa na wszystkich przemiennych C-algebrach z jedynką, a stwierdzenie Deligne'a–Milne'a 2.8 identyfikuje funktor automorfizmów tensorowych funktora zapominającego z G. Nie zakłada się, że dowolny schemat tannakowski jest zredukowany; zredukowany model G w tej części pochodzi z klasycznej PV.

Odpowiedniość końcowa 2+1 zakończona merytorycznie. Dowód tensorowy 2+1 oraz przykłady 1+1 pozostają zaliczone bez powtórzeń.

## Dalszy zakres

TeX niezmieniony. Brak lokalnego checkoutu, wykonawczego P2/P3, kompilacji, CI, PDF i aktualizacji formalnych rejestrów aktywnego DA. Następnie odrębny sceptyczny odbiór pozostałych zmienionych kontekstów, preflight integracji DA-15, następnie odbiór techniczny i formalne statusy na zgodnych wejściach. Nie otwierać DA-01–14.
