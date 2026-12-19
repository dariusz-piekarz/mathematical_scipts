# AL-11–12 — druga lokalna stabilizacja, 06.12.2026

Odczyt na 1715d7eb7c3042c283a081025d5c5815e09dfb4a. Ponownie odczytano pełne jednostki objęte dziewięcioma korektami, zgodnie z [raportem naprawczym](2026-12-06-AL-11-12-skeptical-local-repair.md) i [pierwszą lokalną stabilizacją](2026-12-06-AL-11-12-scoped-stabilization-01.md). Standardy i przydział bez zmian.

## AL-11 — ce18ca718b03e5169c2f6720b5026a0aec1012af

- thm:lin11-tensorowa-uniwersalna: rozpisanie obu nawiasowań na sumie jednorodnych składników daje sumy po trzech indeksach; trójliniowość pozwala porównać je składnik po składniku. W stopniu zero mnożenie przez skalar jest zgodne z każdym położeniem czynnika. Skończoność sum i dobrze określone kanoniczne izomorfizmy z AL-10 wystarczają bez założenia skończonego wymiaru V. Przedłużenie f przez f_k i f_0 jest multiplikatywne i jedyne.
- prz:lin11-sym2: w charakterystyce 2 suma dwóch mieszanych jednomianów jest zerowa, lecz niezerowość samego e1e2 wynika z bazy S²(V), której dowód nie wymaga dzielenia przez 2. Definicja 2_K poprzedza rachunek.
- thm:lin11-zew-baza: baza dualna do B określona przed funkcjonałami D_I. Różne rosnące krotki tej samej długości mają różne zbiory indeksów, więc przy I≠J pojawia się zerowy wiersz; przy I=J macierz jest jednostkowa. Funkcjonały rozdzielają współczynniki, bez dzielenia przez k!. Rozpiętość z reguły znaków i zaniku powtórzeń. Pusta baza dla k>n, stopień zero K, n=0 poprawne.
- thm:lin11-formy-alt: definicja Alt^k(V*) poprzedza izomorfizm, dotyczy form na V; przypadek k=0 ma dokładnie skalarne wartości. Dla dowolnego V funkcjonał na potędze wyznacza formę, zaś własność uniwersalna daje odwrotność. Skończony wymiar potrzebny dopiero dla identyfikacji z potęgą V*; macierz ewaluacji na rosnących krotkach jednostkowa; uwzględniono k>n.
- cor:lin11-shuffle, teza: zdefiniowano Sh(p,q) przed wzorem. Dla p=0 lub q=0 rosnący drugi lub pierwszy blok wyczerpuje cały zbiór, więc jedyne przetasowanie to identyczność; przy p=q=0 korzystamy z S_0 i interpretacji formy jako skalara.
- cor:lin11-shuffle, dowód: mu+nu zdefiniowana przed użyciem; obie części mają rozłączne obrazy i są bijekcjami. Dla pi, posortowane osobno listy jego wartości określają sigma; pozycje w tych listach określają dokładnie mu i nu. Nie ma inwersji między blokami samej permutacji blokowej; znak pi rozkłada się na trzy czynniki. Wzór determinantowy grupuje się bez normalizacji, także w charakterystyce 2. Przeniesienie z form prostych przez dwuliniowość i zgodność z przykładem zachowane.

## AL-12 — 171edf2ced4448e5c4c00f9c111edaaa930e51bc

- prz:lin12-nie-dwuliniowa: b(i,i)=-1 i b(i,1)=i≠-i=conj(b(1,i)); obie przeszkody wykazane. h(z,w)=conj(z)w spełnia aksjomaty zgodnie z wcześniejszym przykładem n=1. Sformułowanie nie sugeruje jedyności; dodatnie wielokrotności również są iloczynami skalarnymi (sprawdzenie audytowe, nie nowy przykład w tekście).
- def:lin12-ortonormalna: delta z wartościami 1_K i 0_K dla i,j z indeksów rodziny podana przed warunkiem. Zastosowanie h(e_i,.) do skończonej kombinacji wyodrębnia współczynnik bez sprzężenia, zgodnie z liniowością drugiego argumentu. Warunek dla pustej rodziny pusty, niezależność zachowana.
- prop:lin12-norma-izometrii: q_V i q_W określone jawnie w odpowiednich przestrzeniach. Zachowanie normy daje równość przekątnych po podniesieniu do kwadratu; liniowość U umożliwia użycie odpowiedniej polaryzacji nad R lub C (w C także argumenty u±iv). Zachowanie iloczynu daje normę przez przekątną; dodatnia określoność zapewnia iniektywność, bez wymogu skończonego wymiaru lub zupełności.

## Wynik

Drugi lokalny czysty odczyt 9/9 korekt, zakres poprawiony osiąga 2/2 w obu rozdziałach. Niezmienione jednostki zachowują 2+1; nie powtarzano ich audytów. Sprawdzono rzeczywiste bloby AL-01–12 i tematycznych zależności AA-18 (be03b5ffdaef6e8833da46e147799df82b0c322c), DG-03 (206cda331f391b2ae8f46fe23e27796c3f6ac14d), FA-13 (a929412e3ed8784163d6fd3101c468d518a836a3): zgodne z wcześniejszymi dowodami. Nie zmieniano TeX, przykładów, rysunków, testów ani manifestu. Brak odbioru technicznego: odświeżenie manifestu, kontrola standardów, synchronizacja listingów, CI i PDF nadal otwarte. Formalne E3/DG-01 8/25. Następnie odrębne lokalne sceptyczne potwierdzenie dziewięciu korekt i odbiór techniczny całej partii AL-09–12.
