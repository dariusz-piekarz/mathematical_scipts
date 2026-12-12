# DT-07–09 — uzgodnienie matematyczne i dodatkowe pokrycie E3/DG-01, 2026-12-04

Uzupełnienie distribution_theory_ch07_09_E3_DG01_2026-12-04.md. Aktualne źródła identyczne z historycznymi odbiorami: DT-07 3a7c49fb086bc2ff9da2e3e8923991fc1e294087, DT-08 c92fb0411d44089510be665052d4ceeb2f0da56e, DT-09 19604981bfd7bdb9f377169abf13b134244628d9. Zachowano wcześniejsze audyty 35 dowodów i 16 jawnych przykładów. Nie powtarzano 2+1.

Dodatkowy odczyt:
- DT-07: oszacowanie drugiego rzędu (zerowanie pierwszych momentów, współczynnik 1/2, wspólny nośnik, jednostajność na B), aproksymacja E' przez funkcje testowe ze wspólnym zwartym nośnikiem, gęstość w L^p dla p skończonego (obcięcia, kwadraty wartości zespolonych, regularność miary, wygładzanie charakterystycznej F_r, przypadek F pustego), uwaga o transpozycji i zbieżności silnej.
- DT-08: dokładny rząd pochodnej normalnej ważonej miary (czynnik 1+|grad h|² po uwzględnieniu miary, faza zespolona b(s_0), wspólny nośnik, przypadek d=1); obie przeszkody algebraiczne (H²=H i Leibniz; x pv(1/x)=1 oraz x delta=0 bez Leibniza); brak osobno ciągłego rozszerzenia w obu topologiach przez jednostronne jądra i jednoznaczność granic. Nie utożsamia się odmiennych zestawów założeń tych trzech wyników.
- DT-09: pochodna słaba L1 z odcięciem, zanik wyrazu 1/R i poprawny znak; regularyzacja Gaussa (Fubini, normalizacja, koncentracja wokół zera, ciągłość translacji), punktowa zbieżność bez globalnej ograniczoności f (ogon przez supremum jądra razy normę L1), zgodność normalizacji PDE. Bez koniecznych korekt w sprawdzonym zakresie.

Porównanie pełnych źródeł trzech zmienionych zależności DT-09 z raportem 30.11:
- AF-11 74b3ca4bbc8d717ab193330efe94441e7c82e39d -> 5507c8f49acba25764015bf9ef1bd70ab57e8e44: 485 linii, jedna zamiana włożenie -> zanurzenie w przykładzie l1 -> l2.
- ME-14 32ef7dc930eff34051619db7302ecf55e6b71cba -> c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5: 712 linii, dwa tytuły z włożenia -> zanurzenia.
- PDE-08 c06391a61cea206c4220bd71f8a1f6d32b30e222 -> f6133ce4bd38f75938f0ca00e32c91382d0fc29c: 3055 linii, dwie zamiany włożenia -> zanurzenia.
Wyniki wykorzystywane w DT-09 zachowane. DT-01–06 zgodne matematycznie na podstawie dwóch poprzednich raportów reconciliation; pozostałe DT-07/08 bez zmian. Nie przeprowadzano audytu wszystkich zależności pośrednich.

Historyczne CI DT-07 46318976156, DT-08 46320597678, DT-09 46323470909 PASS i wizualne odbiory 14+9+10 stron według raportów. Nie uruchomiono nowego CI i nie oglądano aktualnego PDF. E3 nie podwyższono: pozostaje potwierdzenie pełnego pokrycia wszystkich jednostek nieoznaczonych i aktualny odbiór techniczny. Bez zmian TeX i nowych przykładów.
