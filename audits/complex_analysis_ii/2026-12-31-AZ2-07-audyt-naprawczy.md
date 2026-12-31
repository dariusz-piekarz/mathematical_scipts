# AZ2-07 — audyt naprawczy (31.12.2026)

- Właściciel: AZ2-owner, wyłączny przydział treści AZ2-07.
- Baza wznowienia `8be317e4a983b2ff5c3ce1c95ac26d209fe7b53f`, rodzic zapisu `f03cfdb2d0501376ec44bc24ab680bdc3c569011`.
- Źródło: `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex`.
- Blob wejściowy `0d75be5dfc9f26774df1532c10af8050bb56efeb` (1240 wierszy), po naprawach `ada7788d381b8b7bdac198464a19d613158da356` (1606 wierszy). Nie dodano wyników, przykładów ani nowych etykiet. Nie zmieniono rozdziałów AZ2-01–06.

## Pełny odczyt naprawczy

Odczytano pięć sekcji, cztery definicje, czternaście wyników z dowodami i cały tekst ciągły. Brak środowisk przykładów. Rachunek trywialnej wiązki na końcu jest konieczną weryfikacją konwencji znaków, nie nowym tematem. Poniżej zakres napraw, nie końcowy status E3/DG-01/S3/R3.

| Jednostka | Kontrola i naprawa |
|---|---|
| az2:sec:conformal-metrics, az2:def:conformal-metric | Jawny zakres stopni, zespolone przedłużenia działań, konwencja współrzędnych. Sprawdzone konwencje seskwiliniowości i metryki. |
| az2:prop:conformal-metric-existence | Rozpisano zmianę map, dodatniość punktowego sklejenia, antysymetrię m(Jv,w), liniowość/antyliniowość i gładkość h, niezmienność ilorazu współczynników. |
| az2:def:hodge-star, az2:prop:conformal-star | Jawne operatory zerowe w stopniach brzegowych; istnienie i liniowość konstrukcji w bazie, poprawność skalowania i znaku. |
| az2:prop:hodge-energy | Typ i stopień d*beta, znak przy k=1 i k=2, zerowa norma gładkiej formy. Stokes na zwartej powierzchni bez brzegu. |
| az2:lem:compact-sobolev | Uzupełniono lukę identyfikacji uzupełnienia z mierzalnymi przekrojami L2: zupełność przez lokalne współczynniki i sumę po podziale jedności, gęstość przez wygładzanie k=0. Jawne oszacowania zmian trywializacji (łańcuch, iloczyn, podstawienie), przejście od lokalnej charakterystyki do globalnej normy, równoważność dwóch układów map i oszacowanie ograniczoności operatora przez sumę lokalną. Rellich na ograniczonych kostkach dla każdej składowej. |
| az2:lem:compact-poincare | Wyjaśniono wyprowadzenie zerowych słabych pochodnych dla granicy L2; lokalna H1, zgodność stałych na przecięciach i przeliczalne pokrycie. |
| az2:thm:compact-poisson | Ustalono normę Hilberta z różniczką; jawny kontrakt Lax–Milgrama na jądrze średniej, słaby wzór w mapie i dodatnie pole V. Potwierdzono hipotezy bootstrapu, przejście p=d=2 do p=4 i Morrey, sklejenie gładkich przedstawicieli. |
| az2:thm:hodge-one-decomposition | Potwierdzono znaki obydwu równań Poissona i ortogonalność; jednoznaczność przez trzy podprzestrzenie ortogonalne, normalizacja potencjałów. |
| az2:cor:harmonic-de-rham | Uzupełniono przejście od współczynników wymiernych w definicji b1 AZ2-04 do rzeczywistych przez rozszerzenie skalarów kompleksu łańcuchów: rozkład na obrazy, dopełnienie cykli i dopełnienie jądra. Nie utożsamiamy bez uzasadnienia wymiarów nad różnymi ciałami. |
| az2:thm:genus-holomorphic-differentials | Rachunek dbar z wedge dz, domknięcie i typ (1,0), jawne przejście wymiaru rzeczywistego do zespolonego i przypadek g=0. |
| az2:def:bundle-dbar | Rozliczono lokalne współczynniki na przecięciu baz i map, regułę łańcuchową w zmiennej z oraz stopień dwa równy zero; jądro to H0. |
| az2:prop:bundle-adjoint | Doprecyzowano metrykę hermitowską wiązki i tensorów, normę na L2, lokalne parowanie i sklejenie formalnego sprzężenia, typ macierzy symbolu. |
| az2:lem:bundle-elliptic-estimate | Rozpisano obie lokalne nierówności H1 oraz wagi H i lambda. Kluczowa naprawa: dla każdego z D i D-dagger jawne równanie testowe z właściwą wagą, następnie równanie dystrybucyjne po usunięciu sprzężenia i gładkiej wagi. Uzasadniono komutację splotu i pochodnej, zbieżność L2 na R2, przejście H1 przez zupełność, bootstrap i sklejenie gładkich przedstawicieli. |
| az2:thm:bundle-fredholm | Rozróżniono sprzężenie formalne od sprzężenia operatora H1→L2; parowania przedłużone przez gęstość, równanie słabe równoważne równaniu dla przedłużenia. Sprawdzono skończoność jądra, oszacowanie na dopełnieniu ortogonalnym, domkniętość obrazu przez ciąg Cauchy'ego i identyfikację kowymiaru. |
| az2:def:bundle-dbar-laplacian, az2:thm:bundle-hodge | Wskazano gładką dziedzinę złożenia, harmoniczne rzuty (także jądro zerowe), obie implikacje rozwiązywalności i oba przypadki stopnia; zgodność znaków i czynnika 1/2 w trywialnej wiązce. |
| az2:cor:bundle-harmonic-quotient | Sprawdzono liniowość i jednoznaczność klasy; dowód bez kohomologii snopowej, dualności Serre'a ani RR. |

Żadna z napraw nie wymaga nowej teorii spoza przyjętego zakresu. W szczególności nie przeniesiono ogólnej teorii Hodge'a z właściciela DG-15; nie używano Riemann–Roch.

## Zależności

Wszystkie 9 bezpośrednich wejść i AZ2-06 związany z ciągłością rozdziałów zgodne z przygotowaniem.

| ID | Ścieżka | Blob (zgodny) |
|---|---|---|
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| AZ2-05 | `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` |
| AZ1-19 | `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex` | `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` |
| PDE-09 | `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex` | `0fb2754a2a64fb4d228723b5bdc815123e985af9` |
| PDE-10 | `chapters/pl/partial_differential_equations/10-zanurzenia-i-zwartosc-sobolewa.tex` | `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` |
| PDE-11 | `chapters/pl/partial_differential_equations/11-metody-wariacyjne-i-twierdzenie-laxa-milgrama.tex` | `01f8fd1a5bbd18375fb399d50c3dbf0692009bf8` |
| PDE-15 | `chapters/pl/partial_differential_equations/15-regularnosc-sobolewa-rozwiazan-eliptycznych.tex` | `a6c756e96986936c2b1ad8071a3bba96c4f778ac` |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` |
| AZ2-06 | `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` |
Wewnętrzne przejście na X dowiedzione lokalnie; zweryfikowano kontrakty PDE-09 (p=2, k=0/1 i kostki), PDE-10 (Rellich, wykładnik krytyczny, Morrey p=4), PDE-11 (rzeczywista przestrzeń Hilberta), PDE-15 (macierz I2 i lokalna gładka prawa strona), TOP-09 (de Rham i Stokes). Zakresowe dowody E3/DG-01 bezpośrednich aktywnych właścicieli pozostały zgodne. 5/5 rejestrów i katalog identyczne wobec przygotowania; nie aktualizowano ich. Od poprzedniego zapisu 4 równoległe commity DG/TD4 (2 przed odczytem bazy, 2 przed zapisem), bez kolizji z wejściami i planem AZ2.

## Kontrole statyczne i rachunek

- 24/24 etykiety zachowane; 26/26 lokalnych oraz 34/34 kwalifikowanych wystąpień odsyłaczy (26 różnych celów), zgodność statyczna etykiet w źródłach na rodzicu.
- Parser lexical-0.2 (scan szkicu, nie aktywny katalog): 73 segmenty, 62982/62982 znaków pokrytych, 0 diagnostyk, self-test 21/21. Terminologia i mapy: 0 naruszeń; standardy matematyczne: 0 kandydatów.
- Pomocnicza kontrola SymPy: 8/8 (gwiazda, laplasjan skalarny, dwa rachunki współdokładne, sprzężenie z gładką wagą, symbol laplasjanu Dolbeaulta, czynnik 1/2 i rachunek CR). Kod `audits/complex_analysis_ii/az2-07-sign-regression.py`. Pierwszy przebieg nie upraszczał sprzężenia pochodnych funkcji rzeczywistych: wprowadzono jawne poprawne założenie o rzeczywistości ich pochodnych w zmiennych rzeczywistych, bez zmieniania rachunku matematycznego. Test rachunkowy nie zastępuje dowodu ani odrębnego wspólnego E3/DG-01.

## Stan

Audyt naprawczy zakończony. Bez formalnego nadania E3, DG-01 ani DK-01, bez aktywacji katalogowej i CI/PDF. Test wykonawczego resolvera i polski skład pozostają centralnymi bramkami technicznymi (patrz AZ2-06). **Następnie: jeden wspólny E3/DG-01 AZ2-07 na blobie `ada7788d381b8b7bdac198464a19d613158da356`.** Szczególnie krytycznie sprawdzić regularność słabą i przejście od współczynników do teorii wiązki, a także jednorazową kontrolę rachunku w tekście.
