# AP-13 — lokalna rewalidacja DK-01, partia 02 (13.12.2026)

Odczyt blobu 6e7096bf24dc48aec5d70413d32ae169a3bbefae, poprawki a574d88c288feb710d9ebed953e90a13b4d18bac, nowy blob 5c3d7c4f2eefcdfbfd3a2d4653b5a0c0fa328f0b. Wykorzystano historyczne DG-01/E3 ALG-16 na blobie 9a550408185710ac8361c158683d2cd7cbcfe3c4; rewalidacja wyłącznie zmienionych jednostek i nowego kontekstu, zgodnie z AGENTS §5.1. Rachunek przykładu nieprzeliczany.

| Jednostka | R3 | S3 | Uzasadnienie i stan |
|---|---|---|---|
| ga:def:proj-veronese | PASS | PASS | Dodatni d, typ S^(d)-modułu, działanie i indeksy zgodne z gradacją. |
| ga:lem:proj-veronese-generation | PASS | PASS | Jawne d,n,m, generatorzy stopnia jeden, rozkład jednomianu na m grup po d, m=0. |
| ga:def:proj-saturated-ideal | naprawiono | naprawiono | Uzasadnienie własności ideału, rosnącej rodziny, jednorodności potęg i wszystkich składowych; odczyt nowej wersji otwarty. |
| ga:def:proj-hilbert-function | PASS | naprawiono | Doprecyzowano generatory i mapę z sumy przesuniętych modułów oraz formalny t i Z((t)); odczyt zmienionego kontekstu otwarty. |
| ga:thm:proj-hilbert-series | naprawiono | naprawiono | Indukcja po q zmiennych, także q=0, stopień mapy, jądro i obraz, mianownik q-1; odsyłacz do wielozmiennowej wersji Hilberta. Odczyt zmian otwarty. |
| ga:thm:proj-hilbert-polynomial | PASS | PASS | Licznik zerowy i n=0 objęte dowodem, m>=b i jednoznaczność; wynik dla ustalonego A oraz M. |
| ga:cor:proj-hilbert-additivity | PASS | PASS | A-moduły, homomorfizmy stopnia zero, addytywność w każdym stopniu, przesunięcie r. |
| ga:ex:proj-hilbert-hypersurface | PASS | PASS | Zachowany kontekst k,A,n,d i dokładny ciąg; odsyłacz do stożkowej ALG-16 ma zgodny kontekst i rachunek. |
| ga:lem:proj-graded-prime-filtration | naprawiono | naprawiono | Uzasadnienie jednorodności anihilatora i podmodułu cyklicznego; typy ilorazów i ich gradacji, przeciwobrazy oraz dokładny wynik o noetherowskości. Odczyt zmian otwarty. |
| ga:lem:proj-graded-noether-normalization | PASS | naprawiono | Doprecyzowano warunki indukcji dla S' i zachowanie algebraicznej niezależności w S; odczyt zmienionego fragmentu otwarty. |

W bilansie przejętych jednostek 5/10 ma czysty lokalny odbiór obu osi, R3 7/10, S3 5/10 przed odrębnym odczytem napraw. Nie nadawano PASS nowym poprawkom przez sam zapis. Wprowadzający kontekst (w szczególności typy gradacji podmodułu i ilorazu, zgodność działania i przesunięcia) rozszerzono i pozostawiono do odczytu. Nie ponawiać pięciu czystych jednostek poza ewentualnym wpływem doprecyzowanego kontekstu.

Zależności: AP-03 i ALG-16 identyczne na gałęzi szkicu i ITER6 (fab27aff85f00ad8f51f064afce1b47192234ec9 i 9a550408185710ac8361c158683d2cd7cbcfe3c4); AP-12 blob 69bd7e6e8c49d3ebfa6166620f2310fed44ac02f na PR #44, na ITER6 nadal brak ścieżki w momencie odczytu. Zweryfikowane fizyczne cele: 4 zewnętrzne AP-03/ALG-16, 1 AP-12 na kandydacie oraz 1 lokalny. Przed aktywacją rozliczyć AP-12 na scalonej bazie, pełną mapę importerów i właściciela ALG. 12 unikatowych etykiet, 10 etykiet historycznych, 6 proof, 1 przykład, bez nowych przykładów; nie zmieniano aktywnych źródeł i rejestrów. Brak CI/PDF/resolvera dla AP-13.

PR #44: wszystkie sześć workflow zakończone success, także 49154214423. API zmiennie zwraca mergeable true/false; porównanie od bazy 9baa4b4 wykazało 11 równoległych commitów AZ I/RTPC/infrastruktury, nie modyfikowano kandydata. Nie potwierdzono scalenia. Kolejny krok: pojedynczy odczyt pięciu napraw i zmienionego kontekstu, mapa migracyjna ALG-16 oraz rozliczenie rzeczywistego stanu PR #44; bez powtarzania odebranych rachunków.
