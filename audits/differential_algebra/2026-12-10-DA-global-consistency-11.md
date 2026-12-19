# DA — globalny audyt spójności, partia 11 (10.12.2026)

DA-owner. Podstawa odczytu da2e675080bf6d0860625441f0b673274b20f25e, integracji e9226d63a3bfd5ddc8714eb907185fc80b12ac53. Kontynuacja partii 10. Aktualny AGENTS.md i standardy odczytane. Bez zmian TeX, nowych przykładów i ponawiania dowodów. Wszystkie 17 aktualnych blobów zgodne z kandydatami M/E oraz inwentarzem.

## Jawny graf

Ponowny skan wszystkich 17 aktywnych źródeł z maskowaniem komentarzy i podstawowych środowisk dosłownych. Wynik liczy wystąpienia ref/eqref/cref/atlasref, nie unikalne krawędzie. 364 różne deklaracje etykiet, brak duplikatów wewnątrz DA.

| DA | Wszystkie | Własny rozdział | Wcześniejszy DA | Inny skrypt |
|---|---:|---:|---:|---:|
| 01 | 13 | 9 | 0 | 4 |
| 02 | 21 | 6 | 3 | 12 |
| 03 | 27 | 16 | 11 | 0 |
| 04 | 42 | 30 | 12 | 0 |
| 05 | 35 | 18 | 17 | 0 |
| 06 | 45 | 32 | 13 | 0 |
| 07 | 34 | 25 | 9 | 0 |
| 08 | 46 | 30 | 16 | 0 |
| 09 | 38 | 25 | 13 | 0 |
| 10 | 15 | 9 | 5 | 1 |
| 11 | 19 | 10 | 9 | 0 |
| 12 | 19 | 9 | 10 | 0 |
| 13 | 21 | 6 | 15 | 0 |
| 14 | 15 | 9 | 6 | 0 |
| 15 | 23 | 10 | 7 | 6 |
| 16 | 41 | 24 | 17 | 0 |
| 17 | 46 | 20 | 13 | 13 |
| Razem | 500 | 288 | 176 | 36 |

Bieżący pomiar zastępuje sumy historyczne partii (171 plus dwa nowe odsyłacze między rozdziałami); nie są to identyczne liczniki, różnica trzech wystąpień nie jest nowym defektem. Zero jawnych odsyłaczy do późniejszych DA. 43 różne skierowane krawędzie między rozdziałami DA; każda prowadzi do rozdziału wcześniejszego, zatem graf tych krawędzi jest acykliczny. Lista (źródło → cele):

02→01; 03→01; 04→01,03; 05→01,02,04; 06→03,04,05; 07→05,06; 08→01,05,06,07; 09→05,06,07,08; 10→02; 11→02,10; 12→02,11; 13→01,02,10,12; 14→01,02,10,13; 15→01,05; 16→01,02,05,12,14; 17→01,02,05.

Mapy historycznych zależności M obejmują powyższe krawędzie i dodatkowo DA-05→DA-03. Ta także prowadzi wstecz. Nie są kompletnym grafem wyników; nie zastępują odczytu semantycznego. Spośród 288 lokalnych odsyłaczy tylko jeden ma deklarację celu później w pliku (DA-10, wiersz 22, zapowiedź twierdzenia da:thm:differential-reduction, etykieta w wierszu 197). Jest to zapowiedź wyniku we wstępie, nie przesłanka dowodu. Pozostałe odsyłacze nie prowadzą do późniejszej deklaracji. Nie wyklucza to zależności ukrytych w nieetykietowanym tekście.

23 wystąpienia tekstowych oznaczeń DA poza własnym rozdziałem: zapowiedzi DA-06–09, DA-12/13/14/16/18/19, powroty do wcześniejszych rozdziałów oraz jawne wyłączenie DA-14 w DA-15. Oznaczenia DA-18 (DCF) i DA-19 (eliminacja) są przyszłymi tematami zgodnymi z planem, a nie aktywnymi celami LaTeX ani przesłankami bieżących dowodów. Nie aktywowano nowych rozdziałów. Bez stwierdzonego cyklu logicznego w jawnie kontrolowanym zakresie.

## Zależności między skryptami

36 wystąpień zewnętrznych (33 różne cele) mają właścicieli w 14 ścieżkach historycznych zależności M (TG-01/04, AA-09/11/12/18/21, KAT-19–22, ALG-04/19/20). KAT-20 jest zależnością kontekstową, bez osobnego jawnego celu w DA. W odczytanych 14 aktywnych źródłach nie znaleziono bezpośrednich odsyłaczy zwrotnych o prefiksach DA, da: ani historycznych rodzinach etykiet DA (aa:def:differential, aa:tw:pv, aa:lem:pv, aa:ch:picard, aa:st:pv, aa:tw:algebraic-derivation, aa:tw:differential-trace). To kontrola bezpośredniego sąsiedztwa, nie dowód braku dowolnego cyklu przechodniego w całej bibliotece. Semantykę użycia przejrzano w partiach 03–10; w tej partii nie powtarzano dowodów.

Cykle kompilacyjne: master DA importuje aux TG, AA (prefiks AA-) i KAT; AA importuje aux DA i TR, TG importuje aux AA. Zatem DA↔AA i DA→TG→AA→DA są cyklami kompilacyjnymi, nie potwierdzonymi cyklami dowodowymi. Odsyłacze atlasref do ALG mają inną semantykę niż xr-hyper. Produkcyjny resolver pozostaje odrębną bramką.

## Kontrola historycznych źródeł i migracji

Pełne drzewo Git podstawy (7661 wpisów, truncated=false). Master DA ma 17 input aktywnych rozdziałów w kolejności 01–17, zgodnie z katalogiem books.json. Nie importuje drafts ani sources. W drzewie nie ma ośmiu dawnych ścieżek AA-43–50 o nazwach DA; pobrano ich bloby historyczne z inwentarza. Porównano też dziewięć zachowanych szkiców DA (02,10–17) z aktywnymi odpowiednikami.

| Zakres | Historyczne źródła | Historyczne etykiety zachowane |
|---|---:|---:|
| AA-43–50 → DA-01,03–09 | 8 | 203/203 |
| drafts DA-02,10–17 | 9 | 158/158 |
| Razem | 17 | 361/361 |

Trzy nowe etykiety występują w DA-01; 361 historycznych + 3 nowe = 364 aktywne. Żadna etykieta tych źródeł nie jest dostępna wyłącznie w archiwum. W topic_registry.json brak dawnej ścieżki AA-43–50 o nazwie DA ani ścieżki drafts DA. Kontrola archiwów dotyczy całego zidentyfikowanego zbioru bezpośrednich poprzedników DA, nie pełnego przeszukania treści wszystkich monolitów sources i pozostałych skryptów. Bez produkcyjnego resolvera nie nadano formalnego PASS pochodzenia etykiet w całej bibliotece.

## Stan

Diagnostyka 17/17, naprawy 9/9, lokalna rewalidacja 9/9, historyczne E3/DG-01 17/17. Jawny graf DA acykliczny; poprzednicy DA 17/17 sprawdzeni. Niejawne zależności poza przejrzanymi zastosowaniami oraz przechodnie cykle między skryptami pozostają ograniczeniem. Następnie produkcyjny resolver (atlas-content-validation), kontrola jego artefaktu w zakresie DA, końcowy DA independent technical acceptance oraz PDF. Pełny odbiór aplikacyjny osobno. Nie uruchomiono CI w tej partii.
