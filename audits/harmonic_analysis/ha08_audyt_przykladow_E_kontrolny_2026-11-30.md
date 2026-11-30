# HA-08 — drugi czysty audyt przykładów E (30.11.2026)

Blob: e88eec5f7e161e4981d27dfbfcde524c1be50fa3. Ponowny odczyt wszystkich czterech przykładów.

- FFT czterech próbek: podział na indeksy parzyste i nieparzyste, dwa widma długości 2, czynniki motylkowe i rachunek kosztu 8 dodawań/4 mnożeń sprawdzone.
- Aliasing: równość próbek dla częstotliwości 3 i 11 przy $f_s=8$, współczynniki DFT dla zespolonej harmonicznej oraz dwa indeksy 3 i 5 dla cosinusa zgodne.
- Shannon: całka Gaussa/sinc, próbki w punktach $n/(2B)$ i pojedynczy wyraz rekonstrukcji sprawdzone.
- Okno Hanna: rozwinięcie cosinusa, trzy sumy charakterów, przesunięcie widma, wartości 4 i -2 dla N=8 oraz kontrast z oknem prostokątnym zgodne.
- Tekst ciągły: nie znaleziono dodatkowych odrębnych rachunków poza tymi przykładami.

Drugi czysty odczyt 2/3, bez zmian. Pozostaje osobne sceptyczne potwierdzenie i wspólny CI/PDF.