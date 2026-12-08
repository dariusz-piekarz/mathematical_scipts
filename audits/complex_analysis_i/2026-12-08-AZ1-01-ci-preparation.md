# AZ1-01 — przygotowanie bramki technicznej

Wejście c05d8647e8576ae9ad7585e84c5d166933220f3e, źródło bd03cbb9094791edcafd20f1205af1a7b0ddaa95, ITER6 odczytany na 9bfd853d179158a5b21a49e9ed46e3df0d7333a8. Sześć zależności zgodnych z odbiorem; wspólne bazowe parser, generator, katalog, test synchronizacji i blok listings bez zmian na ITER6. Nie ingerowano w matematykę ani rejestry.

Dodano tools/tests/test_complex_analysis_i_ch01.py: cztery metody testowe, katalog i preambuła, rzeczywisty parser i resolver dla 9 kwalifikowanych wystąpień i lokalnych odsyłaczy, skończona regresja metryki cięciwowej (64 pary, 512 trójek; niezależna formuła przez sferę) i porównania metryk. Testy są nowymi regresjami wykonawczymi, nie powtórzeniem ręcznego odbioru.

Dodano .github/workflows/complex-analysis-i-ch01.yml: dokładny checkout, walidacja żądania, testy zakresowe, trzy kompilacje i porównanie aux/toc, artefakty PDF/logów, osobne zadanie sprawdzające globalny styl listings. Push na gałęzi integracyjnej powinien uruchomić workflow. Nie deklarowano wyniku, dopóki rzeczywisty przebieg nie zostanie odczytany. Routing i wspólne bramki do uzgodnienia z centralnym właścicielem; obecny zakres nie jest pełnym odbiorem aplikacji. Wspólne rejestry niezmienione; pełna kontrola archiwów otwarta.
