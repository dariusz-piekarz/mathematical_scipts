# AL-11–12 — pierwsza lokalna stabilizacja po odbiorze sceptycznym, 06.12.2026

Stan odczytu 986da773c049a26b38935725bfa8d390cfde1d4b. Porównano diff 817fb2cb82155c1f98d5ffbb26a4af9f49689411 oraz kompletne zmienione jednostki, nie tylko linie diff. Zakres zgodny z planem i [raportem naprawczym](2026-12-06-AL-11-12-skeptical-local-repair.md). Standardy bez zmian.

## AL-11 — ce18ca718b03e5169c2f6720b5026a0aec1012af

1. thm:lin11-tensorowa-uniwersalna: oba nawiasowania są trójliniowe jako złożenia mnożeń dwuliniowych; równość na prostych tensorach rozszerza się kolejno na składowe i skończone sumy. Stopień zero osobno przez działanie skalarów; własność uniwersalna i jednoznaczność na generatorach zachowane.
2. prz:lin11-sym2: 2_K=1_K+1_K=0_K przed rozwinięciem kwadratu w charakterystyce 2. Przemienność daje dwa jednakowe wyrazy mieszane, ale e1e2 jest niezerowym elementem bazy; nie utożsamia się zaniku współczynnika z zanikiem wektora.
3. thm:lin11-zew-baza: baza dualna do B podana przed D_I; delta Kroneckera zdefiniowana we wstępie rozdziału. D_I jest naprzemienna przez kolumny wyznacznika i faktoryzuje się przez potęgę zewnętrzną. Ewaluacja na bazie daje 1 dla równych krotek, 0 dla różnych; rozpiętość i niezależność nie używają dzielenia; k>n, n=0 i k=0 zachowane.
4. thm:lin11-formy-alt: Alt^k(V*) opisuje formy na V, nie formy na V*; k=0 oznacza K. Pierwsza identyfikacja dla dowolnego V przez własność uniwersalną i w stopniu zero ewaluację w 1. Druga identyfikacja wymaga skończonego wymiaru, dowód na bazach, determinantowa naprzemienność w obu grupach argumentów; przypadki k>n i k=0.
5. cor:lin11-shuffle, teza: Sh(p,q) zdefiniowane przed sumą przez rosnące listy w obu blokach; dla bloku pustego warunek pusty i jedyne przetasowanie przy p=0 lub q=0 to identyczność. Stopień zero interpretowany jako skalar, nie wymaga dzielenia.
6. cor:lin11-shuffle, dowód: permutacja blokowa mu+nu określona na rozłącznych przedziałach indeksów przed rozkładem; obie części są bijekcjami, sortowanie list pi wyznacza jednoznaczne sigma, mu, nu. Brak inwersji między blokami permutacji blokowej daje iloczyn znaków; grupowanie sumy determinantowej po sigma rozdziela się na wyznaczniki obu bloków. Rachunek działa również w dodatniej charakterystyce, zachowuje wcześniejszy przykład (+,-,+).

## AL-12 — 171edf2ced4448e5c4c00f9c111edaaa930e51bc

1. prz:lin12-nie-dwuliniowa: b(z,w)=zw jest dwuliniowa, b(i,i)=-1 i b(i,1)=i różne od sprzężenia b(1,i). Standardowy h(z,w)=conj(z)w jest przykładem, a nie twierdzeniem o jedyności. Zgodność z wcześniejszym przykładem n=1.
2. def:lin12-ortonormalna: delta dla indeksów i,j z J określona przed warunkiem h(e_i,e_j)=delta_ij. Rodzina ortonormalna jest liniowo niezależna przez zastosowanie h(e_i,.) do skończonej kombinacji; warunek także dla pustej rodziny. Sprzężenia i kwantyfikatory zgodne z przyjętą konwencją.
3. prop:lin12-norma-izometrii: q_V i q_W określone przed równością q_W(Uv)=q_V(v); zachowanie normy implikuje tę równość, a liniowość U zachowanie argumentów polaryzacji (w R tylko u+-v, w C także u+-iv). Odwrotna implikacja przez przekątną; dodatnia określoność daje trywialne jądro, także dla zerowego V.

## Wynik

Pierwszy czysty odczyt wszystkich dziewięciu korekt: 1/2 w obu rozdziałach. Nie stwierdzono potrzeby następnej korekty. Niezmienione jednostki pozostają odebrane 2+1; nie powtarzano ich audytów. Porównano bloby AL-01–12 i tematycznych celów DG-03 (206cda331f391b2ae8f46fe23e27796c3f6ac14d) i FA-13 (a929412e3ed8784163d6fd3101c468d518a836a3) z poprzednimi dowodami: zgodne. Nie zmieniano TeX, przykładów, rysunków, testów ani manifestu. Odświeżenie manifestu, kontrola standardów, synchronizacja listingów, CI i PDF nadal otwarte. Formalne E3/DG-01 8/25. Następnie drugi lokalny odczyt dziewięciu korekt, odrębne sceptyczne potwierdzenie i odbiór techniczny AL-09–12.
