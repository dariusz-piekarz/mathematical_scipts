# LIE-10 — pierwszy odczyt stabilizacyjny i DK-01 (08.12.2026)

Odczyt df64c6b4022a82971dc6fa53aa1906d2cc2d487e, źródło chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex, wejściowy blob aafbe842a171b5055729b59ea2aa8245bd8cc24c. Odczytano aktualny AGENTS.md i nowy obowiązkowy standard DK-01. Aktywny przydział LIE-owner potwierdzony. Nie ponawiano historycznych regresji.

## Odczyt zmienionych dowodów

1. aa:tw:lie-weight-decomposition: poprawny przypadek V=0 i U=0, trójki sl2 z LIE-04 i pełna redukowalność sl2 z LIE-05 przy spełnionych hipotezach; wielomiany minimalne ograniczeń dzielą wyjściowe, więc wspólna diagonalizacja jest legalna. Baza h_i wyznacza funkcjonał; przesunięcie wagi wynika z tożsamości reprezentacji. DK-01 ujawnił niejawne kwantyfikatory lambda, alpha i współczynników c_i. Doprecyzowano; odczyt nie jest czysty.
2. aa:tw:lie-weight-reflection: suma Kh_i i ker(alpha_i) jest prosta dzięki alpha_i(h_i)=2; niezmienniczość W_eta pod działaniem trójki, przypadek zerowy i równość wymiarów przeciwnych przestrzeni własnych poprawne. Doprecyzowano dziedzinę i przeciwdziedzinę s_i, dowolne a z K (również niewystępujące wartości) i identyfikację grupy odbić z rzeczywistą grupą Weyla. Oba działania są wierne na korzeniach, a generatory dają odpowiadające sobie permutacje na podstawie LIE-05; bez utożsamiania K z podciałem R. Korekta; stabilizacja od nowa.
3. aa:lem:lie-highest-cyclic: słowo jest jednorodne wagowo lub zerowe, stabilność S względem e_i z indukcji i relacji [e_i,f_j], względem f_i przez dołączenie litery; stabilizator S jest podalgebrą zawierającą generatory. Każdy podmoduł zawierający v zawiera wszystkie słowa. Niepuste słowo nie wraca do wagi lambda, gdyż współczynniki w bazie korzeni prostych są nieujemne i nie wszystkie zerowe w charakterystyce zero. Z rozkładu na przestrzenie wagowe wynika W_lambda=Kv. Weryfikacja hipotez LIE-06 oraz lokalnej reguły przesunięcia; poprawki do tej reguły i definicji nie zmieniły jej znaczenia. Dowód i sformułowanie bez zmian; pierwszy czysty odczyt PASS (1/2).
4. aa:tw:lie-highest-necessary: istnienie maksymalnego elementu skończonego częściowo uporządkowanego zbioru; przesunięcie przez e_i daje zero. Wzory komutacyjne LIE-05 obowiązują dla każdej reprezentacji ograniczonej do trójki; różność wartości własnych w charakterystyce zero gwarantuje pierwszy zanik, również m=0. Dominująca całkowitość nie wymaga porządku K. Dla modułu nieprzywiedlnego cykliczność i antysymetria dają jedyną wagę najwyższą. DK-01: rozróżniono wagę dowolnego wektora od uprzednio wybranej maksymalnej oraz dopisano zakres i; odczyt nie jest czysty.

## Pokrycie historyczne i przykład

Dowód 5 aa:tw:lie-highest-uniqueness identyczny z odebranym AA-65 de5a75ddc4688815c350abde96e8b32923fcd2f5. Cykliczność i jednowymiarowość najwyższej przestrzeni w V⊕W wynikają z lematu bez hipotezy nieprzywiedlności sumy. Projekcje zachowują działanie i są surjektywne przez nieprzywiedlność składników; niezerowe jądro jednej dawałoby cały drugi składnik, sprzeczność z jednowymiarowością C_lambda. Zmiany lokalnych wyników nie zmieniły ich hipotez ani tez potrzebnych tutaj. PASS uzgodnienia integracji, pozostaje odrębne sceptyczne potwierdzenie.

Przykład aa:prz:lie-highest-sl3: zachowane dane i rachunki AA-65, sprawdzone przesłanki LIE-04/06. Wagi naturalne i sprzężone zgodne, znaki operatorów obniżających i podwyższających odpowiadają wzorom. Komutator na funkcjonale ma poprawny znak; rozkład podmodułu i jednowymiarowe przestrzenie dają nieprzywiedlność. DK-01: dopisano definicję E_ij, dziedzinę i przeciwdziedzinę działania sprzężonego, liniowość otrzymanego funkcjonału oraz zakresy indeksów i typ d_sk. Przykład wymaga pierwszego czystego odczytu po tych korektach. Diagram i wyniki niezmienione; skład wymaga PDF.

## DK-01 — pokrycie odczytu

- Wprowadzenie i notacja: defekt usunięty (zbiór Phi, typy generatorów, zakres i, kanoniczne zanurzenie Z w K, typy działania).
- aa:def:lie-module-weight: odczyt bez defektu; V_lambda określone dla dowolnego funkcjonału, warunek niezerowości dla wagi.
- aa:tw:lie-weight-decomposition: defekt kwantyfikacji usunięty, jw.
- aa:def:lie-dominant-integral i akapit porządku: doprecyzowano P, P_+ jako podzbiory h*, poprawiono zgodność gramatyczną; relacja na h* ma jednoznaczne warunki, bez porządku na K.
- aa:tw:lie-weight-reflection: korekty typu odwzorowania i wartości własnych, jw.
- aa:def:lie-highest-vector i akapit równoważności: dopisano lambda∈h*; anihilator jest podalgebrą, oba kierunki uzasadnione.
- aa:lem:lie-highest-cyclic: PASS odczytu sformułowania i dowodu, indeksy słów określone.
- aa:tw:lie-highest-necessary: sformułowanie poprawne, doprecyzowanie zmiennych w dowodzie, jw.
- aa:tw:lie-highest-uniqueness: sformułowanie i konstrukcje mają określone typy; brak defektu.
- Akapit końcowy teorii: PASS odczytu; istnienie modułów dla wszystkich wag dominujących i ogólne twierdzenie Weyla odłożone, nie są przesłankami.
- aa:prz:lie-highest-sl3 oraz diagram i podpis: korekty typów i indeksów, dane i diagram zachowane.
Odczyt objął cztery sekcje i tekst poza środowiskami; formalna DK-01 pozostaje otwarta do potwierdzenia po korektach. Nie nadajemy formalnego PASS na podstawie samego skanowania.

## Stan

13 zamian c1457670ee5116766da8a2a58f1786e50f72f2af i dwie korekty cc39a03c0a08f88914ef685fd96e3d203654111d, nowy blob 41fa8809f3e26fe20fe635b3ca66302b244d1948. Porównanie bloków proof przed i po: [false,false,true,false,true]. Dowód 3 zachowuje 1/2+1; 1,2,4 po korektach 0/2+1. Przykład 0/1+1. Historyczny dowód 5 zachowany, integracja wstępnie uzgodniona. 10 etykiet, 19/19 celów ref, bilans środowisk PASS. Cztery zależności zgodne z raportem naprawczym: LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c; LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3. Manifest i CI/PDF otwarte; nie zlecano dodatkowej kompilacji. Pilotaż: brak wykonania kanonicznego scan i pełnego checkoutu w tej partii, użyto porównania bloków i odczytu właścicielskiego; brak porównywalnego pomiaru czasu, bez deklaracji P2 PASS. DK-01 wcześniejszych 01–09 do odrębnej rewalidacji, bez automatycznego anulowania historycznych odbiorów.

Następnie: drugi czysty odczyt dowodu 3, pierwszy czysty odczyt 1,2,4 oraz poprawionych jednostek DK-01 i przykładu; sceptyczne uzgodnienie dowodu 5.
