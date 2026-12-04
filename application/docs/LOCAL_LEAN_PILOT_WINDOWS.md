# Lokalny pilot Lean na Windows — przygotowanie 04.12.2026

Status: **prepared_only / blocked**, bez wykonanej inferencji. Pliki w
`config/local_lean_pilot/` są kandydatem do eksperymentu, nie aktywną
konfiguracją serwera ani zgodą na wykonanie. Adapter `local_model` nadal
odmawia uruchomienia. Nie zmieniono kanonicznych źródeł TeX/Lean ani rejestru
zaakceptowanych formalizacji.

## Ustalony stan komputera

- Windows 11 Home, build 26300; około 32 GiB RAM i RTX 3060 Laptop 6 GiB VRAM
  według wcześniejszego pomiaru sprzętu.
- Po poleceniu użytkownika uruchomiono instalację przez RunAs:
  **WSL 3.0.5 zainstalowany**, wynik instalatora exit 0. Ponowny odczyt
  `wsl --status` pokazuje domyślną wersję 2, lecz brak gotowości hypervisora.
  Nie ma jeszcze zarejestrowanej dystrybucji Ubuntu.
- Wirtualizacja w firmware, VMMonitorModeExtensions i SLAT są dostępne;
  HypervisorPresent=false. Podwyższony odczyt/włączenie składnika
  VirtualMachinePlatform potwierdził State=Enabled i RestartNeeded=true.
  Ponowne `wsl --install -d Ubuntu-24.04 --no-launch` zakończyło się exit 0
  z komunikatem, że zmiany wymagają ponownego uruchomienia systemu.
- Bieżący proces nie ma uprawnień administratora; stałe skrypty instalacyjne
  uruchomiono przez systemowy mechanizm podniesienia uprawnień. Ollama, Lean i Lake nie są
  dostępne w jego PATH. To kontrola tej sesji, nie dowód braku wszystkich
  instalacji w dowolnym miejscu dysku.
- Obecne natywne próby nadzorcy wymagają Linux, procfs, przestrzeni nazw,
  seccomp i cgroup v2. Samo zainstalowanie WSL nie potwierdzi tych warunków.
  Próbę inferencji trzeba dodatkowo zintegrować i zweryfikować; istniejący
  smoke wykonuje wyłącznie odczyt wersji Ollama.

## Kandydat modelu i pochodzenie

[Qwen2.5-Coder 7B Instruct Q4_K_M w rejestrze Ollama](https://ollama.com/library/qwen2.5-coder:7b-instruct-q4_K_M)
ma 4 683 074 048 bajtów wag. Licencję Apache-2.0 deklaruje również
[oficjalna karta modelu Qwen](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct).
To kandydat do pomiaru, bez potwierdzonej jakości formalizacji Lean lub
zmierzonego zużycia pamięci na tym komputerze. Pierwszy profil przewiduje
CPU, 12 GiB RAM, 6 wątków, 120 s, wejście do 32 KiB i wyjście do 1024
tokenów. Są to deklaracje wymagające wymuszenia przez nadzorcę. Nie
zadeklarowano zgodności nadzorcy z GPU ani pełnego zmieszczenia w 6 GiB VRAM.

Przypięte dane pobrane 04.12.2026 z oficjalnego rejestru:

| Składnik | SHA-256 |
| --- | --- |
| Manifest `7b-instruct-q4_K_M` | `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364` |
| Wagi | `60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463` |
| Warstwa licencji | `832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e` |
| Konfiguracja obrazu | `d9bb33f2786931fea42f50936a2424818aa2f14500638af2f01861eb2c8fb446` |

Pobrano mały manifest, konfigurację i tekst licencji; sprawdzono ich SHA
oraz rozmiary. Wag nie pobrano, więc nie przypisano im kontroli integralności
lokalnego pliku. Walidator manifestu i profilu przechodzi, zachowując
`available=false`, `model_verified=false`, `execution_allowed=false` i
`certificate=false`. Nazwa tagu jest mutowalna; przyszłe pobranie musi
odpowiadać przypiętemu manifestowi i wszystkim jego warstwom.

Runtime pozostaje przy [Ollama 0.40.18](https://github.com/ollama/ollama/releases/tag/v0.40.18),
tak jak istniejący smoke. Archiwum Linux amd64:
`https://github.com/ollama/ollama/releases/download/v0.40.18/ollama-linux-amd64.tar.zst`,
SHA-256 `b82649006cb5b54ed1237fa2d1a26a7f939a4fd03150033759acbff7ff315adf`
według przypięcia w `.github/workflows/ollama-pinned-version-smoke.yml`.
Nie pobrano ani nie uruchomiono tej binarki lokalnie. Piny bibliotek trzeba
ustalić na rzeczywistym hoście WSL; pomiarów z GitHub Actions nie wolno
przepisywać jako pomiaru tego komputera.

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

## Krok wymagający działania administratora

Według [instrukcji Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install)
instalację WSL rozpoczyna się w PowerShell uruchomionym jako administrator,
a następnie ponownie uruchamia komputer. Przygotowana ścieżka używa Ubuntu
24.04 jako punktu wyjścia do kontroli środowiska:

```powershell
wsl --install -d Ubuntu-24.04
# Po wymaganym restarcie i utworzeniu konta użytkownika w Ubuntu:
wsl --list --verbose
```

Docelowa dystrybucja musi mieć WSL 2 i konto zwykłego użytkownika.
Nie zmieniamy domyślnej dystrybucji ani innych instalacji użytkownika.
W tej sesji zainstalowano WSL i potwierdzono wymagany składnik Windows.
Nie wykonano restartu. Logi i wyniki instalatorów są w TEMP:
`atlas-wsl-install.log`, `atlas-wsl-install-result.json` oraz
`atlas-wsl-feature-result.json`. Nie należy traktować exit 0 instalatora
jako dowodu działającego Ubuntu. Po restarcie trzeba ponownie sprawdzić
`wsl --list --verbose`, w razie potrzeby dokończyć instalację Ubuntu-24.04
i utworzyć konto zwykłego użytkownika.

## Warunki faktycznego pilota

Po udostępnieniu WSL trzeba kolejno potwierdzić możliwości jądra i cgroup,
pochodzenie runtime/bibliotek, izolację plików i sieci, zamknięcie procesów
potomnych oraz egzekwowanie limitów podczas **inferencji**. Zgodnie z
[kontraktem runtime](LEAN_LOCAL_RUNTIME_CONTRACT.md) niezależny odbiór
bezpieczeństwa nadal jest pending. Samo techniczne CI go nie zastępuje.

Dopiero potem: pobranie i kontrola przypiętych wag, ograniczony bezstanowy
transport `/v1/responses`, walidacja odpowiedzi bez narzędzi, pilot
LeanFlow/Lemex z przypiętych rewizji opisanych w
[przeglądzie narzędzi](LATEX_TO_LEAN_EXISTING_TOOLS_REVIEW_2026-11-26.md)
i izolowana kompilacja kandydatów na Lean 4.26.0. Wszystkie wyniki pozostają
`draft/needs_review`; kompilacja i ocena zgodności matematycznej mają
oddzielne statusy. Bez opłat API, usług chmurowych lub automatycznego
nadpisywania kanonicznych źródeł.
