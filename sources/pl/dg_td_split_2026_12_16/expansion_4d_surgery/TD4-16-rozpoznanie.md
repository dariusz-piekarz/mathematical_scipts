# TD4-16 — rozpoznanie i przygotowanie

Data: 17.12.2026. Baza: `c2d3cc11692fbff9b9e91dbf7e92b3d0724ff0de`. Właściciel: kontynuacja DG/TD, wyłączny zakres TD4-16. Etap przygotowania, nie audyt naprawczy, E3/DG-01 ani S3/R3.

## Rozliczenie istniejącego materiału

| Właściciel | Zakres rozpoznany | Decyzja |
|---|---|---|
| GT33 | wiersze 938–977: zastosowanie sumy Gompfa w konstrukcji; wcześniejszy knot surgery, obliczenia niezmienników | GT33 pozostaje właścicielem knot surgery i zastosowania; nie duplikować; ogólna konstrukcja sumy to TD4-16 |
| GT31 | m.in. 805, 978–1012: model powierzchni eliptycznej, zastosowanie kontrakcji symplektycznej | zachować, nie utożsamiać kontrakcji z sumą |
| GT34, R36 | syntezy przykładów i chirurgii, nie pełne wykłady ogólnego sklejenia normalnych wiązek | źródła kontekstowe; pozostają niezmienione |
| ALG06/07/08/10 | powierzchnie algebraiczne, przecięcia, rozdmuchania, minimalne modele, związki z topologią | właściciele konstrukcji algebraicznych; nie migrować |
| AT04/05/08/09/11 | van Kampen, Mayer–Vietoris, Künneth, orientacja, dualność, klasy Eulera/Thoma i wzór na samoprzecięcie | jawne wykorzystanie, bez powielania działów |
| DG16/17 | otoczenie tubularne, przecięcia, charakterystyczne klasy | wykorzystać pierwsze, klasy i dualność prowadzić po kanonicznym AT; na razie nie zmieniać DG |
| TD4-15 | ogólna chirurgia torusa, wzory grupy podstawowej, χ/σ, modele | poprzedni nieaktywny kandydat po odbiorze lokalnym i technicznym; zależność do wspólnej aktywacji |

W objętych kwerendą źródłach nie znaleziono pełnego wykładu sum wzdłuż powierzchni, rachunku torusów obrzeżnych ani lokalnego modelu Luttingera. Nie jest to globalny dowód nieobecności każdego wystąpienia słowa w bibliotece.

## Nowy materiał

1. Wiązki normalne i klasy Eulera, przeciwne samoprzecięcia, dane sklejenia; skręcenia przy trywialnym obramowaniu.
2. Van Kampen z grupą brzegu (bez założenia injektywności grup peryferyjnych), meridian, Mayer–Vietoris i warunki rozszczepienia.
3. Forma przecięcia otoczenia dyskowego dla dowolnego samoprzecięcia, charakterystyka Eulera, sygnatura oraz liczby Bettiego.
4. Torusy obrzeżne przy zerowych samoprzecięciach. Jądro w dopełnieniu przez dualność i wycięcie; iloraz całkowity przy dodatkowej nietorsyjności obu powierzchni. Produktowy przykład kontrolny. Pełna forma przecięcia w ogólności pozostaje poza udowodnionym zakresem.
5. Konstrukcja sumy symplektycznej w modelu normalnym i jawna forma na szyjce, uzgodnienie pól przez skalowanie/Mosera; odrębne przytoczenie twierdzenia McCarthy'ego–Wolfsona w 4D.
6. Lagrangian framing, jawny model symplektyczny Luttingera, działanie na meridianie i izotopia do reprezentanta liniowego, π₁/H₁, χ/σ i przykład T⁴.

## Wejścia zewnętrzne

- Gompf, [A new construction of symplectic manifolds](https://doi.org/10.2307/2118554), Ann. of Math. 142 (1995), 527–595; podstawowy zakres sumy symplektycznej.
- Ionel–Parker, [The symplectic sum formula for Gromov–Witten invariants](https://users.math.msu.edu/users/parker/AnnalsIP2.pdf), §2 (model sumy; bez przytaczania formuły GW).
- Hamilton, [Generalized fibre sums of 4-manifolds and the canonical class](https://arxiv.org/abs/0907.2671), odniesienie dla torusów obrzeżnych i ograniczenia rachunku formy przecięcia.
- McCarthy–Wolfson, [Symplectic gluing along hypersurfaces and resolution of isolated orbifold singularities](https://users.math.msu.edu/users/mccarthy/publications/orb3.pdf), Thm 4.2 (wprost przytoczone, nie dowodzone).
- Auroux–Donaldson–Katzarkov, [Luttinger surgery along Lagrangian tori and non-isotopy for singular symplectic plane curves](https://arxiv.org/abs/math/0206005), §2 (model lokalny, konwencja znaku określona w rozdziale).
- Addytywność Nowikowa, symplektyczne i lagranżowskie twierdzenia o otoczeniu oraz twierdzenie Mosera: jawne wejścia; nie deklaruje się ich ponownego dowodu.
- Niezmienniki gauge, ogólne formuły klas kanonicznych oraz dalsze operacje chirurgiczne pozostają w planowanych zakresach. Przy odbiorze E3/DG-01 rozstrzygnąć docelowe odsyłacze do twierdzeń Mosera/Weinsteina i dualności; przy aktywacji uwzględnić przenoszone identyfikatory DG.

## Kontrola mechaniczna

1280 wierszy, 6 sekcji, 20 jednostek (2 lematy, 4 stwierdzenia, 2 definicje, 7 twierdzeń, 3 wnioski, 2 przykłady), 15 środowisk proof, 21 unikatowych etykiet. 11 lokalnych wystąpień ref ma cele; 11 atlasref, 9 różnych celów, rozpoznanych w przypiętych plikach. Zbilansowane środowiska i nawiasy klamrowe. Nie jest to pełny resolver ani kompilacja.

| Kwalifikowany cel | Plik | Wiersz etykiety | Status |
|---|---|---:|---|
| `TOP-11::cor:samoprzeciecie-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | 4723 | źródłowy |
| `DG-16::thm:otoczenie-tubularne` | `chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex` | 917 | źródłowy |
| `TOP-11::thm:euler-zeros-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | 4589 | źródłowy |
| `TOP-04::thm:van-kampen` | `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | 920 | źródłowy |
| `TD4-15::thm:td4-torus-pi1` | `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex` | 174 | roboczy |
| `TOP-05::thm:mv-przestrzenie` | `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` | 784 | źródłowy |
| `TD4-15::prop:td4-torus-chi-sigma` | `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex` | 256 | roboczy |
| `TOP-11::thm:euler-thom-16` | `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | 4202 | źródłowy |
| `TOP-08::thm:kunneth-v4` | `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex` | 1782 | źródłowy |

TD4-15 nie należy jeszcze do aktywnego katalogu: jego dwa kwalifikowane cele mają obecnie znaczenie robocze, wymagają wspólnej aktywacji. Nie zmieniono masterów, katalogu, formalnych rejestrów ani routingu. Nie uruchomiono ponownie kompilacji TD4-15.

## Przypięte źródła

- `chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex`: `495bc938d7f13f9ef5b1906ffac7b08e26ab96da`
- `chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex`: `1004f3fa268c47cc41c6d64545b593556a28e6b4`
- `chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex`: `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c`
- `chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex`: `2543a4ed5aa0e07b55215c6471a318ae209b697a`
- `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex`: `48b0cbe63af983517b750df1fcc5d74f3963be95`
- `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex`: `b804bb787655339604ffc691a851e3fb10d7ae54`
- `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex`: `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- `chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex`: `91f9761129cc03d5553ecd130059071df873f3a0`
- `chapters/pl/differential_geometry_and_topology/17-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `11e21d14486676e9f61a332fdf096daf7a652231`
- `chapters/pl/graph_and_knot_theory/31-egzotyczna-czterorozmaitosc-parka-konstrukcja-i-topologia.tex`: `db03e5fd4042fcb097af0bb73c88a8d96dd54eee`
- `chapters/pl/graph_and_knot_theory/33-chirurgia-wzdluz-wezla-i-niezmienniki-czterorozmaitosci.tex`: `fa8434ad8776cae733c0599cae609d5660482ab2`
- `chapters/pl/graph_and_knot_theory/34-od-grafow-plumbingowych-do-egzotycznych-struktur-gladkich-synt.tex`: `5158ccc4c8590a82dd9caa049b0c22cc71323ecc`
- `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`: `2f9c415001ae94d1a5b61d542f3aa7733f178f40`
- `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`: `aed90f83dfb718f807ef12c991e8924746fd3394`
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R36-36-grafy-wezly-cztery.tex`: `50020b7831c790ed449d2c007e639a1dc23206f6`

Następnie: jeden zakresowy audyt naprawczy TD4-16; jeden E3/DG-01; jeden S3/R3; techniczny podgląd i wspólna aktywacja według planu.
