# AT-36 — wstępny przegląd materiałowy (09.12.2026)

Migawka e98a24d607b4e30760ea90e95ff99c7dc14fd947, uzgodniona z 66d52449cfb70fa2ca5952a1ad746d75d3680a7e; brak równoległych zmian zakresu AT. Właściciel: AT-36, wyłącznie przyszły szkic sources/pl/algebraic_topology_candidate/36-kobordyzmy-zespolone-i-formalne-prawa-grupowe.tex, docelowo przed dodatkiem AT-31. K-teoria osobno. Katalog i rejestry nie zawierają AT-36. Odczytano AGENTS, standardy, plany, instrukcję pilotażu i rejestry; dostęp API bez wykonawczego checkoutu, bez deklaracji CLI/P2.

## Właściciele
- AT-17 d473cdd6899b867b9b1708bb5544e8769bea19e6: def:at-gen-coho-spectrum, def:at-gen-coho-ring, thm:at-gen-coho-products, thm:at-gen-coho-ahss.
- AT-18 630d1ebf12aab97f44bf6f1e78ab8e95cce8d9e8: ch:pt-v9, thm:pt-MO-v9, lem:thom-transversal-v9-audyt; 1985–2018 zapowiada MU. Nie powielać Pontriagina–Thoma.
- AT-33 9bd15bcfb938e0bcf82970ec9e173ac5a2b79a6d: sec:at-adv-novikov, thm:at-adv-novikov; 1978–2148 opisują wieżę, współoperacje, jednostki, komoduły, płaskość i zbieżność dla sfer. Utrzymać konwencje, nie powtarzać zbieżności.
- AT-35 ddb03634fe49487b50338fd5c293283cde053e4f: wzmianka końcowa. Historyczny monolit sources/pl/topologia_algebraiczna(2).tex: trzy wzmianki o MU (17817, 17826, 17849), brak osobnego rozdziału. Celowane DG-17/19/20 i ALG-07/15 oraz pozostałe archiwa otwarte; grupowe pobranie części źródeł zwróciło błąd API.

## Siedem sekcji
1. Stabilne struktury zespolone normalne, stabilizacja, brzeg, relacja kobordyzmu i pierścień Omega^U; odróżnić normalną i styczną konwencję.
2. Widmo MU: BU(n), wiązki uniwersalne, przestrzenie Thoma, mapy struktury i iloczyn przez sumę Whitney'a, zespolony Pontriagin–Thom; MU_k=pi_k MU=MU^{-k}(*).
3. Orientacja zespolona przemiennego widma pierścieniowego, normalizacja na CP^1, klasy Thoma, pierwsza klasa Cherna, twierdzenie o wiązce rzutowej; przejście do CP^infty z kontrolą lim^1, jawny wybór wiązki i konwencji znaku.
4. Jednowymiarowe przemienne formalne prawa grupowe nad przemiennym pierścieniem z jedynką: aksjomaty, formalna odwrotność i ścisłe zmiany współrzędnych; dowody rekurencji i tożsamości, gradacja, prawo iloczynu tensorowego wiązek.
5. Pierścień Lazarda przez współczynniki i relacje, dowód reprezentowalności. Wielomianowość Lazarda i izomorfizm Quillena jako głębokie wyniki zewnętrzne, jeśli pełne dowody nie mieszczą się w uzgodnionym zakresie. Nie utożsamiać klas CP^n z całkowitymi generatorami wielomianowymi. Rozdzielić gradację MU_* i MU^*.
6. Współoperacje MU, algebroid Hopfa, ścisłe izomorfizmy praw formalnych i ich składanie; algebra wielomianowa MU_*MU nad MU_*, zgodność z AT-33, jawne struktury modułowe tensorów.
7. BP, lokalizacja przy p, p-typowość, wysokość nad ciałem charakterystyki p i połączenie z Adamsa–Novikova. Bez odrębnej pełnej teorii chromatycznej i Landwebera poza uzgodnionym zakresem. Nowe przykłady nie są w tej partii dopisywane.

Źródła wstępne: Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (4.1.7, 4.1.18–19 już wykorzystane w AT-33), Adams, Stable Homotopy and Generalised Homology, część II, D. Chua, Complex oriented cohomology theories, https://dec41.user.srcf.net/exp/coct/sect0005.html. Pełna weryfikacja hipotez, numerów i dowodów otwarta.

Bez zmian TeX, nowych CI, formalnych awansów lub aktywacji. R3/S3 od tworzenia, teoria 2+1, przykłady 1+1, DK-01, E3/DG-01 i odbiór techniczny. Globalny R3/S3 istniejących rozdziałów odrębnie, bez powtarzania odebranych zakresów. CI składu 48357854741 w toku przy ostatnim odczycie, notacja 48357854395 PASS. Następnie odczyt zależności DG/ALG i sekcje 1–2.
