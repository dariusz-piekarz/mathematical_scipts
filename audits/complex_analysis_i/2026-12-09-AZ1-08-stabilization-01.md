# AZ1-08 — pierwsza czysta stabilizacja teorii

Wejście: 0109f48be8815857b0c3dee89591622ea989f624, gałąź az1-integration-2026-12-08. Źródło drafts/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex, blob ef92fab91e4c586a2c6f4d2b47a7015d13536905. Odczyt wszystkich czterech sekcji po repair-01 i repair-02, bez zmian źródła.

| Grupa | R3 | S3 | Wynik i uzasadnienie odczytu |
|---|---|---|---|
| Wstęp i konwencje | PASS | PASS | Metryka d_C z typem i wzorem, O(U) z ustaloną dziedziną; otwarte koła i dodatnia orientacja odziedziczone. |
| az1:thm:cauchy-integral-disk | PASS | PASS | Skończone podpokrycie kół z podwojonym promieniem daje dodatnie eta; dla v poza domkniętym kołem rzut promieniowy ma niezerowy mianownik i leży w kole. Ciągłość g_z w z wynika z definicji pochodnej; poza z reguła ilorazu. Odczyt AZ1-06 potwierdza dopuszczalność jednego punktu wyjątkowego; AZ1-05 daje 2πi dla |z-c|<r. Brak użycia wyższych pochodnych. |
| Uwaga brzegowa | PASS | PASS | Nie stosuje się wzoru wewnętrznego na brzegu, gdzie jądro jest nieokreślone. Bez twierdzeń o wartości głównej. |
| az1:thm:cauchy-kernel-derivative | PASS | PASS | Niepusty zwarty ślad z definicji drogi; delta dodatnie, dla |h|≤delta/2 mianowniki oddalone od zera. B-A=h; rozkład różnicy potęg po podzieleniu przez A^m B^m daje dokładnie sumę w Q, znak dodatni. Q(ζ,0)=m/(ζ-z)^{m+1}. Jednostajna ciągłość na zwartym iloczynie daje granicę maksimum; ML z AZ1-05 oraz skończoność długości przez AM2-35 domykają iloraz. Także L=0 i M=0. |
| Notacja pochodnych wyższych | PASS | PASS | Rekurencja zaczyna się od F, kolejna pochodna tylko przy istnieniu poprzedniej i jej różniczkowalności. |
| az1:cor:cauchy-kernel-higher-derivatives | PASS | PASS | n=0 i 0!=1; krok indukcyjny mnoży n! przez n+1, holomorficzność każdego I_m wynika z poprzedniego twierdzenia. |
| az1:thm:cauchy-higher-derivatives | PASS | PASS | Równość ograniczeń f i I_1/(2πi) na kole. Otwarte otoczenia umożliwiają indukcję globalnego istnienia pochodnych przez lokalność; wzór na każdym dopuszczalnym kole. Puste U rozliczone. |
| Uwaga o regularności | PASS | PASS | Ciągłość f′ jest konsekwencją, a nie przesłanką lokalnego twierdzenia Goursata. |
| az1:cor:holomorphic-real-smooth | PASS | PASS | Rzeczywista różniczka G_n ma postać mnożenia przez f^{(n+1)}; pochodne cząstkowe x,y dają G_{n+1}, iG_{n+1}. Iteracje w dowolnym porządku są ciągłe; AM2-17 ma właściwe kryterium C^m dla odwzorowania rzeczywistego. |
| az1:cor:cauchy-mean-value | PASS | PASS | Dodatnia parametryzacja, r>0, dzielenie przez re^{it} dopuszczalne. Skrócenie i daje 1/(2π); AM1-30 pozwala zmienić wartości na końcach przedziału, składowo. |
| az1:thm:cauchy-estimates | PASS | PASS | Maksimum skończone na niepustym zwartym okręgu, |ζ-c|=r, długość 2πr; współczynnik n!/(2π) i r^{n+1} dają n!M_r/r^n. n=0 i M_r=0 dopuszczalne. |
| az1:cor:cauchy-estimates-open-disk | PASS | PASS | Koła domknięte z r<R mieszczą się w dziedzinie; r_j→R od dołu, granica nierówności przy stałej lewej stronie. Nie potrzeba wartości f na brzegu. |
| Zapowiedź Liouville'a | PASS | PASS | Wyłącznie zapowiedź zastosowania, nie przesłanka. |
| az1:thm:morera | PASS | PASS | Ciągłość ograniczenia i zerowanie całek po trójkątach w dowolnym lokalnym kole. AZ1-06 star-triangle-primitive daje holomorficzną F; holomorficzność F′ wynika z już dowiedzionego wzoru dla pochodnych. Nie zakłada się holomorficzności f. U puste rozliczone. |
| az1:cor:holomorphic-local-characterization | PASS | PASS | AZ1-06 local-primitive obowiązuje na każdym dopuszczalnym kole; (2)→(1) przez regularność pochodnej; Goursat daje (1)→(3), Morera daje (3)→(1). Wspólna ciągłość i przypadek pusty jawne. |
| Ograniczenie lokalności | PASS | PASS | AZ1-05 reciprocal-no-primitive obejmuje c=0, r=0, R=+∞; reguła ilorazu daje holomorficzność 1/z. Historyczny kontrprzykład, bez nowego rachunku. |
| Zapowiedź analityczności | PASS | PASS | Brak użycia przyszłego wyniku. |

Kontrola statyczna wykonana na źródle: 11/11 unikatowych etykiet, 10 dowodów, 13/13 lokalnych i 26/26 kwalifikowanych wystąpień odsyłaczy, wszystkie cele znalezione w odpowiednich plikach; stos środowisk pusty po odczycie, brak błędów zagnieżdżenia. Sprawdzono rzeczywiste wypowiedzi kryteriów AZ1-05/06 i AM1-30/AM2-17/AM2-35.

Bloby zależności na wejściu: AZ1-01 a896caa7abb4b44ff4c91e52df44242587f041d0; AZ1-02 2a1e7ab32ac47d7ae64154c3df928e2839df4717; AZ1-03 9e0273918d6c218e0bdf3e3dd0b4a5f321543bf5; AZ1-05 33a89d47427f9b8eb25141b7b898d630dbdea65a; AZ1-06 68c16ad379255f512c872928efc2983a196a2b26; AM1-30 7e8832a7597bcdcaaddbc15163292db7c4708b11; AM2-17 5507706c575403165fc160a952ad7afb9d95403a; AM2-35 6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e. Trzy zależności AM identyczne na sprawdzonym ITER6 4cc7f81c20061d34cc28651bde2f19c6b51925d3.

Wynik: pierwsza czysta stabilizacja 17/17, bez nowych defektów, R3/S3 PASS w odczytanym zakresie. Nie zmieniano TeX. Brak nowych przykładów; pełne archiwa, wykonawczy resolver, druga stabilizacja i sceptyczny odbiór oraz formalne DK-01/E3/DG-01 i CI/PDF pozostają otwarte. Nie aktywowano rozdziału i nie zmieniano ITER6. Następnie drugi odrębny czysty odczyt 17 grup.
