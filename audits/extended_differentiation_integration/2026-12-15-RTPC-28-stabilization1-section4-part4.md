# RTPC-28 — pierwsza stabilizacja sekcji 4, partia 4 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section4-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: rtpc:cor:parametric-vitali, jeden wniosek i jeden dowód.

- Hipotezy — PASS: jawnie przejęto tylko przestrzenie, dziedzinę parametru i całkowalność przekrojów oraz funkcji d. Jednostajna całkowalność dotyczy całej rodziny klas skalaryzacji po testach z kuli jednostkowej i dostatecznie małych dopuszczalnych przyrostach; jednostajna zbieżność według miary jest odrębnym założeniem. Nie wymaga się punktowej pochodnej normowej, mierzalności norm reszt ani majoranty norm.
- Dunford, Pettis, Birkhoff — PASS: liniowość zapewnia całkowalność reszty, hierarchia całek daje właściwą skalaryzowalność. Dla dowolnego ciągu dopuszczalnych przyrostów po odrzuceniu skończonego początku hipotezy twierdzenia Vitaliego są spełnione z funkcją graniczną zero; otrzymujemy zbieżność q_{z_tau}(S) do zera wzdłuż ciągu. Oszacowanie przez półnormę q po każdym A, a następnie przez q po S, zapewnia jednostajność po zbiorach mierzalnych. Przeciwdziedziny X'' dla Dunforda i X dla Pettisa/Birkhoffa są poprawne.
- Gelfand — PASS: niezależne h i d_h o wartościach w Y', osobna rodzina ewaluacji na Y, zastosowanie odpowiedniej części Vitaliego do zerowej funkcji słabo mierzalnej z gwiazdką. Półnorma r ogranicza normy reszt całek w Y' niezależnie od A.
- Granica — PASS: dowolność ciągu dopuszczalnych przyrostów i kryterium ciągowe dają pełną granicę supremum norm po A, a stąd pochodną normową dla każdego ustalonego A. Nie utożsamiono jednostajnej zbieżności skalaryzacji według miary ze zbieżnością normy funkcji podcałkowej.

Cztery różne jawne cele odsyłaczy potwierdzono: lokalny thm:norm-parametric-differentiation15b oraz thm:birkhoff-hierarchy15b, thm:uniform-vitali15b i thm:vector-integral-multipliers15b w RTPC-27 (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Hipotezy i półnormy odpowiadają cytowanym wynikom. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 28/36 jednostek, 22/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane, z wcześniejszymi lokalnymi korektami odnotowanymi w raportach. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 5, partia 1 — definicja przestrzeni Sobolewa funkcji o wartościach w przestrzeni Banacha oraz twierdzenie o reprezentancie bezwzględnie ciągłym i pochodnej dystrybucyjnej. Dwie jednostki i jeden dowód. Bez ponawiania sekcji 1–4.
