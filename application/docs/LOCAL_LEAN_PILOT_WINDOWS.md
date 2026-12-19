# Lokalny pilot Lean na Windows — aktualizacja 10.12.2026

Status: **środowisko WSL gotowe do prób / transport testing / inferencja blocked**.
Nie wykonano inferencji. Szczegółowe dowody znajdują się w dzienniku Atlasu.

Wznowienie 10.12: uzupełniono brakujące wyzwalacze i listy testów protokołu,
transportu i obserwatora w szybkim CI Linux/Windows. Lokalnie WSL: 28 testów
PASS bez pominięć; Windows: 28 PASS z 12 jawnymi pominięciami prób Linux;
pełna lista szybkiego joba Windows: 293 PASS z 48 pominięciami. To próby
syntetyczne, bez modelu. Pełny lokalny zestaw aplikacji zakończył się FAIL
(1318 testów, 10 failures, 12 errors, 90 skipów, 10 unreviewed), m.in.
z powodu braków środowiska testowego oraz niezgodności z bieżącymi źródłami.
Pełny CI nadal nie ma zaliczenia. Odtworzone cztery wejścia mają ten sam
SHA-256 pakietu co 05.12: `1b60217d31031caf8b2148b3584b7461df807d98ea391297b729ad5c17b7a4cc`.
Szczegóły, baza testów i następny krok: wpis 10.12 w
[dzienniku Atlasu](ATLAS_DEVELOPMENT_PROGRESS.md).

Kontynuacja 10.12: poprawny odczyt Actions z filtrem `event=push` potwierdził
[fast #48498667948](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48498667948)
PASS na poprzednim kandydacie; wcześniejszy wniosek o braku przebiegów był
błędny. Pełny app #48498667898 zakończył się FAIL. Usunięto lokalny brak
klienta HTTP i Node.js oraz odświeżono dokładną kotwicę niezależności liniowej
po odczycie aktualnej definicji LA-01. Nadal jest to kandydatura needs_review,
bez zatwierdzenia semantyki lub wykonania Lean. Nowa lista szybkiego zestawu
Windows: 308 testów PASS / 48 pominięć. Nowy pełny lokalny raport:
1423 testy, 11 failures, **0 errors i 0 unreviewed skipów**, wynik FAIL.
Pozostałe zgłoszenia i aktualne CI są rozliczane oddzielnie w dzienniku.

Klient testowy jest zainstalowany w istniejącym `.venv` przez
`uv pip install --python .venv/Scripts/python.exe httpx`, zgodnie z CI.
Node jest dostępny bez instalacji globalnej; przed lokalnymi testami w nowej
sesji PowerShell dodaj go do PATH wyłącznie tej sesji:

```powershell
$env:PATH = "$env:LOCALAPPDATA\Atlas\tools\node-v26.15.0-win-x64;$env:PATH"
node --version
```

Pliki w
`config/local_lean_pilot/` są kandydatem do eksperymentu, nie aktywną
konfiguracją serwera ani zgodą na wykonanie. Adapter `local_model` nadal
odmawia uruchomienia. Nie zmieniono kanonicznych źródeł TeX/Lean ani rejestru
zaakceptowanych formalizacji.

## Ustalony stan komputera

- Windows 11 Home, build 26300; około 32 GiB RAM i RTX 3060 Laptop 6 GiB VRAM
  według wcześniejszego pomiaru sprzętu.
- Po potwierdzonym restarcie HypervisorPresent=true. Instalacja
  `wsl --install -d Ubuntu-24.04 --no-launch` zakończyła się exit 0.
  Ubuntu 24.04.5 LTS działa w WSL 2 na jądrze
  `6.18.58.1-microsoft-standard-WSL2`, z systemd i cgroup v2.
- Utworzono zwykłe konto `atlas`, UID/GID 1000, ustawione jako domyślne
  dla tej dystrybucji. Nie nadano mu sudo ani hasła; czynności instalacyjne
  wykonano jawnie przez `wsl -d Ubuntu-24.04 -u root`.
- Zainstalowano GCC, nagłówki libc, python3-venv, zstd, curl i certyfikaty CA.
  Nie zainstalowano globalnej usługi Ollama ani nie otwarto portu na hoście.
- Rzeczywista próba systemd: osobne przestrzenie sieci i IPC, wyłącznie
  loopback, zerowe capabilities, NoNewPrivs=1, brak typowych urządzeń GPU;
  odczytano 12 GiB memory.max, swap=0, cpu.max=600000/100000 i pids.max=64.
  **58 testów PASS bez pominięć**, w tym natywne próby cgroup; filtr seccomp
  sprawdzony również w nowym wątku i po exec. To dowody tych prób,
  bez potwierdzenia pełnej izolacji przyszłej inferencji.

## Kandydat modelu i pochodzenie

[Qwen2.5-Coder 7B Instruct Q4_K_M w rejestrze Ollama](https://ollama.com/library/qwen2.5-coder:7b-instruct-q4_K_M)
ma 4 683 074 048 bajtów wag. Licencję Apache-2.0 deklaruje również
[oficjalna karta modelu Qwen](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct).
To kandydat do pomiaru, bez potwierdzonej jakości formalizacji Lean lub
zmierzonego zużycia pamięci na tym komputerze. Pierwszy profil przewiduje
CPU, 12 GiB RAM, budżet 6 CPU, 120 s, wejście do 32 KiB i wyjście do 1024
tokenów. Są to deklaracje wymagające wymuszenia przez nadzorcę. Nie
zadeklarowano zgodności nadzorcy z GPU ani pełnego zmieszczenia w 6 GiB VRAM.

Przypięte dane pobrane 04.12.2026 z oficjalnego rejestru:

| Składnik | SHA-256 |
| --- | --- |
| Manifest `7b-instruct-q4_K_M` | `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364` |
| Wagi | `60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463` |
| Warstwa licencji | `832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e` |
| Konfiguracja obrazu | `d9bb33f2786931fea42f50936a2424818aa2f14500638af2f01861eb2c8fb446` |

Pobrano wszystkie pięć przypiętych blobów, w tym 4 683 074 048 B wag.
Sprawdzono rozmiary i SHA-256, następnie produkcyjny verify_store potwierdził
cały magazyn: 5 blobów / 4 683 087 561 B. Magazyn znajduje się w Ubuntu pod
`/home/atlas/.cache/atlas-pilot/qwen25-coder7b/models`.
Odrębna próba z rzeczywistymi montowaniami systemd tylko do odczytu
potwierdziła store_read_only_observed i store_launch_path_observed oraz
odmowę EROFS przy próbie otwarcia wag do dopisywania. Nie załadowano wag.
Weryfikacja zachowuje
`available=false`, `model_verified=false`, `execution_allowed=false` i
`certificate=false`. Nazwa tagu jest mutowalna; kolejne użycie nadal wymaga
aktualnej kontroli przypiętego manifestu i wszystkich warstw.

Runtime pozostaje przy [Ollama 0.40.18](https://github.com/ollama/ollama/releases/tag/v0.40.18),
tak jak istniejący smoke. Archiwum Linux amd64:
`https://github.com/ollama/ollama/releases/download/v0.40.18/ollama-linux-amd64.tar.zst`,
SHA-256 `b82649006cb5b54ed1237fa2d1a26a7f939a4fd03150033759acbff7ff315adf`
według przypięcia w `.github/workflows/ollama-pinned-version-smoke.yml`.
Pobrano archiwum i sprawdzono ten SHA-256 oraz przypięcie binarki
`73af1097ab335a18600a3937b4e41f16fd29ee341978fa5b3b9ef220f3ec04cd`
(44 995 632 B). Binarka znajduje się w Ubuntu pod
`/home/atlas/.cache/atlas-pilot/ollama-0.40.18/dist/bin/ollama`.
Rzeczywisty exercise_ollama_version z produkcyjnym exec i kontrolą TCP,
procesu, mapowań, seccomp i cgroup przeszedł dla wersji 0.40.18. Biblioteki
zmierzono na tym WSL przed startem i sprawdzono przed/po HTTP; nie używano
pomiarów CI jako pomiaru lokalnego hosta. Pusty magazyn, bez inferencji;
proces i cgroup zakończone poprawnie.

## Warstwa protokołu i transportu — testing

`backend/lean_local_inference_protocol.py` wiąże profil i pełne wejście przez
SHA-256, przygotowuje bezstanową kopertę Responses z wyłączonymi narzędziami
i interpretuje wyłącznie tekst jako niezaufany szkic. Wewnętrzny
`backend/lean_local_inference_transport.py` przyjmuje wyłącznie świeże,
połączone gniazdo przekazane przez zaufanego nadzorcę. Nie wykonuje connect,
DNS, proxy, instalacji, uruchomienia procesu ani ponowień. Kontroluje całe
żądanie do 32 KiB, nagłówek do 4 KiB, ciało odpowiedzi do 64 KiB, całkowity
odczyt do 128 KiB i wspólny termin. Obsługuje Content-Length, ograniczony
chunked bez rozszerzeń/trailerów oraz zamknięcie połączenia. Odrzuca
niejednoznaczne ramkowanie, zdarzenia SSE, kompresję i odpowiedzi narzędzi.

**14 testów PASS na Windows i WSL** z rzeczywistym lokalnym TCP, lecz
syntetycznymi odpowiedziami; nie są dowodem zgodności z inferencją Ollama.
Wymagana jest integracja z nadzorcą wiążącym źródła, proces, model i izolację
przed/po wymianie oraz formalnie wymagany niezależny odbiór bezpieczeństwa.
Adapter local_model pozostaje niedostępny. Nie uruchomiono tego transportu
przeciwko modelowi ani nie wykonano kompilacji kandydatów Lean.

### Obserwacja przed i po wymianie — integracja 05.12.2026

`backend/lean_local_inference_observer.py` łączy transport z obowiązkowymi
próbkami źródeł, binarki procesu, przestrzeni sieci, limitów cgroup oraz
przypiętego magazynu tylko do odczytu. Utrzymuje pidfd i własne kopie
deskryptorów; oryginalne deskryptory pozostają własnością nadzorcy.
Całe pliki źródłowe są hashowane z limitem 2 MiB i kontrolą nazw/inode,
bez podążania za dowiązaniami także w katalogach nadrzędnych. Niepowodzenie
kontroli po HTTP usuwa tekst odpowiedzi z wyniku. Nie ma ponowień.

To wewnętrzna obserwacja zlecana przez zaufany nadzorca, nie launcher ani
zgoda na wykonanie. Kontrole bibliotek inferencji, IPC/urządzeń, rzeczywistego
załadowania modelu, egzekwowanie twardych limitów i niezależny odbiór
pozostają obowiązkiem kompletnego nadzorcy. Próbki nie zapewniają ciągłej
niezmienności ani wyłączności deskryptora TCP. Adapter i API nadal nie
uruchamiają modelu.

Lokalna próba WSL połączyła rzeczywiste źródło LST-01, proces Python i jego
gniazdo TCP, oddzielną przestrzeń sieciową, cgroup oraz dwukrotną weryfikację
całego pobranego magazynu Qwen tylko do odczytu. Wynik
ATLAS_WSL_INFERENCE_OBSERVER_NATIVE_PASS, poprawne zakończenie cgroup,
exit 0. Serwer był syntetycznym serwerem Python; nie załadowano modelu
i nie uzyskano żadnej formalizacji.

## Odtworzenie wejść pilota

Z katalogu `application`, interpreterem z zależnościami aplikacji:

```powershell
.\.venv\Scripts\python.exe -m scripts.prepare_local_lean_pilot --out "$env:TEMP\atlas-free-formalizer-pilot-current.json"
```

Polecenie otwiera indeks SQLite tylko do odczytu, sprawdza kanoniczne
rozdziały i korzysta z produkcyjnego `lean_transcription.prepare` dla:

- LST-01, `thm:de-morgan-logic`;
- LST-02, `thm:negation-quantifiers`;
- LST-02, `thm:same-quantifier-order`;
- LST-02, `thm:swap-mixed`.

Zachowuje pełne fragmenty i kontekst obu rozdziałów, identyfikatory,
zakresy oraz oddzielne skróty fizycznego pliku i tekstu indeksowanego.
Normalizacja BOM/końców wierszy odpowiada parserowi indeksu; fizyczne bajty
pozostają osobno identyfikowane. Nie nadpisuje istniejącego wyjścia i nie
wykonuje sieci, modelu ani Lean. Niezgodność źródła lub niejednoznaczność
etykiety zatrzymuje przygotowanie.

Pakiet z 04.12: 4 obiekty, 101 762 bajty,
SHA-256 `223f148c2a6532282fbb159b84f52da98483897c75af13bccc6a180b5bf8b749`.
Starszy pakiet z 27.11 ma już inne skróty rozdziałów i nie może zastępować
nowego przygotowania. Pełny kontekst nie jest automatycznie skracany do
limitu modelu: dokładne żądanie każdego przypadku wymaga osobnego wyboru
kontekstu i kontroli zachowania definicji, dziedzin oraz hipotez.

## Jawny wybór kontekstu pojedynczego żądania

`scripts.prepare_local_lean_request` przygotowuje osobny raport dla jednego
z czterech przypadków. Ponownie odczytuje indeks tylko do odczytu i sprawdza
kanoniczne źródło przez `prepare_case`. Wymaga `--module`, `--label`,
`--expected-document-sha256` (skrót indeksowanego tekstu) oraz
`--expected-file-sha256` (skrót fizycznych bajtów), odczytanych z aktualnego
pakietu powyżej. Zmiana któregokolwiek źródła wymaga ponownego wyboru.

Kontekst wskazuje się przez powtarzane `--context-lines PIERWSZY:OSTATNI`.
Numery są włączne, liczone od 1 w bieżącym rozdziale. Zakresy muszą być
uporządkowane, rozłączne i poza zakresem twierdzenia, które zawsze trafia
do wejścia w całości. Najwyżej 16 zakresów; nie ma automatycznego skracania
ani dobierania definicji. Alternatywa `--no-context` jawnie zapisuje pusty
kontekst i również pozostawia obowiązek recenzji semantycznej.
`--out` wskazuje nowy raport; istniejący plik nie zostanie nadpisany.
Pełna składnia: `python -m scripts.prepare_local_lean_request --help`.

Pole `input` zawiera dokładny planowany tekst wejścia: instrukcję, całe
twierdzenie oraz wybrane wiersze z ich położeniem. Limit 32 768 bajtów UTF-8
obejmuje wszystkie te składniki wraz z serializacją JSON. Raport zapisuje
`input_bytes`, `input_sha256`, powiązanie ze źródłem i identyfikator zależny
od wyboru kontekstu oraz fizycznego pliku. Zewnętrzny raport nie jest
tekstem dla modelu. Przyszły transport musi osobno ograniczyć pełną
kopertę protokołu i ponownie zweryfikować aktualność źródeł.

To narzędzie przygotowawcze offline: `prepared_only`,
`semantic_review=required`, `execution_allowed=false`, `certificate=false`.
Nie potwierdza kompletności definicji i hipotez, nie wywołuje modelu,
nie kompiluje Lean i nie odblokowuje istniejących adapterów. Dla rzeczywistej
próby nadal trzeba sprawdzić semantykę każdego wybranego kontekstu oraz
spełnić warunki izolacji i odbioru opisane poniżej.

## Odtwarzalny wybór czterech kontekstów — 04.12.2026

Plik `config/local_lean_pilot/lst_context_selection.json` przypina jawny
wybór do aktualnych bajtów dwóch rozdziałów. Odczytano poniższe zakresy
oraz całe cztery twierdzenia. To własny przegląd kontekstu przez asystenta,
nie niezależny odbiór przekładu Lean ani pełny audyt rozdziałów.

| Przypadek | Zakresy kontekstu (włącznie) | Bajty pola input |
| --- | --- | ---: |
| LST-01, de Morgan | 66–96, 128–149, 188–202, 270–286, 307–321, 323–382, 393–407, 474–493 | 10537 |
| LST-02, negacja kwantyfikatorów | 18–44, 68–74, 95–106, 135–156, 308–326 | 5556 |
| LST-02, jednakowe kwantyfikatory | 18–44, 68–74, 95–106, 135–156, 396–410 | 5320 |
| LST-02, mieszane kwantyfikatory | 18–44, 59–65, 68–74, 95–106, 135–156, 362–379, 423–471 | 8007 |

Git bloby: LST-01 `9a8da2e9e28037c860e549f004823728b9144568`,
LST-02 `6a55f9ca1931744afceba197a0225dd74bc3fdf0`.
SHA-256 fizycznego pliku i tekstu indeksowanego są tu zgodne (LF, bez BOM):
LST-01 `c8bfb6dafbc06e14ef069b36a556c436a924f33d6efd0e0aaaee976147681a5c`,
LST-02 `f6a64db30e5662a6855f5b1ea3c4fa86da26edd0ff42e2ef9f505faf1f157041`.
Skrypt porównuje oba skróty oddzielnie, także gdy w przyszłości się różnią.
Nie odświeża przypięć samoczynnie. Odtworzenie z katalogu `application`:

```powershell
.\.venv\Scripts\python.exe -m scripts.prepare_selected_lean_pilot --out "$env:TEMP\atlas-selected-lean-pilot-current.json"
```

Wymagany aktualny indeks SQLite. Skrypt wymaga dokładnie czterech przypadków
w kolejności pilota, niepustego kontekstu i ścisłego schematu wyboru.
Odrzuca nieznane pola, powtórzone klucze, brakujące/powtórzone przypadki,
niezgodne źródła i przekroczenia limitu pojedynczego wejścia. Po przygotowaniu
sprawdza ponownie każdy rozdział; nie zapisuje częściowego pakietu.
Raport ma skrót wyboru, skrót fizycznego JSON wyboru i odrębne identyfikatory
wejść. Zapisuje wyłącznie nowy plik, bez sieci, inferencji i kompilacji Lean.
Zmiany po przygotowaniu wymagają ponownej walidacji przed przyszłym wykonaniem.

### Sprawdzenie znaczenia i warunki oceny przyszłego kandydata

**LST-01.** Oryginał kwantyfikuje po dowolnych formułach, nie wyłącznie po
dwóch gotowych wartościach logicznych. Kontekst obejmuje skończoną składnię
z pięcioma spójnikami, ich tablice, jednoznaczne obliczenie wartości i definicję
równoważności przy każdym wspólnym wartościowaniu. Powtarzające się litery
muszą mieć tę samą wartość. Sprawdzenie czterech par wartości formuł wystarcza:
każde wspólne wartościowanie daje jedną z tych par, choć nie wszystkie pary
muszą być osiągalne dla formuł ze wspólnymi literami. Oba prawa zachowujemy
osobno. Samo twierdzenie o `p q : Prop` nie dokumentuje jeszcze całej
semantyki źródła; potrzebny jest związek z formułami i ich wartościowaniem.
Można wykorzystać istniejące definicje po sprawdzeniu ich zgodności.
Przy modelowaniu wartościowania jako funkcji na wszystkich literach należy
uzasadnić, że każde przypisanie do występujących liter rozszerza się przez
wartość 0 poza nimi i że te dodatkowe wartości nie zmieniają wyniku.

**Negacja kwantyfikatorów.** Oba prawa dotyczą dowolnego predykatu na D,
bez założenia niepustości. Pierwsze prawo korzysta z klasycznego przejścia
od braku kontrprzykładu do prawdziwości wszystkich przypadków; nie wolno
przedstawić tej części jako ogólnie konstruktywnej. Drugie prawo utożsamia
brak świadka P z fałszywością P dla każdego argumentu. Dla pustego D pierwsza
równoważność porównuje fałsz z fałszem, druga prawdę z prawdą. Kontekst
odróżnia pusty zakres kwantyfikatora ograniczonego od niepustego uniwersum
standardowej struktury pierwszego rzędu. W Lean można użyć dowolnego typu D,
w tym Empty, albo podzbioru wspólnego uniwersum, bez dodawania Nonempty D.

**Jednakowe kwantyfikatory.** D i E mogą być różne i puste. Zmienia się
kolejność wiązania zmiennych, ale predykat pozostaje P(x,y); zamiana na
P(y,x) zmieniłaby znaczenie, a przy różnych typach mogłaby być bezsensowna.
Dla kwantyfikatorów ogólnych obie strony wymagają P dla każdej tej samej
pary (x,y). Dla egzystencjalnych ten sam świadek (x,y) daje świadków po obu
stronach, z przestawioną kolejnością przedstawienia. Jeżeli choć jedna
dziedzina jest pusta, obie formuły ogólne są prawdziwe, a obie egzystencjalne
fałszywe. Kandydat musi zawierać obie równoważności, bez dodatkowej hipotezy
o niepustości i bez zmiany typów argumentów.

**Mieszane kwantyfikatory.** W poprawnym kierunku istniejący wspólny świadek
y działa dla każdego x, więc można go użyć ponownie po wskazaniu x.
Dla D pustego wniosek jest prawdziwy; poprzednik jest prawdziwy dokładnie,
gdy E jest niepuste. Dla D niepustego i E pustego obie strony są fałszywe.
We wszystkich tych przypadkach implikacja pozostaje prawdziwa. Nie wolno
zastąpić jej równoważnością ani dodać niepustości jako ogólnej hipotezy.
Oryginał zawiera także osobną tezę o zawodności odwrotności. Jej źródłowy
kontrprzykład na liczbach naturalnych zachowujemy: dla każdego x świadkiem
jest x+1, lecz wspólny świadek y wymagałby po podstawieniu x=y nierówności
y<y. Kontekst zawiera ten przykład i jego uzasadnienie oraz pomocniczy
przypadek D=E=pusty, gdzie formuła dla każdego–istnieje jest prawdziwa,
a istnieje–dla każdego fałszywa. Sam dowód poprawnego kierunku nie pokrywa
całej zawartości twierdzenia.

Przy wyborze porównano wcześniejsze raporty LST-01/LST-02 oraz istniejące
deklaracje `LST01_SyntaxValuations.lean` i `LST02_Quantifiers.lean`.
Nie dołączono tych plików Lean do wejść modelu; ich obecność i historyczna
kompilacja nie są wynikiem nowego pilota. W rejestrach rozdziałów pozostają
dotychczasowe statusy: ten przegląd nie obejmuje wszystkich dowodów,
przykładów i odsyłaczy rozdziałów i nie nadaje E3/DG-01.

Wybrane fragmenty zawierają także tekstowe odsyłacze do szerszego materiału;
nie deklarujemy pełnego domknięcia zależności dowolnych wycinków TeX.
Wybrany kontekst zawiera definicje potrzebne do czterech opisanych tez,
ale wygenerowany kod i wszystkie użyte interpretacje wymagają odrębnej
oceny na dokładnych wejściach. `semantic_review=required`,
`independent_review=pending`, `execution_allowed=false`, `certificate=false`
pozostają bez zmian. Nie powstał jeszcze żaden nowy kandydat Lean.

## Uruchomienie zainstalowanego Ubuntu

Po potwierdzonym restarcie i instalacji z 5 grudnia nie trzeba ponawiać
instalatora. Powłokę zwykłego użytkownika otwiera polecenie:

```powershell
wsl -d Ubuntu-24.04
wsl --list --verbose
```

Domyślnym użytkownikiem Ubuntu-24.04 jest atlas. Nie nadano mu sudo;
administracyjne kroki przygotowania wykonano przez jawne wskazanie
`wsl -d Ubuntu-24.04 -u root`. Starsze logi instalacji z 4 grudnia są w TEMP:
`atlas-wsl-install.log`, `atlas-wsl-install-result.json` oraz
`atlas-wsl-feature-result.json`. Obecne dowody uruchomienia Linux i prób
izolacji opisano wyżej; nie są wyprowadzane wyłącznie z exit 0 instalatora.

## Warunki faktycznego pilota

Próby środowiska, wersji runtime oraz integralności magazynu są wykonane.
Pozostają: integracja transportu z nadzorcą, ciągłość kontroli źródeł,
faktycznie użytych wag i bibliotek inferencji, procesów potomnych oraz
egzekwowanie limitów podczas **inferencji**. Zgodnie z
[kontraktem runtime](LEAN_LOCAL_RUNTIME_CONTRACT.md) niezależny odbiór
bezpieczeństwa nadal jest pending. Samo techniczne CI go nie zastępuje.

Dopiero po wymaganym odbiorze i integracji: rzeczywisty bezstanowy
przebieg `/v1/responses`, walidacja odpowiedzi bez narzędzi, pilot
LeanFlow/Lemex z przypiętych rewizji opisanych w
[przeglądzie narzędzi](LATEX_TO_LEAN_EXISTING_TOOLS_REVIEW_2026-11-26.md)
i izolowana kompilacja kandydatów na Lean 4.26.0. Wszystkie wyniki pozostają
`draft/needs_review`; kompilacja i ocena zgodności matematycznej mają
oddzielne statusy. Bez opłat API, usług chmurowych lub automatycznego
nadpisywania kanonicznych źródeł.
