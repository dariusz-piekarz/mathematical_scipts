# NCL-10 — logika kwantowa: odbiór źródłowy

- Wejście: `4d55db12367da095765e4c8b1d574fc8363bfcfd`.
- Wyjście: `a6fef276fa102832d46f6bcec60d160592102771`.
- Wszystkie 40 pierwotnych dowodów przeczytano i sprawdzono wraz z twierdzeniami zewnętrznymi. Po uzupełnieniach 45 dowodów, 9 przykładów.
- M: kraty z ortodopełnieniem i ortomodularne, sprzężenie Sasakiego wraz z przykładem niedomkniętego obrazu rzutu, zgodność i przemienność rzutów, oba rachunki OL/OML, stany i reguła Borna w skończonym oraz nieskończonym wymiarze, jednoznaczność i ekstremalność, Kochen–Specker, Peres–Mermin, krata operatorów von Neumanna, reprezentacja Wignera i algebra efektów.
- Uzupełnienia: pełny dowód struktury podkraty elementów zgodnych z ustalonym elementem wraz z rodziną parami zgodną, rozpisanie dowodu reprezentacji i normalizacji Gleasona z dokładnie oznaczonego zewnętrznego twierdzenia regularności nieujemnej funkcji ramowej (Gleason 1957, tw. 3.5 s. 892; reprezentacja tw. 4.1 ss. 892–893), pełny dowód Wignera dla dowolnego wymiaru (normalizacja faz, zgodność znaków, domknięcie przypadku współczynnika zerowego), jawne rzuty rzędu jeden i skończona rodzina baz wyprowadzona z kwadratu Peresa–Mermina, wraz z wymuszeniem zgodności wspólnej podprzestrzeni spektralnej.
- Zewnętrzne: regularność funkcji ramowej Gleasona (nie sama reprezentacja), twierdzenia Pirona i Solèr (oryginalne publikacje i precyzyjne postaci: Stubbe–Van Steirteghem tw. 7.1 s. 32 oraz Holland tw. 1.3, s. 3 arXiv:math/9504224v1). Sprawdzono numerację, zgodność hipotez oraz konwencję prawego/lewego modułu i normalizację ciągu ortonormalnego.
- DG-01: prawidłowe rozróżnienie stanów skończenie i przeliczalnie addytywnych, domknięcia w kracie Hilbertowskiej, stany w wymiarze dwa, kontekstowość, różnica między iloczynem sekwencyjnym, koniunkcją i projekcją Sasakiego; Wigner obejmuje przestrzenie nieośrodkowe.
- E3/S3/R3: 35/35 odsyłaczy rozstrzygnięte, 82 etykiety, parser bez ostrzeżeń; standardy 0/329 usterek, terminologia 0 naruszeń.
- Kontrole uzupełniające: dokładna arytmetyka macierzy Pauliego i rzutów wspólnych, zgodność faz Wignera, rozkłady przemiennych rzutów. Pierwsze uruchomienie ujawniło błąd porównania zmiennoprzecinkowego w regresji; zastąpiono porównanie arytmetyką dokładną, usunięto zależność od numpy; 39/39 końcowych testów NCL.
- Odbiór lokalny źródła: PASS; globalny techniczny i PDF następnie.

- Korekta globalna E3: oba historyczne odwołania do AF-32 zmieniono na aktualne AL-14/OP-14 i OP-14/OP-06; blob przed korektą `a6fef276fa102832d46f6bcec60d160592102771`, po korekcie `daab16beab11a6fb472fab3572125fc7632b0927`. Rewalidacja tych fragmentów i testów tomu.
