# GLR-08 — drugi, sceptyczny audyt naprawczy

Wejście: 3b79b8eefdade89068ef6335a4da7e7702a4b3ea, blob 8b24b85a057e3d5c0307c00f0d3c4ccf60c92c76.

- Bez spójności grupy równoważność z nilpotentnością algebry jest fałszywa: grupa dyskretna Sym(3) ma algebrę zerową, ale jej dolny szereg centralny stabilizuje się na A₃. W kierunku grupa → algebra dowód rzeczywiście nadal działa.
- Bez jednospójności eksponenta nie musi być iniektywna: okrąg ma jednowymiarową algebrę abelową, lecz eksponenta ma jądro 2πiℤ. Nie zamieniono lokalnego wielomianu BCH na stwierdzenie o globalnym logarytmie okręgu.
- Test znaków: dla grupy Heisenberga komutator elementów (1,0,0) i (0,1,0) to (0,0,1), zgodnie z konwencją oraz nawiasem macierzowym. W Sol D₁−I jest rzeczywiście odwracalna, więc dolny szereg centralny stabilizuje się mimo zakończenia szeregu pochodnego.
- Domknięcie dowolnej rozwiązalnej podgrupy jest rozwiązalne dlatego, że wyraz szeregu pochodnego domknięcia zawiera się w domknięciu odpowiedniego wyrazu (nie potrzeba równości). Dopisano ten argument.
- Sprawdzono, czy alternatywne dopełnienie w U(2) mogłoby usunąć przecięcie ±I. Nie może: trzy jawne komutatory pokazują, że pochodna algebry u(2) to su(2), a centralność radykału wymusza, by należała do każdego dopełnienia. Dopisano ten rachunek i użyto jednoznaczności spójnej podgrupy immersyjnej.
- Warunek domknięcia obrazu Γ w czynniku półprostym korzysta z jego zawierania się w dyskretnym domkniętym centrum; nie zakładamy, że dowolny rzut zbioru domkniętego jest domknięty.

Nie wykryto błędnej tezy ani brakującej istotnej hipotezy. Przypadki testowe poza uzupełnieniem istniejącego przykładu U(2) pozostają w raporcie. Następny etap: E3/DG-01.

Źródło po doprecyzowaniu: 4836ebde466f7808cdc786dd3f3f85c83b2240a6.
