# RTPC-28 — trzeci przebieg stabilizacji, sekcja 3, partia 2 (15.12.2026)

Kontynuacja partii 1. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: prop:weakstar-primitive-derivative15b; jedno stwierdzenie i jeden dowód.

- Całkowalność i ciągłość — PASS: mierzalne skalaryzacje z całkowalną majorantą ||y||g; dla dowolnego zbioru mierzalnego całka wyznacza ograniczony liniowy funkcjonał w Y'. Oszacowanie normy przyrostu przez całkę g daje bezwzględną ciągłość normową. Końce przedziałów mają miarę zero.
- Wspólny zbiór wyjątkowy — PASS: ośrodkowość Y daje przeliczalny gęsty ciąg w domkniętej kuli jednostkowej; norma h jest supremum mierzalnych modułów ewaluacji. Usunięcie przeliczalnej sumy wyjątków dla pochodnych skalarnych, punktów niebędących punktami Lebesgue'a g oraz wyjątków dominacji i skończoności g daje jeden mierzalny zbiór zerowy.
- Przejście od przeliczalnych testów do wszystkich — PASS: normy ilorazów różnicowych dla obu znaków przyrostu są ograniczone przez g(t)+1 przy małych przyrostach. Oszacowanie błędu przez (2g(t)+1) razy odległość testów i błąd na ustalonym elemencie gęstego ciągu daje granicę dla całej kuli, także przy g(t)=0. Skalowanie obejmuje dowolny y. Nie myli się zbieżności dla wszystkich testów w jednym punkcie ze zbieżnością normową.
- Dunford i Pettis — PASS: Y=X', h=J_X f, zachowanie normy, całkowalność i tożsamość całek Dunforda i Gelfanda. Przy Pettisie D=J_X P, więc bezwzględna ciągłość normowa P oraz słaba zbieżność jej ilorazów wynikają na tym samym zbiorze pełnej miary, niezależnym od testu. Zbiór N_f nie jest utożsamiany z N dla odrębnej funkcji h.

Potwierdzono cztery zależności pojęciowe: RTPC-24 def:dunford15b (46d373f8d6d110f224173456cf8a666173ca177d), RTPC-25 def:pettis15b (88cbd3ebd86ad248036ba46e53c5c93a6ec53868), RTPC-26 def:gelfand15b (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7), RTPC-03 rtpc:thm:ac-lebesgue (8e17a40b15e2d5a461a8f089388c51553dfbc8e2). Bez nowych jawnych odsyłaczy i bez zmian źródła.

Stan po partii 2: 23/36 jednostek, 17/27 dowodów, 5/5 przykładów. Czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Bez pełnego resolvera i CI/PDF. Partię 3 objęto tym samym krokiem wykonawczym zgodnie z poleceniem podwojenia zakresu.
