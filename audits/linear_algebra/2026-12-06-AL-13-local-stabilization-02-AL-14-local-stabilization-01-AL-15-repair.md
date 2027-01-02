# AL-13–15 — stabilizacja lokalna i audyt naprawczy, 06.12.2026

Stan odczytu a4e2323871fe816adb911490ba145e3583de8500. Przydział AL-13–16 i rejestry sprawdzone.

## AL-13 — druga czysta stabilizacja lokalna

Blob 48253fcdc3dfc896d2279d3746019ad9760b7327 bez zmian. Ponownie odczytano kompletne jednostki obejmujące 15 korekt. Sprzężona transpozycja i addytywność w pierwszym argumencie; jednoznaczność rozkładu, wymiar, rzut na prostą (mianownik dodatni i konwencja liniowości), rzut na dopełnienie; norma 1 w wizualizacji, ortogonalizacja i tolerancja; rzut nieortogonalny, obliczenie B*B=2, obie implikacje równań normalnych, regresja (7/6,1/2 i norma² reszty 1/6), rozwiązanie minimalnej normy dla rzędu jeden. Nie stwierdzono usterek w poprawionych jednostkach. AL-09 i AL-12 bez zmian, FA-13 blob a929412e3ed8784163d6fd3101c468d518a836a3 zgodny. 2/2 dla dotkniętego zakresu; odrębny sceptyczny odbiór pozostaje otwarty.

## AL-14 — pierwsza czysta stabilizacja lokalna

Blob bee81195df7b4f31eac0b4a1c75628bf0e68d3d7 bez zmian. Odczytano jednostki obejmujące 17 korekt: krotność przez podzielność, znak wyznacznika także w char 2 i n=0, niezależność liniową przez c_jv_j, rachunek AP=PD, kompresję Schura i przeciwdziedzinę rzutu, rachunki wektorów własnych H (obie normy 1, iloczyn 0), niemożliwość rzeczywistej diagonalizacji H przez rzeczywistą macierz, indukcję rzeczywistą z bazą n=0, wielomian A_t i warunek det(v,A_tv)=0, definicję P_lambda, maksimum ilorazu Rayleigha, język supremum, flagę, izomorfizm ilorazu i wymiar dopełnienia. AL-12 i AL-13 zgodne; OP-14 odsyłacz tematyczny. Bez nowych usterek; 1/2 dla poprawionego zakresu, wcześniejsze odczyty niezmienionych jednostek zachowane. Nie uruchamiano listingów.

## AL-15 — odczyt naprawczy

6d00c264adda00c12637e36a59872c74961d190c → ab3a17b92a9112c0c22ed5c56bc3b52e0c2d41fb. Historyczny blob 5a17f877bf3639cebc33ca95c202aca4498bd6c9 i raporty re_audit_from_ch12/15_iteration_02 oraz 03 z 22.11.2026 wykorzystano dla niezmienionych jednostek. Odczytano bieżące źródło: 13 dowodów, 7 przykładów, 2 wizualizacje i uwagi.
- LU/LDU: dopełnienie Schura, wiodące minory, indukcja i jednoznaczność, puste macierze. PLU: oba przypadki kolumny, permutacje i rachunek blokowy. Przykłady LU i pivot, uwaga o układach.
- Cholesky: hermitowskość i dodatniość Schura, konstrukcja oraz dodatnia przekątna, jednoznaczność, przykład zespolony i uwaga półokreślona.
- QR: indukcyjna ortogonalizacja, krok zerowy, pełny rozkład, dodatniość przekątnej i jednoznaczność; przykład 3x2 i wizualizacja rzędu 1/2. Householder: faza, niezerowość wektora, normy i działanie.
- SVD: widmo A*A, rząd, ortonormalne bazy, dodatnie wartości osobliwe, puste wymiary, przykład prostokątny, wizualizacja elipsy i odcinka; normy i jądro. Eckart–Young: oszacowanie na przecięciu jąder, norma Frobeniusa przez rzut i Bessela, monotoniczność, przypadki k=0 i k>=r.
- Pseudoodwrotność: cztery równania, obrazy/jądra rzutów, jednoznaczność przez najmniejszą normę, przykład rzędu 1. Dodatni pierwiastek i rozkład biegunowy: wspólna baza własna, macierz częściowej izometrii, obrazy i jądra, jednoznaczność oraz rozszerzenie przy osobliwości.
- Korekty (24): LU: rozmiar bloku; przykład LU; PLU: zerowa kolumna; układy trójkątne; Cholesky: dodatniość Schura; uwaga Cholesky: doprecyzowanie czynnika; QR: ortogonalność reszty; QR: równość rozpiętości; QR: zakończenie jednoznaczności; przykład QR; wizualizacja QR; Householder: niezerowość v; Householder: rachunek normy; SVD: nieujemność widma; wizualizacja SVD; SVD: obraz i jądro; Frobenius: zakres rzeczywisty i zespolony; Eckart–Young: SVD reszty; Eckart–Young: norma Frobeniusa; pseudoodwrotność: właściwy odsyłacz; przykład pseudoodwrotności; biegunowy: definicja E; uwaga biegunowy: odwracalność; uwaga biegunowy: konstrukcja rozszerzenia.
- Zachowano 40 etykiet, wszystkie listingi bajtowo oraz zagnieżdżenie środowisk. 19 różnych poprzednich celów ref istnieje (AL-13 48253fcdc3dfc896d2279d3746019ad9760b7327, AL-14 bee81195df7b4f31eac0b4a1c75628bf0e68d3d7 i lokalne); nowe odsyłacze wskazują istniejące wyniki. OP-03 thm:op03-polar, blob 1cef580f04a5ffa42a3daa4572d585e996e306f3, potwierdzono przestrzeń końcową jako domknięcie obrazu. Odsyłacz tematyczny.
- Zmieniony zakres 0/2. Nie dodawano nowych przykładów ani wyników. Nie wykonywano listingów, testów, generatora manifestu ani kompilacji/PDF. AL-16 niezmieniony; rewalidacja pozostaje otwarta.

## Dalej

Sceptyczny odbiór AL-13, druga lokalna stabilizacja AL-14, pierwsza AL-15 oraz rewalidacja AL-16. Formalne E3/DG-01 12/25.
