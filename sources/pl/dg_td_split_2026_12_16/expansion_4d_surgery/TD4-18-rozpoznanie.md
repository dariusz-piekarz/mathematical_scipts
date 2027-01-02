# TD4-18 — rozpoznanie materiału i właścicieli

18.12.2026 • baza `a3b323249087a1017a110cbd35915f47d75119d4`; wyłącznie TD4-18 (P0), kontynuacja DG/TD. Odczyt źródeł i stosownych sekcji, nie audyt wcześniejszych rozdziałów.

| Źródło | Zakres i dyspozycja |
|---|---|
| R31 56–699, R32 16–694 | Formy przecięcia, uchwyty Cassona i zanurzanie dysków pozostają w TD4-02/05. Nie powtarzać dowodów. |
| R33 93–281 | Klasyfikacja Freedmana i kontraktowalne TOP-wypełnienie sfery homologicznej w konstrukcji E8: nie wolno utożsamiać go z gładkim korkiem. TD4-06 zachowuje klasyfikację. |
| R35 62–221, 222–635 | Ślady splotów, sumy przy końcu, przeszkody gładkie i zwarte świadki egzotycznych R⁴; pozostają w TD4-08. |
| R36, GW22/23/25 | Uchwyty, plumbing, formy, obramowania i twierdzenie Kirby’ego. GW25 664–792 rozróżnia prezentację brzegu i rozmaitość; pełny rachunek 4D docelowo TD4-03/19. |
| GW26/27/31–34 | Wymierna kontrakcja, Park, SW, chirurgia wzdłuż węzła i porównania sklejeń pozostają u swoich właścicieli; nie są ogólnym twierdzeniem korka. |
| TOP04/05/06/11/13/18 | Van Kampen, MV, ciąg pary, Hurewicz, Whitehead, dualność, samoprzecięcie, obramowania i kobordyzmy. Własność topologiczna pozostaje w TOP. |
| TD4-15/16/17 | Konwencje identyfikacji brzegów, torusy, sumy, monodromia i powierzchnie Dolgacheva; nie powtarzać. |

W sprawdzonym korpusie nie znaleziono systematycznego rozdziału o korkach, plugach ani skręceniu Glucka. Wyszukiwanie Akbulut, Gluck, cork nie jest dowodem nieobecności w całym repozytorium. Nowe cele: względna i bezwzględna egzotyczność, przykład korka z rachunkiem uchwytowym, właściwe hipotezy twierdzenia dekompozycyjnego, plug, skręcenie Glucka z obliczeniami oraz granice gładkiego problemu Poincarego. Nie wnioskować o zachowaniu formy przecięcia dowolnego Glucka z samych grup homologii.

## Źródła zewnętrzne rozpoznane
- S. Akbulut, K. Yasui, [Corks, plugs and exotic structures](https://arxiv.org/pdf/0806.3010), definicje 2.1–2.2 i twierdzenie 2.5 — rozróżnienie korka i pluga, wskazanie rodziny przykładów.
- R. Matveyev, [A decomposition of smooth simply-connected h-cobordant 4-manifolds](https://arxiv.org/abs/dg-ga/9505001) — źródło twierdzenia dekompozycyjnego dla gładkiego pięciowymiarowego h-kobordyzmu; pełne hipotezy i konkluzje do opracowania następnie.
- [Doubles and Gluck twists](https://web.math.princeton.edu/facultypapers/Gabai/Doubles.Gluck.pdf), definicja 2.1 — mapa obrotu na brzegu i rozdzielenie typu gładkiego od topologicznego.

## Przypięte źródła
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R31-31-freedman-formy-przeciecia.tex`: `db143f4b75a68297010aef37442e7c9b857464d1`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R32-32-uchwyty-cassona.tex`: `1cdc13e47a12e83089c9ba3e054e35a25f477bc8`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R33-33-freedman-klasyfikacja.tex`: `26150cd65813c22539a33d2d0ab2feeb8f661bfa`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R35-35-egzotyczne-r4.tex`: `ae08bdfd078dcb7de850a8a164f42a28957d1635`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R36-36-grafy-wezly-cztery.tex`: `50020b7831c790ed449d2c007e639a1dc23206f6`
- `chapters/pl/graph_and_knot_theory/22-wezly-i-rozmaitosci-czterowymiarowe.tex`: `14172e2f77d6455f77ce2c218d239444c418da0b`
- `chapters/pl/graph_and_knot_theory/23-grafy-plumbingowe-formy-przeciecia-i-krata-e8.tex`: `aee554709ef45426521031f155f90854b4318402`
- `chapters/pl/graph_and_knot_theory/25-rachunek-kirby-ego-operacje-na-ramowanych-splotach-i-grafach.tex`: `8070b0f8bf8db34b1d3645bdc265b6375b0236b1`
- `chapters/pl/graph_and_knot_theory/26-wymierna-kontrakcja-od-grafow-plumbingowych-do-egzotycznych-cz.tex`: `cf2e1e33995582d9bf75c6709a02ac6291f3b0ef`
- `chapters/pl/graph_and_knot_theory/27-uogolniona-wymierna-kontrakcja-i-lancuchy-cpq.tex`: `a362a16170de4b45e4815b427a50ef7f2d0cfc29`
- `chapters/pl/graph_and_knot_theory/31-egzotyczna-czterorozmaitosc-parka-konstrukcja-i-topologia.tex`: `db03e5fd4042fcb097af0bb73c88a8d96dd54eee`
- `chapters/pl/graph_and_knot_theory/32-niezmienniki-seiberga-wittena-i-egzotycznosc-rozmaitosci-parka.tex`: `4edbc7f58b2b2d771afdf9b682be867200d02c8d`
- `chapters/pl/graph_and_knot_theory/33-chirurgia-wzdluz-wezla-i-niezmienniki-czterorozmaitosci.tex`: `fa8434ad8776cae733c0599cae609d5660482ab2`
- `chapters/pl/graph_and_knot_theory/34-od-grafow-plumbingowych-do-egzotycznych-struktur-gladkich-synt.tex`: `5158ccc4c8590a82dd9caa049b0c22cc71323ecc`
- `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`: `2f9c415001ae94d1a5b61d542f3aa7733f178f40`
- `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex`: `48b0cbe63af983517b750df1fcc5d74f3963be95`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- `chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex`: `baa937f791cd4c54ee310d1b652bb2758e280c6f`
- `chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex`: `035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`: `e09e6f3267e4b3143cd05e653d547217deb6932d`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex`: `21583003c5ade726c9691d1a839eb0f56e7788ce`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex`: `b2014aa408023686a366762d3341bf56041bef65`
- `chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex`: `39c91f05c6c841b0e85e7709ea35c574ad8b629c`
