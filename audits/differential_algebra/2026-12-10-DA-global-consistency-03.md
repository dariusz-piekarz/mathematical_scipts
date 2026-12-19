# DA — globalny audyt spójności, partia 03 (10.12.2026)

DA-owner, kontynuacja partii 02. Rewizja odczytu 1c1e88843f4712bfdd925b9054d44d1adf2ca157. AGENTS.md 601eb2ded9c7e0ab844e288344be7981eaf09d8a; odczytano standard DG-01, terminologię, DK-01, dokument pilotażu, plan i rejestr M. Tryb odczytowy przez API, bez uruchomienia CLI, resolvera i pełnego grep archiwów. Nie powtarzano odebranych dowodów ani rachunków.

## Źródła i interfejsy

| Rozdział | Aktualny blob zgodny z reviewed_blob M | Zakres źródła (wiersze) |
|---|---|---|
| DA-01 | c0d502ae1e1295121ed1b18bbe9ee745d37f6886 | 780 |
| DA-02 | 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539 | 477 |
| DA-03 | 4150c5a7f52b67f6076a40adbf5d95c0253da741 | odczyt celowany |
| DA-04 | 3ab1d38323d24e09eeba7f8709d8ac26ad958145 | 1114+ |
| DA-05 | 727df7ec9ed0345022bdb511849dd683b7688179 | 1017 |

Przejrzano kontekst 43 jawnych wystąpień odsyłaczy między DA-01–05 (3+11+12+17 w rozdziałach 02–05), w tym odwołania wprowadzające i tematyczne. Nie utożsamiać wystąpień z 43 niezależnymi dowodami. Odczyt semantyczny dotyczy interfejsów, nie pełnego pokrycia tekstu DK-01.

- DA-02 → DA-01 (w.7,307,402): pojęcia ciała i rozszerzenia różniczkowego zgodne; ogólniejsza definicja pierścienia różniczkowego nie narzuca charakterystyki zero. Przy podstawieniu do ciała charakterystyka zero i typ punktu są jawne. R3/S3 interfejsu zgodne.
- DA-03 → DA-01 (w.23,239,365,381,427,469,502,525,551,562; dodatkowo wprowadzenie w.11): skończoność rozszerzenia i charakterystyka zero dla śladu i normy; współczynniki w C_F, a nie dowolne stałe L. Definicja elementarności dopuszcza kroki algebraiczny, logarytmiczny i wykładniczy z dokładną pochodną; warunek C_E=C_K jest dodatkowy i zachowany na piętrach. W dostateczności dołączenie nowej funkcji pierwotnej tylko jeśli brak jej w niższym ciele, więc hipoteza lematu o stałych spełniona. Przykłady logarytmu i e^x zgodne z DA-01. R3 zgodne; w.469 zbyt ogólny odsyłacz (S3/DG-01, niżej).
- DA-04 → DA-01/03 (w.8,49,99,106,121,193,204,206,252,273,742,905): hiperwykładniczość Dt/t=h nie jest utożsamiona z elementarnością ani przestępnością; przestępność i brak nowych stałych są dodatkowymi założeniami kryteriów. Wykładnicza niestałego wielomianu: przy założeniu algebraiczności norma daje sprzeczność, a kryterium stałych ma właściwy znak -mh. Lemat o częściach wielomianowych stosowany do przestępnego generatora z Dt=ht, również do generatora odwrotnego przy ujemnych potęgach. Twierdzenie Liouville'a stosowane nad C(x,t), nie nad samym C(x); w przypadku współczynnika zerowej potęgi postać Liouville'a przechodzi do większego ciała dzięki wspólnym stałym. W przypadku krzywej y²=1-x⁴ ciało stałych pozostaje C z powodu algebraiczności rozszerzenia i algebraicznej domkniętości C; współczynniki Liouville'a należą do C. Nie wykryto sprzeczności R3/S3 w tych interfejsach.
- DA-05 → DA-01/02/04 (w.22 dwa cele,151,153,193,242,249,449,503,506,538,586,617,679,736,757,771): lokalizacja dziedziny R i pierścienia wielomianów względem potęg niezerowego det X spełnia hipotezy DA-02; ideał różniczkowy jest właściwy, więc iloraz niezerowy i posiada derywację. Prostota różniczkowa nie jest mylona ze zwykłą prostotą; głębokie twierdzenia PV są jawnie cytowane. Przykłady wykładnicze/logarytmiczne spełniają hipotezy przestępności i stałych. Rozszerzenie algebraiczne przy Riccatim zachowuje C dzięki jego algebraicznej domkniętości. Rozróżnienie elementarności i liouvillowskości zgodne z DA-01 (oba rodzaje kroków mają właściwy zakres); nie zakłada się algebraicznej domkniętości stałych w twierdzeniu Liouville'a, w przeciwieństwie do przytoczonej teorii PV. Przykład Gaussa: zgodny w interpretacji analitycznej; jeżeli ma również wyrażać abstrakcyjną nieelementarność nad K, jawnie wskazać przejście do wspólnego rozszerzenia z K(t) z zachowaniem stałych lub ograniczyć sformułowanie do zarodków. Nie deklarować ogólnej redukcji bez uzasadnienia. R3/S3 tego rozszerzonego odczytania pozostaje otwarte.

## Zależności zewnętrzne i rejestr

W M dla DA-01–05 zapisano 10 różnych ścieżek zależności. 1/10 zgodna bajtowo (TG-01), 9/10 ma nowsze bloby. To nie jest automatycznie regresja matematyczna ani podstawa anulowania E3/DG-01. Bieżące sformułowania odczytane celowo:
- TG-04: 69ce30924706334c32d24b3cf59f358746dee360 → b9081a92bf3284c477020e610826e9ddbb53508b. W.298 i 359: element pierwotny oraz wzory śladu/normy dla skończonego rozdzielczego rozszerzenia; DA-01 zapewnia rozdzielczość przez charakterystykę zero.
- AA-21: 6ca214b4608359ce02ebbe42c5fb2e8368852f8c → c9149f14008f39de39246294cb03a69cc9fb2976. W.29–40: baza transcendencji to algebraicznie niezależny podzbiór L z L algebraicznym nad K(B); dokładnie używana własność w DA-01.
- AA-09: ee2571b14268c5b02146afc91da7cea83eb03fa7 → 8942c64cfaeb7bff5570e19f5d1052242afff12d. W.53,472,510,664: pierścień z jedynką (dopuszcza zerowy), ideał, generowanie przez dowolny zbiór także pusty, ideał pierwszy właściwy. DA-02 zgodny.
- AA-11: 2f2acd42686a863c26294c0dcdf44ccad76a0954 → b8c48771938d580e89fa2ee156f26ee61efec402. W.101,791: własność uniwersalna i skończona liczba zmiennych; DA-02 stosuje kolejne skończone pierścienie i ich zgodne homomorfizmy.
- AA-12: 3b434de8c555b8ed7c86141e4f25947a94a77f74 → 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e. W.28,41,117,310: pierwiastnik, ideał radykalny, przykład (x^m), lokalizacja; zgodne z użyciami DA-02 również w charakterystyce dodatniej przy kontrprzykładzie.
- DA-01: 88b323410312d10d60d9fd39bf99ce2b6f4002b7 → c0d502ae1e1295121ed1b18bbe9ee745d37f6886.
- DA-02: 70b4f9096006590df3196ad5151792cabf5f5bb6 → 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539.
- DA-03: 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f → 4150c5a7f52b67f6076a40adbf5d95c0253da741.
- DA-04: bf0dd0d54eb63cb980365a2e8722c443555b3d1b → 3ab1d38323d24e09eeba7f8709d8ac26ad958145.

Nie przepisano historycznych dependency_blobs. Uzgodnienie dowodów wpływu na poziomie jednostek i ewentualny zapis aktualnych zależności jako osobnego dowodu pozostają otwarte; nie wykonano pełnego porównania starych i nowych blobów.

## Celowane usterki do naprawy

1. DA-01 w.284–293: brak jawnego odsyłacza przed pierwszym użyciem bazy transcendencji. Wstawić odwołanie do AA-aa:def:alg-independent (AA-21); prefiks AA- zgodny z entrypointem DA. Matematyczne znaczenie zgodne, S3/DG-01 odsyłacz otwarty.
2. DA-03 w.468–470: odsyłacz do całego rozdziału DA-01 zamiast konkretnego przykładu aa:prz:derivative-algebraic-sqrt (lub twierdzenia aa:tw:algebraic-derivation-extension). Hipotezy w przykładzie zgodne, bez ponawiania rachunku; naprawa odsyłacza otwarta.
3. DA-05 w.757–779: rozróżnić precyzyjnie nieelementarność lokalnego wzoru i ewentualną szerszą tezę abstrakcyjną (jak wyżej). Nie dodawać nowego twierdzenia ani przykładu.

Stan: diagnoza jawnych interfejsów 5/17 rozdziałów, nie globalny PASS. W tej partii bez zmian TeX i statusów, bez ponawiania dowodów, CI/PDF nie uruchamiano. Następnie celowane naprawy dwóch odsyłaczy i doprecyzowanie zakresu DA-05, lokalny odczyt tylko dotkniętych miejsc oraz uzgodnienie zależności bez zastępowania dowodów historycznych. Później DA-06–09, DA-10–14, DA-15–17. Pełny resolver, archiwa, niejawny graf zależności i końcowy CI/PDF otwarte.
