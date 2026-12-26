# AM2-29–31 — częściowy odbiór interaktywny (04.12.2026)

Odczytano aktualne źródła, zgodne z reviewed_blob. Lokalnie odtworzono sześć listingów w Pythonie/Plotly 6.5.2 z asercjami. Wszystkie wygenerowały HTML. Test Chromium/Playwright przez osadzenie HTML. WebGL niedostępny.

- AM2-29 (7ae6e234a5474244f9f2dcf4d6830d974758027a): am2_29_lebesgue.html: dla N=2,4,8,16 sprawdzono pokrycie kwadratu przez wielokąty (suma pól 1), ograniczenia wartości x+y oraz sumy 1/2, 7/12, 5/8, 31/48, zgodne z 2/3-1/(3N). am2_26_layers.html: 20 wysokości przekroju, pola (1-t)^2.
- AM2-30 (4e60dc6a42f34cdd53c31aff96609a19524c2439): am2_30_sections.html: dla wszystkich 42 stanów pole z triangulacji zgodne z 1+t lub 1/2+2t. am2_30_jacobian.html: sześć zdarzeń input, pola z wzoru wielokątowego: pole wyjściowe 4h², stosunek pól u; tytuł aktualizuje się, brak pageerror. am2_30_curvilinear_cells.html: dla siedmiu rozmiarów i dwóch układów współrzędnych poprawne indeksy trójkątów i skończone współrzędne siatki.
- AM2-31 (9ddeadbd7d41180afb6870fb2cc45726fae98f35): am2_27_tubes.html: objętości prostopadłościennych otoczeń dla 10 promieni i trzech kowymiarów zgodne z 8r^m.

Test wywołań Plotly.update dla pięciu wykresów 3D: łącznie 16 wybranych stanów (3+3+4+3+3), prawidłowe liczby widocznych śladów. Każdy stan jednak zgłaszał przy aktualizacji wyjątek 'container is not an object'; także próba z argumentem 'title.text' nie przywróciła tytułu. Brak nieprzechwyconych pageerror. Nie ustalono przyczyny wyjątku. Nie przypisujemy go jednoznacznie źródłom ani WebGL. Kontrola tytułów i fizycznego renderowania wymaga ponownego testu w środowisku z działającym WebGL. Dwuwymiarowy wykres jakobianu działał w izolowanym HTML, bez testu integracji czytnika.

Bez zmian TeX. Formalne E3 pozostaje otwarte. Nie powtarzano audytu matematycznego przykładów ani PDF.
