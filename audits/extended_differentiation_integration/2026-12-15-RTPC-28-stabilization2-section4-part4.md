# RTPC-28 — druga stabilizacja sekcji 4, partia 4 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section4-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rtpc:cor:parametric-vitali, jeden wniosek i jeden dowód.

- Hipotezy — PASS: z poprzedniego twierdzenia przejęto wyłącznie przestrzenie, dziedzinę parametru oraz całkowalność przekrojów i funkcji d (odpowiednio d_h). Jednostajna całkowalność dotyczy klas wszystkich skalaryzacji reszt dla dopuszczalnych małych przyrostów i testów z kuli jednostkowej. Zbieżność według miary jest jednostajna względem testów. Nie wymagano mierzalności norm reszt, ich całkowalnej majoranty ani punktowej pochodnej normowej.
- Dunford, Pettis i Birkhoff — PASS: dowolny ciąg dopuszczalnych przyrostów po odrzuceniu skończonego początku spełnia hipotezy twierdzenia Vitaliego z funkcją graniczną zero; liniowość i hierarchia całek zapewniają całkowalność reszt w odpowiednich sensach. Wniosek q_{z_tau_n}(S)→0 daje oszacowanie normy całki po A przez q_{z_tau_n}(A)≤q_{z_tau_n}(S), również dla Birkhoffa dzięki zgodności z Pettisem. Typy przestrzeni X'' i X poprawne.
- Gelfand — PASS: niezależny zestaw funkcji h,d_h w Y', testy z Y, właściwa część twierdzenia Vitaliego daje r_{z^h_tau_n}(S)→0. Liniowość i oszacowanie normy całki Gelfanda zapewniają zbieżność jednostajną względem A w Y'. W obu przypadkach kryterium ciągowe daje granicę dla wszystkich dopuszczalnych przyrostów rzeczywistych, a nie tylko dla jednego ciągu.

Potwierdzono cztery różne jawne cele odsyłaczy: lokalne thm:norm-parametric-differentiation15b oraz thm:uniform-vitali15b, thm:vector-integral-multipliers15b i thm:birkhoff-hierarchy15b w RTPC-27 (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Hipotezy twierdzeń oraz oszacowania q i r zweryfikowane bez zmian źródła. Nie uruchamiano pełnego resolvera ani CI/PDF.

Stan: druga runda 28/36 jednostek, 22/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane bez zmian w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 5, partia 1 — definicja przestrzeni Sobolewa funkcji o wartościach w przestrzeni Banacha oraz reprezentant bezwzględnie ciągły. Dwie jednostki i jeden dowód. Bez ponawiania sekcji 1–4.
