# AP — diagnostyka pięciu blokad AT–DG i przygotowanie AP-05

AP-owner; kandydat 975fc6bf438a03d371a63ea732e13ad95b63d4e3; ITER6 6977f9b8794f5fd52215e2a619f617d7344da337. Przydział migracji AP-01–04 bez rozszerzenia. Odczyt AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1.

## Pakiet do właściciela AT/DG

Pięć niepowodzeń z przebiegu 48976643063; trzy pliki testów nadal mają identyczne bloby na sprawdzonym ITER6. Odczytano właściwe asercje i aktualne źródła, nie wykonano nowego CI. Proponowane rozliczenie bez osłabiania kontroli:

1. test_mayer_vietoris_boundary_is_constructed_not_asserted (03_06_09_10): AT-09 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a używa s_k i delta^{k-1}, DG-10 fd6563b1969cfbedf9fd9d0635786e2fec6c9661 używa s i delta bez indeksów. Zachować kontrolę wzoru różnicy ograniczeń, podziału jedności, konstrukcji podniesienia, niezależności od reprezentanta i dokładności, osobno dla obu notacji.
2. test_merge_manifest_protects_all_unique_labels (03_06_09_10): porównano rzeczywiste zbiory label obu par. AT-03/DG-06: wspólnych 62/62, żadna dotychczasowa etykieta wyłączna nie zniknęła, jedna dodatkowa wyłączna AT-03: thm:at-kunneth-complex-field. AT-09/DG-10: wspólnych 60/60, brak różnic wyłącznych. Właściciel powinien sprawdzić nową jednostkę i uzupełnić wyłącznie lewą listę manifestu ETAP_02; pozostawić test równości zbiorów i zakaz automatycznego scalania.
3. test_relative_hurewicz_does_not_apply_five_lemma_to_pi2 (06_09): AT-06 39c91f05c6c841b0e85e7709ea35c574ad8b629c jawnie dodaje x_0 w obu grupach względnych stopnia 2, opisuje ilorazy przez obrazy grup absolutnych; lemat pięciu stosowany dla i>=3. Dostosować asercje do jawnej bazy i zachować kontrolę obu ilorazów oraz argumentu w stopniu 2.
4. test_singular_triangle_gives_correct_hurewicz_h1_signs (06_09): w tym samym AT-06 symbol brzegu ma indeks 2. Wzór q=t_1/2+t_2 oraz beta-(alpha*beta)+alpha są obecne; zachować dokładną kontrolę znaków i obliczenie wartości w wierzchołkach.
5. test_chain_contraction_sign_proof_is_explicit (11_17): AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a stosuje operator L zamiast K (K oznacza kompleks), z pełnym wzorem L(a tensor b)=h(a) tensor b+(-1)^|a| P(a) tensor h(b), tożsamością partial L+L partial=id-P tensor P oraz wyborem H(sigma)=Lz. Zachować kontrolę całego wzoru, tożsamości i pojedynczego przypisania H, nie tylko obecności słowa L.

To diagnoza statyczna i propozycje dla właściciela, nie odbiór matematyczny AT/DG. Nie zmieniano ich plików, manifestu ani testów. Globalny CI nadal FAIL na ostatniej wykonanej rewizji. AP-PDF i regresja algebraiczna zachowane według raportów 04–05. Aktualny ITER6 dziewięć commitów ponad ostatnią wspólną bazą 0488dfc; scalenie po rozliczeniu blokad, z ochroną nowych zmian AT/AM2/Lean. Nie powtarzać CI bez zmiany wejść odpowiedzialnych za błędy.

## AP-05 — kontrola wejściowa, wyłącznie odczyt

Plan v2 (raport 2026-12-11-AP-inventory-04.md): AP-05 — moduły skończenie prezentowane i ideały Fittinga, zależności AP-03 i AP-04. Nie używać starszej mapy v1 (w której AP-05 obejmował także płaskość); płaskość należy do AP-06.

- AA-13 ca00bd4408ffab1bc6a388b72d408a49b68c25e4, w.13–62: twierdzenie aa:tw:noether-finite-presentation i przykład aa:prz:noether-finite-presentation-z6 pozostają w źródle do kolejnej migracji. Zachować etykiety, dowód jądra skończenie generowanego z AP-03 i rachunek Z/6Z. Nie wycofywać trzech pozostałych etykiet dotyczących ideałów pierwotnych.
- AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07, w.242–360: ogólne moduły wolne i prezentacje, aa:def:modules-presentation, aa:tw:modules-presentation-exists; pozostają w AA, AP korzysta przez odsyłacz. Ogólny przypadek modułów lewych/prawych nie powinien zostać zawężony przez migrację.
- AA-17 23424638c09ec72769121d685ce96903039d85da, w.262–312: definicja ideałów minorowych aa:def:determinantal-ideals i lemat aa:lem:minor-invariant ograniczone do PID. Dowód wykorzystuje rozwinięcie Cauchy'ego–Bineta nad pierścieniem przemiennym, więc daje punkt wyjścia do ogólnego przypadku; rozszerzenie hipotez wymaga własnego odbioru, nie automatycznego przeniesienia PASS. AA zachowuje postać Smitha i klasyfikację nad PID. W.83: aa:wn:pid-finite-presentation pozostaje wynikiem specjalistycznym AA.
- Z raportu inwentaryzacji 04: GKT-18 wykorzystuje zerowy ideał Fittinga; nie sprawdzano ponownie źródła GKT w tej partii. Pełny dowód niezależności od wyboru skończonej prezentacji nie został potwierdzony w dotychczasowej inwentaryzacji.

Kolejność przygotowania AP-05: porównanie pełnych jednostek i odbiorów AA-13/16/17, aktualny odczyt GKT-18, mapa zależności/aliasów i zakres nowych wyników (niezależność ideałów Fittinga od prezentacji, konwencje brzegowe). Bez tworzenia nowego materiału, bez aktywacji i bez przejmowania innych przydziałów. Rozpoczęcie właściwej migracji AP-05 po uzgodnieniu zakresu i domknięciu AP-01–04.
