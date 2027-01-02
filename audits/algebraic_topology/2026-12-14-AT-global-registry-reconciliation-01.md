# AT — uzgodnienie rejestrów, partia 1 (14.12.2026)

Punkt wyjścia: eda081524b3c2e5f2345677a2951de081ccf5ef7, raport 902faf39b788bd136501812a47673d1b7ce010bc. Przed zapisem potwierdzono, że późniejsza zmiana dotyczyła wyłącznie raportu RTPC. AGENTS i plan lokalny odczytane. Commit 2626b53733cfe587a13ceb3a3d4e90c9322e6487 aktualizuje tylko source_blob AT-00–15 w inwentaryzacji na podstawie 16 rzeczywistych SHA odczytanych po scaleniu. Pole historyczne blob, pozostałe wpisy i rejestry E/M zachowane. Zgodność source_blob (lub blob przy braku source_blob) po tej zmianie: 34/37, pozostają AT-20,35,36. Nie oznacza to automatycznej aktualności dowodów E/M.

## Powiązanie dowodów lokalnych

| AT | Dowód odnaleziony na aktualnym źródle | Stan |
|---|---|---|
| 00 | plan, partia 00–04 z 09.12; pełne 41 wierszy | delta jednego zdania o zakresie; R3/S3 lokalnie PASS, aktualne oględziny osobno |
| 01 | ten sam plan, blob be4bbef4, całość 436 wierszy | lokalny odbiór udokumentowany, aktualność zależności/techniki do uzgodnienia |
| 03 | plan, domknięcie 03/04 z 09.12, blob 0d9e32a2, 2059 wierszy | lokalny odbiór udokumentowany |
| 04 | ten sam plan, blob 2f9c4150, 1778 wierszy | lokalny odbiór udokumentowany |
| 06 | plan, sekcja 7 i lokalne domknięcie 10.12, blob 39c91f05 | lokalny odbiór udokumentowany |
| 08 | 2026-12-10-AT-08-DK01-section-06-final.md, wskazany w planie, blob b804bb78 | lokalny odbiór wskazany, raport i zależności do rozliczenia |
| 09 | 2026-12-11-AT-09-DK01-section-10-part-02.md, wskazany w planie, blob 192dfb2f | lokalny odbiór wskazany, raport i zależności do rozliczenia |
| 13 | 2026-12-11-AT-13-DK01-local-close.md + technical-acceptance.md | lokalny odbiór i CI/PDF na aktualnym źródle udokumentowane |
| 14 | 2026-12-12-AT-14-DK01-local-close.md + technical-acceptance.md | lokalny odbiór i CI/PDF na aktualnym źródle udokumentowane |
| 15 | 2026-12-12-AT-15-DK01-local-close.md + technical-acceptance.md | lokalny odbiór i CI/PDF na aktualnym źródle udokumentowane; niespójny licznik lokalnego raportu do wyjaśnienia |

AT-02,05,07,10,11,12: nie ustalono jeszcze pełnego łańcucha odbiorczego prowadzącego do aktualnego bloba. Nie uznano braku dowodu w tej partii za błąd matematyczny.

## AT-13–15 — rzeczywiste istniejące dowody

AT-13: lokalny close 4428/4428 wierszy, 9 sekcji, 10 dowodów, 14 przykładów, 11 raportów. Blob close f8349a1fd613e07bd1de70127b0f3a5f71812477 → aktualny baa937f791cd4c54ee310d1b652bb2758e280c6f: porównano pełne teksty obu blobów, różnica w multizbiorze wierszy to 6 zamian terminologii inkluzji/zanurzeń i doprecyzowanie odwzorowania indukującego równoważność grupoidów, bez innych różnic w multizbiorze wierszy; nie jest to dowód zachowania ich kolejności. CI 48888956162, artefakt 16575981159, 729 stron, wizualnie AT-13 39/39 (315–353).

AT-14: close 8/8 sekcji, 3513/3513 wierszy, 10/10 dowodów, 15/15 przykładów. Blob 188fbf11d0160dedf6ca04ba03e632579f8c94cb → 29dafc67bd825c449fc2b59ee54174ce25254379: pełne teksty, 4 usunięte i 7 dodanych wierszy w multizbiorze (lokalne współrzędne afiniczne i iloczyn tensorowy, łamanie wierszy). Raport techniczny potwierdza redakcyjny zakres. CI 48955821806, resolver 48955773737, PDF 16609082135, 737 stron, AT-14 32/32 (354–385).

AT-15: close i odbiór techniczny na identycznym aktualnym blobie d2bca73c5cf9b4baad4a88e0bb2e97e7edffb312. Raport techniczny i plan podają 1576/1576 wierszy, 7/7 sekcji, 8/8 dowodów, 7/7 przykładów, 12/12 etykiet. Raport local-close ma niespójny zapis 0/8,0/7,0/12 przy tych samych liczbach całkowitych; nie rozstrzygnięto jeszcze, czy liczniki oznaczają brak zmian czy błąd zapisu. Nie przypisujemy dodatkowego pokrycia bez wyjaśnienia. CI 48963029483, resolver 48962981652, PDF 16611009666, 741 stron, AT-15 15/15 (386–400).

Łącznie 86 stron historycznej kontroli układu na aktualnych źródłach tych trzech rozdziałów, nie nowy rendering końcowego PDF. Zachować te dowody, rozliczyć rzeczywiste zmiany zależności i paginacji względem końcowego tomu. Końcowy CI 49400451999 pozostaje ważny w zakresie źródeł AT, bez ponawiania.

## Następny krok
Uzgodnić dowody AT-00–04 i AT-13–15 z aktualnymi zależnościami, potem przenieść wyłącznie potwierdzone lokalne odbiory do czterech rejestrów z zachowaniem historii; poprawić licznik raportu AT-15 po sprawdzeniu raportów cząstkowych. Pozostałe źródła 05–12 rozliczać partiami, bez powtarzania odebranych dowodów. Formalnie rozbieżności reviewed_blob E/M nadal 22/37; nie nadano fikcyjnego PASS. Nie uruchomiono nowych kompilacji, nie zmieniono TeX ani cudzych przydziałów.
