# AT-25 — odbiór PDF, stan bramek (2026-12-07)

Źródło blob 79960ec3b2b47d79b377b8dc26a45eca86e0cb71, commit a1fb4a620c1a4edd774b55700ad0ca133fc8e538. Kontynuacja technical-01. TeX niezmieniony od jego zapisu.

- CI AT-25–26 47832073668: success, artefakt 16063124883, ZIP 3234876 bajtów. Pobranie i rozpakowanie faktyczne, PDF 432 strony, AT-25 strony fizyczne i drukowane 409–422. Obejrzano 14/14 stron na czterech montażach, bez widocznych przepełnień, obciętych wzorów i kolizji. Ostatnia strona częściowo wypełniona, nie pusta. Listing Python str. 420 czytelny, kolorowany, numerowany, bez widocznego obcięcia; rysunki TikZ str. 416 i 420 czytelne.
- Dwa istniejące odwołania do HTML str. 417 i 420 renderują się jako nazwy plików. Nie potwierdzono istnienia/działania tych plików; nie zastępowano ich nowymi rysunkami.
- Końcowy log po dwóch przebiegach nie zawiera Overfull, undefined ani Missing character, jednak zawiera rzeczywiste ostrzeżenie LaTeX „Label(s) may have changed. Rerun to get cross-references right.” Nie uznaje się stabilizacji etykiet za zakończoną mimo success workflow. Potrzebny dodatkowy przebieg i kontrola aux/toc/out.
- Notacja 47832073702 PASS, terminologia 47832073711 PASS. Cross-volume 47832073836 FAIL, globalny AT 47832073572 FAIL (198 błędów, 6 ostrzeżeń). Aplikacja 47832073667 była w toku podczas poprzedniego odczytu. Nie deklaruje się pełnego resolvera ani pełnego CI.
- Zachowano odbiór 2+1 teorii i 1+1 jawnych przykładów. Otwarta końcowa bibliografia, stabilizacja odsyłaczy LaTeX, pełny resolver, kontrola synchronizacji stylu listingu i odbiór HTML. E3 i DG-01 formalnie otwarte.
