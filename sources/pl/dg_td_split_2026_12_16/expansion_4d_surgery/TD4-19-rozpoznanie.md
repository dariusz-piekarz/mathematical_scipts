# TD4-19 — rozpoznanie materiału (2026-12-19)

Podstawa `132c444ea3f2f9099055e6c43c199ce735885470` (ITER6). Priorytet P0; roboczy rozdział „Trisekcje, diagramy i zamknięta teoria Kirby’ego”. Przydział: kontynuacja DG/TD, wyłączny zakres TD4-19. TD4-15–18 pozostają odebrane lokalnie i nieaktywne; bez ich ponownego audytu.

## Kwerenda zakresowa

Odczytano 48 plików TeX (aktywne TOP/DG/GW, archiwalne raw/TD, raw/4D, raw/TG3 i szkice TD4-15–18) i 5 dokumentów na temat rozdzielenia i routingu. Sprawdzono nazwy i treści dotyczące trisekcji, Gay–Kirby, Laudenbach–Poénaru, Heegaarda oraz zapisu kropkowanego. W tym zakresie nie znaleziono systematycznego wykładu trisekcji ani twierdzenia o domykaniu przez 3- i 4-uchwyty; nie jest to dowód nieobecności w całym repozytorium lub poza nim. Odnotowano istniejące użycie rozkładu Heegaarda jako wejścia zewnętrznego w GW-20 oraz zapis kropkowany w R32 i TD4-18.

### Właściciele i precyzyjne kotwice

| Materiał | Właściciel / istniejące miejsce | Rozliczenie |
|---|---|---|
| Morse, model CW i dołączanie uchwytów | DG-18: `thm:uchwyt-morse-17`, `thm:cw-morse-17` | Przywołać, nie przepisywać dowodów. |
| Rozkład, dualność, względny kompleks, rachunek Eulera, przesuwanie i geometryczne znoszenie | DG-19: `thm:rozklad-uchwyty-18`, `thm:dualny-uchwyt-18`, `thm:kompleks-uchwytow-18`, `prop:euler-uchwyty-23`, `prop:slide-18`, `thm:zniesienie-18` | Specjalizacja do 4D i domknięcia; przy znoszeniu wymagać jednego geometrycznego przecięcia, nie tylko algebraicznego. |
| Usuwanie skrajnych uchwytów | DG-20: `lem:zero-m-hc-19` (niepuste spójne brzegi) | Dla zamkniętej rozmaitości odrębny argument grafem/drzewem i dualnością; nie stosować bez hipotez. |
| Dane normalne | DG-16: `def:obramowanie-normalne` | Przypomnieć przy definicji diagramu. |
| Chirurgia 3D i rozkład Heegaarda | GW-20: `sec:kt-wallace`, w. 1243–1325 | Nie ma pełnej definicji diagramu Heegaarda; wyodrębnić potrzebne dane. |
| 2-uchwyty i forma przecięcia | GW-22: `thm:kt-handle-boundary`, `thm:kt-handle-intersection`, `st:kt-handle-slide` | Nie przenosić bez hipotez formuły macierzy splecenia na dowolny diagram z 1- i 3-uchwytami. |
| Klasyczny rachunek Kirby’ego dla brzegów | GW-25: `prop:tg-kirby-congruence`, `sec:tg-kirby-scope`, w. 664–731 | Ruch ±1 zachowuje brzeg, ale na ogół zmienia 4-rozmaitość; osobno rachunek dla zamkniętych 4D. |
| Zapis kropkowany, przykłady chirurgii i wymiany | R32 (w. 90), R36, TD4-18 (w. 505–508), TD4-17: `thm:td4-lefschetz-handle` | Ujednolicić opis, nie dublować konstrukcji korków, Cassona ani rozwłóknień. |
| Niezmienniki | TOP-04 `thm:van-kampen`, TOP-05 `thm:mv-przestrzenie`, TOP-08 `thm:kunneth-v4`, TOP-11 `thm:forma-przeciecia-16` | Przywołać z hipotezami; nie utożsamiać zgodności niezmienników z dyfeomorfizmem. |

### Aktualny stan rejestrów (nie nadawano statusów)

| Rozdział | Blob skrócony | E | DG-01/rejestr M | CI / PDF |
|---|---|---|---|---|
| DG-16 | `91f9761129cc` | E0 | pending | unknown / unknown |
| DG-18 | `72853541e9f7` | E0 | pending | unknown / unknown |
| DG-19 | `b8318c2d0472` | E0 | pending | unknown / unknown |
| DG-20 | `388db05e7e5f` | E0 | pending | unknown / unknown |
| GW-20 | `ab3bf8c64b54` | E0 | pending | unknown / unknown |
| GW-22 | `14172e2f77d6` | E0 | pending | unknown / unknown |
| GW-25 | `8070b0f8bf8d` | E0 | pending | unknown / unknown |
| TOP-04 | `2f9c415001ae` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |
| TOP-05 | `48b0cbe63af9` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |
| TOP-08 | `b804bb787655` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |
| TOP-11 | `86ce39eb155a` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |
| TOP-18 | `035e1078b7bd` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |
| TOP-29 | `ac0921177ece` | E3 (zgodny blob) | verified (zgodny blob) | pass / pass |

Źródła DG/GW mają odpowiednie treści, ale ich bieżące rejestry nie wykazują formalnego E3/DG-01; nie przypisujemy im PASS. Zachować rozliczenie właścicieli podczas wspólnej aktywacji. Statusy TOP podano wyłącznie na podstawie zgodnych blobów M/E. Archiwa i szkice nie są aktywnymi rozdziałami. Nie modyfikowano żadnego istniejącego właściciela.

## Zewnętrzne wejścia do przygotowania

- F. Laudenbach, V. Poénaru, *A note on 4-dimensional handlebodies*, Bull. Soc. Math. France **100** (1972), 337–344, [DOI 10.24033/bsmf.1741](https://www.numdam.org/item/BSMF_1972__100__337_0/): przedłużanie dyfeomorfizmu brzegu 4-wymiarowej bryły 1-uchwytowej. Oddzielić warunek istnienia wypełnienia od jednoznaczności po sklejeniu; nie utożsamiać samej homologii brzegu z rozpoznaniem jego typu.
- D. T. Gay, R. Kirby, *Trisecting 4-manifolds*, Geom. Topol. **20** (2016), 3097–3132, [arXiv:1205.1565](https://arxiv.org/abs/1205.1565), Tw. 4, Lemat 10, Tw. 11, Wn. 12, Lemat 13 i §2: zrównoważone trisekcje, istnienie, wspólna stabilizacja, równoważność diagramów, związek z uchwytami i modele standardowe. Istnienie i jednoznaczność jako odrębne przytoczone twierdzenia, nie jako dowód z rachunku Eulera.
- J. Meier, T. Schirmer, A. Zupan, *Classification of trisections and the Generalized Property R Conjecture*, [arXiv:1507.06561](https://arxiv.org/abs/1507.06561), §3, Def. 3.7–3.8, Tw. 3.10: niezrównoważone trisekcje i stabilizacje pojedynczych sektorów; g zwiększa się o jeden i tylko odpowiednie k_i o jeden; stabilizacja zrównoważona Gay–Kirby wykonuje wszystkie trzy.
- Dla zupełności ruchów uchwytowych w zamkniętym 4D: oddzielne wejście Cerfa; doprecyzować zakres, wersję uporządkowaną według indeksów i reprezentację diagramową przed zapisaniem twierdzenia. Pomocnicza lektura [S. Fushida-Hardy, notatki z wykładu C. Manolescu MATH 283A, §2.2 i §2.7](https://web.stanford.edu/~cm5/4Mnotes.pdf). Nie wywodzić zupełności z klasycznego twierdzenia o chirurgii 3D.

## Zakres przygotowania TD4-19

1. Uporządkowany rozkład zamkniętej, spójnej, gładkiej, zorientowanej 4-rozmaitości z jednym 0- i jednym 4-uchwytem; graf 0/1 i dualny graf 3/4, obszary i sfery przyczepienia, przykład kontrolny dla 1/2. Ustalić definicję 4-wymiarowej bryły 1-uchwytowej i spójnej sumy brzegowej (także zero uchwytów).
2. Diagram Kirby’ego z okręgami kropkowanymi oraz obramowanymi, odróżnienie 1-uchwytów od 0-obramowanych 2-uchwytów; określić wprost konstrukcję i brzeg. Zamknięcie przez 3- i 4-uchwyty tylko przy brzegu o odpowiednim typie, wówczas jednoznaczne do dyfeomorfizmu zorientowanego. To nie jest twierdzenie o dowolnych wypełnieniach ani o dowolnym względnym znakowaniu brzegu.
3. Izotopie, przesunięcia uchwytów, tworzenie/znoszenie par, w szczególności 1/2 i 2/3 (dualnie); jawnie oddzielić stabilizacje diagramów dla tej samej 4-rozmaitości od dołączenia rozdmuchania ±1, operacji zachowującej brzeg. Ograniczenia macierzy i prezentacji grupy; definicja ruchów z hipotezami i zupełność jako wynik zewnętrzny.
4. Rozkład Heegaarda 3D (bryły uchwytowe, kompletne układy dysków, diagram i standardowy typ), trisekcja (g;k1,k2,k3), sektory i przecięcia z kołnierzami i zgodną gładkością po wygładzeniu naroży, diagram (Σ;α,β,γ), warunki trzech par. Euler przez włączenia-wyłączenia ze zgodnymi triangulacjami albo MV: χ(X)=2+g−k1−k2−k3. Wyjaśnić także rozkład uchwytów w wersji (1,k1,g−k2,k3,1), wskazując konwencję sektorów i źródło; nie zakładać równości k_i.
5. Konstrukcja rozmaitości z diagramu i niezależność od układów dysków; stabilizacje i ich wpływ na parametry, twierdzenia Gay–Kirby o istnieniu i stabilnej jednoznaczności oddzielnie. Trzy obowiązkowe przykłady S⁴ (0;0,0,0), CP² (1;0,0,0), S²×S² (2;0,0,0) z geometrycznym rozpoznaniem standardowego modelu, a nie z samych parametrów lub formy przecięcia.

Przygotowanie w dwóch–trzech partiach, następnie jeden audyt naprawczy, jeden E3/DG-01, jeden S3/R3, izolowany odbiór techniczny i wspólna aktywacja P0. Na tym etapie nie powstał jeszcze rozdział TeX, nie wykonano audytów ani CI/PDF/resolvera.

## Przypięte źródła kwerendy

- `chapters/pl/differential_geometry_and_topology/15-twierdzenie-sarda-i-transwersalnosc.tex` — `cbcc2adeaaa46e817c2ece8f83e8146224d1e677`
- `chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex` — `91f9761129cc03d5553ecd130059071df873f3a0`
- `chapters/pl/differential_geometry_and_topology/18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex` — `72853541e9f78dbc61faf23bf63bfabe5ce50a1c`
- `chapters/pl/differential_geometry_and_topology/19-kobordyzmy-i-rachunek-uchwytow.tex` — `b8318c2d0472c73df83520e7d3084bcc77248244`
- `chapters/pl/differential_geometry_and_topology/20-twierdzenie-smale-a-o-h-kobordyzmie.tex` — `388db05e7e5f2ebfab9c82870e8ca0a83563b88e`
- `chapters/pl/graph_and_knot_theory/11-grafy-na-powierzchniach-grafy-dualne-i-homologia-komorkowa.tex` — `4342d0a38a6d641f55ae374c70969963f7a8bafe`
- `chapters/pl/graph_and_knot_theory/14-grafy-reeba-i-funkcje-morse-a-na-powierzchniach.tex` — `0718c6837140a6389f75ecccfab64072c653fa5e`
- `chapters/pl/graph_and_knot_theory/18-teoria-wezlow-od-diagramow-do-rozmaitosci-czterowymiarowych.tex` — `748027deb833426e2dfd7ee2a52c3a0b0a7a2a66`
- `chapters/pl/graph_and_knot_theory/20-uzupelnienia-wezlow-geometria-i-chirurgia-dehna.tex` — `ab3bf8c64b541aabccf250fd5b7972116f6183b4`
- `chapters/pl/graph_and_knot_theory/22-wezly-i-rozmaitosci-czterowymiarowe.tex` — `14172e2f77d6455f77ce2c218d239444c418da0b`
- `chapters/pl/graph_and_knot_theory/23-grafy-plumbingowe-formy-przeciecia-i-krata-e8.tex` — `aee554709ef45426521031f155f90854b4318402`
- `chapters/pl/graph_and_knot_theory/24-rozmaitosci-seiferta-i-grafy-gwiazdziste.tex` — `14f96ce269671b3f97d05ccf97c3952f55303540`
- `chapters/pl/graph_and_knot_theory/25-rachunek-kirby-ego-operacje-na-ramowanych-splotach-i-grafach.tex` — `8070b0f8bf8db34b1d3645bdc265b6375b0236b1`
- `chapters/pl/graph_and_knot_theory/26-wymierna-kontrakcja-od-grafow-plumbingowych-do-egzotycznych-cz.tex` — `cf2e1e33995582d9bf75c6709a02ac6291f3b0ef`
- `chapters/pl/graph_and_knot_theory/27-uogolniona-wymierna-kontrakcja-i-lancuchy-cpq.tex` — `a362a16170de4b45e4815b427a50ef7f2d0cfc29`
- `chapters/pl/graph_and_knot_theory/31-egzotyczna-czterorozmaitosc-parka-konstrukcja-i-topologia.tex` — `db03e5fd4042fcb097af0bb73c88a8d96dd54eee`
- `chapters/pl/graph_and_knot_theory/33-chirurgia-wzdluz-wezla-i-niezmienniki-czterorozmaitosci.tex` — `fa8434ad8776cae733c0599cae609d5660482ab2`
- `chapters/pl/graph_and_knot_theory/34-od-grafow-plumbingowych-do-egzotycznych-struktur-gladkich-synt.tex` — `5158ccc4c8590a82dd9caa049b0c22cc71323ecc`
- `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` — `2f9c415001ae94d1a5b61d542f3aa7733f178f40`
- `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` — `48b0cbe63af983517b750df1fcc5d74f3963be95`
- `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex` — `b804bb787655339604ffc691a851e3fb10d7ae54`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` — `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- `chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex` — `035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d`
- `chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex` — `16c7daa329e9b9d2b30f7e5c58a882565fbf319a`
- `chapters/pl/algebraic_topology/29-topologia-gladkich-zespolonych-odmian-projektowych-twierdzenia.tex` — `ac0921177ecef4226a4d743050a5bea0c6f80c8c`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R31-31-freedman-formy-przeciecia.tex` — `db143f4b75a68297010aef37442e7c9b857464d1`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R32-32-uchwyty-cassona.tex` — `1cdc13e47a12e83089c9ba3e054e35a25f477bc8`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R33-33-freedman-klasyfikacja.tex` — `26150cd65813c22539a33d2d0ab2feeb8f661bfa`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R34-34-donaldson.tex` — `494376a462731fc01de9dd44f186941bf59b1070`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R35-35-egzotyczne-r4.tex` — `ae08bdfd078dcb7de850a8a164f42a28957d1635`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R36-36-grafy-wezly-cztery.tex` — `50020b7831c790ed449d2c007e639a1dc23206f6`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/DG15-15-twierdzenie-sarda-i-transwersalnosc.tex` — `cbcc2adeaaa46e817c2ece8f83e8146224d1e677`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/DG16-16-zanurzenia-i-otoczenia-podrozmaitosci.tex` — `91f9761129cc03d5553ecd130059071df873f3a0`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/DG18-18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex` — `72853541e9f78dbc61faf23bf63bfabe5ce50a1c`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/DG19-19-kobordyzmy-i-rachunek-uchwytow.tex` — `b8318c2d0472c73df83520e7d3084bcc77248244`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/DG20-20-twierdzenie-smale-a-o-h-kobordyzmie.tex` — `388db05e7e5f2ebfab9c82870e8ca0a83563b88e`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R21-21-torsja-s-kobordyzm.tex` — `a19834035c42c465364c24a181e6d78d50db5a9d`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R22-22-chirurgia-geometryczna.tex` — `21e5275ba5007594062401c8766732b0de5d7b1e`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R23-23-przeszkoda-chirurgiczna.tex` — `2cfe824378046a59cff74fd5d1f922123981c6df`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R24-24-ciag-chirurgii.tex` — `0d5cc762c54ef617e47c6232f97cc2bd6c58690a`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R25-25-poincare.tex` — `81044597f0f85fb804c7f5be52e3181cb7aa95f8`
- `sources/pl/dg_td_split_2026_12_16/raw/TD/R26-26-sfery-milnora.tex` — `53af01ebbaa92cc2e56093afc33078cef0290903`
- `sources/pl/dg_td_split_2026_12_16/raw/TG3/R30a-30a-poincare-trzy.tex` — `ba91c055a1dfc396ad2e106f63140d5b5e582bb4`
- `sources/pl/dg_td_split_2026_12_16/raw/TG3/R30b-30b-geometrizacja-thurstona.tex` — `3e64d75b941d217cdcd01e933cbe499059d6539a`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex` — `e09e6f3267e4b3143cd05e653d547217deb6932d`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex` — `21583003c5ade726c9691d1a839eb0f56e7788ce`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex` — `b2014aa408023686a366762d3341bf56041bef65`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-korki-akbuluta-skrecenia-glucka-i-wymiana-z-brzegiem.tex` — `016bfea1b6cdb8cbf23b754921d6d292607eac24`
- `sources/pl/dg_td_split_2026_12_16/README.md` — `f2bfa8a16f8d1b77e9eab8e7b9cc0736fee67bea`
- `sources/pl/dg_td_split_2026_12_16/routing.json` — `ced308d82a86905f4fae851f816b647ac22c50cd`
- `sources/pl/dg_td_split_2026_12_16/r31_36_gt22_34/README.md` — `41803d1cc7a2ab4c079801b5afe2dc2f8b3d1598`
- `sources/pl/dg_td_split_2026_12_16/td15_20/README.md` — `80c90dbc1006be0daa69213c7c9334be6aa65e6f`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/README.md` — `7e6ad18116b6f4a201286dda82791306df16df25`
