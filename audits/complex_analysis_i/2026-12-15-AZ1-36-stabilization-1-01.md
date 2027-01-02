# AZ1-36 — pierwsza stabilizacja, sekcje 1–2

15.12.2026. Przydział: drafts/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex, gałąź az1-36-material-review-2026-12-15. Blob odczytany 97f1f06a7540cd10df342a6103613e60a4d14dc8. Plan ITER6 f519a795a9fc842bb2f1c353a92d48e2c81c7aa4. Odczyt pełnego tekstu sekcji 1–2 po naprawach; nie zmieniono źródła.

## R3 — niezależny odczyt matematyczny

1. az1:def:holomorphic-product — PASS. Definicja granicy lokalnie jednostajnej także na pustym i niespójnym U, jednoznaczność z granic punktowych; ogony jako przesunięte ciągi. Konwencja odrębna od zbieżności skalarnej AM2-05; w szczególności dopuszczenie zerowych wartości granicy nie jest sprzecznością.
2. az1:thm:holomorphic-product-normal — PASS (dowód). Dla ustalonego K ogony s_p maleją do zera, s_M<1/2, zatem skończony iloczyn szacowany przez s_p/(1-s_p). P_q ograniczone przez 2p_K(P_M) dla q>=M; różnica P_q-P_p przez 2p_K(P_M)s_p/(1-s_p). Nie dzielimy przez P_M. Punktowa zupełność C i przejście do granicy w nierówności dają jednostajność na każdym K, również przy p_K(P_M)=0. Holomorficzność z AZ1-11. Dla dowolnego c nowy K=domknięte koło, s_M<1/3; każdy czynnik n>M niezerowy, T_M istnieje przez zastosowanie części (i) do przesuniętego ciągu i |T_M-1|<1/2. Równość P=P_M T_M przez granicę punktową. Obie implikacje o zerach poprawne, M=0 i U puste rozliczone.
3. az1:cor:holomorphic-product-multiplicity — PASS (dowód). Obszar i nieidentyczna zerowość czynników wykluczają lokalną identyczną zerowość przez zasadę tożsamości. Wspólne koło dla skończonej liczby czynników; niezerowy ogon; suma wykładników. P nieidentycznie zerowy na niepustym przekłutym kole przed zastosowaniem nu_c(P). Wszystkie dalsze krotności zero, także przy M=0.
4. az1:def:weierstrass-primary-factor — PASS. Wielomian w wykładniku, p nieujemny całkowity, p=0 i pusta suma.
5. az1:lem:weierstrass-primary-estimate — PASS (dowód). E_p=(w-1)(-exp S_p) ma jedyne proste zero, E_p(0)=1. Tożsamość teleskopowa bez dzielenia przez 1-w, więc także w=1. Pochodna -w^p exp S_p, p=0 osobno. Na |u|<=1/2 mamy |S_p(u)|<=1, stąd |exp S_p(u)|<=e; całkowanie po odcinku t w, t w [0,1], daje e|w|^(p+1)/(p+1), w=0 rozliczony. Kontrakty drogi i funkcji pierwotnej spełnione.
6. az1:thm:canonical-product-convergence — PASS (dowód). a_n niezerowe, |a_n|->infty, dowolny K ograniczony przez R; od pewnego N argument z/a_n ma moduł <=1/2. Warunek szeregu dla tego R i skończony początek dają sumowalność półnorm. F(0)=1. Każdy czynnik ma jedno proste zero w a_n; powtórzenia zliczane przez sumę krotności. Skończoność indeksów przy każdym c wynika z ucieczki modułów. Dobór p_n=n i równoważność warunków sumowalności dla stałego p poprawne; brak twierdzenia o konieczności dla zbieżności iloczynu.

## S3 — odrębny odczyt typów, kwantyfikatorów i notacji

1. PASS: U otwarty (niekoniecznie obszar), p_K półnorma na C(U) z p_pusty=0; P_N w O(U), indeksy całkowite, granica P jako funkcja U->C. Zgodność z AZ1-11.
2. PASS: K dowolny niepusty zwarty; s_N zależy od K, wybór M odnawiany dla koła, p,q całkowite; supremum użyte przed uzyskaniem holomorficzności P. T_M zdefiniowany w (ii) jako granica ogona, równość na całym U, niezerowość na domkniętym kole.
3. PASS: obszar niepusty i spójny; nu_c tylko dla funkcji nieidentycznie zerowych, wartość 0 poza zerami; wykładniki i funkcje h_n na wspólnym kole, ograniczenie T_M, puste sumy i iloczyny; indeksy zgodne.
4. PASS: E_p:C->C, p>=0 całkowity, w dowolny zespolony; zerowa potęga określona jako stały wielomian.
5. PASS: S_p wielomian C->C, u,w i t o jawnych zakresach, gamma:[0,1]->C, całka z ciągłej pochodnej; e=exp(1); oszacowanie na domkniętym kole, bez niejawnego wyboru gałęzi logarytmu.
6. PASS: f_n:C->C, F_N dla N>=0, R rzeczywisty dodatni, p_n nieujemny całkowity, nu_c zgodnie z sekcją 1, liczność skończonego zbioru; notacja p_K spójna. S_p z dowodu poprzedniego lematu jawnie przywołana. Przypadek stałych indeksów odróżniony od zmiennych.

## Świadectwo

Aktualne odczyty ITER6: AM2-05 a1569fa962b101008294c753851b3e89e5e78db9 (definicja i oszacowanie iloczynu skalarnego); AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85 (obszar); AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 (holomorficzność, reguły); AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2 (wykładnicza); AZ1-05 6222a5802e34522ed653c221130382be4ec78243 (funkcja pierwotna i odcinek); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (tożsamość, lokalny rozkład, krotność); AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe (zbieżność, granica holomorficzna). Wszystkie 13 różnych celów kwalifikowanych, 15 wystąpień w sekcjach 1–2 rozliczono przez kontrakty; bez ponawiania odbioru źródeł. 7 unikalnych etykiet z etykietą rozdziału, 6 lokalnych odsyłaczy, stos środowisk zgodny. Nie uruchomiono resolvera ani CI/PDF.

Wynik pierwszej stabilizacji zakresowej: R3 6/6 jednostek, 4/4 dowodów; S3 6/6 jednostek, 4/4 dowodów. Brak zmian matematyki i tekstu. Nagłówek komentarza technicznego nadal mówi o szkicu sekcji 1–2; do aktualizacji przy aktywacji, bez wpływu na treść i odbiór. Nie jest to jeszcze zakończona pierwsza runda całego rozdziału. Pełna kwerenda archiwalna, E3/DG-01 i odbiór techniczny pozostają otwarte. Bez zmian ITER6, mastera i rejestrów produkcyjnych.

Następnie AZ1-36 — pierwsza stabilizacja sekcji 3: cztery jednostki i trzy dowody, oddzielnie R3/S3. Nie ponawiać sekcji 1–2 pierwszej rundy ani AZ1-01–35.
