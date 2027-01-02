# DG-05 — odczyt naprawczy po złożeniu (01.01.2027)

- Wejście: `14eba92f07df10ba6b031c169ada1214fc779f3e`; baza zapisu: `9b47b6aa8a0b3fbf709b56c993164539220c0459`.
- Kandydat: [DG-05](DG-05-orientacja-calkowanie-i-Stokes.tex), `ff8b0ab0277d923f52375e8e4ed883c47173564d` → `49e1a7c01315a7440b07bd9809eab1c63fa864fa`.
- 38/38 ścieżek odczytanych; 13/13 przypiętych źródeł zgodnych z poprzednim złożeniem. Między odczytem i bazą zapisu 3 niezależne commity (ANI3, AZ2 i plan DG4/TD4); jedyna delta wśród wejść to nadrzędny plan, odczytana i niezależna od DG05. 37/38 wejść identycznych.
- Zakres: całość czterech sekcji kandydata, kontekst scalania, rzeczywiste delty i zależności. Nie jest to ponowny pełny audyt matematyczny odebranych fragmentów AT09 ani formalny E3/DG-01 kandydata.

## Zasada migracji zatwierdzona przez użytkownika

Przy podziale DG zastępować słabsze istniejące opracowanie pełniejszą zgodną wersją z AT, AM2 lub innego skryptu, zamiast pisać materiał drugi raz. Porównać hipotezy, zakres, konwencje, dowody, przykłady i etykiety; zachować niepokryte treści DG oraz ustalić jednego kanonicznego właściciela, a w pozostałych miejscach stosować odsyłacze i rozliczone aliasy. Świadectwa audytowe przenosić wyłącznie w zakresie zgodnych blobów/jednostek; badać delty i nowy kontekst. Nie zmieniać odebranych kandydatów ani aktywnych skryptów przed centralnym routingiem.

## Rozstrzygnięcie źródeł

| Źródło | Decyzja |
| --- | --- |
| AT09 | Pełniejsza wersja abstrakcyjna, zgodny odebrany blob `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a`. W DG05 używamy jej orientacji, podziału jedności, całki i Stokesa; formalna kohomologia pozostaje w AT09. |
| DG10 | Stare źródło ze statusem pending/E0. Zachowano unikatowy przykład pierścienia oraz historyczne etykiety i indeksy, a wspólne słabsze opracowania zastąpiono pełniejszymi z AT09. |
| AM2-38–40 | Zachowują pełniejszą wersję euklidesową (m.in. całkowanie na osadzonych podrozmaitościach i przypadki klasy C1/naroży, klasyczne twierdzenia, metryczne interpretacje). Nie zastępują abstrakcyjnego dowodu DG05. Cztery klasyczne jednostki DG10 pozostają kanonicznie w AM2-40. |
| DG01–04 | Zależności i lokalne etykiety, bez zmian zamrożonych kandydatów. |

Weryfikacja zgodności dowodów i przykładów będzie przyrostowa: zgodny AT09 i AM2-30/38/40; AM1-30 oraz AM2-39 zachowują wcześniej udokumentowane rozliczenie delty w raporcie złożenia i routingu. Wszystkie te źródła są identyczne z wejściem poprzedniej iteracji.

## 31 lokalnych zastąpień tekstu

- **Podział jedności i orientacja:** Jawny nośnik, zgrupowanie funkcji według indeksów pokrycia, przedłużenie przez zero; wymiar zerowy, orientacja iloczynu i brak zależności kierunku zewnętrznego od metryki, kontrakcja punktowa.
- **Orientacja przeciwobrazu i koorientacja:** Przypadek q=0 rozliczony osobno przed użyciem lokalnej postaci submersji. Dowód przy brzegu zachowany z AT09 (surjekcja na wektorach stycznych, zachowanie ostatniej współrzędnej); dla koorientacji doprecyzowano iloraz form, gładkie lokalne ramy i podniesienia, dodatnie czynniki na przecięciach. Bez dodawania nowej jednostki.
- **Przykłady orientowalności:** Doprecyzowano warunek na klasie w wiązce Möbiusa, lokalne odwrotności nakrycia sfery w mapach rzutowych DG01 oraz orientację sfery jako brzegu.
- **Całkowanie:** Zwartość nośnika sumy i zgrupowane podziały; liniowość przeniesiona z dowodu Stokesa do twierdzenia o dobrze określonej całce; porównanie całki na okręgu z parametryzacją dotyczy dowolnej gładkiej formy. Zachowano zmianę zmiennych i niezmienniczość z AT09.
- **Stokes i przykłady:** Zachowano oba lokalne rachunki i znaki, rozdzielono grupowanie podziału i jego użycie od zwartości nośnika formy. Uściślono dziedziny cofnięć w przykładzie dysku, gradient i znaki nierówności w pierścieniu. Obie całki pierścienia i wszystkie trzy rysunki bez zmiany.
- **Mosty AM2 i AT:** Doprecyzowano dziedziny klasycznych twierdzeń (bez kopiowania dowodów AM2); dodano lokalny odsyłacz do lematu o homotopii DG04. Kohomologia, Mayer–Vietoris, porównania singularne pozostają w AT09.

Szczegółowy rejestr zmian zawiera `routing.json`, klucz `dg05_repair.changes`. Bez nowych jednostek, dowodów, przykładów i rysunków, bez odtwarzania pełnych dowodów z innych skryptów.

## Bilans i kontrola źródła

| Kontrola | Wynik |
| --- | --- |
| Sekcje / jednostki | 4 / 16 (bez zmian) |
| Dowody / przykłady | 8 / 5 (bez zmian liczby) |
| TikZ / indeksy | 3/3 oraz 3/3 identyczne |
| Etykiety kandydata | 24/24 identyczne, 198 unikatowych etykiet w kontekście DG01–05 |
| Historyczne jednostki DG10 | 19/19 rozliczone: 15 fizyczne, 4 kanonicznie AM2-40 |
| Historyczne etykiety DG10 | 25/25 rozliczone: 21 fizycznych, 4 oczekujące na aliasy AM2-40 |
| Odsyłacze zwykłe | 41/41 wystąpień źródłowo rozliczone; wszystkie poprzednie zachowane |
| Odsyłacze kwalifikowane | 11/11 wystąpień, 10 różnych celów w przypiętych plikach |
| Bilans środowisk | 0 niedopasowań |
| Oba self-testy i skanery math/context/chart | PASS, 0 naruszeń |
| Rzeczywisty resolver, skład, CI/PDF i aktywacja | Nie wykonywano |

**Następnie:** DG05 wspólny lokalny E3/DG-01 dla rzeczywistych delt i niepokrytego zakresu; potem S3/R3 z DK-01, izolowany odbiór techniczny i przekazanie centralne. DG01–04 frozen. Nie ponawiać odebranych rachunków bez konkretnej delty. Nie nadawać formalnych statusów ani nie regenerować centralnych rejestrów przed odbiorem i aktywacją. DG01–04, aktywne DG/AT/AM2 oraz DG4/TD4 pozostają bez zmian.
