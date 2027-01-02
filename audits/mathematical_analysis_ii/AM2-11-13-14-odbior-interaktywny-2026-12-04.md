# AM2-11, AM2-13, AM2-14 — częściowy odbiór interaktywny (04.12.2026)

Odczytano aktualne źródła i porównano SHA z rejestrem audytów. Odtworzono listingi lokalnie z asercjami numerycznymi, pomijając fig.show(). Nazwy HTML zachowano zgodnie ze źródłami, także gdy odpowiadają dawnej numeracji.

| Rozdział | Blob | HTML | Generowanie | Numeryka |
|---|---|---|---|---|
| AM2-11 | e44d2457e289f3ddaf34a90d937859e61bdc5c70 | am2_36_geometric.html | PASS | PASS |
| AM2-13 | cd3fe237f86b4ee295d26e5e544212328cece406 | am2_11_paths.html | PASS | PASS |
| AM2-14 | 04b909f1f10cda3f02f86018c5e4cffa028f2434 | am2_12_direction.html | PASS | PASS |

- AM2-11: na siatce zespolonej sprawdzono sumy dla N=4,16,64 przez porównanie z bezpośrednim sumowaniem oraz wzór na resztę. Plotly zainicjalizował cztery ślady; programowe przełączenie widoczności N=4 poprawne.
- AM2-13: jedyny NaN na siatce odpowiada (0,0), moduł pozostałych wartości nie przekracza 1/2, obie gałęzie y=x² mają wartość 1/2, osobny znacznik w początku ma wartość 0. Zainicjalizowano cztery ślady.
- AM2-14: sprawdzono wszystkie 73 kierunki, wzór przekroju i centralny iloraz różnicowy, 366 śladów i 73 kroki suwaka. W Chromium programowo wyemitowano zdarzenie plotly_sliderchange dla kątów 0,90,135,180,270,360 stopni: za każdym razem oczekiwane sześć widocznych śladów (powierzchnia i pięć śladów stanu), prawidłowy indeks i tytuł z pochodną kierunkową. To test callbacku, nie fizycznego przeciągania suwaka.

Chromium headless/Playwright: brak pageerror dla trzech dokumentów. WebGL niedostępny, także po próbie flag ANGLE/SwiftShader. Wszystkie trzy dokumenty wyświetlają komunikat WebGL is not supported. Renderowanie 3D, obrót kamery, pełny test kontrolek i integracja czytnika pozostają niepotwierdzone. Nie przypisujemy formalnego E3. Bez zmian TeX.
