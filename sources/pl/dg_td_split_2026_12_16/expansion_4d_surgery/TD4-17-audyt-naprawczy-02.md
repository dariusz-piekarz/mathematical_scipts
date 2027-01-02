# TD4-17 — pojedynczy audyt naprawczy, partia 2 (2026-12-18)

- Właściciel: kontynuacja DG/TD, wyłącznie TD4-17; baza `b6c3f4750268892523bf31e6e0750ce198f5509f`.
- Źródło: `85f85a469a40dd8fb378c5f3984021c0b36c4b67` → `0c6c467b39d47205543440a72d7bbde972174d62`.
- Odczyt audytu naprawczego: sekcje 7–10, od „Rozwłóknienia rodzaju jeden” do końca, 23 jednostki, 17 dowodów, 2 przykłady i tekst ciągły. Sekcje 1–6 pozostają identyczne jako tekst, z dowodem w TD4-17-audyt-naprawczy-01.md. Łącznie 56/56 jednostek, 37/37 dowodów, 7/7 przykładów, 10/10 sekcji. Liczba jednostek, dowodów i przykładów bez zmian. To koniec tej samej rundy naprawczej.
- Nie jest to wspólny E3/DG-01 ani wspólny S3/R3; nie przyznano formalnych statusów.

## Rozliczenie jednostek

| Etykieta | Wynik kontroli naprawczej |
|---|---|
| `thm:td4-torus-mapping-class` | Sprawdzono SL(2,Z), relację warkoczową, 2-łańcuch i nieskończony rząd skrętu brzegowego. Doprecyzowano źródło prezentacji i jednoczesne odwrócenie konwencji skrętów. |
| `cor:td4-torus-multiple-12` | Sprawdzono nierozdzielanie istotnego okręgu, sprzężenie skrętów i abelianizację Z/12Z; cykl ściągalny daje zero. |
| `prz:td4-elliptic-word` | 12n dodatnich skrętów, tożsamość w torusie zamkniętym, n-ty skręt przy brzegu, sekcja -n, grupa trywialna; nie wyprowadzano izomorfizmu rozwłóknienia z samej homologii. |
| `thm:td4-e1` | Sprawdzono wymiar kubików, niezależność liniowych warunków osobliwości w dwóch punktach, kowymiar ≥2 złych loci, rozdmuchanie, adjunkcję i typ cyklu. Uzupełniono spójność powierzchni i włókien; skorygowano nazwę wiązki. |
| `def:td4-en` | Jawny całkowity n, zmiana współrzędnych pęku i odpowiadająca zmiana P,Q, identyfikacja modelu n=1 przez rzut. |
| `thm:td4-en-fiber-sum` | Gładkość w rozgałęzieniu nad regularną wartością, n podniesień każdego węzła, spójność, rozkład na W i produkt z B_n, indukcja dla sumy włóknistej z zgodnymi trywializacjami. |
| `thm:td4-en-invariants` | Sekcje, cofnięcie normalnej wiązki, stopień n, van Kampen i sygnatura addytywna. Uzupełniono wolność H2 i dowód prymitywności f, zdefiniowano obraz sekcji. |
| `st:td4-en-canonical` | Adjunkcja w CP²×CP¹, wyznacznik ciągu konormalnego, Hodge i GAGA, n=2 oraz liczby K3. |
| `thm:td4-en-classification` | Sprawdzono zakres tw. Moishezona–Livnégo, dodatniość, różność wartości, nieściągalność i dodatnią liczbę punktów krytycznych; doprecyzowano pojęcie izomorfizmu jako pary dyfeomorfizmów. |
| `def:td4-en-log-transform` | Podano typ k, klasy w homologii i grupie podstawowej brzegu, konkretną mapę Ψ_m i orientację odwrotną względem W_k, rozszerzenie trywializacji i wzory odwrotne na kołnierzu. m=1 oznacza pierwotny produkt. |
| `st:td4-en-multiple-class` | Nakrycie stopnia m przez retrakcję, równość klas regularnych włókien przez transport i trywialne normalne, brak sekcji z liczby nawinięć; określono sekcję ciągłą. |
| `lem:td4-en-many-complement` | Dysk wokół drzewa i produkt nad C, zabicie czynnika torusowego oraz iloczynu meridianów, niezależność od trywializacji zachowującej bazę; wolna grupa rzędu k-1. |
| `thm:td4-en-log-pi1` | Wypchnięcia z surjekcją grupy brzegu na Z², tylko relacja meridianu, zachowano rozróżnienie między ogólnym sklejeniem a lokalnym modelem rozwłóknienia; jawne drogi bazowe. |
| `cor:td4-en-log-two` | Eliminacja generatora i tożsamość Bézouta; przypadki k=1 i k=2, także krotność jeden. |
| `st:td4-en-log-invariants` | Addytywność χ i σ; abelianizacja skończona dla dodatnich krotności, PD nad R; b₂ i indeksy bez założenia jednospójności. |
| `thm:td4-en-log-fiber-divisibility` | Grupa dopełnienia trzeciego włókna, rząd meridianu pq przy NWD=1, wycinanie i Künneth, klasa Thoma, unimodularność i jednoznaczny reprezentant funkcjonału; jawne całkowite p,q. |
| `thm:td4-en-holomorphic-log` | Wolne działanie cykliczne, wybór gałęzi logarytmu i pierwiastka, jawna odwrotność, krotność. Uściślono okresową trywializację, porównano całe kołnierze przez translację odciętą funkcją η, nie tylko macierz brzegu; identyczność poza zmienionymi otoczeniami. |
| `thm:td4-en-log-canonical` | Wzór dξ_old∧dt=m w^(m-1)dξ∧dw, niezmienniczość formy i dokładny rząd zera, sklejenie sekcji wiązki i identyfikacja klas Cherna przez zera. |
| `cor:td4-en-log-canonical-two` | Współczynnik npq-p-q, kwadrat zero, redukcja mod 2 klasy prymitywnej, spinowość i obie możliwości parzystości p,q. |
| `def:td4-dolgachev` | p,q>1, NWD=1, dwa różne miejsca transformacji; rozróżnienie kategorii analitycznej i rzutowej; brak nieuzasadnionej niezależności biholomorficznej. |
| `thm:td4-dolgachev-homeo` | Jednospójność i gładkość, nieparzysta nieokreślona forma unimodularna, niezmiennik Kirby’ego–Siebenmanna zero, właściwe zastosowanie Freedmana. |
| `thm:td4-dolgachev-smooth` | Zweryfikowano tw. 3.3.8 Gompf–Stipsicz i jednospójny zakres; wyjaśniono relatywną minimalność i zgodność transformacji z ich konstrukcją. Bez podstawiania formuł SW z b₂⁺>1. |
| `prz:td4-dolgachev-23` | (2,3): pq=6 i współczynnik 1; (2,5): pq=10 i współczynnik 3; (2,2): grupa Z/2Z, brak homeomorfizmu z E(1), nie stosuje się twierdzenia o podzielności ani definicji Dolgacheva. |

## Kontrole i źródła

Odczyt tekstu ciągłego obejmował także definicję powierzchni eliptycznej w kategorii analitycznej, relację z kategorią rzutową, okresy rodziny krzywych eliptycznych, regularne i wielokrotne włókna, różnicę między sekcją a wielosekcją, notację i zakres twierdzeń klasyfikacyjnych. Weryfikacja zewnętrzna:
- Farb–Margalit, *A Primer on Mapping Class Groups*, tw. 2.5, stw. 4.12, §5.1.2; porównano prezentację i relację łańcuchową (https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf).
- Nicolaescu, *An Invitation to Morse Theory*, przykłady 4.5 i 4.15, pęk kubików i 12 osobliwych włókien (https://jasoncantarella.com/downloads/nic_morse_theory.pdf).
- Degtyarev–Salepçi, *Products of pairs of Dehn twists and maximal real Lefschetz fibrations*, §4.1, tw. 4.1 (https://doi.org/10.1215/00277630-2077026). Użyto zakresu z co najmniej jednym punktem krytycznym.
- Gompf–Stipsicz, *4-Manifolds and Kirby Calculus*, §3.3, lemat 3.3.4 i tw. 3.3.8; potwierdzono lokalny model przez punkt torsyjny i logarytm, kryterium spinowości oraz klasyfikację gładką dwóch względnie pierwszych krotności. Przytoczone wyniki klasyfikacji pozostają wyraźnie wynikami zewnętrznymi.

Weryfikacja rachunkowa: relacja ABA=BAB i (AB)^3=-I, (AB)^6=I; dla n=2 liczby (24,-16,22,3,19); dla (2,3), (2,5), (2,2) obliczenia podzielności i NWD; kontrola 920 małych przypadków parzystości dla względnie pierwszych p,q (zgodna z dowodem ogólnym). Rachunki oznaczonych przykładów zostały rozliczone w tej rundzie; nie powtarzać ich mechanicznie.

Kontrola statyczna całości: 57/57 etykiet niezmienionych; 113/113 odsyłaczy lokalnych i 33/33 kwalifikowanych źródłowo (cele jednoznaczne w 24 przypiętych źródłach); zbilansowane środowiska i nawiasy; wyszukane naruszenia terminologiczne — 0. Wszystkie 24 bloby zależności zgodne, pierwsza partia zachowana. Szkic pozostaje nieaktywny; bez produkcyjnego resolvera, formalnych E3/DG-01/S3/R3 i CI/PDF. Sekcje 1–6 nie były ponownie audytowane.

## Następny krok

Jeden wspólny odczyt E3/DG-01 całego TD4-17 (56 jednostek, 37 dowodów, siedem przykładów i tekst ciągły), raportując oba kryteria oddzielnie. Następnie jeden wspólny S3/R3; odbiór techniczny i wspólna aktywacja dopiero po bramkach merytorycznych. Bez kolejnej rundy naprawczej.
