# Blok spektralny AL — sceptyczny odbiór sekcji 1–4

07.12.2026. Odrębny odczyt po dwóch czystych stabilizacjach, obejmujący 4 sekcje, 5 dowodów i wszystkie związane definicje i rachunki. Bez koniecznych korekt.

Źródło: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob ab6e36514a5dbdd9e61a093b33fde9bee654cdbc. Wszystkie 10 zależności na odczytanym drzewie zgodne z audytem naprawczym oraz aktualnymi formalnymi wpisami E3 i DG-01:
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

## Próby zakwestionowania argumentów

- Courant–Fischer: sprawdzono przypadek przestrzeni wymiaru 1, powtarzające się i ujemne wartości własne, brak jednoznaczności optymalnych podprzestrzeni oraz niezmienniczość ilorazu względem skalarów zespolonych. Wewnętrzne ekstrema istnieją na kompresji, nawet jeżeli M nie jest niezmiennicza. Wymiarowe przecięcia nie są puste poza zerem i mają prawidłowy kierunek ograniczenia. Zewnętrzne ekstrema są osiągane na jawnie wskazanych E_k,F_k; nie potrzeba twierdzenia o zwartości przestrzeni podprzestrzeni.
- Weyl: próba odwrócenia indeksowania wykazuje, że dla uporządkowania malejącego górne ograniczenie ma indeks i+j-1 i korzysta z dolnych przestrzeni własnych, dolne i+j-n z górnych. Wymiary przecięć mają odpowiednie dolne granice. A i B nie muszą mieć wspólnej bazy własnej; liniowość ilorazu względem operatora wystarcza. Wniosek o dodatniej półokreśloności B obejmuje niepełny rząd i zera w widmie.
- Cauchy: niezmienniczość M nie jest hipotezą. Porównanie rodzin dopuszczalnych podprzestrzeni daje maksimum po mniejszej rodzinie nie większe, minimum nie mniejsze. Dolny indeks k+n-m jest dopuszczalny także przy m=1 lub m=n. Główna podmacierz reprezentuje kompresję dzięki ortonormalnej bazie standardowej; nie utożsamia się jej z dowolnym ograniczeniem operatora.
- Gerszgorin: argument działa dla macierzy niediagonalizowalnej i wartości własnych nierzeczywistych. Wybór współrzędnej maksymalnej daje dodatni mianownik także przy zerowych pozostałych współrzędnych. Transpozycja zachowuje wielomian charakterystyczny bez sprzężenia współczynników; stąd wersja kolumnowa ma te same środki, a nie środki sprzężone. Nie wyprowadza się nieudowodnionej tezy o liczbie wartości własnych w składowych sumy kół.

## Pomocnicza kontrola przypadków brzegowych wykonana w tej sesji

NumPy, tolerancja bezwzględna 1e-10. A=diag(4,-2,-2), v=(1,i,2), B=vv*, T=QAQ* z Q otrzymaną przez QR macierzy o wierszach (1,i,2), (2,1,-i), (i,2,1). Kontrola nieprzemienności A,B: 1; Weyl górna 6, dolna 6, monotoniczność przy dodatniej półokreśloności 3; osiąganie ekstremów Couranta–Fischera 3+3 na podprzestrzeniach własnych; przeplatanie dla kompresji T do pierwszych k współrzędnych 6. Gerszgorin: macierz trójkątna o wierszach (1+2i,3,4i),(0,1+2i,1),(0,0,-i), sprawdzono wszystkie trzy wartości własne w sumie kół wierszowych i kolumnowych, 6 asercji. Razem 34/34 PASS. Nie jest to dowód ani pełne CI. Przypadków tych nie dodano jako przykładów do TeX.

24/24 cele odsyłaczy sekcji 1–4 zgodne, bez ponawiania audytu kanonicznych zależności. Sceptyczny odbiór 4/7 sekcji, 5/10 dowodów. Brak nowych przykładów; poprzednie propozycje pozostają otwarte. Pełna inwentaryzacja aktywnych i archiwalnych źródeł poza zakresem celowanym, integracja, CI/PDF i formalne E3/DG-01 nadal otwarte. Następnie osobny sceptyczny odczyt sekcji 5–7.
