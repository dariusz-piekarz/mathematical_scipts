# AT-22–25 — centralne uzgodnienie regresji (14.12.2026)

Wejście 64d131188cef3f410a07c66da27ef513affaa15c. AGENTS.md i lokalny plan odczytane. Bez zmian źródeł matematycznych, E3/DG-01, rejestrów i ITER6.

- AT-22/23: commit 80a02d8c6deb39d17ad7e108612a785888854c67; test_topology_chapters_21_22.py, blob e7a1a14b97e1d1abaa745895a23c2bbc06ed7b8e -> 28364ef5153af8d01d78d78e3d433f53529e998e. 6+9=15 wzorców zaktualizowanych, 15/15 nowych dopasowanych na aktualnych źródłach w kontekstach istniejących kontroli. Dziedzina mapy, rodzina f_t, homotopia wygładzania, metryka, znaki incydencji, współczynniki, typy odwzorowań i porównania kohomologii.
- AT-24/25: commit d0895457ec5da4838b65db7d07e2546181ae8fd4; test_topology_chapters_23_24.py, blob 34d174e9a3da965208ea8c1c001117d87b8798cc -> b612a9a1cac6e40a3fb646edb0428698663da1db. 7+12=19 wzorców zaktualizowanych; 46/46 dodatnich wzorców w czterech dotkniętych metodach znalezionych po normalizacji białych znaków. Zachowano kontrole negatywne, numeryczne, strukturalne. Uściślenia dotyczą źdźbeł, indeksowania pokryć, rodziny operatorów, orientacji, hipotez kompleksu przecięcia i rozdmuchania. Normalizacja dotyczy wyłącznie zawijania wierszy w dodatnich kontrolach fragmentów, nie treści matematycznej.
- Łącznie 34 zmienione wzorce w dwóch testach; brak usuniętych metod. Wykonano statyczne sprawdzenie nowych wzorców, nie unittest ani pełne CI. Nie ponawiano rachunków historycznych.

Otwarte: pozostałe pary testów (AT-21, AT-26–31), zgodność zastosowań zmienionych celów AT-23–29, trzy moduły wspólne AT-29/ALG (#50/#52), produkcyjny resolver, wspólny CI/PDF i formalizacja. Następnie statyczny przesiew pozostałych par i lokalne rozliczenie rzeczywistych zmienionych zależności, następnie jeden odbiór wykonawczy na przypiętym kandydacie.
