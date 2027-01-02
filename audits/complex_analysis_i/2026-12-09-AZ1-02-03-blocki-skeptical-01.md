# AZ1-02–03 — sceptyczny odbiór uzupełnień według Błockiego

Odczyt po dwóch zapisanych stabilizacjach, 503a5b6511d732d7859a8ed6dcdc8fbc89455822, źródła 5cde1393831bfd91502f6b5ab7d45dbd82367242 i ac367ce65a7fcf30ff1f669c96c7c3f2110546e3. Próby podważenia ograniczone do nowych jednostek i zmienionego zdania; nie ponawiano wcześniejszych odbiorów.

| Grupa | R3 | S3 | Próba podważenia |
|---|---|---|---|
| AZ1-02 az1:def:complex-derivative — klasy O | PASS | PASS | Rozdzielono różniczkowalność w p od holomorficzności w otoczeniu. O_*(U) nie oznacza niezerowego elementu algebry; jest klasą funkcji nigdzie niezerujących się. Zmiana przeciwdziedziny O(U,V) określona jawnie. |
| az1:cor:holomorphic-algebra i dowód | PASS | PASS | Dla g o zerach dzielenie globalne wykluczone przez O_*. Stałe 0 i 1 należą do O, a odwrotność tylko przy niezerowaniu. Złożenie ma poprawną dziedzinę i obraz. |
| az1:cor:wirtinger-forms i dowód | PASS | PASS | Na bazie rzeczywistej (1,i) wartości dz to (1,i), dbar z to (1,-i); układ odwracalny nad C, stąd dokładnie zapis i odwrotne wzory. |
| az1:cor:wirtinger-conjugation i dowód | PASS | PASS | Dla f=z otrzymujemy (bar f)_z=0, (bar f)_bar z=1, dla f=bar z odwrotnie; znaki zgodne. Samo istnienie częściowych wystarcza do tych tożsamości. |
| az1:thm:local-holomorphic-inverse-c1 i dowód, uwaga | PASS | PASS | Gdy f'=0 nie stosuje się twierdzenia; przy f'≠0 rzeczywisty wyznacznik mnożenia to |f'|²>0. AM2-21 zapewnia odwracalność w całym U_0; g' jest odwrotnością skalaru w punkcie f(z), nie w z. C¹ zachowane jako hipoteza do czasu teorii Cauchy'ego. |
| az1:thm:wirtinger-curve-chain i dowód | PASS | PASS | Krzywa może mieć gamma'(t)=0, wtedy obie strony 0. Dla sprzężenia f=zbar wzór daje conjugate(gamma'), zgodnie z rzeczywistym parametrem. |
| AZ1-03 az1:cor:exp-geometry i dowód | PASS | PASS | Dla pionowej prostej wszystkie punkty obrazu mają moduł dodatni; nie jest to dysk. Pozioma prosta daje półprostą bez 0; różne parametry nie dają tego samego modułu. |
| az1:cor:exp-ode i dowód | PASS | PASS | lambda=0 daje stałą 1, c=0 daje stałą 0. Bez spójności U jednoznaczność z jednej wartości nie zachodzi, ale U jest obszarem. Bez dzielenia przez f ani przez lambda. |
| az1:def:principal-argument i uwaga | PASS | PASS | Arg(-r)=-π, a granica z góry to π; nieciągłość rzeczywiście dotyczy każdego r>0, 0 poza dziedziną. Nie traktujemy arg jako skalaru. |
| ma2:thm:principal-log — zmienione zdanie | PASS | PASS | Na D globalny Arg nie osiąga -π, więc wzór z wartościami (-π,π) jest jego ograniczeniem. Stary dowód pozostaje poprawny. |
| az1:lem:dalembert i dowód | PASS | PASS | Przy m=n reszta 0; przy P(p)≠0 oraz b_m≠0 pierwiastek v istnieje bez ZTA, z AM I. Wybór t z przedziału (0,1) daje ścisłe zmniejszenie, nie tylko asymptotyczne. |
| az1:thm:fundamental-algebra, dowód i rozkład | PASS | PASS | Przy n=1 oszacowanie nadal dąży do ∞; P(0)=0 jest dopuszczalne, minimum 0. Gdy P(p)≠0 promień R-|p|>0 gwarantuje punkt w kole. Wielomian zerowy i stałe wykluczone przez n≥1, a_n≠0. Iteracja dzielenia zatrzymuje się na stałej a_n. |

12/12 grup po 2+1. Brak nowych usterek matematycznych. Zmiany techniczne w bieżącym odbiorze PDF wyłącznie nazwy, położenie rysunku i głębokość spisu treści; porównanie całych dowodów, przykładów i zbiorów odsyłaczy PASS, nie resetują stabilizacji. Bez formalnego DK-01/E3/DG-01 dla całych rozdziałów i bez integracji ITER6.
