# Blok spektralny AL — pierwszy odczyt stabilizacyjny, sekcje 1–4

Data: 07.12.2026. Źródło: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob 98886f7409083a70aaffacfbcaa3ed9d85e21165. Sekcje 1–4 identyczne znak w znak z wersją po naprawie, blob a8f8366d97171b0982553dbbe74e99635244a99f (commit dab79d0). Odczyt bez koniecznej korekty; pierwsza stabilizacja tylko badanego zakresu, nie pełne 2+1.

## Pokrycie i ustalenia

- Sekcja 1, definicja kompresji i dowód Couranta–Fischera: dodatni mianownik i jednorodność ilorazu przy rzeczywistych i zespolonych skalarach; zgodna konwencja liniowości drugiego argumentu. Kompresja jest liniowa i samosprzężona przy T=T*, bo reszty rzutów należą do dopełnienia ortogonalnego. Wewnętrzne ekstrema wynikają z twierdzenia o ilorazie Rayleigha na niezerowej podprzestrzeni. Zweryfikowano oba przecięcia z E_k i F_k, rachunek wymiarów, kierunki ograniczeń, osiąganie ekstremów i przypadki k=1,n oraz wielokrotnych i zerowych wartości własnych. Nie jest potrzebna zwartość grassmannianu.
- Sekcja 2, nierówności Weyla i wniosek: przy i+j-1<=n przecięcie dolnych przestrzeni własnych ma wymiar co najmniej n-k+1; przy i+j-n>=1 przecięcie górnych ma wymiar co najmniej k. Niezależne bazy własne wystarczają; nie użyto przemienności. Dla i=k,j=1 uzyskuje się górne, dla i=k,j=n dolne oszacowanie, a nieujemność najmniejszej wartości własnej B daje monotoniczność przy dodatniej półokreśloności. Wymiar n=1 i oba skrajne indeksy dopuszczalne.
- Sekcja 3, przeplatanie Cauchy'ego: kompresja na M ma ten sam iloraz; maksimum po rodzinie ograniczonej do M nie przewyższa maksimum po rodzinie w V, minimum nie jest mniejsze. Indeks k+n-m jest dopuszczalny i odpowiada wymiarowi m-k+1. Sprawdzono m=n, brak indeksów dla m=0, hermitowskość głównej podmacierzy i jej identyfikację z macierzą kompresji w uporządkowanej bazie współrzędnych.
- Sekcja 4, koła Gerszgorina: dla dowolnego wektora własnego istnieje współrzędna o dodatnim maksymalnym module. Nierówność trójkąta daje promień wierszowy; transpozycja zachowuje wielomian charakterystyczny przez AL-04 i AL-06, niezależnie od diagonalizowalności. Wersja kolumnowa poprawna także dla macierzy zespolonych; promień zerowy, n=1 oraz n=0 poprawnie rozliczone.

Przeczytano wszystkie 5 dowodów, 4 sekcje oraz definicje i rachunki w tekście. Bez nowych przykładów; zgoda na proponowane przykłady pozostaje otwarta. Zweryfikowano 24 różne cele odsyłaczy (20 zewnętrznych, 4 wewnętrzne). Wszystkie 7 zależności zachowuje bloby z audytu naprawczego oraz ma zgodne formalne wpisy DG-01 i E3:
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: 8a6f013ac7452532378293eb6fc01029806e424b
- chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
- chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex: c075855bcf6add675869b2af83c5b8c16e26f6ca
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex: 171edf2ced4448e5c4c00f9c111edaaa930e51bc
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7

## Pomocnicza kontrola numeryczna wykonana w tej sesji

NumPy, seed 20261207, wymiary 1–8, po 8 losowań dla każdego wymiaru i obu ciał R/C, tolerancja bezwzględna 1e-10. Włączono macierz zerową, skalarną, diagonalną i niediagonalizowalny blok Jordana. Sprawdzono ekstrema na górnych i dolnych podprzestrzeniach własnych, obie nierówności Weyla dla wszystkich dopuszczalnych par indeksów, kompresje do ortonormalnych układów wszystkich dodatnich wymiarów oraz przynależność do sum kół wierszowych i kolumnowych.

- Courant–Fischer: 1152/1152.
- Weyl: 3840/3840.
- Przeplatanie: 576/576 (jedna kontrola całego widma na kompresję).
- Gerszgorin: 1152/1152.
- Razem: 6720/6720.

Wyniki są niezależną kontrolą pomocniczą, nie dowodem twierdzeń ani formalnym CI. Nie powtarzano pozostałych wcześniejszych regresji, nie zaliczano ich na podstawie samych deklaracji z raportów.

## Stan

Pierwsza stabilizacja 4/7 sekcji i 5/10 dowodów, druga i sceptyczny odbiór jeszcze otwarte. TeX niezmieniony. Brak integracji, kompilacji, formalnych E3/DG-01 dla szkicu. Globalna inwentaryzacja zależności nadal otwarta. Następnie pierwszy odczyt sekcji 5–7 i drugi odczyt sekcji 1–4.
