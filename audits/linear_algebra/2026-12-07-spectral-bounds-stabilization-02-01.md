# Blok spektralny AL — domknięcie pierwszej stabilizacji i drugi odczyt sekcji 1–4

07.12.2026. Źródło: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob ab6e36514a5dbdd9e61a093b33fde9bee654cdbc. Partia pięciu sekcji: 7 (pierwszy czysty odczyt po korekcie) oraz 1–4 (drugi czysty odczyt). Odczyt sześciu dowodów i związanych z nimi definicji, rachunków i przypadków brzegowych. Bez koniecznych korekt.

## Sekcja 7 — pierwszy czysty odczyt

Sprawdzono poprzednią korektę: m,n>=0 w hipotezach; alpha_j i beta_j mają definicje po ustaleniu k, przed ich użyciem, z zakresem j=1,...,p. Zastosowanie Cauchy'ego–Schwarza dotyczy ustalonego j i dwóch rzeczywistych wektorów w C^k. Nie wymaga pełności układów osobliwych. Dla p=0 odrębnie sprawdzono m=0 (puste sumy w elementach iloczynu) i n=0 (pusty ślad). Przy p>0 składniki śladu a_i u_i*Bv_i mają prawidłowe wymiary, ponieważ u_i w K^m, v_i w K^n. Wagi w_j są w [0,1] i mają sumę <=k dzięki dwóm zastosowaniom Bessela w obu przestrzeniach. Ponowne rozwinięcie prawej strony tożsamości z b_k daje dokładnie różnicę sum; człon b_k(k-suma wag) ma właściwy znak także dla zerowych wartości osobliwych. Teleskopowanie a_k-a_{k+1} z a_{p+1}=0 zachowuje kierunek oszacowania. Osiągalność dla obu list zapewniają prostokątne macierze diagonalne o zgodnych wymiarach; argument obejmuje wielokrotności i zera. Pierwsza stabilizacja zaliczona.

## Sekcje 1–4 — drugi odczyt

1. Courant–Fischer: sprawdzono, że kompresja jest liniowa i samosprzężona względem ograniczonego iloczynu skalarnego, nawet gdy podprzestrzeń nie jest niezmiennicza. W obu wzorach ekstrema wewnętrzne istnieją dzięki twierdzeniu Rayleigha na niezerowej kompresji. Dla dowolnego M wymiaru k przecięcie z F_k ma wymiar co najmniej 1, a dla M wymiaru n-k+1 analogicznie z E_k. Średnia ważona rzeczywistych wartości własnych ogranicza iloraz także dla ujemnych wartości. E_k i F_k osiągają właściwe ekstrema; nie wymaga się jednoznaczności tych podprzestrzeni. Przypadki k=1,n i wartości wielokrotne są objęte dowodem.
2. Weyl: zweryfikowano rozróżnienie k=i+j-1 (górne oszacowanie przez min–max) i k=i+j-n (dolne przez max–min) oraz dodatniość wymiarów wybranych podprzestrzeni. Addytywność sprzężenia zapewnia samosprzężoność sumy. Wniosek: i=k,j=1 daje górne, i=k,j=n dolne oszacowanie; nieujemność lambda_n(B) wynika z dodatniej półokreśloności. Nie zakłada się przemienności A,B.
3. Cauchy: sprawdzono oba kierunki nierówności przy ograniczaniu rodzin podprzestrzeni; m-k+1 odpowiada dokładnie indeksowi k+n-m. Identyfikacja kompresji z główną podmacierzą w bazie współrzędnych nie wymaga niezmienniczości M. Dla m=n równość, m=0 brak indeksów, m=n-1 klasyczna postać z następną wartością własną. Hipoteza hermitowskości zachowana.
4. Gerszgorin: maksymalna współrzędna wektora własnego ma dodatni moduł, można przez niego dzielić. Nie użyto diagonalizowalności ani rzeczywistości widma. Wersja kolumnowa wynika z transpozycji, nie sprzężonej transpozycji: wielomian charakterystyczny jest identyczny także nad C. Zerowy promień, n=1 i n=0 rozliczone. Odsyłacze do transpozycji i wyznacznika odpowiadają użytym własnościom.

Druga stabilizacja sekcji 1–4 zaliczona. Sekcje 1–6 są znak w znak identyczne z wersją odczytaną przed poprzednią lokalną korektą sekcji 7 (blob 98886f7409083a70aaffacfbcaa3ed9d85e21165); bieżące źródło zgodne z commit 940c187. Pierwsze stabilizacje sekcji 1–6 zachowane.

## Kontrola zależności i struktury

29 różnych celów odsyłaczy badanego zakresu, 35/35 całego szkicu rozwiązanych lokalnie. 20 unikatowych etykiet, środowiska poprawnie zagnieżdżone. Wszystkie 10 zależności zachowuje bloby z poprzedniego audytu i aktualne wpisy DG-01 oraz E3:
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

Nie uruchamiano ponownie regresji numerycznych ani kompilacji; niniejszy raport dotyczy odczytu matematycznego i faktycznie przeprowadzonej kontroli źródła, nie nowej bramki CI. Brak nowych przykładów (0 bloków przyklad w szkicu, wcześniejsze propozycje pozostają niezatwierdzone). Pełna inwentaryzacja poza zakresem celowanym otwarta.

## Stan

Pierwsza stabilizacja: 7/7 sekcji, 10/10 dowodów. Druga stabilizacja: 4/7 sekcji, 5/10 dowodów. Sceptyczny odbiór: 0/7. TeX bez zmian. Następnie drugi odczyt sekcji 5–7 i sceptyczny odbiór sekcji 1–4 (w osobnych etapach, z zachowaniem 2+1). Bez integracji, CI/PDF i formalnych statusów.
