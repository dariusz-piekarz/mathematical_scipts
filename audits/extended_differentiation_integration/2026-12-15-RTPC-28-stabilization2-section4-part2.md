# RTPC-28 — druga stabilizacja sekcji 4, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section4-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: thm:norm-parametric-differentiation15b, jedno twierdzenie i jeden dowód.

- Hipotezy — PASS: jeden ustalony rodzaj całki, całkowalność wszystkich przekrojów i reprezentanta pochodnej, wspólny zbiór zerowy dla punktowej pochodnej normowej, jawna mierzalność norm reszt. Jedna całkowalna majoranta reszt dla małych przyrostów; zbiór wyjątkowy dominacji może zależeć od przyrostu. Automatyczna mierzalność reszt w przypadku Bochnera poprawnie odróżniona od pozostałych przypadków.
- Przejście graniczne — PASS: dla dowolnego ciągu dopuszczalnych przyrostów reszty dążą do zera poza wspólnym N; po odrzuceniu skończonego początku przeliczalna suma zbiorów wyjątkowych dominacji jest zerowa. Skalarna zbieżność zmajoryzowana i kryterium ciągowe dają granicę całek norm reszt równą zero.
- Oszacowanie jednostajne — PASS: liniowość zapewnia całkowalność reszty z_tau, norma całki Dunforda w X'' nie przekracza całki R_tau po A przez supremum po kuli X'. Dla Bochnera, Birkhoffa i Pettisa zgodność z Dunfordem po każdym A i izometryczność J_X dają identyczne oszacowanie w X. Ograniczenie przez całkę R_tau po S jest niezależne od A, więc supremum po wszystkich zbiorach mierzalnych dąży do zera. Brak potrzeby silnej mierzalności reszty we wszystkich rodzajach całek.
- Gelfand — PASS: niezależne h,d_h w Y', jawne przeniesienie hipotez na normę Y', liniowość i oszacowanie normy całki przez supremum po kuli Y. Analogiczny argument DCT daje zbieżność jednostajną względem A w normie Y'.

Potwierdzono jawny odsyłacz thm:birkhoff-hierarchy15b w RTPC-27 (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77), w tym zgodność całek po każdym zbiorze mierzalnym, oraz zależność thm:birkhoff-basic15b w RTPC-23 (39db9c77e4311609e37f6a24a9940400621965af), w tym liniowość i całkowanie ograniczeń. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 26/36 jednostek, 20/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 4, partia 3 — całkowalna dominacja pochodnych i różniczkowanie wyższych rzędów całki Bochnera. Jeden wniosek i jeden dowód. Bez ponawiania partii 1–2.
