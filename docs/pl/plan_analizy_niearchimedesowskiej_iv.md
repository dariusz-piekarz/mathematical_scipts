# ANI4: Niearchimedesowska geometria analityczna

**Plan zatwierdzony: 56 rozdziałów, 8 części.**
Stan: użytkownik zatwierdził 1 I 2027 o 00:09:57 CET natychmiastowe
przejście do ANI4 po pełnym odbiorze i dostarczeniu ANI3. Realizacja po
jednym rozdziale, z pełnymi dowodami i audytami; kolejny rozdział bez
czekania na zgodę, jeden meldunek o zakończeniu i rozpoczęciu. Pełny
PDF dopiero po odbiorze tomu. ANI3 odebrany i dostarczony: 342 strony, 8/8 CI, ITER6 b15c009. ANI4: 56/56 rozdziałów i wprowadzenie odebrane produkcyjnie na ITER6 1a0350a; 420 stron, 605 dowodów, 155 przykładów, 8/8 właściwych bramek.
Przegląd źródeł repozytorium ITER6: d53eb61, aktualny HEAD
przy zapisie: aeb0249.

## Rozdzielenie odpowiedzialności pomiędzy tomami

- TCN: struktura ciał z wartościowaniem, rozszerzenia, Hensel,
  ciała reszt, dyskretne i wyższe wartościowania, Puiseux,
  Levi-Civita i Hahn (TCN-30–35); nie powtarzamy tych konstrukcji.
- ANI1: rachunek ultrametryczny, szeregi i normy Gaussa, zera i
  krotności, twierdzenie przygotowawcze Weierstrassa i twierdzenie Weierstrassa o dzieleniu (ANI1-13–15),
  lokalna analityczność w charakterystyce 0 i p (ANI1-18–25),
  Puiseux/Levi-Civita/Hahn (ANI1-26–38).
- ANI2: miara, całkowanie, analiza harmoniczna; nie kopiujemy teorii
  miary do geometrii, lecz w odpowiednim miejscu odsyłamy do niej.
- ANI3: przestrzenie lokalnie wypukłe i Banacha, iloczyny tensorowe,
  dualność, nuklearność, algebry Banacha i ich widmo Berkovicha
  (plan ANI3-33–40, zwłaszcza 35). ANI4 rozbudowuje strukturę
  geometryczną, snopy i morfizmy, nie powtarza teorii widma.
- AP: różniczki Kählera, gładkość i étale (AP-22), uzupełnienia,
  Henselowskość, wartościowania, Chevalley, płaskość i zstępowanie
  (AP-23–30,38–40).
- AG: analityfikacja zespolona, schematy, snopy, kohomologia, dywizory,
  krzywe, odmiany abelowe, geometria toryczna (AG-09,11–19,21–24).
  W ANI4 należą do nas wersje ultrametryczne, warunki ich zgodności
  oraz przykłady braku analogii. RGA (01–30) pozostaje właścicielem
  rzeczywistej geometrii analitycznej. AZ3 i geometria zespolona
  zachowują własne zakresy.
- Pełna p-adyczna teoria Hodge'a, diamenty, kohomologia pryzmatyczna,
  arytmetyczna geometria algebraiczna i teoria reprezentacji będą
  osobnymi tematami; nie rozciągamy ANI4 na całe te dziedziny.

## I. Algebry afinoidalne (01–08)

1. Od lokalnej analityczności do geometrii globalnej: przykłady nieciągłości
   geometrycznych intuicji archimedesowskich; algebry funkcji i punkty.
2. Algebry Tate'a i ważone algebry Gaussa: ścisłe i nieścisłe promienie,
   własność uniwersalna, normy i dokładne warunki zbieżności.
3. Twierdzenie Weierstrassa o dzieleniu i twierdzenie przygotowawcze Weierstrassa w algebrach Tate'a, zmiana
   współrzędnych; wielowymiarowe rozszerzenie ANI1-14.
4. Noetherowskość, domknięcie ideałów, ścisłość homomorfizmów oraz moduły skończone.
5. Normalizacja Noether, wymiar, analityczne twierdzenie o zerach; ścisłe
   algebry afinoidalne i ograniczenia w przypadku nieścisłym.
6. Redukcja kanoniczna i stopniowana, elementy ograniczone i topologicznie nilpotentne.
7. Iloczyny, uzupełnione iloczyny tensorowe algebr afinoidalnych, zmiana ciała.
8. Dyski i polidyski, pierścienie i polipierścienie, torusy; jawne normy
   Gaussa i Laurenta oraz zasada maksimum.

## II. Geometria sztywna (09–16)

9. Punkty klasyczne i Spm(A), ciała reszt, niewystarczalność zwykłej topologii.
10. Dziedziny Laurenta, Weierstrassa i wymierne: równania i własności uniwersalne.
11. Dziedziny afinoidalne i twierdzenie Gerritzena–Grauerta o pokryciach wymiernych.
12. G-topologia Tate'a, pokrycia dopuszczalne, snop strukturalny.
13. Twierdzenie Tate'a o acykliczności, kompleksy Čecha; pełny dowód
    w odpowiedniej klasie pokryć wymiernych.
14. Sklejanie przestrzeni sztywnych, produkty włókniste, zanurzenia otwarte i domknięte.
15. Różniczki analityczne, przestrzenie styczne, gładkość, étale, jakobian
    i ciąg przechodniości różniczek w analitycznym kontekście.
16. Wymiar, osobliwości, normalizacja, płaskość i morfizmy skończone;
    jawne hipotezy analityczne zamiast automatycznego przenoszenia AP.

## III. Snopy i twierdzenia globalne (17–24)

17. Snopy koherentne na afinoidach i moduły skończone, wiązki wektorowe.
18. Kohomologia koherentna, pokrycia acykliczne, obliczenia dysków,
    pierścieni i przestrzeni rzutowych.
19. Przestrzenie quasi-Stein, twierdzenia A i B Kiehla, ograniczenia i granice projektowe.
20. Morfizmy właściwe, rozdzieloność, względny brzeg i zwartość:
    dokładne rozróżnienia.
21. Twierdzenia Kiehla o koherencji wyższych obrazów prostych i obrazie
    właściwym; porównanie z Chevalleyem i Remmertem.
22. Analityfikacja schematów skończonego typu; funktorialność, włókna,
    porównanie morfizmów.
23. Niearchimedesowskie GAGA dla schematów właściwych: snopy, kohomologia,
    analityczne podprzestrzenie przestrzeni rzutowych.
24. Dywizory Cartiera, funkcje meromorficzne, grupa Picarda, residua
    i jawne przykłady.

## IV. Geometria Berkovicha (25–32)

25. M(A) jako przestrzeń punktów analitycznych, ciała H(x), redukcje i
    wymiary, gęstość punktów sztywnych w ścisłym nietrywialnym przypadku.
    Ogólna konstrukcja widma pozostaje w ANI3-35.
26. Prosta afiniczna i rzutowa Berkovicha, punkty typów 1–4 nad zupełnym
    algebraicznie domkniętym K, rodziny kul, zanik typu 4 przy zupełności sferycznej.
27. Struktura drzewa, drogi, topologia, retrakcja pierścienia, lokalna
    zwartość mimo braku lokalnej zwartości C_p (w odpowiedniej klasie przestrzeni).
28. Obszary analityczne i dziedziny wymierne, snop strukturalny, przestrzenie
    dobre (good) i ogólne, ścisłe i nieścisłe.
29. Sklejanie przestrzeni Berkovicha, produkty i rozszerzenia skalarów.
30. Morfizmy, włókna, względny brzeg, właściwość, étale i gładkość.
31. Kohomologia koherentna i topologiczna oraz wpływ klasy przestrzeni;
    nie zakładać bezwarunkowo metryzowalności czy lokalnej ściągalności.
32. Porównanie przestrzeni sztywnych i Berkovicha w odpowiednich
    kategoriach przestrzeni ścisłych, parazwartych/quasi-rozdzielonych;
    punkty klasyczne i wszystkie półnormy.

## V. Modele formalne i geometria adyczna (33–40)

33. Spf(A), ideały definicji, formalna skończona prezentacja i snopy.
34. Włókna generyczne i specjalne, specjalizacja i tuby, modele dysku i pierścienia.
35. Rozdmuchania dopuszczalne i twierdzenie Raynauda o lokalizacji
    kategorii formalnych modeli; najpierw zupełne DVR i kategoria qcqs.
36. Redukcja dobra, zła i półstabilna, modele regularne, równanie xy=π.
37. Pierścienie i pary Hubera, f-adyczność, topologicznie nilpotentna
    jednostka, ciągłe wartościowania dowolnej rangi.
38. Spa(A,A+), topologia spektralna, wymierne lokalizacje, specjalizacje,
    punkty rangi większej niż 1 także nad bazą rangi 1.
39. Snopy O,O+ na Spa, warunki sheafy, strongly noetherian i stably
    uniform; kontrprzykłady bezwarunkowej snopowości, sklejanie i morfizmy.
40. Porównanie sztywnych, Berkovicha i adycznych; modele formalne,
    maksymalne uogólnienia i ilorazy Hausdorffa w odpowiednich klasach
    (przestrzenie Spa nie są w ogólności przestrzeniami Hausdorffa).

## VI. Krzywe, szkielety i tropikalizacja (41–48)

41. Dyski i pierścienie Berkovicha w krzywych gładkich, redukcje,
    typy punktów, węzły.
42. Skończone pokrycia krzywych, modele półstabilne i wierzchołki,
    twierdzenie o półstabilnej redukcji z warunkami zmiany bazy.
43. Szkielety krzywych, graf dualny, metryka −log|q|, retrakcje i
    wzór na rodzaj krzywej (b_1 grafu plus rodzaje komponentów).
44. Funkcje harmoniczne i odcinkowo afiniczne na szkielecie,
    formuła nachyleń i wzór Poincarégo–Lelonga.
45. Krzywe eliptyczne o redukcji multiplikatywnej, uniformizacja Tate'a,
    E_q^an ≅ G_m^an/q^Z dla 0<|q|<1, j(q), koło i redukcja.
46. Krzywe Mumforda, grupy Schottky'ego, jakobiany i uniformizacja
    niearchimedesowska bez dublowania algebraicznej teorii AG.
47. Tropikalizacja torusów i odmian, początkowe degeneracje, min-plus,
    wielościany i twierdzenia porównawcze w odpowiednich hipotezach;
    przykłady w charakterystykach 0 i p.
48. Tropikalizacja a szkielet, kompaktifikacja, wierna tropikalizacja
    krzywych i ograniczenia w wyższym wymiarze; związki z teorią potencjału.

## VII. Kohomologie i nowoczesne kierunki (49–52)

49. Topologia i snopy étale, skończone pokrycia étale, grupa podstawowa,
    rozgałęzienie; porównanie Artina–Schreiera oraz Kummera (n odwracalne).
50. Kohomologia étale i porównania, w szczególności odmiany właściwe,
    współczynniki torsyjne i ℓ-adyczne, hipotezy dotyczące charakterystyki reszt.
51. Analityczna kohomologia de Rhama, ograniczenia lematu Poincarégo
    na domkniętych dyskach (małe dzielniki), pierścienie, dagger i
    kontrolowana nadzbieżność.
52. Ciała, algebry i przestrzenie perfektoidalne w charakterystyce
    resztowej p, tilting, prawie czystość, jawne przykłady C_p i
    uzupełnienia F_p((t^{1/p^∞})). Głębokie twierdzenia jawnie oznaczone;
    pozostałą teorię Hodge'a, diamenty i pryzmaty pozostawiamy osobnym tomom.

## VIII. Inne ciała i granice uogólnień (53–56)

53. Porównanie geometrii rangi 1 nad Q_p, jego rozszerzeniami, C_p i
    F_q((t)); charakterystyka dodatnia: Frobenius nie jest na ogół étale,
    nierozdzielczość i ograniczenia kryteriów różniczkowych.
54. Puiseux i ciała Hahna rangi 1: konieczność uzupełnienia Puiseux,
    promienie, redukcja, typy punktów i przykłady zupełności sferycznej
    pod właściwymi hipotezami, po przejściu do algebraicznie domkniętej bazy.
55. Ciało Levi-Civity: geometria względem naturalnego wartościowania rangi 1,
    polidyski, redukcja i przykłady w odpowiedniej kompleksyfikacji.
    Ścisłe rozróżnienie od porządkowej geometrii nad ciałem rzeczywiście
    domkniętym oraz słabej zbieżności w ANI1–3.
56. Hahn dowolnej rangi, wyższe ciała lokalne, wartościowania złożone,
    warunki istnienia zgrubienia rangi 1, topologicznie nilpotentnej
    jednostki i f-adyczności. Gdy dodatnia wartość γ=v(π) ma współkońcowe
    wielokrotności, topologia pierścienia wartościowania jest (π)-adyczna,
    także w pewnych przypadkach wyższej rangi (np. Z×Z leksykograficznie).
    Przy braku przeliczalnej rodziny współkońcowej pełna topologia wartościowania
    nie spełnia pierwszego aksjomatu przeliczalności. Kiedy klasyczna geometria Tate'a nie
    ma zastosowania; wartościowanie trywialne i nieścisłe promienie,
    zbiory definiowalne w strukturach analitycznych Henslowskich
    jako odrębna teoria. Tabela hipotez i kontrprzykładów.

## Polityka dowodów i źródła

Nad zupełnym ciałem rangi 1 dowody ogólne podajemy raz, a przy
przykładach systematycznie używamy Q_p, C_p, F_q((t)), odpowiednich
ciał Hahna i Levi-Civity. W przypadkach, gdy twierdzenie wymaga
dyskretnej, nietrywialnej lub sferycznie zupełnej wartości,
algebraicznego domknięcia, doskonałości, charakterystyki 0,
warunku noetherowskiego lub odwracalności liczby całkowitej,
hipoteza musi być jawna. W wyższej randze nie zakładamy automatycznie
istnienia rzeczywistej normy zgodnej z wartościowaniem.

Pełne dowody zasadniczych konstrukcji, precyzyjnie udokumentowane
wyniki zewnętrzne (numer, wersja, hipotezy, strona/sekcja) tam,
gdzie pełny dowód głębokiego wyniku wykracza poza możliwości tomu;
konsekwencje rozwijamy dowodowo. DG-01/E3/S3/R3, regresje, resolver,
identyfikatory źródłowe, lokalny skład i odbiór po każdym rozdziale.
Bez ćwiczeń; pełny PDF po odbiorze całego tomu.

Źródła pierwotne i podstawowe sprawdzone przy planowaniu:

- Tate, *Rigid analytic spaces*, Invent. Math. 12 (1971).
  https://doi.org/10.1007/BF01403307
- Berkovich, *Spectral theory and analytic geometry over non-Archimedean
  fields*, AMS Math. Surveys and Monographs 33 (1990).
- Berkovich, *Étale cohomology for non-Archimedean analytic spaces*,
  Publ. Math. IHÉS 78 (1993).
  https://www.numdam.org/item/PMIHES_1993__78__5_0/
- Huber, *Continuous valuations*, Math. Z. 212 (1993), 455–477.
  https://virtualmath1.stanford.edu/~conrad/Perfseminar/refs/Hubercontval.pdf
- Huber, *A generalization of formal schemes and rigid analytic varieties*,
  Math. Z. 217 (1994), 513–551.
  https://virtualmath1.stanford.edu/~conrad/Perfseminar/refs/Huberformalrigid.pdf
- Raynaud, *Géométrie analytique rigide d'après Tate, Kiehl, ...* (1974).
  https://www.numdam.org/item/MSMF_1974__39-40__319_0/
- Baker–Payne–Rabinoff: https://arxiv.org/abs/1404.0279
  i https://arxiv.org/abs/1104.0320
- Scholze, *Perfectoid spaces* (2012).
  https://pmihes.centre-mersenne.org/articles/10.1007/s10240-012-0042-x/
- Cluckers–Lipshitz: https://arxiv.org/abs/0908.2376
  i https://arxiv.org/abs/1312.5932

- Temkin, *A new proof of the Gerritzen-Grauert theorem*, Math. Ann. 333
  (2005), 261–269, DOI 10.1007/s00208-005-0660-4.
  https://www.math.huji.ac.il/~temkin/papers/Gerritzen_Grauert.pdf
- Grosse-Klönne, *Rigid analytic spaces with overconvergent structure sheaf*,
  J. reine angew. Math. 519 (2000), 73–95. https://arxiv.org/abs/1408.3329
- Kiehl, *Theorem A und Theorem B in der nichtarchimedischen
  Funktionentheorie*, Invent. Math. 2 (1967), 256–273.
  https://doi.org/10.1007/BF01425404
- Kiehl, *Der Endlichkeitssatz für eigentliche Abbildungen in der
  nichtarchimedischen Funktionentheorie*, Invent. Math. 2 (1967), 191–214.

Szczegółowe źródła, wersje i hipotezy należy sprawdzić wprost dla każdego
twierdzenia w trakcie redakcji.
