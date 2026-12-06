# HA-08 — sceptyczne potwierdzenie E (30.11.2026)

Blob: e88eec5f7e161e4981d27dfbfcde524c1be50fa3. Trzeci odczyt wszystkich czterech przykładów.

- FFT dla czterech próbek: sprawdzono parzyste i nieparzyste wektory, transformaty E=(1,1), O=(1,3), motylki i wyjścia (2,1−3i,0,1+3i). Koszt 8 dodawań/odejmowań i 4 mnożeń jest poprawny w jawnie określonym modelu liczenia mnożenia przez 1.
- Aliasing: 3 i 11 przy $f_s=8$ dają identyczne próbki; dla cosinusa indeksy 3 i 5 są zgodne z symetrią rzeczywistą.
- Shannon: całka z F=1/(2B) to sinc(2Bt), próbki są zerowe poza n=0 i dokładnie jeden wyraz pozostaje.
- Okno Hanna: ponownie policzono trzy sumy geometryczne, $W_0=N/2$, $W_1=W_{N-1}=-N/4$, a dla N=8 i ℓ=3 wyjście ma 4,−2,−2 na indeksach 3,2,4. Okno prostokątne ma tylko wartość 8 przy k=3.

Brak luki i błędu normalizacji. Trzeci etap 3/3 zaliczony. E3 wymaga wyłącznie wspólnej walidacji CI/PDF na tych samych blobach.