# RTPC-28 — trzeci przebieg stabilizacji, sekcja 4, partia 4 (15.12.2026)

Kontynuacja partii 3 w tym samym kroku wykonawczym. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rtpc:cor:parametric-vitali; jeden wniosek i jeden dowód.

- Hipotezy — PASS: z twierdzenia normowego przejęto wyłącznie przestrzenie, dziedzinę parametru i całkowalność przekrojów oraz d. Reszty z_tau są poprawnie określone dla dopuszczalnych niezerowych przyrostów rzeczywistych. Jednostajna całkowalność dotyczy klas wszystkich skalaryzacji z kuli jednostkowej dualu i wszystkich dostatecznie małych przyrostów; zbieżność według miary jest jednostajna względem testów. Gelfand ma odrębne założenia z testami z predualu Y. Brak wymagań punktowej pochodnej normowej, mierzalności norm reszt i majoranty jest zgodny z użytym kryterium.
- Vitali i Dunford/Pettis/Birkhoff — PASS: dla dowolnego ciągu dopuszczalnych przyrostów pomijamy skończony początek; całkowalność reszt z liniowości, hierarchia zapewnia całkowalność Dunforda i zgodność całek na każdym zbiorze. Funkcja graniczna zero jest słabo mierzalna. Hipotezy twierdzenia o jednostajnym Vitalim spełnione dla podrodziny skalaryzacji ciągu; q_{z_tau}(S) dąży do zera. Oszacowanie norm całek reszt przez q(A)≤q(S) daje zbieżność jednostajną względem A, z normą X'' dla Dunforda i X dla Pettisa/Birkhoffa.
- Gelfand — PASS: niezależna reszta w Y', liniowość całki Gelfanda, funkcja graniczna zero słabo mierzalna z gwiazdką. Kryterium Vitaliego daje r_{z^h_tau}(S)→0; norma całki reszty ograniczona przez tę półnormę niezależnie od A. Kryterium ciągowe domyka oba przypadki, bez przejścia od zbieżności skalarnej do normowej bez odpowiedniej jednostajności.

Potwierdzono cztery jawne cele odsyłaczy: lokalny thm:norm-parametric-differentiation15b oraz RTPC-27 thm:birkhoff-hierarchy15b, thm:uniform-vitali15b i thm:vector-integral-multipliers15b (blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Sprawdzono rzeczywiste hipotezy i tezy, w tym definicje półnorm q,r, zgodność całek i oszacowania dla wszystkich A. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: trzeci przebieg 28/36 jednostek, 22/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane bez zmian. Czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Rejestry kanoniczne bez zmian.

**RTPC-28 — Następnie:** trzeci przebieg, sekcja 5, partie 1–2 łącznie — definicja przestrzeni Sobolewa, reprezentacja ciągła, oszacowania przyrostów, zupełność i ciągłość śladów. Cztery jednostki i trzy dowody. Bez ponawiania sekcji 1–4, pełnego resolvera ani CI/PDF.
