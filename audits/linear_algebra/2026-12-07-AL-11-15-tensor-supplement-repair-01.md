# AL-11/15 — wspólny audyt naprawczy uzupełnień tensorowych (07.12.2026)

Migawka d195a9afc2c423287e55c436e9239da3035e56cd. Szkice wejściowe AL-11 6d77a1cee62e7d0af7d6f21c893821bad22c9e56, AL-15 ea2db44593b4ed6b2702827d58b7c53cda89372d. Zależności: AL-11 ce18ca718b03e5169c2f6720b5026a0aec1012af, AL-15 55a2b5051fed1a4153523e5d5654a546fde466e1, AL-10 91f14ea934623c83a80989c2553ced96b55fa759, AL-12 171edf2ced4448e5c4c00f9c111edaaa930e51bc.

## Odczyt 5/5 dowodów
1. AL-11, rozkład drugiej potęgi: uściślono kanoniczny izomorfizm jako parę naturalnych map ilorazowych. Sprawdzono sumę rzutowań, zerowanie obu iloczynów, obrazy jako jądra oraz trywialny przekrój. Przy char K=2 i V≠0 tensor v⊗v jest niezerowy i leży w obu jądrach; nie wolno wówczas dzielić przez 2. Rozkład nie jest twierdzeniem o wyższych potęgach. Nie wymaga skończonego wymiaru.
2. AL-15, iloczyn skalarny: doprecyzowano argumenty funkcji h jako tensory, półtoraliniowość i hermitowskość zgodnie z konwencją AL-12; jawne rozdzielenie sumy na tensorach prostych. Dodatnia określoność wynika z jednoznaczności współrzędnych. Rozpiętość przez tensory proste daje jednoznaczność i niezależność od bazy. Przypadek zerowego wymiaru objęty definicją.
3. AL-15, Schmidt: dopisano jawne założenia i unitarność sprzężonej macierzy V, uzasadniono uporządkowanie przekątnej w odwrotnym przejściu do SVD i przypadek zerowego tensora. Współczynniki U_ai razy sprzężone V_bi są poprawne dla iloczynu dwuliniowego. Rząd pochodzi z AL-10, lista dodatnia z jednoznaczności SVD, norma z ortonormalności tensorów. Nie twierdzimy, że wektory Schmidta są jednoznaczne.
4. AL-15, wartości osobliwe Kroneckera: sprawdzono sprzężoną transpozycję, iloczyn macierzy Grama, leksykograficzne utożsamienie przestrzeni i pełną bazę wektorów własnych. Jawne uzasadnienie krotności (również zbieżnych iloczynów), ograniczenia liczby dodatnich wartości przez mp i nq oraz dopełnienia do min(mp,nq). Gdy którykolwiek wymiar jest zerowy, min(mp,nq)=0.
5. AL-15, normy: sprawdzono maksimum dodatnich iloczynów dla dwóch niezerowych czynników, sumę kwadratów i nieujemne pierwiastki; doprecyzowano zakres sum, także gdy lista jest pusta. Korzystamy z istniejącej własności SVD, nie powtarzamy jej dowodu.

## Kontrola strukturalna
Wirtualna integracja: AL-11 bezpośrednio przed podsumowaniem, AL-15 po całej sekcji SVD i przed najlepszym przybliżeniem. 7 nowych etykiet, 11 różnych celów odsyłaczy, brak lokalnych kolizji, brak nierozwiązanych i wyprzedzających odsyłaczy w sprawdzanym zakresie; bilans środowisk obu szkiców PASS. Nie jest to globalna kontrola resolvera ani kompilacja.

Audyt naprawczy 5/5 dowodów zakończony. Wszystkie wymagają dwóch odczytów stabilizacyjnych i sceptycznego odbioru. Przykładów nie dodano ani nie przeliczano. Aktywne rozdziały, manifesty i formalne E3/DG-01 niezmienione; CI/PDF nie uruchamiano.
