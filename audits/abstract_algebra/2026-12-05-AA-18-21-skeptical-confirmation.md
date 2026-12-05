# AA-18–21 — odbiór sceptyczny +1, 2026-12-05

Odrębne potwierdzenie na HEAD 0617468df11f78539d781ce6f1d75428513df987 po dwóch pełnych czystych odczytach. Ponownie pobrano i porównano 4 źródła i 11 źródeł zależności: wszystkie 15 blobów zgodne z wpisami stabilizacji. Bez zmian TeX i bez dodawania przykładów. Pokrycie wszystkich jednostek zostało udokumentowane w stabilization-01 i stabilization-02; w tym odczycie skoncentrowano się na możliwych lukach i przypadkach granicznych.

| Rozdział | Blob | Odbiór |
|---|---|---|
| AA-18 | f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f | 2+1 PASS, techniczny otwarty |
| AA-19 | 6c3168fdb5170625112b35f855137f31011dc7ee | 2+1 PASS, techniczny otwarty |
| AA-20 | 907ce71ffc90f0dab6962b8732601880a0a6f313 | 2+1 PASS, techniczny otwarty |
| AA-21 | 6ca214b4608359ce02ebbe42c5fb2e8368852f8c | 2+1 PASS, techniczny otwarty |

## Sceptyczne potwierdzenie
- AA-18: rozróżnienie grupy wolnej i ilorazu przy rozdzielności skalarów; uniwersalność także dla nieprzemiennego pierścienia, łączność przez dwa zastosowania własności uniwersalnej. Dla ilorazu IN sprawdzenie reprezentantów, naturalny wzór zgodny z homomorfizmami modułów. Prawostronna dokładność przez H, lokalizacja z mnożnikiem t także przy torsji, naturalność wobec f, zamiana czynników w definicji płaskości. Przykład Q: każda projekcja do Z zeruje się, więc zanurzenie w moduł wolny jest niemożliwe. Hom i baza tensorowa, także wymiar 0. Nie wymaga się, by niezerowe tensory proste były zawsze niezerowe ani by Q było rzutowe.
- AA-19: w relacji ułamków skracanie dotyczy niezerowego elementu dziedziny; przypadek Z/6 wyklucza rozszerzenie do ciała; kwaterniony mają obustronną odwrotność i nie komutują; charakterystyka 0/p, Frobenius nie jest na ogół surjektywny, argument stopni nie wymaga doskonałości. Izomorfizm C przez resztę stopnia <2 zachowuje skalary; oba pierwiastki ±i są różne. Brak cyklu z TG-01: konstrukcja C samodzielna, TG-01 jedynie dalsze uogólnienie.
- AA-20: współczynnik wiodący 1 nie może zniknąć nawet nad pierścieniem z dzielnikami zera; przypadek pierścienia zerowego rozpatrzony; porządek leksykograficzny i ograniczenie stopnia dają skończoność; różnice wykładników dają jednoznaczność. Viète z krotnościami, char 2/3 bez dzielenia, f/a dla nieunormowanego f. Uwaga o Galois nie wymaga odpowiedniości Galois.
- AA-21: skończone nośniki relacji przy Zornie, algebraiczność elementów nad większym ciałem, Gauss dla F[z] (UFD, pierwotność), istotna zmienna poprzez porównanie współczynników, wymiana z x=d dopuszczalna; przypadki pustych baz i nieskończonej mocy. W wieżach użyto rzeczywistych ciał pośrednich. Czysta nierozdzielczość dotyczy wszystkich elementów, nie tylko generatora t, a argument stopnia p nie zakłada doskonałości K. AA-20 gwarantuje algebraiczną niezależność s,p. Zależności TG-01,02 sprawdzone na tych samych blobach co poprzednio. Brak koniecznej poprawki merytorycznej.

## Odbiór techniczny — nieukończony
- CI na ostatnim zmienionym źródle 2e98ea76: 47534403523 FAIL (Stale manifest: abstract_algebra_manifest.json), 47534403525 FAIL (m.in. dwa testy historycznego AA-37), 47534403732 FAIL (ALG-18 embedding-context), 47534403510 FAIL (testy aplikacji); brak aktualnego artefaktu PDF z tego przebiegu.
- Poprawiono dwa testy historycznego AA-37 dla aktualnego AA-21: dokładny zbiór odsyłaczy zewnętrznych rozdziału obejmuje też aa:lem:gauss-denominators, testy sprawdzają unikatową etykietę w AA-11 oraz AA-20. Commity fb3058230b7839dc605a2934edabc68094e77857, b663a642b61580767a0cd95d74aacae8722bd33f. Nie osłabiono kontroli zbioru odsyłaczy.
- Manifest AA odtworzono przez obliczenie SHA-256 i długości bajtowej wszystkich 26 aktywnych źródeł (UTF-8; test znanego skrótu abc, kontrola zgodności aktualnego drzewa ze sprawdzonymi blobami i katalogiem). Zmieniły się wyłącznie rekordy AA-18–21. Commit cae993a2af9a7679fb1548ae36a0a35d6d3cf64e. Generator Python nie był uruchomiony bezpośrednio; jego algorytm odtworzono i oczekuje weryfikacja CI.
- Nowe CI 47537320319 (Algebra books validation) i 47537164720 (split regression validation po zmianie obu testów) w toku przy zapisie. Wcześniejszy split CI zawiera również błędy poza AA; nie modyfikowano DT ani ALG. Nie ma jeszcze aktualnego PDF do oględzin. Formalne E3 i DG-01 pozostają otwarte. Historyczne rozbieżności inwentaryzacji innych rozdziałów nadal do uzgodnienia przy globalnym audycie.

## Aktualizacja wyników po zapisaniu napraw
- 47537164720: oba poprawione testy AA-37 PASS (test_internal_refs, test_labels_and_references). Pełna suita 5396 testów: 3 niepowodzenia, wszystkie odnoszą się do testu FA24_kernel_correspondence_01 (także jego dwóch odziedziczonych uruchomień w DT). Nie są to błędy AA-18–21.
- Algebra books validation 47537320319: walidacja manifestów PASS, aktualny etap: Install TeX.
- 47537320405: bramka notacyjna FAIL z powodu nierozstrzygniętego embedding-context w ALG-18, linia 891. Pozostawiono poza zakresem.
- Odbiór PDF i formalne statusy otwarte.
