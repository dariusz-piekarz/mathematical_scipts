# GLR-09 — drugi, sceptyczny audyt naprawczy

Wejście: 1b6a0cc98681499346841c33d41abd2838f6c0d7, blob 5aa59d7fc1c4d43ae75d1c1d61465ecc174cd3c8.

- Bez spójności nie ma globalnej surjektywności eksponenty: w skończonej nietrywialnej grupie Liego eksponenta zerowej algebry trafia tylko w jedynkę. Także w grupie zwartej niespójnej nie wszystkie punkty muszą leżeć w torusach.
- Przypadek abelowy i grupa trywialna: lista niezerowych wag adjungowanych może być pusta. Wtedy wspólne jądro to cała algebra i X₀=0 jest poprawnym wyborem. Dopisano ten przypadek oraz uzasadnienie wyboru w przypadku niepustej listy.
- Centralizator pojedynczego elementu w zwartej spójnej grupie może być niespójny. Niezależny test: półobrót wokół osi w SO(3) ma centralizator blokowy izomorficzny z O(2). W dowodzie sprzężoności torusów używamy wyłącznie składowej jedynki centralizatora, bo oba rozważane torusy są spójne i zawierają jedynkę.
- Iloraz definiujący grupę Weyla jest grupą, ponieważ T jest normalna w swoim normalizatorze; nie trzeba jej normalności w G. Dopisano rozróżnienie w definicji.
- Rzut podgrupy domkniętej nie musi być domknięty. W rozkładzie centralnym unikamy tego wniosku, bo drugim czynnikiem na jądrze jest skończone Z(K). Skończoność pochodzi z zerowej algebry centrum i niezależnie wykazanej zwartości K.
- Ta sama algebra może dawać różne kraty okresów. W modelu SU(2)→SO(3) kąt kwaternionowy θ daje obrót o 2θ. Przy identyfikacji prostych stycznych przez różniczkę okres torusa SU(2) ma długość 2π w parametrze θ, a w SO(3) już π. Nie wyprowadzamy kraty tylko z danych układu pierwiastków.
- U(1) spełnia przykład Weyla z trywialnym S₁; półprosty czynnik trywialny nie wymaga stosowania twierdzenia Bonneta–Myersa w wymiarze 0.

Nie wykryto błędnej tezy ani brakującej istotnej hipotezy. Przypadki testowe zapisano w audycie, nie jako nowe przykłady w rozdziale. Następny etap: E3/DG-01.

Źródło po doprecyzowaniu: 8079ebe66041e4fd9cee289a6b3a5de08f673689.
