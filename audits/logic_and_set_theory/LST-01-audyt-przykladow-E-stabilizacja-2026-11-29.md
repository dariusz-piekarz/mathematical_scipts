# LST-01 — pierwszy audyt przykładów i stabilizacja

29.11.2026. Wejście a988d5198579989c9c7838030dda5802e175f0ad, wyjście 9a8da2e9e28037c860e549f004823728b9144568; commit 30c9beb11164d90e7fc1c4f82b4fca192e847d1e.

Przeczytano cały rozdział w dwóch zakresach: 20 przykładów, 7 uwag, tekst ciągły i źródło jednego drzewa składniowego TikZ. Większość przykładów była już dostatecznie szczegółowa. W pięciu przykładach uzupełniono: obliczenie fałszywego poprzednika, kontrprzykład do błędnej negacji koniunkcji i odwołanie do de Morgana, rzeczywisty dowód równoważności parzystości n i n² w obu kierunkach, jawne kolumny DNF/CNF dla XOR, indukcję i kontrwartościowanie dla nieskończonego łańcucha przesłanek (także pusty podzbiór). W tekście ciągłym rozpisano liczbę 16 funkcji dwuargumentowych i nieskończoność syntaktycznie różnych formuł. Siedem lokalnych edycji, zachowane etykiety, struktura i liczba środowisk.

Rzeczywiście wykonane testy Python: 8/8 grup PASS. Prawa de Morgana, przeciwstawienie i negacja implikacji, XOR, parzystość dla 201 liczb całkowitych, kontrwartościowanie, 510 wartościowań skończonych łańcuchów długości 1–8, 510 podzbiorów takich łańcuchów i ich kontrwartościowania, 64 przypadki (wszystkie 16 funkcji dwuargumentowych po 4 wartościowania) dla konstrukcji DNF/CNF. Kontrole skończone nie zastępują dowodów.

Sprawdzono 13 odsyłaczy lokalnych i 1 do teorii modeli. Etykieta ch:syntax-fol istnieje w MOD-24 (blob 5015a7b838bebef105ccbe915c2e986e801e0c46); import externaldocument potwierdzony źródłowo (entrypoint 3c07ca3ad34aefc1994b19a80032cbbc561476d2), nie w PDF. Diagram sprawdzono w źródle, bez renderowania.

E2, pierwszy przegląd zakończony poprawkami; 0/3 czystych audytów. Następny krok: pierwszy pełny czysty audyt na niezmienionym źródle, po nim drugi i osobne sceptyczne potwierdzenie. CI/PDF odroczone zgodnie z kolejką; nie uzyskano ich potwierdzenia. Audyt ogólny bez zmian.
