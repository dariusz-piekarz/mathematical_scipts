# HA-01–25 — jednorazowa rewalidacja zmian i uzgodnienie zależności (2026-12-27)

Właściciel HA-E3-S3. Przypięty kandydat źródłowy `4da1de09c6f1199b510e773a87a3429c4f9cef58`. Bez modyfikacji źródeł TeX, bez nowych przykładów i bez ponawiania pełnych E3/DG-01. Dowody wcześniejszych odbiorów: raporty DK-01 w lokalnym planie, M/E oraz [domknięcie HA-25](HA-25-DK01-partia-11-2026-12-27.md). Zgodność 25/25 aktualnych blobów porównana z ostatnimi wpisami M/E; 18/25 było identycznych, 7/25 wymagało odczytu kontekstowego.

## Siedem delt źródłowych

| Rozdział | Blob wcześniej odebrany | Blob aktualny | R3 | S3 | E3 delta | DG-01 delta | Uzasadnienie |
|---|---|---|---|---|---|---|---|
| HA-02 | `d0f3cb2e53911529135109194540d3de30f644d0` | `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c` | PASS | PASS | PASS | PASS | w. 417, dowód Dirichleta–Jordana: punkty końcowe przedziału końcowego to zbiór miary Lebesgue'a zero; Fubini, oszacowanie przez C i przypadek g(δ)=0 pozostają ważne. |
| HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | PASS | PASS | PASS | PASS | w. 609 i 777, thm:dt-HL-pointwise-approx oraz thm:dt-dyadic-weak. Całka K po całej R^d to dokładnie hipoteza twierdzenia; łańcuch od Q do kolejnych rodziców ma objętości 2^{jd}\|Q\|, więc tylko skończenie wiele przekracza próg średniej dla f∈L¹ i t>0. Przypadek pustej rodziny i rozłączność maksymalnych kostek bez zmian. |
| HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | PASS | PASS | PASS | PASS | w. 322, odsyłacz HA-13::ex:dt-riesz-l2. Aktualny cel istnieje, m₁(ξ)=−i sign(ξ) (w zerze 0) i symbol Hilberta w L², zgodna unitarna normalizacja. Porównanie ma charakter tematyczny: HA-12 uzasadnia równość symboli samodzielnie, HA-13 korzysta z twierdzenia o H, brak nowego cyklu dowodowego. |
| HA-18 | `dcafa8e332c40318c60bfdd3c256f1d92c549043` | `1c8207cc9a1089b2665bde6e3e60bb2934c64084` | PASS | PASS | PASS | PASS | w. 165, thm:dt-Hs: naturalne zanurzenie H^s→H^t przy s≥t. Oba jako podprzestrzenie S′, odwzorowanie identycznościowe, b_{t−s}∈(0,1], stąd iniektywność i norma ≤1; s=t również. |
| HA-19 | `f053958a5358b7a6cb548c6b2d3b34a9da0493ed` | `4e3628a9627a81a0fb48a0ad02ebb8e64722849f` | PASS | PASS | PASS | PASS | w. 339 i 1061–1063: cor:dt-lorentz-holder, thm:dt-holmstedt. Hölder dla miary dt/t zachodzi także przy q=1 lub ∞ i wykładniku sprzężonym; klasy L^{p_i}→L⁰ według tej samej relacji p.w., iniektywność i liniowość i ciągłość lokalnie według miary z Czebyszewa dla p_i<∞, dla ∞ z normy supremum istotnego; σ-skończoność zapewnia Hausdorffa. |
| HA-20 | `24d1f6ac1e2288b1a3fcb3c7505369ed71cbc816` | `f423edc06ac094a4ca56131885f96f527031658c` | PASS | PASS | PASS | PASS | w. 133–135, 859–863, 969, 1051. H¹_at zdefiniowano jako podzbiór klas L¹; f↦f jest liniowe, iniektywne, \|\|f\|\|₁≤\|\|f\|\|_H¹. G_s=\|U(s,·)\|^q, więc całka z G_s^{1/q} po R^d jest całką z \|U\|, q>0; czynnik 2 w oszacowaniu realnej i urojonej części bez zmian. W aproksymacji b wspartą w Q_k i o zerowej całce: jawne ∫_{Q_k} b=0, korekta średniej ma normę L¹ ≤\|\|h_N−b\|\|₁, więc łączny błąd ≤2\|\|h_N−b\|\|₁. |
| HA-21 | `672a4fa3198e0dc025978f5b5cf942660f8edd7e` | `77eeb272579a7c18d59e7a44e08909e27f395a5d` | PASS | PASS | PASS | PASS | w. 877–886, ex:dt-hardy-zero-integral-not-sufficient. Przestrzeń po prawej to jądro ciągłej całki w L¹, odwzorowanie f↦f (norma L¹) liniowe i ciągłe przez HA-20; niesurjektywność z niezmienionego kontrprzykładu o normie L¹=2 i zerowej całce, test obciętym logarytmem daje log N+1−(2log2−1)→∞. Zmieniono tylko końcowy wniosek, nie dane i nie rachunek. |

Kontrola statyczna równoważności: wszystkie etykiety, kolejność i nazwy środowisk oraz liczba przykładów bez zmian. 13/13 wcześniejszych przykładów w siedmiu rozdziałach zachowuje dane i rachunki; w HA-21 przejrzano zmieniony wniosek. E3/DG-01 to lokalne rewalidacje, nie nowe formalne odbiory. Zapisano poprzednie rekordy w M/E i zachowano historyczne statusy techniczne.

## Zależności

Porównano wszystkie jawne mapy ostatnich lokalnych odczytów M (dowodowe i tematyczne) i E (`source_revalidation.dependency_blobs`) dla 25 rozdziałów, pobierając wskazane pliki na przypiętej bazie. Rozliczono 27 rozbieżności M w mapach bezpośrednich, 4 w tematycznych; 21 rozbieżności w mapach E pokrywa się z zakresem M. Pozostałe wpisy tych map zgodne. Porównanie dotyczy ostatnich lokalnych wpisów, nie przenosi historycznych dowodów technicznych.

| Rozdział | Zależność | Blob z dowodu | Aktualny blob | Uzgodnienie zakresowe |
|---|---|---|---|---|
| HA-02 | HA-03 | `1a7fa377890d71689fdbe270fa29398d9e6c90a8` | `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` | HA-02 w. 181/190 zapowiada dodatnią aproksymację jedności i średnie Fejéra, obecne w HA-03; nie jest przesłanką dowodu. |
| HA-03 | HA-02 | `d0f3cb2e53911529135109194540d3de30f644d0` | `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c` | Zmiana nazwy punktów końcowych w dowodzie bez zmiany tezy, normalizacji lub założeń; przekazywane wyniki bez zmian. |
| HA-04 | HA-02 | `d0f3cb2e53911529135109194540d3de30f644d0` | `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c` | Zmiana nazwy punktów końcowych w dowodzie bez zmiany tezy, normalizacji lub założeń; przekazywane wyniki bez zmian. |
| HA-05 | HA-15 | `5e3a4b0e2429ce34cc1146ccde5ab920bcfefbe5` | `e743c3b99990260f63346b976306ac006d47ba3e` | HA-05 w. 112: cor:dt-hilbert-riesz-projections-lp dla 1<p<∞; aktualny cel dopisuje typy P_+, P_{≥0} i definicję P₀, formuły oraz ograniczoność bez zmian. Zgodność z L² i projekcjami częstotliwościowymi zachowana. |
| HA-06 | HA-02 | `d0f3cb2e53911529135109194540d3de30f644d0` | `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c` | Zmiana nazwy punktów końcowych w dowodzie bez zmiany tezy, normalizacji lub założeń; przekazywane wyniki bez zmian. |
| HA-07 | HA-08 | `e88eec5f7e161e4981d27dfbfcde524c1be50fa3` | `c15b98bce21563b46553f8caef497ae70c9bdb72` | HA-07 w. 429: thm:ha-fft-complexity nadal daje O(N log N) dla N=2^m≥2 przy dostępnych czynnikach, z jawnym modelem kosztu; N=1 identyczność. |
| HA-09 | GMT-01 | `dc0617f5844848512a5423e7b171c7326691ae9f` | `c6097075c80a0373299a764c6299bdd8d7e0b16b` | thm:5r-24 oraz thm:HL-weak-24: sformułowania identyczne; w HA-09 rodzina niepusta, ograniczone promienie i ośrodkowość R^d. Dowód 5r doprecyzowano przez wybór najmniejszego indeksu punktu zbioru gęstego; bez zmiany wniosku. |
| HA-09 | GMT-02 | `3cc5e673bc5ea8f56ccdfecd205765d024695342` | `13bcbd5da2fb9baa8c418f34c700b361a9b169c4` | Po rozdzieleniu starego źródła w GMT-02 zachowano thm:lebesgue-diff-25 (tylko tytuł) i cor:cubes-differentiation-25 (treść identyczna). Definicja średniej i punktu Lebesgue'a zgodna; odsyłacze kontekstowe HA-09/14. |
| HA-10 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Definicja M i słabe/silne oszacowania oraz różniczkowanie dyadyczne bez zmian; obie delty nie zmieniają zastosowań. |
| HA-10 | HA-19 | `f0bceae64740ab523ff71b96614a08541c6fc8ed` | `4e3628a9627a81a0fb48a0ad02ebb8e64722849f` | HA-10 w. 398, odsyłacz tematyczny, sec:ha-lorentz zachowuje zakres metod K/J i interpolacji; odsyłacz nie jest przesłanką twierdzenia. |
| HA-12 | HA-13 | `7a20667c25aef469f05b0ef871f84c6b2ce504a2` | `6b3c61a039fdd81240e01c719cafa24116d52636` | Aktualny ex:dt-riesz-l2 ma dokładnie stosowany symbol; dopisane typy i R₁=H przy d=1, HA-12 porównuje symbole samodzielnie. |
| HA-13 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-14 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Zastosowanie thm:dt-dyadic-weak do |f|/h∈L¹, dodatni próg; łańcuch rodziców ma tę samą treść, teza bez zmian. |
| HA-14 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-14 | GMT-02 | `3cc5e673bc5ea8f56ccdfecd205765d024695342` | `13bcbd5da2fb9baa8c418f34c700b361a9b169c4` | Po rozdzieleniu starego źródła w GMT-02 zachowano thm:lebesgue-diff-25 (tylko tytuł) i cor:cubes-differentiation-25 (treść identyczna). Definicja średniej i punktu Lebesgue'a zgodna; odsyłacze kontekstowe HA-09/14. |
| HA-15 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Definicja M i słabe/silne oszacowania oraz różniczkowanie dyadyczne bez zmian; obie delty nie zmieniają zastosowań. |
| HA-15 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-17 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Definicja M i słabe/silne oszacowania oraz różniczkowanie dyadyczne bez zmian; obie delty nie zmieniają zastosowań. |
| HA-17 | HA-18 | `c8178a90c16e921b07c68de9c7ff8176ef9d25e2` | `1c8207cc9a1089b2665bde6e3e60bb2934c64084` | Odsyłacz tematyczny do potencjałów Bessela, sekcja nadal istnieje; nie jest używany w dowodzie. |
| HA-20 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | thm:dt-HL-pointwise-approx dla f∈L¹, jądro ρ o całce 1; jawna dziedzina całki odpowiada dotychczasowej hipotezie. Pozostałe oszacowania maksymalne bez zmian. |
| HA-20 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-21 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Definicja M i słabe/silne oszacowania oraz różniczkowanie dyadyczne bez zmian; obie delty nie zmieniają zastosowań. |
| HA-21 | HA-20 | `24d1f6ac1e2288b1a3fcb3c7505369ed71cbc816` | `f423edc06ac094a4ca56131885f96f527031658c` | Stwierdzenie prop:dt-hardy-banach: norma L¹ kontrolowana przez atomową, gęstość sum skończonych, warunek zerowej całki i iniektywność; zastosowania w. 500,607,713,884 zgodne. |
| HA-21 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-22 | HA-09 | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` | Zastosowanie thm:dt-dyadic-weak do |f|/h∈L¹, dodatni próg; łańcuch rodziców ma tę samą treść, teza bez zmian. |
| HA-22 | HA-12 | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | Zmiana wyłącznie odsyłacza porównującego symbole Hilberta/Riesza; wszystkie twierdzenia o Hilbercie i odsyłacze wykorzystywane przez ten rozdział niezmienione. |
| HA-23 | HA-18 | `dcafa8e332c40318c60bfdd3c256f1d92c549043` | `1c8207cc9a1089b2665bde6e3e60bb2934c64084` | HA-23, w. 1652, 1712 i 2125: definicja J^s, izometria i równość H^m=W^{m,2} bez zmian; s≥t — terminologia. |
| HA-12 | HA-14 | `665588aedda95a180703e6cffc05e0ece405ae6a` | `c4787f9c397af0cd9f2f20dafcdfaa407f9c7511` | HA-12 końcowa uwaga wskazuje dalszy materiał: CZ (HA-14), oszacowania M. Riesza, obcięcia (HA-15), Hardy (HA-20), BMO i przypadki końcowe (HA-21), obecny w tych źródłach; jawnie bez użycia w dowodach HA-12. |
| HA-12 | HA-15 | `5e3a4b0e2429ce34cc1146ccde5ab920bcfefbe5` | `e743c3b99990260f63346b976306ac006d47ba3e` | HA-12 końcowa uwaga wskazuje dalszy materiał: CZ (HA-14), oszacowania M. Riesza, obcięcia (HA-15), Hardy (HA-20), BMO i przypadki końcowe (HA-21), obecny w tych źródłach; jawnie bez użycia w dowodach HA-12. |
| HA-12 | HA-20 | `af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa` | `f423edc06ac094a4ca56131885f96f527031658c` | HA-12 końcowa uwaga wskazuje dalszy materiał: CZ (HA-14), oszacowania M. Riesza, obcięcia (HA-15), Hardy (HA-20), BMO i przypadki końcowe (HA-21), obecny w tych źródłach; jawnie bez użycia w dowodach HA-12. |
| HA-12 | HA-21 | `3c93c53056c0c1eec548b475dab53669ddad4da4` | `77eeb272579a7c18d59e7a44e08909e27f395a5d` | HA-12 końcowa uwaga wskazuje dalszy materiał: CZ (HA-14), oszacowania M. Riesza, obcięcia (HA-15), Hardy (HA-20), BMO i przypadki końcowe (HA-21), obecny w tych źródłach; jawnie bez użycia w dowodach HA-12. |

Migawka aktualnych wejść M/E (wraz z HA-01–25):
- `chapters/pl/harmonic_analysis/01-uklady-ortogonalne-i-wspolczynniki-fouriera.tex`: `f727e1290b566f163c396cf4de6e06e9d01a5518`
- `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex`: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`
- `chapters/pl/harmonic_analysis/07-dyskretna-transformacja-fouriera.tex`: `91ac4749a5e25748036edce514e1a80da600723c`
- `chapters/pl/harmonic_analysis/09-operator-maksymalny.tex`: `071b2dfc846354d1cd5675363f63e7813e63cf0f`
- `chapters/pl/harmonic_analysis/19-przestrzenie-lorentza-i-interpolacyjne.tex`: `4e3628a9627a81a0fb48a0ad02ebb8e64722849f`
- `chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex`: `0bb65bfe5fe722a4588ebf8624c9c26df8bd7f5a`
- `chapters/pl/harmonic_analysis/04-zbieznosc-jednostajna-i-punktowa.tex`: `6af46725ec760ded7351cdf13ba1fdcaca042f7e`
- `chapters/pl/harmonic_analysis/13-transformaty-riesza.tex`: `6b3c61a039fdd81240e01c719cafa24116d52636`
- `chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex`: `2e3675736b0a43a09ead1e5bf03098790b8253ab`
- `chapters/pl/harmonic_analysis/10-interpolacja-rzeczywista.tex`: `adfc78b82128a96fab9e86c164c109b4324c2987`
- `chapters/pl/harmonic_analysis/14-rozklad-i-teoria-calderona-zygmunda.tex`: `c4787f9c397af0cd9f2f20dafcdfaa407f9c7511`
- `chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex`: `1c8207cc9a1089b2665bde6e3e60bb2934c64084`
- `chapters/pl/harmonic_analysis/15-maksymalne-obciecia-i-zbieznosc.tex`: `e743c3b99990260f63346b976306ac006d47ba3e`
- `chapters/pl/harmonic_analysis/20-przestrzenie-hardyego.tex`: `f423edc06ac094a4ca56131885f96f527031658c`
- `chapters/pl/harmonic_analysis/16-mnozniki-fouriera-michlin-hormander.tex`: `31d4a936558edbb234a4fe5baa65860776dd95ad`
- `chapters/pl/harmonic_analysis/23-teoria-littlewooda-paleya.tex`: `8b5d5e8a86b1d8bafaec3a62f35ce49258bfc080`
- `chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex`: `3a7c49fb086bc2ff9da2e3e8923991fc1e294087`
- `chapters/pl/geometric_measure_theory/01-twierdzenia-pokryciowe-vitaliego-i-besicovitcha.tex`: `c6097075c80a0373299a764c6299bdd8d7e0b16b`
- `chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex`: `13bcbd5da2fb9baa8c418f34c700b361a9b169c4`
- `chapters/pl/distribution_theory/12-splot-funkcji-i-young.tex`: `b7f6cc447cbf230e4230225cfeb10c81ecbb0495`
- `chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex`: `c6c6a4acd43aa160438236599faceab0bbe95bad`
- `chapters/pl/distribution_theory/10-dystrybucje-temperowane-i-fourier.tex`: `c404a71c4f029968538eab07a92fd5a4ef14516e`
- `chapters/pl/distribution_theory/04-lokalnosc-nosniki-i-przedluzanie.tex`: `90721ae4092ec7edfd0bc8b90232f71d176464e5`
- `chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex`: `2312e3e42efd784285c58712f17341ed886f5893`
- `chapters/pl/partial_differential_equations/16-oszacowania-calderona-zygmunda-i-schaudera.tex`: `b35f65dc3d11557b2bf54195a4204417271af139`
- `chapters/pl/operator_theory/09-algebry-banacha-widmo-i-promien-spektralny.tex`: `a7ab69bee92edb2f604e7ecfbd01e1da797587f6`
- `chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex`: `332c62d9eccd6b590c69242f6033b953fbb997bd`
- `chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex`: `19604981bfd7bdb9f377169abf13b134244628d9`
- `chapters/pl/distribution_theory/15-transformacja-fouriera-funkcji-radialnych.tex`: `08bcdd95072e05301a79e0c3056bb2846f0146bd`
- `chapters/pl/distribution_theory/21-rozwiazania-fundamentalne.tex`: `5d39bbe3529280fb82e31d8d0b96ff75170074bc`
- `chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex`: `4ffef9134b31be75daf4d26c07d4baf70ab90448`
- `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`: `352c6ee2ac2642cc234614baeca3f0ff19c360ff`
- `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`: `d99c0a234b78c65477587b9043a67a012b19db11`
- `chapters/pl/topological_groups/07-miara-haara-na-grupach-lokalnie-zwartych.tex`: `fc52ea0ef030f5cab5c19cecef16e51dd9878d68`
- `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex`: `9f219d4462f70a91f8f366b125c2c8ff21ea5954`
- `chapters/pl/operator_theory/13-ciagly-rachunek-funkcyjny-i-przemienne-cstar-algebry.tex`: `7c51c6b837ccc6eed18041aa01c134ae83e433ec`
- `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex`: `30091fad12a19e8bc03c3067f84f30c847e43dfe`
- `chapters/pl/distribution_theory/13-interpolacja-zespolona-i-hausdorff-young.tex`: `7092d1704dd1f3a003209958a94bea9822790854`
- `chapters/pl/partial_differential_equations/10-zanurzenia-i-zwartosc-sobolewa.tex`: `7c5a6eddab393a55f8266559908736708c6d63b5`
- `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex`: `a929412e3ed8784163d6fd3101c468d518a836a3`
- `chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex`: `dfd8c662d38147ae1a02d655aafdb2d69e24dc22`
- `chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex`: `f6133ce4bd38f75938f0ca00e32c91382d0fc29c`
- `chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex`: `f98dda3812c594d9ed423cae9899c85c06e1c9f1`
- `chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex`: `b274553bd95a29c9ef8ee594b1460a25a1951c81`
- `chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex`: `22df660b717037c6abeff910cf2d5fd72971acc2`
- `chapters/pl/harmonic_analysis/02-jadro-dirichleta-i-zbieznosc-punktowa.tex`: `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c`
- `chapters/pl/harmonic_analysis/05-sumowalnosc-i-zbieznosc-srednich.tex`: `457e6e53f258b3d0de3046c5bcf6774124b1d996`
- `chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex`: `ef6e61bf4675a8ebfe18e37388ed8f814aa0f25d`
- `chapters/pl/harmonic_analysis/08-algorytmy-szybkiej-transformacji-fouriera.tex`: `c15b98bce21563b46553f8caef497ae70c9bdb72`
- `chapters/pl/harmonic_analysis/17-potencjaly-riesza-i-hls.tex`: `138b9943beb0a985a8588dd521d829d4efc806db`
- `chapters/pl/harmonic_analysis/21-bmo-i-dualnosc.tex`: `77eeb272579a7c18d59e7a44e08909e27f395a5d`
- `chapters/pl/harmonic_analysis/22-wagi-muckenhoupta.tex`: `e24e00680aff4de6a5412b58b3d9a02afbeb3479`
- `chapters/pl/harmonic_analysis/24-przestrzenie-besowa-i-triebel-lizorkina.tex`: `a5a13b4f91cfb1cc433654a42da0df042e6e647a`
- `chapters/pl/harmonic_analysis/25-splot-na-grupach.tex`: `bfe8ef7f9b149f698770a18146f8c004ea652919`

Właściwe zastosowania rozliczone na poziomie zmienionych jednostek; nie jest to dowód kompletności globalnego grafu zależności. W GMT-02 pojawiło się twierdzenie o silnym typie operatora maksymalnego i przykład braku typu (1,1) (thm:gmt02-maximal-strong, ex:gmt02-maximal-not-l1), pokrywające się z HA-09. W globalnym audycie spójności sprawdzić kanonicznego właściciela, zasadność zachowania obu wersji i ewentualne odsyłacze; nie zmieniano GMT ani HA poza uzgodnionym zakresem.

## Punkt wznowienia

25/25 źródeł HA zgodnych z lokalnymi dowodami DK-01 po rewalidacji. 19 wpisów M i 14 wpisów E zaktualizowano przy zachowaniu historii. Brak zmian merytorycznych w źródłach i brak nowych defektów w rozliczanym zakresie. Nie nadano globalnego PASS: do centralnego odbioru pozostają aktualny CI, PDF i resolver/indeks oraz globalna spójność (w tym duplikaty po migracji). Odczyt ręczny i porównania w JS na źródłach GitHub; brak checkoutu, nie uruchomiono CLI pilotażu, walidatora kodu, kompilacji lub pełnego resolvera. Nie uruchamiać ponownie odebranych zakresów bez rzeczywistej zmiany wejść.
