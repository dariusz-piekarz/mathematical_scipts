# AA — globalny audyt spójności IV: jawny graf, odsyłacze do przodu, archiwa

2026-12-06. Migawka źródeł ca3d56e210b4c5fb09fdb71202a30d5891d9fc69. Przed zapisem potwierdzono brak zmian źródeł w głowie 53c6a97d643481aa28788b5d5b703dc7bd934a1e. Wszystkie 26 odczytów zweryfikowano względem SHA blobów drzewa.

## Metoda i zakres
Dwa pliki JSON AA-reference-graph-01-13 i 14-26 zawierają jednostki, etykiety, przypisania bloków proof, wystąpienia odsyłaczy (z linią, kontekstem i tekstem) oraz SHA. Skan leksykalny TeX nie jest parserem semantycznym: przypisuje proof do poprzedniego bloku, nie rozpoznaje wszystkich dowodów prowadzonych poza środowiskiem proof (w szczególności wieloetapowej konstrukcji Banacha–Tarskiego), nie rozwiązuje wszystkich makr i zależności niejawnych. Nie wolno traktować go jako pełnego dowodu braku cyrkularności. W grafie krawędź biegnie od jednostki używającej do jednostki cytowanej.

679 unikatowych etykiet bez kolizji, 701 rozpoznanych jednostek, 335 bloków proof, 350 wystąpień odsyłaczy (318 wewnętrznych zwykłych, 4 zewnętrzne zwykłe, 28 atlasref). W proof występuje 188 odsyłaczy, z czego 184 wewnętrzne, 170 przypisanych po obu stronach do jednostek, 161 różnych par. 14 wewnętrznych odsyłaczy w proof wskazuje rozdział lub równanie nieprzypisane do jednostki; wymagają dodatkowej kwalifikacji. Cztery odsyłacze zewnętrzne w proof to TR-02 (jeden zwykły) i LST-26 (trzy atlasref). Liczby są liczbami wystąpień w bieżącym skanie, nie należy porównywać bezpośrednio ze starszymi raportami stosującymi inną klasyfikację.

| Rozdział | Etykiety | Jednostki | Proof | Odsyłacze | W proof |
|---|---:|---:|---:|---:|---:|
| AA-01 | 24 | 30 | 12 | 7 | 0 |
| AA-02 | 33 | 44 | 23 | 2 | 0 |
| AA-03 | 21 | 30 | 11 | 5 | 3 |
| AA-04 | 18 | 24 | 12 | 3 | 2 |
| AA-05 | 36 | 37 | 19 | 30 | 19 |
| AA-06 | 21 | 25 | 11 | 21 | 12 |
| AA-07 | 85 | 69 | 38 | 75 | 40 |
| AA-08 | 31 | 32 | 12 | 4 | 3 |
| AA-09 | 41 | 39 | 19 | 1 | 0 |
| AA-10 | 26 | 25 | 9 | 1 | 1 |
| AA-11 | 37 | 37 | 19 | 18 | 11 |
| AA-12 | 36 | 35 | 16 | 9 | 5 |
| AA-13 | 21 | 20 | 10 | 7 | 3 |
| AA-14 | 25 | 24 | 15 | 12 | 8 |
| AA-15 | 25 | 24 | 11 | 2 | 1 |
| AA-16 | 36 | 35 | 17 | 32 | 15 |
| AA-17 | 16 | 18 | 9 | 12 | 8 |
| AA-18 | 20 | 25 | 12 | 14 | 3 |
| AA-19 | 20 | 20 | 9 | 6 | 2 |
| AA-20 | 9 | 12 | 2 | 2 | 0 |
| AA-21 | 15 | 16 | 7 | 7 | 6 |
| AA-22 | 9 | 10 | 3 | 5 | 2 |
| AA-23 | 20 | 19 | 10 | 14 | 6 |
| AA-24 | 23 | 22 | 11 | 25 | 19 |
| AA-25 | 13 | 11 | 6 | 13 | 6 |
| AA-26 | 18 | 18 | 12 | 23 | 13 |

## Silnie spójne składowe i kolejność
Algorytm Tarjana na parach jednostek wskazał jedynie cztery jednoelementowe składowe z pętlą: lem:obrot-rozdzielajacy (eq:7-1), tw:pelna-sfera (eq:7-2), jednostka oznaczona eq:8-2 (eq:8-2, eq:8-3), aa:tw:pgl2-signatures (aa:eq:pgl2-orbit-count). Są to przywołania wcześniej zapisanych wzorów wewnątrz tego samego argumentu, nie odwołania do tezy udowadnianej. Brak wieloelementowej SCC w grafie jawnym. Nie stwierdzono odsyłacza do przodu w środowisku proof. To nie rozstrzyga zależności niejawnych.

Odczyt wszystkich 8 odsyłaczy do przodu:
- AA-01:780 -> AA-02 aa:prz:a4-bez-szostki: jawna zapowiedź przykładu po grupach ilorazowych.
- AA-04:291 -> AA-04 aa:prz:sylow-a4: zapowiedź niecyklicznej podgrupy Sylowa, późniejszy przykład samodzielnie oblicza V.
- AA-06:724,739,751 -> AA-08 aa:ch:grupy-abelowe, aa:tw:abelian-tensor-cyclic i AA-18 aa:ch:module-tensor-product: sekcja jawnie zapowiada teorię, nie stanowi podstawy dowodu w AA-06.
- AA-07:953 -> subsec:so3: zapowiedź definicji w wieloetapowym dowodzie.
- AA-17:120 -> aa:lem:smith-bezout: zapowiedź odwracalnej zmiany bazy, dowód lematu jest niezależny od twierdzenia Smitha.
- AA-23:383 -> aa:fig:crossed-lines: ilustracja, nie przesłanka rachunku ideałowego.

## Wewnętrzni właściciele i duplikaty
- AA-12 aa:tw:prime-local-correspondence i AA-23 aa:tw:krull-localization-primes: wspólna bijekcja ideałów pierwszych jest dowodzona dwukrotnie. AA-23 dodatkowo zachowanie i odzwierciedlanie inkluzji oraz wykorzystuje lokalizację ilorazu w dowodzie pierwszości. Proponowany właściciel bijekcji AA-12; AA-23 zachować wzmocnienie porządkowe i zastosowanie wymiarowe, po formalnym odbiorze ewentualnego skrócenia. Nie usunąć etykiety używanej w AA-24.
- AA-12 aa:def:noetherian-ring-intro / aa:tw:noetherian-acc i AA-13 aa:def:noether-full: prawidłowe przypomnienie; AA-13 jawnie korzysta z twierdzenia AA-12, nie powtarza dowodu równoważności.
- AA-08 aa:tw:abelian-tensor-universal / aa:tw:abelian-tensor-cyclic i AA-18 aa:tw:tensor-universal / aa:prz:tensor-cyclic: AA-08 samodzielnie wprowadza tensor grup abelowych i wylicza wynik dla grup cyklicznych; AA-18 ma ogólny zakres modułowy, przykład cykliczny jest krótką konsekwencją twierdzenia o ilorazach. Zachować jako powiązanie i ponowne zastosowanie, bez scalania rozdziałów. Pełne porównanie AA-08 i AA-18 w części konstrukcji pozostaje do odbioru.
- AT-02 zawiera pierwsze twierdzenie o izomorfizmie modułów (okolice linii 402), konstrukcję tensoru thm:tensor-uni-v5 (495), prawostronną dokładność (594). Kandydaci na duplikaty AA-16/18; nie zaliczono porównania pełnych dowodów. Nie zmieniano AT. Poprzednie ustalenia DG-05 i ALG pozostają w raportach II–III.

## Archiwa
Preambuła books/pl/abstract_algebra.tex zawiera dokładnie 26 bezpośrednich inputów z chapters/pl/abstract_algebra, w kolejności 01–26. Trzy zachowane szkice w drafts/pl/abstract_algebra (AA-05, AA-07, AA-16) zawierają odpowiednio 8, 6, 10 etykiet; wszystkie 24 wystąpienia mają odpowiedniki w aktywnych źródłach. Nie są inputami książki. Nie stanowią drugich aktywnych właścicieli i pozostają dowodami historycznej procedury, nie usuwać. Zidentyfikowany plik sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex ma 50 etykiet, żadnej identycznej z AA; również nie jest inputem AA. To kontrola wymienionych ścieżek, nie pełne przeszukanie wszystkich historycznych wersji i wszystkich generatorów manifestu.

## Rozstrzygnięcie
Brak zmian TeX, testów i formalnych rejestrów. Nie uruchomiono CI/PDF ani resolvera. Nie zamknięto globalnego audytu: pozostają niejawne krawędzie, przypisanie wieloetapowego dowodu AA-07, rozstrzygnięcie zgłoszonych duplikatów, przegląd pozostałych granic oraz wykonawcza kontrola resolvera. Nie powtarzano E3/DG-01.

## Aneks: jawne krawędzie jednostka -> jednostka (TSV)
Identyfikator jednostki odpowiada plikom JSON, pierwsza etykieta jest nazwą pomocniczą; brak etykiety zastępuje ID. Linie dotyczą źródła odsyłacza. Pętle od eqref pozostawiono jako dane surowe do kontroli, nie jako logiczne zależności.

```tsv
source_id	source_label	target_id	target_label	lines	commands
03.8	aa:tw:orbita-stabilizator	02.6	aa:tw:lagrange	182	ref
04.7	aa:wn:central-p	03.22	aa:tw:centrum-pgrupy	160	ref
04.13	aa:tw:sylow2	03.11	aa:prz:akcja-kosety	359	ref
05.2	aa:lem:maxnormal	02.35	aa:tw:odpowiedniosc	32	ref
05.5	aa:lem:two-max	05.2	aa:lem:maxnormal	107	ref
05.7	aa:tw:jordan-holder	05.4	aa:tw:existcomp	195	ref
05.7	aa:tw:jordan-holder	05.6	aa:def:finite-multiset	198	ref
05.13	aa:lem:zassenhaus	02.31	aa:tw:izo-pierwsze	394,407	ref,ref
05.15	aa:tw:schreier-refinement	05.13	aa:lem:zassenhaus	453	ref
05.16	aa:wn:schreier-composition	05.15	aa:tw:schreier-refinement	480	ref
05.16	aa:wn:schreier-composition	02.35	aa:tw:odpowiedniosc	486	ref
05.21	aa:tw:solvable-series	05.19	aa:lem:derived-abelian	579	ref
05.23	aa:tw:solvable-composition-factors	05.4	aa:tw:existcomp	632	ref
05.23	aa:tw:solvable-composition-factors	05.22	aa:lem:solvable-extension	636	ref
05.23	aa:tw:solvable-composition-factors	05.19	aa:lem:derived-abelian	644	ref
05.23	aa:tw:solvable-composition-factors	05.8	aa:lem:finite-abelian-simple	646	ref
05.23	aa:tw:solvable-composition-factors	05.21	aa:tw:solvable-series	653	ref
05.25	aa:tw:a5-simple	01.14	aa:lem:znak	706	ref
05.28	aa:tw:alternating-simple	05.27	aa:lem:alternating-three-cycle-conjugacy	880	ref
05.34	aa:tw:pgroup-nilpotent	03.22	aa:tw:centrum-pgrupy	1002	ref
05.34	aa:tw:pgroup-nilpotent	05.33	aa:lem:upper-lower	1009	ref
06.6	aa:tw:internal-direct	06.2	aa:tw:direct-product	134	ref
06.13	aa:tw:split-semidirect	06.11	aa:tw:internal-semidirect	296	ref
06.21	aa:tw:classify-pq	06.5	aa:lem:product-subgroups	532	ref
06.21	aa:tw:classify-pq	06.11	aa:tw:internal-semidirect	534	ref
06.21	aa:tw:classify-pq	06.20	aa:lem:aut-cq	548,557	ref,ref
06.23	aa:lem:nilpotent-normalizer	05.33	aa:lem:upper-lower	607	ref
06.24	aa:tw:nilpotent-sylow-product	06.5	aa:lem:product-subgroups	683	ref
06.24	aa:tw:nilpotent-sylow-product	06.6	aa:tw:internal-direct	685	ref
06.24	aa:tw:nilpotent-sylow-product	05.34	aa:tw:pgroup-nilpotent	695	ref
06.24	aa:tw:nilpotent-sylow-product	06.2	aa:tw:direct-product	697	ref
06.24	aa:tw:nilpotent-sylow-product	05.33	aa:lem:upper-lower	709	ref
07.7	aa:tw:free-reduction	07.6	aa:lem:free-stack-pair	138	ref
07.9	aa:tw:free-exists	07.8	aa:wn:free-concat	172	ref
07.22	aa:tw:free-product-reduction	07.21	aa:lem:free-product-stack	498	ref
07.23	aa:tw:free-product-normal-form	07.22	aa:tw:free-product-reduction	519	ref
07.23	aa:tw:free-product-normal-form	07.19	aa:def:free-product	575	ref
07.29	aa:tw:nielsen-schreier	07.26	aa:lem:schreier-path	799	ref
07.29	aa:tw:nielsen-schreier	07.27	aa:lem:tree-paths	801	ref
07.29	aa:tw:nielsen-schreier	07.7	aa:tw:free-reduction	812	ref
07.29	aa:tw:nielsen-schreier	07.28	aa:lem:tree-free	820	ref
07.31	aa:tw:schreier-index	07.29	aa:tw:nielsen-schreier	853	ref
07.39	wn:przenoszenie	07.37	lem:skladanie	1009	ref
07.43	tw:cztery-kawalki	07.42	lem:pierwsza-litera	1060,1062	ref,ref
07.49	tw:wolne-obroty	07.48	lem:liczniki	1163	ref
07.53	lem:wyjatkowy	07.11	aa:st:free-count	1193	ref
07.53	lem:wyjatkowy	07.46	lem:os-obrotu	1193	ref
07.57	tw:paradoksalnosc-x	07.43	tw:cztery-kawalki	1225,1225	eqref,eqref
07.59	lem:obrot-rozdzielajacy	07.58	lem:nieprzeliczalnosc	1260	ref
07.59	lem:obrot-rozdzielajacy	07.59	lem:obrot-rozdzielajacy	1266	eqref
07.61	tw:pelna-sfera	07.59	lem:obrot-rozdzielajacy	1275	ref
07.61	tw:pelna-sfera	07.40	lem:lancuch	1275	ref
07.61	tw:pelna-sfera	07.57	tw:paradoksalnosc-x	1275,1279	ref,ref
07.61	tw:pelna-sfera	07.39	wn:przenoszenie	1275	ref
07.61	tw:pelna-sfera	07.61	tw:pelna-sfera	1287	eqref
07.63	wn:kula-bez-srodka	07.61	tw:pelna-sfera	1309	eqref
07.63	wn:kula-bez-srodka	07.62	lem:stozki	1309	ref
07.65	lem:wchloniecie-srodka	07.40	lem:lancuch	1335	ref
07.66	eq:8-2	07.65	lem:wchloniecie-srodka	1343	ref
07.66	eq:8-2	07.63	wn:kula-bez-srodka	1343	ref
07.66	eq:8-2	07.37	lem:skladanie	1343	ref
07.66	eq:8-2	07.66	eq:8-2	1355,1357	eqref,eqref
08.7	aa:st:abelian-module-laws	08.3	aa:lem:module-zero-minus	154	ref
08.22	aa:wn:abelian-sylow	08.20	aa:tw:torsion-primary	405	ref
08.27	aa:st:prufer-properties	08.20	aa:tw:torsion-primary	518	ref
10.20	aa:tw:pid-ufd	10.17	aa:wn:irred-is-prime-pid	432	ref
11.10	aa:tw:finite-field-polynomial-functions	11.9	aa:tw:poly-roots	234	ref
11.12	aa:wn:poly-evaluation-infinite-domain	11.9	aa:tw:poly-roots	270	ref
11.17	aa:lem:gauss-primitive	11.3	aa:lem:poly-degree	385	ref
11.19	aa:lem:gauss-denominators	11.17	aa:lem:gauss-primitive	421	ref
11.22	aa:tw:ufd-polynomial	11.3	aa:lem:poly-degree	495	ref
11.22	aa:tw:ufd-polynomial	11.20	aa:lem:primitive-associates	509,533	ref,ref
11.35	aa:tw:parabola-quotient	11.7	aa:tw:poly-division	795	ref
12.21	aa:tw:localization-saturation	12.20	aa:lem:local-ideal-membership	535	ref
12.23	aa:tw:localization-radical	12.20	aa:lem:local-ideal-membership	581	ref
12.25	aa:tw:prime-local-correspondence	12.20	aa:lem:local-ideal-membership	633	ref
12.28	aa:tw:localization-residue-field	11.15	aa:lem:fracfield-well-defined	723	ref
12.28	aa:tw:localization-residue-field	12.27	aa:tw:localization-at-prime	739	ref
13.10	aa:tw:noether-finite-presentation	13.7	aa:lem:noether-submodules-free	238	ref
13.15	aa:tw:noether-module-finite-algebra	13.8	aa:tw:noether-submodules-fg	377	ref
13.19	aa:lem:primary-radical-prime	12.2	aa:tw:radical-ideal	453	ref
14.5	aa:wn:artin-primes-maximal	14.3	aa:lem:artin-quotient	90	ref
14.11	aa:tw:artin-jacobson-nilpotent	14.7	aa:tw:jacobson-unit-criterion	273	ref
14.16	aa:tw:artin-implies-noether	14.11	aa:tw:artin-jacobson-nilpotent	445	ref
14.16	aa:tw:artin-implies-noether	14.12	aa:wn:artin-semisimple-quotient	447	ref
14.16	aa:tw:artin-implies-noether	14.15	aa:lem:artin-mod-over-fields	476	ref
14.17	aa:tw:nakayama-local	14.8	aa:tw:local-nonunits	521	ref
14.19	aa:tw:nakayama-minimal-generators	14.18	aa:wn:nakayama-submodule	578	ref
14.21	aa:tw:nakayama-jacobson-general	14.7	aa:tw:jacobson-unit-criterion	629	ref
15.11	aa:wn:nc-matrix-simple	15.10	aa:tw:nc-matrix-ideals	237	ref
16.7	aa:tw:modules-first-isomorphism	16.6	aa:lem:modules-submodule-test	181	ref
16.20	aa:prop:simple-module-quotient	16.7	aa:tw:modules-first-isomorphism	529	ref
16.25	aa:tw:module-composition-existence	16.24	aa:tw:module-length-additivity	792	ref
16.26	aa:tw:module-jordan-holder	05.6	aa:def:finite-multiset	808	ref
16.26	aa:tw:module-jordan-holder	16.20	aa:prop:simple-module-quotient	811	ref
16.26	aa:tw:module-jordan-holder	16.24	aa:tw:module-length-additivity	828,848	ref,ref
16.26	aa:tw:module-jordan-holder	16.7	aa:tw:modules-first-isomorphism	845	ref
16.26	aa:tw:module-jordan-holder	16.25	aa:tw:module-composition-existence	850	ref
16.28	aa:tw:module-finite-length-acc-dcc	16.25	aa:tw:module-composition-existence	927	ref
16.30	aa:tw:modules-projective-summand	16.17	aa:tw:modules-splitting	996	ref
16.30	aa:tw:modules-projective-summand	16.12	aa:tw:modules-presentation-exists	999	ref
17.8	aa:tw:smith-normal-form	17.7	aa:lem:smith-bezout	184	ref
17.8	aa:tw:smith-normal-form	17.2	aa:lem:pid-acc17	213	ref
17.12	aa:tw:smith-uniqueness	17.11	aa:lem:minor-invariant	311	ref
17.15	aa:tw:pid-structure	17.4	aa:wn:pid-finite-presentation	392	ref
17.15	aa:tw:pid-structure	17.8	aa:tw:smith-normal-form	394	ref
17.15	aa:tw:pid-structure	10.20	aa:tw:pid-ufd	434	ref
17.15	aa:tw:pid-structure	09.37	aa:tw:crt-ring	472	ref
17.16	aa:wn:abelian-fg-structure	17.15	aa:tw:pid-structure	521	ref
18.10	aa:wn:tensor-two-quotients	18.9	aa:tw:tensor-quotient	363	ref
18.17	aa:tw:projective-flat	18.7	aa:tw:tensor-direct-sum	510	ref
19.14	aa:tw:prime-subfield	19.8	aa:tw:fractions-universal	313	ref
19.15	aa:tw:field-frobenius	19.2	aa:st:field-embedding-injective	354	ref
21.4	aa:tw:transcendence-existence	21.3	aa:lem:transcendence-maximal	114	ref
21.6	aa:lem:transcendence-irreducible-pure	11.19	aa:lem:gauss-denominators	159	ref
21.8	aa:tw:transcendence-degree	21.7	aa:lem:transcendence-essential-variable	229	ref
21.8	aa:tw:transcendence-degree	21.6	aa:lem:transcendence-irreducible-pure	236	ref
21.8	aa:tw:transcendence-degree	21.5	aa:lem:transcendence-exchange	239	ref
21.9	aa:tw:transcendence-tower	21.8	aa:tw:transcendence-degree	358	ref
22.4	aa:tw:noether-normalization	22.1	aa:lem:noether-monic	183	ref
22.5	aa:wn:noether-dimension	21.8	aa:tw:transcendence-degree	258	ref
23.5	aa:cor:krull-quotient-bound	23.4	aa:tw:krull-quotient-primes	126	ref
23.6	aa:cor:krull-nilradical	23.4	aa:tw:krull-quotient-primes	150	ref
23.8	aa:cor:krull-localization-bound	23.7	aa:tw:krull-localization-primes	223	ref
23.9	aa:cor:krull-height-local	23.7	aa:tw:krull-localization-primes	237	ref
23.11	aa:lem:krull-plane-dimension	11.21	aa:tw:gauss-irreducibility	297	ref
24.3	aa:lem:integrality-determinant	24.1	aa:def:integral-element	60	ref
24.4	aa:tw:integrality-transitive	24.3	aa:lem:integrality-determinant	109	ref
24.5	aa:tw:integral-finite-type-finite-module	24.3	aa:lem:integrality-determinant	167	ref
24.8	aa:tw:integral-lying-over	24.7	aa:lem:integral-maximal	290	ref
24.8	aa:tw:integral-lying-over	23.7	aa:tw:krull-localization-primes	300	ref
24.9	aa:tw:integral-going-up	24.8	aa:tw:integral-lying-over	323	ref
24.11	aa:tw:integral-finite-fibers	24.5	aa:tw:integral-finite-type-finite-module	367	ref
24.11	aa:tw:integral-finite-fibers	24.8	aa:tw:integral-lying-over	370	ref
24.13	aa:cor:integral-dimension	24.8	aa:tw:integral-lying-over	440	ref
24.13	aa:cor:integral-dimension	24.9	aa:tw:integral-going-up	441	ref
24.13	aa:cor:integral-dimension	24.10	aa:tw:integral-incomparability	449	ref
24.18	aa:tw:polynomial-krull-dimension	23.10	aa:tw:krull-pid	582	ref
24.18	aa:tw:polynomial-krull-dimension	22.1	aa:lem:noether-monic	602	ref
24.18	aa:tw:polynomial-krull-dimension	24.3	aa:lem:integrality-determinant	619	ref
24.18	aa:tw:polynomial-krull-dimension	24.13	aa:cor:integral-dimension	620	ref
24.19	aa:cor:finite-type-dimension	22.4	aa:tw:noether-normalization	640	ref
24.19	aa:cor:finite-type-dimension	24.3	aa:lem:integrality-determinant	644	ref
24.19	aa:cor:finite-type-dimension	24.13	aa:cor:integral-dimension	646	ref
24.19	aa:cor:finite-type-dimension	22.5	aa:wn:noether-dimension	648	ref
25.3	aa:tw:pgl2-signatures	25.2	aa:lem:pgl2-fixed	110,114	ref,ref
25.3	aa:tw:pgl2-signatures	25.3	aa:tw:pgl2-signatures	118	eqref
25.5	aa:tw:pgl2-classification	25.3	aa:tw:pgl2-signatures	162	ref
25.5	aa:tw:pgl2-classification	25.4	aa:lem:pgl2-index2	182	ref
25.5	aa:tw:pgl2-classification	25.2	aa:lem:pgl2-fixed	206	ref
26.2	aa:lem:binary-full-lift	25.5	aa:tw:pgl2-classification	77	ref
26.6	aa:lem:binary-cyclic-dihedral	25.5	aa:tw:pgl2-classification	159	ref
26.6	aa:lem:binary-cyclic-dihedral	26.3	aa:def:binary-dicyclic	166	ref
26.12	aa:tw:binary-classification	26.1	aa:tw:binary-unitary	362	ref
26.12	aa:tw:binary-classification	26.2	aa:lem:binary-full-lift	365	ref
26.12	aa:tw:binary-classification	26.6	aa:lem:binary-cyclic-dihedral	371	ref
26.12	aa:tw:binary-classification	26.7	aa:def:binary-exceptional	376	ref
26.12	aa:tw:binary-classification	26.10	aa:lem:binary-rotation-character	377	ref
26.12	aa:tw:binary-classification	26.11	aa:lem:binary-real-intertwiner	378	ref
26.12	aa:tw:binary-classification	26.9	aa:prz:binary-order-distributions	394	ref
26.18	aa:tw:binary-min-semi-invariant	26.16	aa:st:binary-orbit-form	635	ref
```
