# DA-22 — derywacje, porównania Rosenlichta i całkowanie asymptotyczne

Kandydat 4b67620e09e27aa678a8001ce4eea76b7fdbaca2, ścieżka robocza `drafts/pl/differential_algebra/22-derywacje-rosenlicht-i-calkowanie-asymptotyczne.tex`. Zależności: DA-20 i DA-21 (bloby 9deafb0cc276a490d3605112b82f8e3e912ad094, 176b7c2f388c520d000cd237a8cd5563be6ac347). Nie powiela DA-01–19.

## M/DG-01
Pełny odczyt 7/7 własnych dowodów: mała derywacja (także silniejszy warunek, derywacja zerowa na reszcie); reguła de l'Hôpitala z obydwoma przypadkami granicy, skończonym/nieskończonym ilorazem i kontrolą mianowników; porównywanie pochodnych dla tej samej strony wartości 0 i dla stron przeciwnych; pochodna logarytmiczna (reguły, jądro, niezależność reprezentanta); cztery nierówności pary asymptotycznej (w tym AC3 przez sprzeczność z nieograniczonym logarytmem i monotoniczność H przez logarytmy bez domniemania ich przynależności do H); normalizacja części głównej i usunięcie skończonej granicy przy R⊆H; przeszkoda supremum (szczegółowo uwzględniono przypadek braku najmniejszego dodatniego elementu oraz przypadek maksimum Ψ). Jeden wynik zewnętrzny: Rosenlicht, *The rank of a Hardy field*, Trans. AMS 280 (1983), nr 2, 659–671, Thm. 1 DOI 10.2307/1999639; zweryfikowane sformułowanie w Berarducci–Mantova, *Surreal numbers, derivations and transseries*, arXiv:1503.00315, Fact 7.1, §7, s. 38 wersji przed wydaniem. Wyraźnie oznaczone jako zewnętrzne, nie rekonstruujemy jego dowodu. Odróżniono przypadek R⊆H, w którym konieczność normalizacji do v(b)≠0 daje odwrotną implikację, od dowolnego ciała Hardiego.

## E3
2/2 przykładów: R(x), rachunek głównego współczynnika P'Q-PQ', również gdy jeden wielomian jest stały, Ψ={1}, brak asymptotycznej funkcji pierwotnej x^{-1} w tym ciele i dokładna funkcja pierwotna w większym ciele; x^m exp(kx), dokładny rachunek błędu m/(kx), znaki k i przypadek m=0. Kontrole wykonywalne 3/3 o charakterze skończonym, bez zastępowania dowodu.

## S3/R3
Pełne jednostki i tekst ciągły odczytano: dziedziny wartościowań i funkcji ψ, nietrywialność, niezerowe mianowniki, reprezentanci kiełków i progi, porównania granic rozszerzonych, hipotezy o R, rozróżnienie dokładnej całki i asymptotycznej. 7 dowodów własnych, 2 przykłady, 14 etykiet, 15/15 odsyłaczy rozwiązywalnych na dokładnych źródłach, 0 standardów notacji. Szkic nieaktywny, odbiór techniczny po pełnym zakresie.

## Rewalidacja delty DA-24
Kandydat po korekcie definicji: de0d83c07e9cc826e0afe52d29b71a8f4d53f0ce. W ADH §4.4 (Lemat 4.4.2, definicja bezpośrednio po nim) mała derywacja zachowuje ideał maksymalny, nie tylko pierścień wartościowania. Rozróżniono małą i bardzo małą derywację; DA-24 zawiera dowód implikacji, kontrprzykład dla odwrócenia oraz twierdzenie o ciągłości. Dotychczasowy dowód DA-22 o pochodnych ograniczonych funkcji wykazuje silniejszy warunek, więc pozostałe dowody i przykłady nie zmieniły się.

Rewalidacja delty składu PDF: 68d5be0aa07d7f2a50852123b7852813e3a048c2. Usunięto dwuwierszowe przejście do DA-23, które w produkcyjnym PDF (artefakt 18092859279) zajmowało samotną stronę 217. Wstęp DA-23 już zawierał tę samą informację; żadnych wyników, dowodów, przykładów, etykiet ani odsyłaczy nie zmieniono.
