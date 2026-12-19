# AL-27 — przygotowanie i audyt naprawczy przykładów

07.12.2026. Użytkownik zatwierdził trzy propozycje zbiorcze poleceniem kontynuacji. Szkic: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex. Wejście ab6e36514a5dbdd9e61a093b33fde9bee654cdbc; po dodaniu 66cb588540b6766e2e2e6b0fd3342080dafcd2ce; po lokalnej korekcie ab83e16ad544f2b8a1919ad5ec77c7f95456f139.

## Zakres odczytu
- ex:lin-spectral-hermitian (koniec sekcji 5): realna macierz symetryczna o widmie 3,1,-1, perturbacja rzędu jeden D=diag(1,0,0), nieprzemienność. Sprawdzono bazę ortonormalną i iloraz Rayleigha, oba ekstrema k=2, dodatnią półokreśloność D, przedziały Weyla oraz dokładne pierwiastki (5±sqrt(5))/2 i -1. Kompresja do span(e1,e3) nie jest ograniczeniem do podprzestrzeni niezmienniczej; jej widmo 2,-1 spełnia obie nierówności przeplatania. Ekstrema Ky Fana 4 i 0 oraz wartość pośrednia 1 poprawne.
- ex:lin-spectral-gershgorin (sekcja 4): macierz nietrójkątna z zespolonymi elementami, promienie wierszowe 2,1,1 i kolumnowe 1,3,0. Zredukowano koła współśrodkowe, obliczono przecięcie sum korzystając z odległości sqrt(17)>4. Widmo 5,1+i±sqrt(2) mieści się w przecięciu. Nie użyto twierdzenia o liczbie wartości własnych w składowych.
- ex:lin-spectral-rectangular (sekcja 7): macierze 2x3 rzędu jeden, wartości osobliwe obu (2,0), minimaks z jądrem wymiaru dwa. Suma ma rząd dwa, wartości 2±sqrt(2); sprawdzono trzy dopuszczalne pary indeksów. Iloczyn AB* jest 2x2, wartości 2sqrt(2),0, trzy pary indeksów. Ślad A*B=2, ograniczenie 4; korekta językowa „ostra” → „ścisła”, bez zmiany rachunku. Uaktualniono komentarz końcowy szkicu.

## Kontrole
Faktycznie wykonano 16 asercji SymPy: widma A, A+D, D, nieprzemienność, kompresja, widmo C, dwa zestawy promieni, rzędy obu macierzy prostokątnych, ich kwadraty wartości osobliwych, kwadraty wartości osobliwych sumy i iloczynu, ślad i rząd sumy. 16/16 PASS. Rachunki symboliczne są kontrolą pomocniczą, nie pełnym CI.
Programowe porównanie: po wyjęciu trzech nowych środowisk i cofnięciu zmiany komentarza końcowego odzyskano dokładnie poprzednie źródło, bez zmian pozostałych dowodów. 23 unikatowe etykiety, 10 dowodów, 3 przykłady, 41 różnych celów odsyłaczy (35 poprzednich, 6 nowych wewnętrznych, wszystkie sześć istnieje); zagnieżdżenie środowisk sprawdzono. Zależności: 10/10 zgodnych blobów i bieżących E3/DG-01. Zachowano dowody wcześniejszego odbioru niezmienionego zakresu, bez powtarzania audytów. Audyt naprawczy przykładów 3/3, stabilizacja 0/2 i sceptyczny odbiór 0/3.

Bez integracji, CI/PDF i formalnych statusów. Pozostałe źródła Biblioteki poza 110 uprzednio sprawdzonymi pozostają otwarte. Następnie odrębna pierwsza stabilizacja wszystkich trzech przykładów, druga stabilizacja i sceptyczny odbiór, po czym integracja.
