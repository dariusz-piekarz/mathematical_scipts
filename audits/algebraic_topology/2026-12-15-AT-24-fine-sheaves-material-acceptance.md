# AT-24 — odbiór merytoryczny E3/DG-01 i zależności nowych jednostek

15.12.2026. Źródło końcowe: commit d385ee5fc2eff4b508301bdee9bc89d5da77b220, blob 7171b9d645c377281f9122f04503babb9cdfc111. Poprzedni blob e5d25840efb1679698a7ee43c82dcb95636c9549 różni się wyłącznie zastąpieniem ogólnego odsyłacza konkretną etykietą thm:podzial-jednosci-formy (AT-09). Porównanie całej treści potwierdziło równoważność; żadna zmiana dowodu ani zakresu hipotez. Zachowano odbiory 2+1 teorii oraz 1+1 przykładu. Zakres nowy: 122 wiersze 993–1114. Historyczne źródło ITER6 6a35302fc167b7342d3546f751cb4a540ea063f1 pozostaje identyczne po odjęciu bloku; 213 fragmentów nie otwierano.

| Jednostka | R3 | S3 | DG-01 merytorycznie | E3 merytorycznie |
|---|---|---|---|---|
| def:at-fine-sheaf | PASS | PASS | PASS | nie dotyczy |
| thm:at-fine-compact-acyclic i dowód | PASS | PASS | PASS | nie dotyczy |
| prz:at-fine-forms i uzasadnienie | PASS | PASS | PASS | PASS |

Dowody: 2026-12-15-AT-24-fine-sheaves-R3-S3-stabilization-1.md i 2026-12-15-AT-24-fine-sheaves-stabilization-2-skeptical.md w tym katalogu. Nie powtarzano stabilizacji. Oddzielny odbiór R3: nośnik endomorfizmu, lokalna skończoność, hipotezy Hausdorffa i lokalnej zwartości, sklejanie, surjektywność ograniczenia do zbiorów zwartych, podział jedności i acykliczność. Oddzielny S3: typ snopu i pola bazowego, typ endomorfizmów oraz ich składowych, indeksy i kwantyfikatory, kiełki, morfizm ograniczenia i stopnie pochodnych. DG-01: wykorzystano pełne odczyty po korekcie, wszystkie istotne przejścia uzasadnione. E3: jeden nowy przykład, jego 1+1 udokumentowane; brak dodatkowych obliczeń lub rysunków w dopisku. Formalne E3/verified jeszcze nie przysługują nowemu blobowi bez aktualnego CI i PDF. Historyczne 11 przykładów i 11 dowodów pozostają odebrane. Nowe liczniki po dodaniu: 12 przykładów, 12 dowodów, 12 sekcji, 2792 wiersze. W razie wymogu innego liczenia dowodów poza proof stosować jawny zakres trzech jednostek.

## Zależności i rozliczenie archiwum
- AT-09, thm:podzial-jednosci-formy, potwierdzono dokładne hipotezy: Hausdorff, przeliczalna baza, dowolne otwarte pokrycie; lokalnie skończona rodzina nośników i przypisanie do pokrycia. Grupowanie w przykładzie zgodne z tym twierdzeniem. Etykieta sprawdzona źródłowo.
- AT-24 sekcja 4: c-soft i acykliczność Gamma_c jako jawnie przyjęty wynik zewnętrzny; nie ponawiano historycznej weryfikacji. Wcześniejsza formalizacja AT-24 dokumentuje Holstein Prop. 5.17; dokładne lokalizatory Iversena pozostają historycznie otwarte.
- KAT-29: lokalne własności snopifikacji i źdźbła; AT-24 sekcje 2–4: sklejanie, kiełki i odwrotny obraz. Nie dodano nowego twierdzenia zewnętrznego ani nowego skryptu do zapisanej mapy zależności.
- 11/11 zapisanych zależności CI/PDF potwierdzono odczytem w gałęzi naprawczej i ITER6. Nie jest to globalny resolver ani kompletny graf niejawny.

- `chapters/pl/category_theory/24-funktory-pochodne-ext-i-tor.tex`: `9cde627131db132316eaf3b358343638bbdfbed8`
- `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`: `2f9c415001ae94d1a5b61d542f3aa7733f178f40`
- `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex`: `b804bb787655339604ffc691a851e3fb10d7ae54`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- `chapters/pl/algebraic_topology/23-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex`: `b37f39a68e88c90bfa4289e9422c65576313e380`
- `chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex`: `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d`
- `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex`: `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a`
- `chapters/pl/category_theory/25-kategorie-triangulowane-i-pochodne.tex`: `b6833370d6c9516933fcb97d2fc9dd79b0f3cfd8`
- `chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex`: `bed439cf85609eb03d0c18fd9fae93612cb699f4`
- `chapters/pl/differential_geometry_and_topology/03-algebra-tensorowa-i-zewnetrzna.tex`: `206cda331f391b2ae8f46fe23e27796c3f6ac14d`
- `chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex`: `5aa20bdc9769ea8718a03cf9e0032174356484ee`

Kandydat archiwalny 20161, wskazany w planie i poprzednim rozliczeniu monolitu: definicja fine i ogólny wynik o acykliczności względem Gamma_c odzyskane w AT-24. Zachowano cel i wynik, zastąpiono historyczny mechanizm argumentem c-soft; nie twierdzi się, że dawny dowód został odtworzony dosłownie. Rozliczenie treści lokalnie 214/214 kandydatów (213 historycznych + 1), ostateczny odbiór archiwów odrębny. Nie ponawiano przeszukiwania całego monolitu.

Centralny bloker: aktualny zakres CI/PDF i resolver dla nowego źródła, następnie formalne statusy i scalenie po uzgodnieniu gałęzi. Nie uruchamiano ręcznie CI ani nie przypisywano historycznego CI 49400451999 lub PDF 16812924156 do nowego blobu. Globalne S, PR #67 i przeglądarka poza zakresem.
