# Etap 9 — geometria i topologia czterowymiarowa

17.12.2026 • źródło: `477e0c03887093e903b2999b7c2e97c7ee60ec8e`.

Rozpoznanie materiału R31–36 i GT22–34, mapa właścicieli przyszłych DG4/TD4/TG3. Nie jest to audyt matematyczny ani aktywacja. GT22–34 mają E0, oczekujący DG-01, S nieustalone; zachować obecne metadane. R31–36 to źródła archiwalne, bez nowych PASS.

## Rejestry i pokrycie

- [Archiwum](register_archive.json), [GT](register_gt.json), [złożenie](assembly.json); kopie surowe w ../raw/4D.
- 19 źródeł, 55 zakresów obejmujących wszystkie linie, 380 oznaczonych jednostek, 161 dowodów, 8 figur i 39 środowisk tikzpicture (liczniki mogą się nakładać), 135 nagłówków.
- 364 etykiety, 397 wystąpień odsyłaczy, 280 celów per źródło; wszystkie mają kandydatów w 70 źródłach. Cztery cele R31 mają kandydatów w różnych blobach (DG17/AT11): thm:forma-przeciecia-16, thm:przeciecie-kubek-16, ch:przeciecia-dualnosc-klasy, cor:samoprzeciecie-16. 177 przychodzących wystąpień odsyłaczy w korpusie. Nie jest to wynik produkcyjnego resolvera.
- Brak luk, przecinania jednostek, środowisk dowodów i rysunków oraz bezpośrednio przylegających dowodów. Zachowane dokładne bloby archiwum.

| Źródło | Jednostki | Właściciele |
|---|---:|---|
| GT22 | 39 | TD4-03, TD4-02, TD4-13 |
| GT23 | 43 | TD4-04, TD4-02, TD4-03, TD4-07, TD4-06, TD4-14 |
| GT24 | 23 | TG3-04, TD4-04 |
| GT25 | 16 | TD4-03, TG3-03 |
| GT26 | 25 | TD4-09 |
| GT27 | 22 | TD4-09 |
| GT28 | 27 | DG4-09, DG4-01, TD4-02, DG4-04, DG4-11, DG4-12, TD4-09, TD4-14 |
| GT29 | 21 | DG4-10, DG4-11 |
| GT30 | 24 | DG4-09, DG4-10, DG4-11 |
| GT31 | 25 | TD4-11, TD4-12 |
| GT32 | 17 | TD4-12, DG4-12 |
| GT33 | 27 | TD4-10 |
| GT34 | 19 | TD4-14 |
| R31 | 7 | TD4-01, TD4-02, TD4-03 |
| R32 | 11 | TD4-05 |
| R33 | 5 | TD4-06 |
| R34 | 9 | TD4-07, DG4-07, DG4-08 |
| R35 | 14 | TD4-08 |
| R36 | 6 | TD4-04, TD4-09, DG4-09, TD4-10 |

## Ustalenia złożenia i punkty kontrolne

- **TD4-01–03:** R31: zachować dodatnią E8, a w GT23 ujemną Q=-E8 wraz z numeracją, znakiem i orientacją. AT11 jest właścicielem abstrakcyjnej teorii przecięć; TD4-02 konkretne formy całkowitoliczbowe; TD4-03 uchwyty i rachunek Kirby’ego (GT22/25). GT25 664–792: klasyczna równoważność chirurgicznych prezentacji brzegu 3D → TG3-03; nie jest to równoważność wypełnień 4D.
- **TD4-04 / TG3-04:** GT24 532–785 (macierz grafu gwiaździstego) → TD4-04, pozostałe części (opis Seiferta i identyfikacja brzegu) → TG3-04. Najpierw podstawy plumbing/Kirby, następnie prezentacja Seiferta, macierze i identyfikacje, w końcu E8. GT23 1126 odwołuje się do thm:tg-seifert-presentation; GT24 579 lem:tg-plumbing-chain-det i 921 lem:tg-kirby-slam-dunk — nie tworzyć cyklu.
- **TD4-05–06:** R32 397–467: twierdzenie o zanurzaniu dysków Freedmana–Quinna, zakres grup, kategoria TOP, osobno kwalifikowane dualne sfery Powell–Ray–Teichner i dodatkowe hipotezy regularnej homotopii; 650–667 standardowość topologiczna uchwytu Cassona. R33 96–148: klasyfikacja z KS, parzystość formy, σ/8 dla parzystej, obie wartości KS dla nieparzystej; GT23 1424–1490 odrębne twierdzenie o topologicznym wypełnieniu ściągalnym. Przykłady z Donaldsonem po twierdzeniu, nie kołowy dowód.
- **DG4-07–08 / TD4-07:** R34 15–242 geometria ASD, energia, BPST → DG4-07. R34 359–578 przestrzenie moduli → DG4-08. R28 indeks ASD nie daje regularności. R34 421–462 zewnętrzne wejścia: kompatybilne perturbacje, redukowalne rozwiązania, stożek nad CP², koniec bąblowy z kołnierzem, orientacje. R34 579–695 warunkowy dowód argumentu o zorientowanym brzegu i zliczaniu w kracie → TD4-07; nie przedstawiać jako pełnego dowodu analitycznego. Nieredukowalne ASD i nieabelowa koncentracja różnią się od SW. GT23 Rochlin niezależnie, E8/2E8. Odsyłacz ch:donaldson do przyszłej części analitycznej rozdzielić.
- **TD4-08:** R35 zachować w całości: trzy zewnętrzne wejścia Gompf 233–410, indukcja 508–635, De Michelis–Freedman 648–795. Historyczne terminy „plastrowalny”, „ogolona” oznaczyć do korekty terminologicznej; bez twierdzenia o nowym pełnym dowodzie.
- **TD4-09:** GT26/27 jako pełniejsza baza niż R36: C_p, C_{p,q}, orientacja brzegu L(p²,1-p), L(p²,1-pq), homologia i π1 dopełnienia, metabolizer, odróżnienie całkowitych od wymiernych warunków. Zewnętrzne istnienie Casson–Harer/uogólnienie. GT28: wzór podnoszenia klas podstawowych Fintushel–Stern zewnętrzny; zachować przykład -4/E(4).
- **DG4-01/04/05/09:** R28 i GT28 harmoniczny rozkład formy przecięcia → DG4-01; GT28 99–155 Spin^c → DG4-04, charakterystyczne klasy → TD4-02. R28 ogólny indeks DG4-05. GT28 156–364 równania i oczekiwany wymiar; GT30 76–194 normalizacja q i Weitzenböck → DG4-09. Krótki R36 nie zastępuje analizy SW. Pełny symbol kompleksu GT30 do DG4-10 po definicji, zachować odrębność od ASD.
- **DG4-10:** Scalenie GT29–30 w porządku logicznym: konfiguracje GT29; lokalny przekrój Coulomba i krata harmoniczna GT30; GT30 590–695 gładka zbieżność modulo cechowanie, globalne oszacowania eliptyczne, Hodge, krata i Rellich; GT29 437–469 reprezentanci Sobolewa, równoważność gładka i zwartość ilorazu; GT30 728–845 uniwersalna surjektywność; GT29 503–548 indeks projekcji Fredholma; GT30 846–958 otwarta i gęsta generyczność C∞ z perturbacjami skończenie wymiarowymi. GT29 odsyła do GT30 w zwartości/generyczności, GT30 do GT29 w ilorazie/Fredholmie. Zachować cele obu etykiet jako przyszłe aliasy, bez dwóch równoległych dowodów.
- **DG4-11/12:** Ściana: GT29 646–982, GT30 1072–1191 lokalny model półprostej przy założonej surjektywności Diraca w rozwiązaniu redukowalnym; generyczna surjektywność na ścianie pozostaje zewnętrznym wejściem, nie wynikiem indeksu. b2+>1: nie dodawać b1=0 do niezmienniczości; b2+=1: komory. Taubes i Taubes–Li–Liu, komora symplektyczna. GT32 617–645 zewnętrzne twierdzenie i wyraźny znak Parka; od 646 zastosowanie w TD4-12.
- **TD4-11–12:** E(1) jako właściciel szczególnej konstrukcji, ogólne powierzchnie w ALG. Park GT31/32: C7, macierz odwrotna i metabolizer; geometryczne istnienie konfiguracji Park/Casson–Harer i symplektyczność GT32 jako zewnętrzne wejścia; nierówności algebraiczne nie zastępują konstrukcji geometrycznej.
- **TD4-13/10/14:** GT22 488–1388 rodzaj, slice/ribbon i 4D konkordancja → TD4-13, GT18/19 ogólne węzły. GT33 chirurgia wzdłuż węzła: cusp, jednospójność dopełnienia, FS jako wejście, K3, ograniczenia wielomianu Alexandra. GT34 synteza z zachowaniem unikalnej arytmetyki indeksu krat. R36 jako zachowany wariant, dopóki nie zweryfikowano równoważności i aliasów.
- **Zależności zewnętrzne:** R31 sec:poincare3-chirurgia → R30a/future TG3-07; R32 def:drzewo-grafowe → DG07/future GT02; R34 sec:app-grupa-u → archiwalny dodatek C (GLR/LA); R34 → R28 indeks ASD. Wieloznaczne nazwy R31 rozdzielić w przestrzeni DG17/AT11. Nie jest to produkcyjny resolver.

## Następny etap

TG3 — R30a/R30b, GT20/21/24, dodatki A–C. Rozliczenie właścicieli i zależności przed fizycznym złożeniem; żadnych automatycznych odbiorów E3/E4, DG-01, S3/R3 ani uruchamiania PDF na tym etapie.
