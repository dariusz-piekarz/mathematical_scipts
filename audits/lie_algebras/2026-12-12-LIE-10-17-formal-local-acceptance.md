# LIE-10–17 — uzgodnienie istniejących odbiorów lokalnych (12.12.2026)

LIE-owner; kandydat 135c729712b9169924614cc608f94302dd808b61, źródła i kontekst kompilacyjny zgodne z 95d08547ff53bd1773a3c91934cba41e9c139887. Nie wykonano kolejnej stabilizacji ani ponownego audytu matematycznego. Porównano rzeczywiste bloby źródeł z raportami sceptycznymi i raportem 2026-12-12-LIE-grading-highest-weight-terminology.md. W ośmiu porównaniach sekwencje delimitowanych wyrażeń matematycznych, etykiet, odsyłaczy i środowisk identyczne; LIE-14 identyczny cały blob. Zmiany w siedmiu pozostałych dotyczą szyku najwyższych wag, bez zmiany definicji, wniosków, danych przykładów i formuł. Dowody pokrycia historyczne zachowane, nie są nowymi audytami na końcowych blobach.

| LIE | Dowody | Przykłady | Różne jawne cele ref/eqref/autoref | Zależności (numery LIE) | Blob odbioru merytorycznego → końcowy blob |
|---|---:|---:|---:|---|---|
| 10 | 5 | 1 | 20 | 1, 2, 4, 5, 6 | 6acaf291bdbf941ce699c1afdfc920d43e271e8f → ba24aacd34a301ce76f45326ed11d919de9ccfc0 |
| 11 | 4 | 2 | 14 | 2, 3, 10 | 3a92b587b657eb784db0c6d2c47bf63244fa4994 → ab1b8c40a567909761e6b49e047a42855256b172 |
| 12 | 6 | 1 | 22 | 2, 4, 5, 6, 7, 10, 11 | 9bc75d67cb910f72920df49aa20a638275be8075 → a24b2346d4fae23fcdaf43fe482e648879d18fd8 |
| 13 | 4 | 1 | 16 | 4, 5, 6, 10, 11, 12 | dec2c032ad114e5119a1e1f56224bc9791876515 → 653bbfe44bf94eef0b3b7ee58966299bd65cd550 |
| 14 | 5 | 1 | 15 | 1, 4, 5, 6, 10, 12, 13 | 9701535887b55b1c76f65f20bda54bd4ddfcb965 → 9701535887b55b1c76f65f20bda54bd4ddfcb965 |
| 15 | 4 | 2 | 31 | 3, 4, 5, 6, 10, 11, 12, 13, 14 | d6d882df0d94dba70ce6d55a0580a25b9aef8e10 → d555ac2fb37960dbf59f6f3cfd44ea06c16199e4 |
| 16 | 4 | 3 | 25 | 1, 4, 5, 6, 10, 12, 13, 14, 15 | 9793ceb246e39d2fc84d3871cc2bfc6ab328acb6 → 3fa7ed4af9e4bc3971cb9cb6cd8e4f3e7ffde9c1 |
| 17 | 4 | 2 | 18 | 5, 6, 10, 12, 13, 14, 15, 16 | e568b6d885c1c6ec65603f7f79d3b70ffd549618 → c4788f99200d8445c94e7643fc3a7dea81081744 |

Kontrola statyczna etykiet w źródłach LIE-01–17: odczyt 17/17 rzeczywistych blobów; wszystkie cele w odczytanym lokalnym zakresie; 0 atlasref w 10–17. Wykorzystano 54 deklarowane zależności z raportów, w tym zależności kontekstowe. Nie jest to globalny resolver ani wykonawczy P2. Zmiany zależności 01–09: odczytano raporty 2026-12-09-LIE-01–09-r3-s3-revalidation.md (każdy osobny plik). Zgodność zakresów: 01 zachowuje modele korzeni, macierze i działania Weyla; niezerowość układu odpowiada niezerowej algebrze półprostej w 10–17; 02 zachowuje definicje reprezentacji i podmodułu, przypadki zerowe oddzielone; 03 zachowuje kryteria Cartana, formę Killinga, rozkład na ideały i perfekcyjność; 04 zachowuje rozkład, normalizację trójek i parowanie; 05 zachowuje klasyfikację sl2, pełną redukowalność, odbicia i realizację rzeczywistą; 06 zachowuje bazę prostych korzeni, generatory, relacje i rozkład Dynkina; 07 zachowuje prezentację Serre'a i konstrukcję modułu. Zastosowania w 10–17 mają te same ciała, hipotezy i konwencje. Zmiany 10–17 są językowe, z udokumentowanym odczytem zmienionych sformułowań. Wcześniejsze bloby zależności pozostają historią.

Dowody merytoryczne: odrębne raporty sceptyczne dla 10–16 oraz historical-coverage-closure dla 17. E3: 10 stabilizacja 02 i sceptyczny odbiór przykładu w 03 (identyczny przykład mimo korekty dowodu 2); 11 stabilizacja 02 i sceptyczny odbiór obu przykładów w 03 (zmiana typograficzna tylko dowodu Whiteheada); 12 stabilizacja 02 i example-skeptical-01; 13 stabilizacja 01 i example-skeptical-01 (identyczny blok przykładu przy korekcie tezy); 14 stabilizacja 02 i skeptical-closure-01; 15 stabilizacja 01 i example-skeptical-01; 16 stabilizacja 01 dla A1/A2, 02 dla B2/G2, odrębne example-skeptical-01/02; 17 targeted-stabilization-01 i historical-coverage-closure, z rzeczywistym historycznym pokryciem V/VI/VII i sceptycznym potwierdzeniem uzupełnionych fragmentów. Nie deklarować nowych odczytów. W rejestrze wolno wskazywać aktualny zakres pokrycia przez dowody historyczne z niniejszym uzgodnieniem; przechować oryginalne bloby oraz ścieżki raportów.

CI 48971883053, job 150624327929 PASS na a9e75ef342fe2eba2c00388d08e17954d3b271cc: manifesty, 3730/3730 regresji, kompilacja siedmiu książek, stabilizacja aux/toc i bramka logów. Różnica od kandydata źródłowego to wyłącznie izolowany workflow. Artefakt 16615324298, 322/322 stron obejrzanych przekrojowo wg planu lokalnego, celowane miejsca powiększone; SHA-256 9b98a245743839e8225d566f12f4b39db39caf0b6e867b11fba951d8c68f4efb. Lokalny odbiór techniczny 8/8. Formalne lokalne E3/DG-01 mogą być rozliczone na kandydacie z zachowaniem dowodów, a nie dopiero po całym audycie globalnym (AGENTS §6–7). Globalna bramka standardów i kolizje poza LIE, aktualny resolver, P2, integracja ITER6 i globalny audyt spójności pozostają otwarte. Brak nowych przykładów, zmian źródeł lub statusów innych skryptów.

Aktualne bloby zależności na kandydacie:
- LIE-01 chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-03 chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- LIE-04 chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- LIE-05 chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- LIE-06 chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- LIE-08 chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex: 374bf68e02057b1321b87316cf4a984f684ec71d
- LIE-09 chapters/pl/lie_algebras/09-podalgebry-cartana-i-rozklad-fittinga.tex: 560de7eaaf6cdadb7232b7f00c83078c348b273d
- LIE-10 chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex: ba24aacd34a301ce76f45326ed11d919de9ccfc0
- LIE-11 chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: ab1b8c40a567909761e6b49e047a42855256b172
- LIE-12 chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: a24b2346d4fae23fcdaf43fe482e648879d18fd8
- LIE-13 chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex: 653bbfe44bf94eef0b3b7ee58966299bd65cd550
- LIE-14 chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- LIE-15 chapters/pl/lie_algebras/15-wzor-charakterow-weyla.tex: d555ac2fb37960dbf59f6f3cfd44ea06c16199e4
- LIE-16 chapters/pl/lie_algebras/16-wzor-wymiarowy-weyla.tex: 3fa7ed4af9e4bc3971cb9cb6cd8e4f3e7ffde9c1
- LIE-17 chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex: c4788f99200d8445c94e7643fc3a7dea81081744
