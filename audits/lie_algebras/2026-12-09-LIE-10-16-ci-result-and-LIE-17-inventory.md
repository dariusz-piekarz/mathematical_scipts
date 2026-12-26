# LIE-10–16 — wynik CI; LIE-17 — przegląd materiałowy (09.12.2026)

Odczyt e5a1bff97190ef81e9cf2bb47d29badc2258fc2f; LIE-17 blob 02c558c6f468eb4b15291f7868cfd64b7b8b5bed. Ręczny odczyt API, bez CLI/P2. Ponowienie zapisu po konflikcie równoległego commitu: plan i źródło zgodne.

Run 48255310481, head 9457c2af2e416dea0f98e5f5d3fdd234e79dc838, job 148135464862: FAIL. Walidator rodzica i manifesty PASS. 3730 testów, 11 FAIL, wszystkie nazwy z AA: ch02, ch04, ch07, ch08, ch17, ch19, ch38_independent, ch40, cross_aa06_07_15_41, cross_aa11_28, cross_aa12_17_23. TeX i PDF pominięte. Bez ingerencji w AA i ponawiania CI na tych samych wejściach. Formalne E3/DG-01 LIE-10–16 otwarte.

## LIE-17 (historyczny AA-72)

Odczyt 6/6 raportów ch72_iteration_01–06 oraz całego źródła. Porównanie z historycznym blobem 74ce108e02500804172271157af3792ce98fa83b: identyczne od drugiego wiersza, tylko komentarz AA-72 -> AA-56 (błędny numer). 5 sekcji, 4 dowody, 2 przykłady, 8 etykiet, 4 różne jawne cele ref (rekurencja, wzór charakterów, funkcja tworząca, regularne orbity). DG-01 pending, E0, kanoniczne pola unknown, inwentaryzacja unverified_at_snapshot.

Zakres: skończoność i rekurencja funkcji partycji, działanie pierścienia grupowego na funkcjach P->Z, funkcja tworząca, wzór Kostanta, warunek klasy modulo Q, algorytm tablicowy i kolejka orbity, A1/A2 (także znoszenie wkładów). Bez potrzeby poszerzania zakresu. Historyczne KMF-01 (88 modeli, 27156 wag, 330 kontroli partycji), KMF-02 (36 przebiegów, 3634 komórki, 762 kontrole funkcji tworzącej) i niezależne A2 (45 modeli, 8265 porównań) udokumentowane. Skrypt test_abstract_algebra_ch72.js identyczny blob 182ed4998ef59dce8c422b072a4652f7b7b7564f; nie powtarzano rachunków. Dawne CI/PDF nie są odbiorem LIE.

Wstępnie potwierdzono sens jawnych odsyłaczy oraz główne zależności: LIE-13 dec2c032ad114e5119a1e1f56224bc9791876515 (pierścień grupowy, charakter, zachowanie P), LIE-14 9701535887b55b1c76f65f20bda54bd4ddfcb965 (E, znak, rho, mianownik, regularność), LIE-15 d6d882df0d94dba70ce6d55a0580a25b9aef8e10 (wzór charakterów). Pełna mapa zależności otwarta.

## Zakres R3/S3

Kontekst: typy i związanie Phi, Delta, r, P, P+, E, s_i, h_i, epsilon, A_nu, L(lambda), przestrzeni wagowych, rho in P, interpretacja wartości całkowitych; poprawić AA-68/69/70/71 na aktualne odsyłacze, zachować etykiety. Definicje: zakresy indeksów w Q, wysokości i rodzinach P_j; doprecyzować identyfikację elementu pierścienia z funkcją współczynników i jednostkę działania, bez mnożenia dowolnych nieskończonych szeregów. Wzór i wniosek: typy i kwantyfikatory oraz odwołania do rho i odbicia. Algorytm: dziedzina danych, współrzędne, całkowitość i zakres tablic, znak i jednoznaczność orbity; koszt dodawań odróżnić od bitowego. Przykłady: jawnie ustalić układ korzeni i lokalny moduł, wagę fundamentalną A1, bazę A2 i najwyższą wagę reprezentacji dołączonej; zachować rachunki.

Przegląd materiałowy wykonany mimo zakończenia CI, ponieważ blokada jest w obcym zakresie. TeX, manifest i rejestry bez zmian, bez formalnych awansów i dodatkowego CI. Następnie audyt naprawczy LIE-17 i uzgodnienie zależności; techniczny odbiór 10–16 po usunięciu regresji AA. Szkic 18 wstrzymany.
