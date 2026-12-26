# RTPC-28 — trzeci przebieg stabilizacji, sekcja 4, partia 2 (15.12.2026)

Kontynuacja partii 1 w tym samym kroku wykonawczym. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: thm:norm-parametric-differentiation15b; jedno twierdzenie i jeden dowód.

- Hipotezy — PASS: wybór jednego rodzaju całki, całkowalne przekroje i d w tym samym sensie, wspólny zbiór zerowy dla punktowej pochodnej normowej, jawna mierzalność norm reszt R_tau, całkowalna majoranta niezależna od przyrostu. Zbiory zerowe w dominacji mogą zależeć od przyrostu; dla Bochnera mierzalność reszt automatyczna.
- Zbieżność całek norm reszt — PASS: dla dowolnego ciągu dopuszczalnych przyrostów punktowa zbieżność poza N, od pewnego indeksu wspólna majoranta poza przeliczalną sumą zbiorów zerowych. Zbieżność zmajoryzowana i kryterium ciągowe dają granicę zero dla całek R_tau; rozpatrywanie dostatecznie małych przyrostów zapewnia skończoność tych całek.
- Oszacowanie jednostajne — PASS: reszta z_tau jest całkowalna z liniowości. Dla Dunforda supremum po kuli jednostkowej X' daje normę w X'' ograniczoną przez całkę R_tau po A. Dla Bochnera, Birkhoffa i Pettisa hierarchia całek na każdym zbiorze mierzalnym i izometryczne zanurzenie J_X przenoszą oszacowanie na normę X. Różnica ilorazu całki i całki d jest dokładnie całką reszty. Oszacowanie przez całkę R_tau po S nie zależy od A, dlatego supremum po wszystkich zbiorach mierzalnych dąży do zera.
- Gelfand — PASS: niezależna reszta z^h_tau w Y', jej mierzalna norma i majoranta, oszacowanie całki przez testy na kuli Y, supremum daje normę Y'. Identyczny argument graniczny dla dowolnego A i jednostajnie po A.

Potwierdzono jawny cel thm:birkhoff-hierarchy15b w RTPC-27 (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77), w tym zgodność całek na każdym zbiorze mierzalnym i tożsamość Dunford–Pettis przez J_X. Sprawdzono także liniowość, ograniczenia i całki po zbiorach mierzalnych w RTPC-23 thm:birkhoff-basic15b (39db9c77e4311609e37f6a24a9940400621965af). Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: trzeci przebieg 26/36 jednostek, 20/27 dowodów, 5/5 przykładów. Dotychczas bez korekt; czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Rejestry kanoniczne bez zmian.

**RTPC-28 — Następnie:** trzeci przebieg, sekcja 4, partie 3–4 łącznie — całkowalna dominacja pochodnych wyższych rzędów i różniczkowanie pod znakiem całki według kryterium Vitaliego. Dwa wnioski i dwa dowody. Bez ponawiania sekcji 1–3 ani partii 1–2, pełnego resolvera i CI/PDF.
