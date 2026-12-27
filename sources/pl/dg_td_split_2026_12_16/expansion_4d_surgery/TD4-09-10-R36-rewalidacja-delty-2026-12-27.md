# Etap 67 — TD4-09/10: rozliczenie R36 i lokalna rewalidacja delty

27.12.2026 • migawka `8fe72e4c854d994ff84ff744a136cbb618cf2c1c`, zapis na `ca063a5f788d7b8337461fab79101c7a889bc30f`. 16/16 przypiętych źródeł residualnych w mapie etapu 66 nadal zgodne. Po odczycie HEAD zmieniły się wyłącznie AF-07 i AF-08 (źródła i raporty); pierwszą próbę zapisu przerwała zmiana HEAD, zachowano oba równoległe commity. Właściciel: kontynuacja DG/TD. Zakres: wyłącznie delta przygotowania 66, archiwalny R36 oraz dotknięte zależności, brak ponawiania historycznych audytów i brak aktywacji.

## 1. R36 — rozliczenie materiału

R36 blob `50020b7831c790ed449d2c007e639a1dc23206f6`, 12 etykiet; archiwum pozostaje nietknięte. Porównano wszystkie cztery sekcje z rzeczywistymi źródłami na przypiętej migawce:

- Forma przecięcia i homologia całkowitego brzegu drzewa: TGRF-16 `thm:tg-plumbing-intersection` i `thm:tg-plumbing-boundary` zawierają pełniejsze dowody, także dla osobliwej macierzy. Nie dublować. Historyczne stwierdzenie wymaga kotwicy obejmującej obie konkluzje.
- Konfiguracja C_p: rekurencja minorów, dodatniość macierzy -Q, relacje cykliczności i ułamek łańcuchowy są w TGRF-16 `lem:tg-rb-minors`, `thm:tg-rb-h1boundary`, `lem:tg-rb-cfrac`, `thm:tg-rb-lens`. Sprawdzono indeksy: dla p=2 jeden wpis -4, p≥3 relacja ostatnia daje -p²; identyfikacja brzegu zachowuje orientację. Rysunki R36 i TGRF-16 (konfiguracja C_p z podpisem p≥6) przedstawiają identyczną strukturę grafową; pozostawić aktywną ilustrację TGRF jako właściciela, zachować oryginał R36 w archiwum. TGRF figura bez etykiety — otwarta rzeczywista kotwica, a nie fikcyjny alias do sekcji.
- Twierdzenie Cassona–Harera i zmiana niezmienników: TD4-09 przyjmuje istnienie diagramu z literatury, wyprowadza rachunek homologii i kryterium grupy przy surjekcji brzegu; pełniejsze kontrakty niż R36. R36 używa słabszego nieprecyzyjnego zwrotu o zanurzeniu; docelowa definicja wymaga gładko osadzonej kopii jako podrozmaitości z brzegiem i ustala orientowane sklejenie. Dwa składniki dawnego twierdzenia połączone w krótkim wniosku z odsyłaczami do zachowanych dowodów.
- Spin^c i SW: R36 to wprowadzenie bez uzasadnienia indeksu, GW-28 sekcje 2–3 zawierają pełniejszy opis klas, konwencję krzywizny, indeks i zastrzeżenia regularności. Nie przenosić skrótu jako drugiej definicji. GW-28 sekcja 5 (562–850) zawiera wzór podnoszenia klas podstawowych, warunek dopuszczalności i kontrolę wymiaru, a nie sam topologiczny bilans TD4-09. Właściwe miejsce DG4-14 z odsyłaczami do TD4-09; formalne E3 GW-28 zachowane. Nie przeniesiono jeszcze samej sekcji.
- Chirurgia wzdłuż węzła: R36 krótszy dowód kontroluje dwie mapy brzegowe przez Mayera–Vietorisa. TD4-10 zachowuje pełniejsze rachunki (także izometria całkowitej formy przez mapę stopnia jeden). TWZ-13 ma szczegółowy alternatywny rachunek H1, więc w TD4-10 zachowano rzeczywiście użyteczny niezależny fragment R36 w stopniach 2/3 (klasa fundamentalna i operator brzegowy), z odsyłaczem do TWZ-13 dla H1. Zachowano oba podejścia bez kopiowania dowodu H1. Spójność dopełnienia wynika z transwersalności drogi, a homologia w i>3 z triangulacji.
- Formuła Fintushela–Sterna: hipotezy R36 (homologicznie nietrywialny torus, cusp, prosto spójne dopełnienie, b2+>1, zamknięta zorientowana gładka prosto spójna X) pokrywają się z TD4-10, ze sprecyzowaniem ramowania, orientacji homologicznej i normalizacji. Homeomorfizm włączono jawnie jako wcześniejszy wynik `thm:tg-ks-homeo`; nie przypisano go samej formule SW. Rodzina K3 i 2n+1 współczynników ma pełniejszy dowód w TD4-10. Sprawdzono że klasa włókna jest prymitywna, a różne wykładniki dają różne klasy. Dodatkowe wyniki (np. brak dyfeomorfizmu odwracającego orientację) pozostają z GW-33.

## 2. Historyczne kotwice

| Etykieta R36 | Właściciel | Stan |
|---|---|---|
| `ch:grafy-wezly-cztery` | TD4-14 | oczekuje na uzgodnienie kotwicy |
| `sec:plumbing-graf-cztery` | TGRF-16 | oczekuje na uzgodnienie kotwicy |
| `prop:plumbing-macierz-cztery` | TGRF-16 | oczekuje na uzgodnienie kotwicy |
| `sec:kontrakcja-wymierna-cztery` | TD4-09 | fizycznie w kandydacie |
| `fig:graf-cp-cztery` | TGRF-16 | oczekuje na uzgodnienie kotwicy |
| `prop:cp-rachunek-cztery` | TD4-09 | fizycznie w kandydacie |
| `thm:kula-bp-cztery` | TD4-09 | fizycznie w kandydacie |
| `prop:kontrakcja-niezmienniki-cztery` | TD4-09 | fizycznie w kandydacie |
| `sec:sw-wprowadzenie-cztery` | DG4-09 | oczekuje na uzgodnienie kotwicy |
| `sec:chirurgia-wezel-cztery` | TD4-10 | fizycznie w kandydacie |
| `thm:fs-chirurgia-cztery` | TD4-10 | fizycznie w kandydacie |
| `prz:ks-k3-cztery` | TD4-10 | fizycznie w kandydacie |

7/12 etykiet dołączono fizycznie, 5/12 ma wyznaczonego właściciela i konkretne odłożone zadanie. Dawne etykiety sekcji kontrakcji i chirurgii znajdują się przy tytułach odpowiednich nowych rozdziałów; dawny przykład rodziny K3 przy mocniejszym twierdzeniu. Należy sprawdzić numerację oraz przychodzące użycia przy aktywacji; żadnego aliasu produkcyjnego nie nadano.

## 3. Rewalidacja źródeł

| Kandydat | Blob poprzedni | Blob po zmianie | Etykiety | Odsyłacze lokalne | Kwalifikowane źródłowo | TikZ |
|---|---|---|---:|---:|---:|---:|
| TD4-09 | `6191fb44c4596244720e0124b9cfd34b669627e1` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | 28/28 | 23/23 | 15/15 | 2/2 |
| TD4-10 | `09f0770effd4fba26e89256d485e731b4d441fa7` | `0e1f04245adae361606ef9a4cb028b642ec8a955` | 27/27 | 23/23 | 12/12 | 3/3 |

Kontrola semantyczna zmienionych jednostek: kapsuła danych C_p ma dokładnie kontrakt trzech wyników TGRF; wniosek o kontrakcji łączy wcześniejsze twierdzenie i kryterium pi1 przy jawnie ustalonym osadzeniu; alternatywny dowód MV ma obie końcowe grupy zerowe i operator łączący izomorficzny; formuła FS ma wyłącznie dodatkowy jawny wniosek z wcześniej udowodnionej topologii. Rozróżnienie chirurgii torusa TD4-15 (dołącza T²×D²) i chirurgii wzdłuż węzła (dołącza S¹×E_K) jest zgodne z definicjami; orientacje brzegowe zgodne. Indeks wymiaru z GW-28 pozostaje przyszłym celem DG4-09, kontrakt użycia w TD4-10 zachowany. Sprawdzono źródło i aktualny blob każdego kwalifikowanego celu; nie zastępuje to resolvera. Środowiska zbilansowane, wszystkie wcześniejsze etykiety oraz TikZ identyczne.

**Stan:** jedna lokalna kontrola delty zakończona, bez formalnego awansu audytów. 55 etykiet w dwóch kandydatach (48 historycznych residualnych GW, 7 z R36); osobno TD4-17 odebrany technicznie wcześniej. Nie skompilowano zmienionych kandydatów w tym etapie; formalne brakujące pokrycie E3/DG-01/S3/R3 i izolowany odbiór techniczny pozostają otwarte. Następnie złożyć TD4-12 z GW-31/32, zachowując wyniki E3 GW-32 i wszystkie etykiety. Przy domknięciu migracji nadal wymagane uzgodnienie pięciu kotwic R36 i produkcyjnego CI/Reader. No active source or register modified.
