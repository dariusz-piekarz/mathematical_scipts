# RTPC-28 — pierwsza stabilizacja sekcji 4, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section4-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: thm:norm-parametric-differentiation15b, jedno twierdzenie i jeden dowód.

- Hipotezy — PASS: jeden ustalony rodzaj całki, wszystkie przekroje i d całkowalne w tym sensie, normowa pochodna względem parametru rzeczywistego poza jednym mierzalnym zbiorem zerowym. Mierzalność norm reszt jest założona, a dla Bochnera automatyczna; nie narzucono silnej mierzalności pozostałym całkom.
- Przejście do L1 — PASS: dla każdego ciągu dopuszczalnych przyrostów dążących do zera odrzucamy skończony początek, a następnie przeliczalną sumę zbiorów wyjątkowych dominacji wraz z N. Zbieżność punktowa reszt i jedna całkowalna majoranta dają zbieżność ich całek do zera, a kryterium ciągowe pełną granicę.
- Oszacowanie — PASS: liniowość całek zapewnia całkowalność z_tau; dla Dunforda supremum po kuli jednostkowej X' daje normę w X''. Hierarchia całek i izometryczność J_X przenoszą oszacowanie na Bochnera, Birkhoffa i Pettisa w X, po każdym A. Wspólne ograniczenie przez całkę reszty po S daje jednostajność względem wszystkich A z Sigma.
- Gelfand — PASS: niezależne h i d_h o wartościach w Y', osobna reszta i założenia mierzalności/dominacji. Supremum po kuli jednostkowej Y i zbieżność zmajoryzowana dają analogiczną granicę w normie Y' jednostajnie po A. Brak zbędnej hipotezy ośrodkowości lub RNP.

Jawny cel thm:birkhoff-hierarchy15b potwierdzono w RTPC-27 (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77), w tym zgodność całek po wszystkich zbiorach mierzalnych. Dodatkowo potwierdzono liniowość i całkowanie ograniczeń w thm:birkhoff-basic15b, RTPC-23 (39db9c77e4311609e37f6a24a9940400621965af). Definicje pozostałych całek rozliczone w poprzednich partiach. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 26/36 jednostek, 20/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane. Partia 2 sekcji 4 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 4, partia 3 — całkowalna dominacja pochodnych i różniczkowanie wyższych rzędów. Jeden wniosek i jeden dowód. Bez ponawiania partii 1–2.
