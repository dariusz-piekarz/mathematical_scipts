# RTPC-28 — trzeci przebieg stabilizacji, sekcja 3, partia 3 (15.12.2026)

Kontynuacja partii 2 w tym samym kroku wykonawczym. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rtpc:thm:weakstar-ac-representation; jedno twierdzenie i jeden dowód.

- Wariacja krzywej — PASS: ponownie odczytano początek dowodu thm:ac-curve-representation15b i potwierdzono, że skończoność, addytywność przedziałowa i bezwzględna ciągłość funkcji wariacji są uzyskane przed zastosowaniem RNP. Mierzalny nieujemny przedstawiciel w=V' jest całkowalny.
- Konstrukcja gęstości — PASS: przeliczalna gęsta podprzestrzeń nad Q lub Q+iQ, mierzalny wspólny zbiór zerowy N_0 obejmujący końce i wyjątki dla pochodnych skalarnych oraz V'. Liniowość granic ilorazów na podprzestrzeni i oszacowanie przez V'(t)||y|| dają jednoznaczne ciągłe przedłużenie na Y; liniowość nad pełnym ciałem wynika z gęstości skalarów. Wartość zero na N_0 i norma ograniczona przez w na całym przedziale.
- Mierzalność i reprezentacja — PASS: ewaluacje na przeliczalnej podprzestrzeni są mierzalnymi granicami ilorazów różnicowych obciętych na odpowiednich zbiorach; gęstość i ciągłość rozszerzają mierzalność na wszystkie ewaluacje. Norma jest mierzalna przez przeliczalny supremum. Całkowalność Gelfanda z poprzedniego stwierdzenia, skalarne Newtona–Leibniza na gęstej podprzestrzeni i ciągłość obu funkcjonałów dają reprezentację dla każdego t, także końców.
- Pochodna i jednoznaczność — PASS: poprzednie stwierdzenie daje zbieżność słabą z gwiazdką na jednym zbiorze pełnej miary; dodanie H(a) niczego nie zmienia. Druga reprezentacja ma własną całkowalną majorantę normy, więc obie gęstości są równe poza sumą dwóch zbiorów zerowych z hausdorffowskości topologii sigma(Y',Y). Brak założenia RNP dla Y' jest uzasadniony.
- Dokładna wariacja — PASS: oszacowanie wszystkich sum podziałowych przez całkę normy gęstości, a w drugą stronę ||h||≤V' i skalarne Newtona–Leibniza dla V; równość dla dowolnego podprzedziału, również u=v.

Potwierdzono dwa jawne lokalne cele odsyłaczy: thm:ac-curve-representation15b i prop:weakstar-primitive-derivative15b. Potwierdzono również zależności pojęciowe RTPC-03 rtpc:thm:ac-lebesgue (8e17a40b15e2d5a461a8f089388c51553dfbc8e2) i RTPC-26 def:gelfand15b (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7). Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: trzeci przebieg 24/36 jednostek, 18/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane bez zmian; czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Rejestry kanoniczne bez zmian.

**RTPC-28 — Następnie:** trzeci przebieg, sekcja 4, partie 1–2 łącznie — różniczkowanie skalaryzacji całek zależnych od parametru oraz różniczkowanie w normie z oszacowaniem jednostajnym względem zbioru mierzalnego. Dwa twierdzenia i dwa dowody. Bez ponawiania sekcji 1–3, pełnego resolvera ani CI/PDF.
