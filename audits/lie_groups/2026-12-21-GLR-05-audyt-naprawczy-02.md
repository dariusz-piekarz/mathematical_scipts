# GLR-05 — drugi, sceptyczny audyt naprawczy

Wejście: 3553e349fe9d9cae078f7dd4c042334bf06a37bd, blob b1ff634dce2250e67f8137756b49509e31a80d70; po korekcie: blob 4cb32dd26abffadc4332047fc83f64c53c7ffc3d. To osobny odczyt po pierwszym audycie, nastawiony na próbę obalenia wniosków.

- G/H bez domkniętości H: singleton {eH} nie jest domknięty, gdy jego przeciwobraz H nie jest domknięty. Gęsta właściwa podgrupa torusa z GLR-04 daje zatem iloraz, który nie jest nawet T₁. Założenie podano w odpowiednim miejscu; definicja topologiczna działa także bez tego założenia.
- G/H bez normalności: stabilizator SO(n) w działaniu na sferze dla n ≥ 2 przeważnie nie jest normalny. Konstrukcja map i wiązki używa tylko mnożenia po prawej przez H, a nie mnożenia po warstwach. Przypadki H={e}, H=G i H dyskretna nie wymagają dodatkowych argumentów konstrukcyjnych.
- Orbita a właściwość: gęsta właściwa orbita przy translacyjnym działaniu prostej na torusie może być immersją bez osadzenia w topologii podprzestrzeni. Nie przeniesiono wniosku o osadzeniu na działania niewłaściwe.
- Wolne bez właściwego: to samo działanie prostej jest wolne, lecz niewłaściwe. Dla punktu x przeciwobraz zwartego T²×{x} przez odwzorowanie działania to cała niezwarta ℝ×{x}. Iloraz nie jest T₁, bo orbita nie jest domknięta. 
- Właściwe bez wolnego: odbicie prostej przez skończoną grupę jest właściwe, lecz stabilizator zera jest całą grupą. Iloraz jest półprostą z końcem, nie rozmaitością bez brzegu. W dowodzie punkt, w którym używamy wolności, jest konieczny: element graniczny stabilizatora ma być jedynką.
- Kontrola dodatnia: dla działania wolnego i właściwego przekrój jest lokalną rozmaitością o wymiarze różnicy wymiarów, a pełne nasycenie jest trywializowane dopiero po wykluczeniu transporterów spoza U. Stały rząd orbit, iniektywność przekroju i zgodność z prawym działaniem nie tworzą błędnego koła.
- Jedyna korekta tego odczytu: jawnie zapisano konwencję rozmaitości bez brzegu, zgodną z lokalnymi twierdzeniami użytymi w dowodzie. Żadne twierdzenie ani cel odsyłacza nie zmieniły się poza tym doprecyzowaniem zakresu już przyjętej kategorii.

Przykłady testowe służą audytowi; nie dodano ich do rozdziału. Następny etap: wspólny E3/DG-01.
