# Blok spektralny AL — pierwszy odczyt stabilizacyjny, sekcje 5–7

07.12.2026. Wejście: 98886f7409083a70aaffacfbcaa3ed9d85e21165. Odczyt wszystkich pięciu dowodów i rachunków w sekcjach 5–7. Sekcje 5–6 czyste; sekcja 7 z lokalną korektą notacji, wymaga ponownego odczytu. Sekcje 1–6 zachowane znak w znak.

- Ky Fan: sprawdzono nieujemność i górne ograniczenie wag, sumę k, tożsamość z odejmowaniem lambda_k, poprawność dla ujemnych i powtarzających się wartości własnych, maksimum i minimum uzyskane z -T, przypadki skrajne, identyfikację śladu U*AU z sumą form. Bez koniecznych korekt.
- Minimax osobliwy: A*A jest samosprzężona i ma wymiar n, k<=min(m,n) jest dopuszczalny; wszystkie ekstrema są osiągane i pierwiastek zachowuje ich kolejność, również przy wartości zero. Dla sumy przecięcie ma wymiar co najmniej n-k+1; dla iloczynu F jest liniowe, iloraz ma wymiar i-1, a jądro jest odpowiednio duże bez założenia iniektywności B. Nierówności poprawne dla obu ciał i rozmiarów prostokątnych. Bez koniecznych korekt.
- Von Neumann: poprawne sprzężenia, Bessel dla niepełnych układów, kontrola obu sum wag, tożsamość z b_k i jej znak, teleskopowanie z a_{p+1}=0, przypadki p=0 i osiągalność. W wykładzie wagi alpha_j,beta_j wprowadzono dopiero po wzorze, w którym występowały; przesunięto ich definicje przed użycie, doprecyzowano ustalony j w Cauchy–Schwarzu oraz jawnie dopuszczono m,n=0. Nie zmieniono tezy ani żadnej nierówności; ostrożnie nie zaliczamy jeszcze czystej stabilizacji sekcji 7.

Zachowano wszystkie 20 etykiet i kolejność odsyłaczy. Sprawdzono 15 różnych celów odsyłaczy sekcji 5–7 (11 zewnętrznych i 4 wewnętrzne). Wszystkie 10 zależności całego szkicu mają bloby zgodne z audytem naprawczym oraz aktualne E3/DG-01:
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: 8a6f013ac7452532378293eb6fc01029806e424b
- chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
- chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
- chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex: c075855bcf6add675869b2af83c5b8c16e26f6ca
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex: a46d4d5447752bef389a711697654c8de3bd95e0
- chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex: 171edf2ced4448e5c4c00f9c111edaaa930e51bc
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 55a2b5051fed1a4153523e5d5654a546fde466e1

## Pomocnicza kontrola wykonana w tej sesji

Uruchomiono NumPy z ziarnem 20261207, tolerancją bezwzględną 1e-10. R/C, macierze losowe, zerowe, rzędu co najwyżej jeden. Ky Fan dla n=1..6 i wszystkich k; macierze m,n=0..5, w iloczynach r=1..5. Wyniki liczone jako pojedyncze wywołania asercji:
- oszacowania Ky Fana: 378/378,
- osiąganie ekstremów Ky Fana: 126/126,
- nierówność von Neumanna: 216/216,
- ekstrema minimaksowe na podprzestrzeniach SVD: 330/330,
- pomocnicze sumy częściowe w dowodzie von Neumanna: 330/330,
- nierówności dla sumy: 630/630,
- nierówności dla iloczynu: 2352/2352.
Razem 4362/4362 PASS. To testy pomocnicze, nie dowód ani pełne CI. Nie ponawiano testów sekcji 1–4.

Pierwsza czysta stabilizacja 6/7 sekcji i 9/10 dowodów, druga 0/7, sceptyczna 0/7. Brak nowych przykładów, integracji, formalnych E3/DG-01 i CI/PDF. Następnie ponowny odczyt sekcji 7 i drugi odczyt sekcji 1–4 (partia pięciu sekcji). Globalna inwentaryzacja nadal otwarta.
