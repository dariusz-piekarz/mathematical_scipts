# ALG-14 — pierwsza czysta stabilizacja zmienionego zakresu (DG-01 + E3)

Data: 04.12.2026. Aktualny szkic drafts/pl/algebraic_geometry/14-kohomologia-snopow.tex, blob ab1ff035211aaa78c3aa1112b163e39969a8ebaa, commit db51729d8edb5262531aef99c5175ffaf8b4296e. Zakres: ponowny odczyt 5 dodanych przykładów, 2 dodanych dowodów, ich powiązań i poprzednio poprawionych miejsc. Nie deklarujemy odrębnego pełnego odczytu wszystkich 35 dowodów — wcześniejszy pełny zakres ma udokumentowane 2+1 w raporcie 2026-11-29-ALG-14-draft.md. Po scaleniu sekcje 1–7 są niezmienione względem szkicu po korekcie terminologii; sekcje 8–11 zawierają uzupełnienia opisane w 2026-12-04-ALG-14-draft-merge.md i 2026-12-04-ALG-14-merge-review-01.md.

## Odczyt zmienionego zakresu

- Kubika: sprawdzono lokalną iniektywność mnożenia przez F również przy F rozkładalnym lub z powtórzonymi czynnikami, bo dehomogenizacja zachowuje różność jednomianów danego stopnia. Długi ciąg daje H⁰=H¹=k dla d=0, H²=0; d≥1 daje znikanie dodatnich stopni i wymiar 3d, także d=1,2. S_m=0 dla m<0 jest ustalone w twierdzeniu kanonicznym.
- A=k[ε]/(ε²): przejście e₁=t⁻³e₀ zgodne z definicją skręceń. W różniczce (a,b)↦t⁻³b−a zakresy wykładników są rozłączne, baza Laurenta nad A pozostaje wolna mimo nilpotentów. Iloraz ma generatory t⁻²,t⁻¹. Redukcja modulo ε zachowuje tę bazę; argument z tensorem ideału (ε) poprawnie pokazuje niepłaskość.
- Podwojony początek: cztery afiniczne otwarte iloczynu dają przeciwobrazy afiniczne, więc quasi-zwartość przekątnej. Przekątna na mieszanym otwartym ma obraz V(x−y)∩D(x), bez punktu początku. Różniczka b−a, jądro diagonalne, obraz k[t], klasy ujemnych potęg dają bazę ilorazu; po rozszerzeniu ciała zachowane wszystkie stopnie. R¹f_*O nie jest koherentny nad punktem z powodu nieskończonego wymiaru.
- Niepłaska zmiana bazy: sprawdzono konwencję macierzy od U₁ do U₀ i odwrotność, warunki b∈k[s] i sb=0, znikanie sekcji również po lokalizacji w każdym niezerowym elemencie. Na włóknie s=0 snop to O(−2)⊕O, a sekcja (0,1) nie jest zerowa. Rzutowość i płaskość p, lokalna wolność E nie zapewniają zgodności H⁰ z niepłaską zmianą bazy.
- Lemat o parowaniach: lokalne rozszczepienie wynika ze skończoności bazy E i możliwości lokalnego podnoszenia sekcji. W regule Leibniza dodatkowe składniki mają znaki (−1)^{a+1} i (−1)^a; zatem parowanie schodzi do kohomologii. Podniesienia kocykli na afinicznych przecięciach istnieją z dokładności sekcji snopów QC. Z równania δ(a~∪b~) wynika znak (−1)^{q+1} dla łączników; naturalność wynika z ewaluacji.
- Dualność wszystkich snopów lokalnie wolnych na Pⁿ_k: n=0 rozpatrzono osobno. Porównanie dwóch LES po zmianie znaku łącznika jest przemienne. Dla skończonych sum skręceń doskonałość już udowodniona. Surjekcja z sumy skręceń istnieje na mocy twierdzenia o generowaniu; jądro lokalnie wolne przez odwracalny minor i parametryzację (−M⁻¹Nv,v), również przy zerowym rzędzie celu. Indukcja zstępująca działa bez kolistości: w stopniu q najpierw surjektywność dla wszystkich snopów, następnie iniektywność wykorzystująca ją dla jądra. Skończoność wynika z twierdzenia Serre'a. Ogólna dualność właściwa pozostaje jawnie cytowana.
- Punkt na P²: snop dualny do ω znika przez brak anihilatorów x w dziedzinie; kompleks Koszula dokładny na U₀ przez pierwszość (x) i na U₁/U₂ przez jednostkę. Wszystkie Ext z O(−1), O(−2) do ω znikają, więc dwa LES prowadzą do Ext^j(F,ω)=H^j(P,O(−3)); tylko j=2 daje k. Bez korzystania z ogólnej dualności.

Nie wykryto koniecznych korekt w sprawdzonym zakresie. Bez zmian źródła i przykładów.

## Uzgodnienie historycznych zależności

Porównano cele 38 różnych atlasref w 8 plikach z wersją historycznie zaakceptowaną (commit d7d667f808bda75252e96800331152ed98968b09). Wszystkie istnieją. Porównanie bloków wskazanych etykiet (wraz z przyległymi dowodami, gdzie występują): 28 identycznych i 10 różniących się. Bez zmiany przywoływanych tez. Stare → aktualne bloby:
- ALG-04: 8c96a01422b761b9f781412d6c6018457bfab773 → 9b3bac7e71811d42190796d7a2b146ab56b8bdcf; 7 bloków identycznych.
- ALG-05: 3ae9ecf690b2aa30f8baf46a0e86c12e6bbe5123 → 31c01e9178116a826a6de1d2e0eb320848a69197; st:ga5-proj-charts identyczny.
- ALG-12: 7169351caa4cf73b17920bc909b0e9f07e80fc1e → af684ec0835a528e895e07805d4a25257a7bdb53; 6 bloków identycznych, naprawa odsyłaczy AA-40 → AA-24 udokumentowana odrębnie.
- ALG-13: 02bc6d38fe7cbe83348558efb9718cbd510cc2b5 → 104fae206491b106ef95928a1fb2da6f3437c015; 4 bloki identyczne, 8 różnic. W ga:thm:qc-exact, ga:ex:nonflat-base-change, ga:lem:qc-affine-finite, ga:cor:flat-pullback, ga:thm:qc-pullback, ga:thm:qc-flat-base-change zmiany terminologiczne i jawna notacja funktora. Dwa uściślenia: ga:lem:qc-sections-localization jawnie identyfikuje M_f i Γ(D(f),F) z jądrem także przy modułach zerowych; ga:st:locally-free-operations jawnie definiuje R=O_X(W). Sprawdzone znaczenie: oba doprecyzowania zachowują tezy i zastosowania w ALG-14. ALG-13 ma odrębny odbiór.
- AA-13: f31233ac5cb0be578c1127610033d9b73c5a0ffb bez zmian; 2 bloki identyczne.
- CAT-23: 9dca27109d9c286439f4ac06f5b943111d3e26df → de7fcd06f5b70959f6e1a20e8a56da4feb2bf598; 3 bloki identyczne, cat:thm:horseshoe zmiana terminologii zanurzeń, bez zmiany dowodu.
- CAT-24: b25d0ec647b891641478b7e7c40184e8a9df5f8e → 9cde627131db132316eaf3b358343638bbdfbed8; 4 bloki identyczne, cat:thm:derived-les zmiana terminologii zanurzeń.
- TOP-23: 55898c30c4d23ddbac67d031e492e96127dbb34a → 95b80c92f86eac68bd56c275e558904f7515cb4e; def:sheaf-cohom-v12 identyczna.

Nie utożsamiamy kontroli tych celów z audytem całych 8 rozdziałów. Uzgodnienie potwierdza zachowanie znaczenia przywołań, a nie automatyczną akceptację innych zmian w zależnościach.

## Stan techniczny

4679 wierszy, 35 proof, 14 przykładów, 69 unikalnych etykiet (zachowane 62 historyczne), 131 lokalnych odsyłaczy bez braków, zagnieżdżenie środowisk poprawne. CI aktualnego szkicu 47366476636 SUCCESS, artefakt 15857346046 istnieje i nie wygasł; bramka standardów 47366476279 SUCCESS. Nie sprawdzono jeszcze wizualnie aktualnego PDF. Nie zmieniono aktywnego katalogu ani tomu II; nie nadano formalnego E3 lub DG-01.

Stabilizacja zmienionego zakresu 1/2, procedura 2+1 1/3. Następnie drugi niezależny odczyt tego zakresu i sceptyczne potwierdzenie, przy niezmienionym blobie oraz odpowiednich zależnościach. Wcześniejsze audyty nie są powtarzane bez przyczyny.
