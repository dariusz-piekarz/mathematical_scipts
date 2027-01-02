# Podpisy mobilne wykresów poza AZ I (20.12.2026)

Baza: 3ed07b6cd789108b83791b9765982a459840a971. Zakres: pozostałe 25 wykresów z przyciętym tytułem lub podpisem w przeglądzie przy szerokości 412 px. Bez zmian TeX, kotwic, rejestracji, parametrów i mechanizmu podglądu.

- 16 samodzielnych zasobów HTML, jedno nakrycie AT-04 w trzech częściach oraz osiem wykresów z fabryk AM2 i RP. Dzielone są tytuły i opisy, które zawierały w jednym wierszu zarówno nazwę, jak i liczby. Pole, długość, objętość, przybliżenia całki, wymiary, prawdopodobieństwa i granice wariancji nadal są wyświetlane.
- Początkowe dane i dane klatek porównano między bazą a poprawką przez odczyt tablic Plotly. Skompresowane dane Kocha i Sierpińskiego nie były zmieniane; łamanie etykiet następuje po dekodowaniu, także w przyciskach wyboru etapu. Porównano 76 stanów danych fabryk, w tym powiązaną metodę Riemanna korzystającą ze wspólnej funkcji.
- Chromium: 75/75 widoków domyślnych przy 320, 412 i 1024 px; przy 320 px dodatkowo 63 próby kontrolek i 40 stanów wyznaczanych przez przyciski/suwaki archiwalne. Brak przyciętych tytułów i adnotacji w zmierzonym zakresie. Integracja: 25/25 otwarć i zamknięć rzeczywistym przyciskiem Reader w ramce przy szerokości strony 412 px, w tym otrzymanie trzech części nakrycia i wyświetlenie jako srcdoc.
- Testy test_reader_plot_assets, test_reader_plot_quality, test_az1_figure_views i git diff --check: PASS. Bez ponawiania PDF, globalnego CI i audytów matematycznych.
