# Etap 69 — TD4-12: audyt naprawczy delty i GW-31 (27.12.2026)

- Kandydat wejściowy `17846ef3bb2ab5b0674809643e3c6b9818548878` na przypiętym commicie `cb63a4e3f7d2cfc91d84f453534e8f9f06ed2239`. Właściciel: kontynuacja DG/TD.
- GW-31: aktualny blob `70e61310256173a2798f7001f8e128b27c5a27ce`, status E0/pending. GW-32: `769a23fc031062edb750a6f6e24641d415c6ce11`, aktualne historyczne E3/DG-01; rewalidacja tylko zmienionych granic i kontraktów.
- AGENTS `b647f146624ff4ee1249735e27ee5bee174649d7`, DG-01 `3db4df91a4c393ed60f441b8d0582ec51a9d5804`, terminologia `a5b713bf7981997846b925e58993894b5f5b2400`.

## Zakres odczytu i naprawy

Jednorazowy odczyt naprawczy źródłowo (nie wspólny formalny E3/DG-01). Odczytano kompletny fragment GW-31 w kandydacie wejściowym, wiersze 1–1021; w GW-32 tylko wprowadzenie, zastosowanie wyników z wcześniejszej części, blok parowania i indeksu, kontrakty odsyłaczy do komór, regularności, zliczania i oszacowania spinora oraz podsumowanie (nie powtarzano dowodu dodatniości i niezależnego audytu niezmiennika). Zachowano wszystkie historyczne etykiety, matematyczne tezy i rysunki.

| Zakres wejściowy (wiersze/etykiety) | Naprawy i sprawdzone kontrakty |
|---|---|
| 1–120, ch:tg-park, sec:tg-park-e1, lem:tg-park-fiber, ex:tg-park-S | Oznaczenia i inwarianty, orientacja, typ E(1), odróżnienie pęku ogólnego TD4-17 od szczególnego pęku Parka; baza całkowitych transformat przez PD i cofnięcie, rachunek s^2 i liczb Eulera. |
| 122–371, sec:tg-park-c7, thm:tg-park-embedding, lem:tg-park-S-classes | Definicja plumbingu, brzegu i meridianów, doprecyzowanie zewnętrznych danych geometrycznych i pozostałej gałęzi, gładkie zanurzenie węzłowego włókna, lokalność wygładzania, jawny punkt bazowy i iloraz van Kampena, bezpośredni rachunek wszystkich odpowiednich par klas; graf i krotności. |
| 372–665, sec:tg-park-boundary, prop:tg-park-Q, lem:tg-park-Q-inverse-full, prop:tg-park-h1-boundary, prop:tg-park-lens, lem:tg-park-metabolizer | Algebraiczne przecięcia, orientowana konwencja splecenia, cykliczność z ogólnego kontraktu TD4-09 przed użyciem; argument o rzędzie generatora; kontrola wszystkich minorów i macierzy odwrotnej, eliminacje w prezentacji, soczewka i metabolizer. |
| 666–839, sec:tg-park-blowdown, thm:tg-park-B7, thm:tg-park-pi1, thm:tg-park-numbers | Jawna spójność i orientacja B_7, wybór sklejenia jako wynik Symington (nie dowolny dyfeomorfizm), orientacja brzegu V, kołnierze van Kampena, addytywność Eulera i sygnatury, UCT, uzasadnienie wzoru c_1^2. |
| 840–918, sec:tg-park-homeo, lem:tg-park-odd, thm:tg-park-homeo | Typ redukcji modulo 2 i klasy Stiefela--Whitneya; zastosowanie Rochlina, unimodularność i klasyfikacja Freedmana przy KS=0. |
| 919–1021, sec:tg-park-summary, oba końcowe przykłady i uwagi | Pełny krok indukcji ułamka, dokładność po przejściu do Q, indeks 49 i 7, ortogonalność obrazu dopełnienia, rozróżnienie obliczeń od zewnętrznej geometrii. |
| 1023–1085, 1227–1243, 1340–1346, 1504–1692, 1694–1701, 1801–1825 (GW-32 delta) | Konwencja całek Hodge'a, zastosowanie indeksu wymaga zgodności kanonicznych struktur Spin^c na V (uzasadniono), założenia małych perturbacji, ściana, generyczność i zliczanie wewnątrz komory, brak zastosowania twierdzenia b_2^+>1, oszacowanie Weitzenböcka i znak komory Taubesa; doprecyzowano listę zewnętrznych danych całego dowodu. |

28 lokalnych grup napraw (oraz ujednolicenia terminologii w tych grupach). Brak nowego przykładu. Zachowano rozróżnienie zanurzenie/osadzenie; napis „forma splecenia” w odsyłaczach zgodny z TD4-09.

## Dowód kontrolny

Niezależna kontrola dokładną arytmetyką SymPy: iloczyn Q_7 G = I_6, wyznacznik i wszystkie wiodące minory, sześć liczników diagonalnych, U^T D U = Q_7 dla zapisanych klas, f jako suma siedmiu składowych z krotnościami, kwadraty f oraz s, wektor parowań klasy kanonicznej i K_R^2. Wszystkie asercje spełnione. To kontrola rachunkowa, nie formalny E3.

- Końcowy blob `183c26688f2e6bf8ac16aa9668df88f649fa41fc`, 1933 wierszy.
- 39/39 etykiet w tej samej kolejności, 6/6 bloków TikZ identycznych, brak niezbilansowanych środowisk.
- 32/32 lokalnych i 24/24 kwalifikowanych wystąpień źródłowo (18 celów). Dodane dwa nowe cele to TD4-17::thm:td4-e1 i TD4-09::prop:cp-rachunek-cztery, oraz dodatkowe zastosowania dotychczasowego ch:tg-rational-blowdown; żadnego poprzedniego kwalifikowanego odsyłacza nie usunięto.
- Przypięte źródła odsyłaczy (unikalne cele, stan: planowane DG4 nie jest aktywnym resolverem):

| Cel | Blob | Rodzaj |
|---|---|---|
| `TD4-17::thm:td4-e1` | `b797b54508854d00dcf1bba552c8ebacca8103f3` | inactive_candidate |
| `TD4-09::ch:tg-rational-blowdown` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TD4-17::sec:gw65-dual-graphs` | `b797b54508854d00dcf1bba552c8ebacca8103f3` | inactive_candidate |
| `TD4-17::prop:gw65-node-blowup` | `b797b54508854d00dcf1bba552c8ebacca8103f3` | inactive_candidate |
| `TD4-09::prop:tg-rb-linkingform` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TD4-09::prop:cp-rachunek-cztery` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TWZ-01::ch:teoria-wezlow` | `2a4939b59f684ddbd6b18f90050e39ed9a4ee4e5` | active |
| `TD4-09::thm:tg-rb-casson-harer` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TD4-09::st:tg-rb-boundary-kernel` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `DG4-01::sec:tg-sw-selfdual` | `b3526526cf642ec40a86e81898cfd0966fd1a12b` | planned_owner_in_residual_GW-28 |
| `DG4-14::prop:tg-sw-general-index-pairing` | `b3526526cf642ec40a86e81898cfd0966fd1a12b` | planned_owner_in_residual_GW-28 |
| `DG4-11::prop:gw29-small-chamber` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-11::prop:tg-sw-wall` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-10::thm:tg-sw12-regular` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `DG4-11::prop:tg-sw12-count` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `DG4-11::prop:tg-sw-cobordism` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-09::thm:tg-sw12-spinor-bound` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `TD4-10::ch:tg-knot-surgery` | `0e1f04245adae361606ef9a4cb028b642ec8a955` | inactive_candidate |

## Otwarte bramki

Następnie wspólny E3/DG-01: wszystkie jednostki GW-31 z brakującym pokryciem na aktualnym materiale oraz zmieniony kontrakt GW-32, bez ponownego audytu jego niezmienionych dowodów. Dalej S3/R3 z DK-01 i odbiór techniczny. Nie uruchomiono CI/PDF, nie zmieniono formalnych statusów ani produkcyjnego routingu; przyszły resolver i rzeczywiste umieszczenie jednostek DG4 w ich rozdziałach pozostają otwarte. Nie aktywowano żadnego źródła. Łącznie 6/16 GW przygotowanych, 107/254 etykiet i 14/27 TikZ.
