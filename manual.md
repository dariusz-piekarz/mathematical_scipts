# Lokalny onboarding Lean w WSL 2

## Atlas — pełny czytnik i kolejka usterek

Z katalogu `application` uruchom Atlas poleceniem
`python -m uvicorn backend.api:app --host 127.0.0.1 --port 8765`.
Ścieżkę indeksu można wskazać przez `MATLIB_DB`. Załadowany rozdział
można otworzyć od razu przy etykiecie przez `/?module=LST-01&label=thm%3Ade-morgan-logic`.
Zakładki i notatki są zapisywane lokalnie w profilu przeglądarki.

Przy wznowieniu prac nad czytnikiem w pierwszej kolejności odczytaj
otwarte zgłoszenia z zakładki **Usterki** lub z `GET /api/reader/issues`.
Gdy serwer nie działa, polecenie z katalogu `application` odczyta domyślną
kolejkę bez uruchamiania aplikacji:

```powershell
@'
from pathlib import Path
import sqlite3

path = Path("data/reader_issues.db").resolve()
with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
    for row in db.execute("""SELECT id, module_id, label, entity_id, description
                             FROM reader_issues WHERE resolved_at IS NULL ORDER BY id"""):
        print(row)
'@ | python -
```

Plik powstaje przy pierwszym użyciu zakładki lub zgłoszeniu. Zmienna
`MATLIB_READER_ISSUES_DB` pozwala wskazać inną lokalną bazę. Wtedy w
poleceniu podaj tę samą ścieżkę. Do sprawdzenia ścieżki przeglądarkowej
po zbudowaniu kanonicznego indeksu służy `python tests/browser_ci_e2e.py`.
Skrypt korzysta z Playwrighta i Chromium oraz tymczasowego pliku zgłoszeń.

## Lokalne wagi do próby LeanFlow i Lemex

13.12.2026 w PowerShell z katalogu repozytorium wykonano odczyt publicznych
nagłówków obu plików przez `curl.exe` 8.13.0 i sprawdzono obecność programu
poleceniem `Get-Command ollama -ErrorAction SilentlyContinue`. Ollama nie
została odnaleziona w `PATH` Windows. Polecenia nie wysyłają treści Biblioteki.
Pobrano plik Qwen. Pierwsze wywołanie osiągnęło limit 240 s po odebraniu
1027321092 bajtów. Wznowienie przez `--continue-at -` dokończyło transfer.
`Get-Item` potwierdził 1117320768 bajtów, a `Get-FileHash -Algorithm SHA256`
potwierdził oczekiwany skrót. Plik jest w `$env:TEMP\atlas-lean-pilot-weights`.
Wersje, rozmiary i skróty obu plików zawiera
[przegląd gotowych wag](application/docs/LATEX_TO_LEAN_EXISTING_TOOLS_REVIEW_2026-11-26.md#aktualizacja-13122026--wagi-do-lokalnego-pilotażu).

Poniższy zapis pozwala powtórzyć odczyt metadanych i przygotować lekki plik
Qwen poza repozytorium. Katalog lokalny to `atlas-lean-pilot-weights`
w systemowym katalogu tymczasowym. Pobieranie wymaga dostępu HTTPS do
Hugging Face i około 1,12 GB miejsca. Tymczasowa nazwa pliku jest zmieniana
po potwierdzeniu rozmiaru i skrótu.

```powershell
$cache = Join-Path ([System.IO.Path]::GetTempPath()) 'atlas-lean-pilot-weights'
$name = 'qwen2.5-coder-1.5b-instruct-q4_k_m.gguf'
$url = "https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/2ab9f8f42af02fc212effaef7c4850c885e965f4/$name"
curl.exe -fsSI --max-time 20 $url | Select-String '^(HTTP/|x-repo-commit:|x-linked-etag:|x-linked-size:)'
if ($LASTEXITCODE -ne 0) { throw 'Błąd odczytu metadanych' }
New-Item -ItemType Directory -Path $cache -Force -ErrorAction Stop | Out-Null
$target = Join-Path $cache $name
$partial = "$target.partial"
if (Test-Path -LiteralPath $target) { throw 'Plik docelowy już istnieje' }
$resume = @()
if (Test-Path -LiteralPath $partial) {
    $resume = @('--continue-at', '-')
}
curl.exe --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --connect-timeout 15 --max-time 240 --max-filesize 1117320768 @resume --output $partial $url
if ($LASTEXITCODE -ne 0) { throw 'Błąd pobierania GGUF' }
$expected = 'cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046'
if ((Get-Item -LiteralPath $partial).Length -ne 1117320768 -or
    (Get-FileHash -LiteralPath $partial -Algorithm SHA256).Hash -ne $expected) {
    throw 'Niezgodny rozmiar lub SHA-256' }
Move-Item -LiteralPath $partial -Destination $target -ErrorAction Stop
```

Ollama 0.40.18 ma wcześniejszą próbę CI ograniczoną do odczytu wersji w
pustym magazynie. Konfigurację zaufanej usługi i warunki uruchomienia
opisuje [kontrakt runtime](application/docs/LEAN_LOCAL_RUNTIME_CONTRACT.md).

### Sprawdzenie przygotowanego magazynu Qwen

13.12.2026 w PowerShell i Pythonie 3.14.8 przygotowano magazyn tymczasowy
`$env:TEMP\atlas-lean-pilot-weights\qwen-ollama-pilot-store`. Z rejestru
Hugging Face pobrano bajty manifestu `Q4_K_M`, konfiguracji, licencji
i szablonu. Użyto `curl.exe` 8.13.0 i zapisano manifest w strukturze
`models/manifests/registry.ollama.ai/library/atlas-qwen-coder/1.5b-q4-k-m`.
Pod `models/blobs/sha256-<skrót>` zapisano trzy pliki metadanych i kopię
zlokalizowanego wcześniej GGUF. `profile.json` wskazuje lokalną nazwę
`atlas-qwen-coder:1.5b-q4-k-m` i deklaruje 8192 MiB RAM, 4 wątki CPU,
180 s, pełne żądanie do 4096 bajtów i odpowiedź do 512 tokenów.
[Publiczny manifest](https://huggingface.co/v2/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/manifests/Q4_K_M)

Właściwy manifest można ponownie odczytać z katalogu repozytorium poleceniem
`curl.exe -fsS --max-time 25 --max-filesize 65536 https://huggingface.co/v2/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/manifests/Q4_K_M`.
Odpowiedź publicznego rejestru nie zawierała nagłówka `Docker-Content-Digest`.
Punktem odniesienia dla kolejnego odczytu są poniższe skróty sprawdzonych
lokalnych plików. Metadane można pobrać z tego samego rejestru, zamieniając
końcówkę adresu `manifests/Q4_K_M` na `blobs/sha256:<skrót>`.

| Plik | Bajty | SHA-256 |
|---|---:|---|
| Manifest | 713 | `7d0404c7ddfeae3cde74941fc23f7c50a135011061c4cee6f9b59f8f2669d5ad` |
| Konfiguracja | 626 | `ad3749361c7a9211cba64caec574b266074083c9ba287b0f08e23aeda93d3c70` |
| Licencja | 11343 | `832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e` |
| Szablon | 1573 | `e94a8ecb9327ded799604a2e478659bc759230fe316c50d686358f932f52776c` |
| Profil lokalny | | `b65248f7a919933e0c8487a9b059a76ae24af60a828aae5a70dbb53cc142be5a` |

W katalogu `application` wykonano testy poleceniem
`python -B -m unittest tests.test_lean_local_runtime tests.test_lean_local_artifact tests.test_lean_local_manifest tests.test_lean_local_blobs tests.test_lean_local_store -q`.
Python Windows 3.14.8 wykazał 43 zaliczone testy i 20 pominięć platformowych.
Na przygotowanym magazynie `lean_local_blobs.verify_manifest_blobs`
potwierdził cztery pliki i 1117334310 bajtów. Błędny skrót manifestu i brak
szablonu zostały odrzucone. Materiał z twierdzeniami nie brał udziału w tej
próbie.

W Ubuntu 24.04 pod WSL z Pythonem 3.12.3 powtórzono kontrolę przez
`lean_local_store.verify_store`. Uruchomiono tymczasowy skrypt zapisany pod
`$env:TEMP\atlas-lean-pilot-weights\verify-qwen-pilot-store.py`:

```powershell
wsl.exe -d Ubuntu-24.04 --exec /usr/bin/python3 -B /mnt/c/Users/DXD/AppData/Local/Temp/atlas-lean-pilot-weights/verify-qwen-pilot-store.py
```

Wynik `store_snapshot_verified` obejmuje przypisaną ścieżkę i cztery pliki.
Z `require_read_only=True` ten sam katalog został odrzucony jako
`store_mount_writable`. Prawidłowa próba uruchomienia będzie wymagała
montowania tylko do odczytu przez zaufaną usługę.

### Lokalna próba montowania i sieci na rzeczywistych wagach

13.12.2026 w Ubuntu 24.04 pod WSL wykonano dwa odczyty magazynu przy
UID 1000 i z `NoNewPrivs`. Pierwszy użył `unshare` z util-linux 2.39.3
i `setpriv`. Drugi użył przejściowej usługi systemd 255.4-1ubuntu8
z `PrivateNetwork=yes`, `BindReadOnlyPaths` i `KillMode=control-group`.
W usłudze odczytano limity cgroup `memory.max=536870912` i `pids.max=24`.
Pierwsze wywołanie `systemd-run` trafiło na niedostępną magistralę.
Próba zakończyła się po ponowieniu z kontrolą gotowości menedżera.
[Właściwości wykonania usługi systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html)

Skrypty pomiarowe i sterowniki zapisano w `$env:TEMP\atlas-lean-pilot-weights`.
Poniższe polecenia PowerShell odtwarzają próbę systemd z tego katalogu.
Linuxowy użytkownik `dariusz` wykonuje sam odczyt. Wywołanie z `--user root`
przygotowuje przejściową jednostkę systemową.

```powershell
$cache = Join-Path ([System.IO.Path]::GetTempPath()) 'atlas-lean-pilot-weights'
$driver = Get-Content -LiteralPath (Join-Path $cache 'qwen-transient-unit-driver.py') -Raw
$encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($driver))
$program = "exec(__import__('base64').b64decode('$encoded'))"
wsl.exe -d Ubuntu-24.04 --user root --exec /usr/bin/python3 -B -c $program
```

Do próby bez menedżera usługi używa się `qwen-kernel-isolation-driver.py`
w tym samym poleceniu. Obie próby odczytały cztery pliki i potwierdziły
skrót manifestu. Jądro zwróciło `EROFS` przy otwarciu manifestu do zapisu.
Jedynym interfejsem był `lo`. Połączenie lokalne działało wewnątrz przestrzeni,
a próba połączenia z gniazdem hosta zwróciła `ECONNREFUSED`. Po zakończeniu
systemd zebrał jednostkę. Pomiary 138,33 s i 139,87 s obejmują jeden odczyt
całego magazynu przez `/mnt/c` z kontrolami izolacji. Próby zakończyły się
przed uruchomieniem Ollama i bez inferencji.

Przygotowano również próbę kopii na dysku Linuksa. Sterownik
`qwen-native-combined-driver.py` z tego samego katalogu kopiuje sześć
plików z kontrolą SHA-256 jako użytkownik `dariusz` do
`/home/dariusz/.cache/atlas-lean-pilot/qwen-ollama-pilot-store`. W przejściowej
jednostce sprawdza następnie trzy odczyty pod wspólnym limitem 180 s.
Polecenie powyżej można powtórzyć, podmieniając nazwę sterownika.
Skrypt uruchomiono, ale limit czasu startu maszyny WSL zatrzymał go
przed wykonaniem kopiowania. Pomiar tej kopii pozostaje otwarty.

## LA-01 — wybór bazy Hamela ze zbioru rozpinającego

W WSL Ubuntu 24.04 z katalogu `application` uruchomiono:

```sh
python3 -m unittest tests.test_lean_ci_audit -q
```

Wynik testów 19/19.

Kompilację i kontrolę aksjomatów wykonuje workflow
`.github/workflows/lean-formalization.yml` na przypiętej wersji
Lean 4.26.0 i Mathlib `2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.
Stan odbioru jest w dzienniku Atlasu.

## LA-01 — istnienie bazy Hamela

W WSL Ubuntu 24.04 z katalogu `application` uruchomiono:

```sh
python3 -m unittest tests.test_lean_ci_audit -q
```

Wynik testów 19/19.

Kompilację i kontrolę aksjomatów wykonuje workflow
`.github/workflows/lean-formalization.yml` na przypiętej wersji
Lean 4.26.0 i Mathlib `2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.
[Przebieg #49125076295](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49125076295)
skompilował deklarację i potwierdził `propext`, `Classical.choice`
oraz `Quot.sound`.

## LA-01 — kryteria bycia bazą

Z katalogu `application` w WSL Ubuntu 24.04 wykonano:

```sh
python3 -m unittest tests.test_lean_ci_audit -q
```

Wynik testów 19/19.

Bezpośrednią kompilację uruchomiono przez `python3 -` w katalogu
`/home/dariusz/atlas-lean-pilot`, używając poniższego skryptu.
Wymaga przygotowanych plików `.olean` w katalogach zależności Lake.

```python
import os
from pathlib import Path
import subprocess

project = Path.cwd()
assert (project / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.26.0"
revision = subprocess.check_output(
    ["git", "-C", str(project / ".lake/packages/mathlib"), "rev-parse", "HEAD"], text=True
).strip()
assert revision == "2df2f0150c275ad53cb3c90f7c98ec15a56a1a67"
libraries = sorted(project.glob(".lake/packages/*/.lake/build/lib/lean"))
assert project / ".lake/packages/mathlib/.lake/build/lib/lean" in libraries
environment = os.environ | {"LEAN_PATH": os.pathsep.join(map(str, libraries))}
target = "/mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteBasisCriteria.lean"
os.execve("/usr/bin/timeout", ["timeout", "540", "/home/dariusz/.elan/bin/lean", target], environment)
```

Lokalna kompilacja przekroczyła limit 540 s. Pierwszy zdalny audyt
wykrył brak jawnego przejścia od wymiaru rozpiętości do wymiaru
przestrzeni. Stan odbioru poprawionej wersji jest w dzienniku Atlasu.

## LA-01 — kryteria skończonej wymiarowości

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 540 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteDimensional.lean
```

Testy przeszły 19/19. Polecenie `lake env lean` przekroczyło limit 540 s.
Bezpośrednia próba użyła powyższego skryptu z plikiem
`LA01_FiniteDimensional.lean` jako `target` i również przekroczyła 540 s.
Rzeczywistą kompilację i kontrolę aksjomatów zakończył pomyślnie
[zdalny audyt #49119185595](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49119185595).

## LA-01 — wymiar podprzestrzeni

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 540 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_SubspaceDimension.lean
```

Wynik testów 19/19. Lean zakończył kompilację z kodem 0 i wypisał
`propext`, `Classical.choice` i `Quot.sound`.

## LA-01 — wymiana Steinitza

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 540 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_ExtendBasis.lean
```

Wynik testów 19/19. Po poprawieniu zapisu równoważności i dowodu dla
pozycji spoza zakresu wymiany kompilacja zakończyła się z kodem 0.
Dla obu twierdzeń Lean wypisał `propext`, `Classical.choice` i `Quot.sound`.

## LA-01 — uzupełnianie rodziny niezależnej do bazy

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 480 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_ExtendBasis.lean
```

Wynik testów 19/19. Lean zakończył kompilację z kodem 0 i wypisał
`propext`, `Classical.choice` i `Quot.sound`.

## LA-01 — współrzędne w bazie Hamela

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 480 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_HamelCoordinates.lean
```

Wynik testów 19/19. Kompilacja zakończyła się z kodem 0. Lean wypisał
`propext`, `Classical.choice` i `Quot.sound`.

## LA-01 — jednoznaczność współrzędnych w skończonej bazie

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 480 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteBasisCoordinates.lean
```

Wynik testów 19/19. Lean wypisał `propext`, `Classical.choice`
i `Quot.sound`.

## LA-01 — jednakowa liczba elementów baz skończonych

Wykonano w WSL Ubuntu 24.04 z Pythonem 3.12.3, Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
timeout 480 ~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteBases.lean
```

Testy przeszły 19/19. Kompilacja zakończyła się z kodem 0 i wypisała
`propext`, `Classical.choice` i `Quot.sound`. Pierwsza próba z limitem
240 sekund zakończyła się bez wyniku kompilacji.

## Atlas — regresje względnego Hurewicza i brzegu trójkąta

Z katalogu `application` w WSL Ubuntu 24.04 z Pythonem 3.12.3 wykonano:

`python3 -m unittest tests.test_at_dg_pairwise_06_09 -q`

Wynik 8/8. Powłoka uruchomiła testy mimo komunikatu WSL o sesji użytkownika
systemd.

## Atlas — regresje homologii Morse’a

Z katalogu `application` w WSL Ubuntu 24.04 z Pythonem 3.12.3 wykonano:

```sh
python3 -m unittest tests.test_at_dg_pairwise_18_18 -q
```

Wynik 10/10.

## Atlas — kontrola odsyłaczy TOP-18 do DG

Z katalogu `application` w WSL Ubuntu 24.04 z Pythonem 3.12.3 wykonano:

```sh
python3 -m unittest tests.test_topology_geometry_graph -q
```

Test przeszedł 1/1. Buduje tymczasowy indeks wybranych rozdziałów z katalogu
i sprawdza każdą kwalifikowaną referencję oraz właściciela etykiety.

## Atlas — regresje grafu po migracji AP

Z katalogu `application` w WSL Ubuntu 24.04 z Pythonem 3.12.3 wykonano:

```sh
python3 -m unittest tests.test_graph_coverage -q
```

Testy grafu przeszły 9/9. Korzystają z kanonicznego katalogu, źródeł i aliasów oraz
tymczasowej bazy SQLite. Test przekrojowy z API uruchamia pełne CI Atlasu
po instalacji `requirements.txt` i `httpx`.

## Atlas — powtórzenie testu przeglądarkowego AM2-29

Z katalogu `application`, po zainstalowaniu zależności z `requirements.txt`,
Playwright i jego Chromium oraz po zbudowaniu indeksu jak w zadaniu `reader-ui`,
uruchom:

```sh
python -m scripts.check_reader_ui --figures
```

Wariant z figurami wymaga również pdfLaTeX i Poppler. Polecenie wykonano
w GitHub Actions na `7d4469eab` i `bc53488a3`. Oba zadania `reader-ui`
przeszły i wypisały `AM2-29 indexed reader: Lebesgue prisms OK`.
[Wynik aktualnej wersji](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49037714406/job/150838195280)

## Atlas — odtworzenie kontroli katalogu Lean

Poniższe polecenie wykonano w CI na `92f150555` z katalogu
`application`, po zbudowaniu kanonicznego indeksu `data/biblioteka.db`
i zainstalowaniu `requirements.txt`.

```sh
python scripts/benchmark_lean_chapter_report.py --samples 6 --output data/lean_chapter_report_benchmark.json
```

Wynik na indeksie 751 rozdziałów: 20 wpisów, 5 `ready`, 15 `draft`,
0 `stale`. Lokalne wywołanie katalogu w systemowym Pythonie WSL
zatrzymał brak FastAPI. Dane odczytano z rzeczywistej próby CI.
[Log pomiaru](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49033771203/job/150823739439)

## L1.3 — sprawdzenie wejść do recenzji semantycznej

Z katalogu głównego repozytorium wykonano w PowerShellu:

```powershell
git diff --exit-code 92f150555 b8df44773 -- application/lean application/scripts/lean_ci_audit.py application/tests/test_lean_ci_audit.py chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex chapters/pl/logic_and_set_theory/02-kwantyfikatory-i-podstawowe-metody-dowodzenia.tex
git diff --exit-code 22beaa554 92f150555 -- application/lean/src/LST02_Quantifiers.lean chapters/pl/logic_and_set_theory/02-kwantyfikatory-i-podstawowe-metody-dowodzenia.tex
```

W obu porównaniach kod wyjścia to 0. Zawartość czterech wpisów LST-02
porównano ponadto jako JSON po odczytaniu obu manifestów przez `git show`.
Kompilację rozliczono istniejącym audytem [#49033771151](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49033771151).

## LA-01 — usuwanie zbędnych generatorów

Test manifestu wykonano w WSL Ubuntu 24.04 z wynikiem 19/19.
Polecenie odtwarzające kompilację korzysta z Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_ExtractBasis.lean
```

Lokalną próbę kompilacji zakończono po otrzymaniu wyniku z GitHub Actions.
Kompilacja i kontrola aksjomatów przeszły na przypiętym commicie.
[Przebieg #49033771151](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49033771151)

## LA-01 — skończony charakter rozpinania i niezależności

Poniższe polecenia wykonano w WSL Ubuntu 24.04 z Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteCharacter.lean
```

Wyniki to 19/19 testów i kod wyjścia 0 dla kompilacji Lean. Dla obu deklaracji raport
zawiera `propext`, `Classical.choice` i `Quot.sound`.
Przypięty audyt również przeszedł. [Przebieg #49031707127](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49031707127)

## LA-01 — kryteria niezależności liniowej

Poniższe polecenia wykonano w WSL Ubuntu 24.04 z Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_LinearIndependenceCriteria.lean
```

Wyniki to 19/19 testów i kod wyjścia 0 dla kompilacji. Dla obu deklaracji raport
zawiera `propext`, `Classical.choice` i `Quot.sound`.
Przypięty audyt również przeszedł. [Przebieg #49029272227](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49029272227)

## LA-01 — reguły rozpiętości

Test manifestu wykonano w WSL Ubuntu 24.04 z wynikiem 19/19.
Polecenie odtwarzające kompilację korzysta z Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_SpanRules.lean
```

Kompilacja i audyt aksjomatów zostały potwierdzone przez przypięty
[przebieg #49012266890](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49012266890).

## LA-01 — minimalność rozpiętości

Poniższe polecenia wykonano w WSL Ubuntu 24.04 z Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_SpanMinimality.lean
```

Wyniki to 19/19 testów i kod wyjścia 0 dla kompilacji Lean. Dla obu deklaracji
raport zawiera `propext`, `Classical.choice` i `Quot.sound`.
Przypięty audyt również przeszedł. [Przebieg #49009911030](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49009911030)

## LA-01 — skończona rodzina właściwych podprzestrzeni

Test manifestu wykonano w WSL Ubuntu 24.04 z wynikiem 19/19.
Kompilację wykonano w Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_FiniteSubspaceUnion.lean
```

Wynik kompilacji to kod 0. Raport aksjomatów wykazał `propext`,
`Classical.choice` i `Quot.sound`. Przypięty audyt Lean/Mathlib przeszedł
na tym samym pliku. [Przebieg #49006991253](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49006991253)

## LA-01 — kryterium dla dwóch podprzestrzeni

Test manifestu wykonano w WSL Ubuntu 24.04 z wynikiem 19/19.
Kompilację wykonano w Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_TwoSubspaces.lean
```

Wynik końcowej kompilacji to kod 0. Raport aksjomatów wykazał `propext`,
`Classical.choice` i `Quot.sound`. Przypięty audyt Lean/Mathlib także przeszedł.
[Przebieg #49004182476](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49004182476)

## LA-01 — rodziny podprzestrzeni

Test manifestu wykonano w WSL Ubuntu 24.04 z katalogu
`/mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application`.
Polecenie `python3 -m unittest tests.test_lean_ci_audit -q` dało 19/19.
Kompilację wykonano w istniejącej kopii środowiska Lean 4.26.0
z Mathlib `2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`.

```sh
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_SubspaceFamilies.lean
```

Wynik kompilacji to kod 0. Kontrola aksjomatów wykazała `propext` dla
przecięcia oraz `propext` i `Quot.sound` dla obu wersji sumy.

## LA-01: kryterium podprzestrzeni (wykonano 12.12.2026)

W istniejącej kopii WSL Ubuntu 24.04 wykonano:

```sh
cp /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_SubspaceCriterion.lean /home/dariusz/atlas-lean-pilot/LA01_SubspaceCriterion.lean
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean LA01_SubspaceCriterion.lean
cd /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application
python3 -m unittest tests.test_lean_ci_audit -q
```

Lean 4.26.0 z Mathlib `2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`:
kompilacja zakończyła się kodem 0; oba `#print axioms` zwróciły `propext`.
Testy manifestu: 19, OK. Przed powtórzeniem sprawdź aktualny blob źródła
LaTeX i ponownie skopiuj plik Lean. Wykonano też CI Lean/Mathlib
[#48996456225](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48996456225)
na opublikowanym `7a9304c665a017489c7af210a60254e26f099842`: PASS.
Niezależna recenzja semantyczna pozostaje otwarta.

Stan sprawdzony 12.12.2026 na Windows 10 Home 19045, Ubuntu 24.04 w WSL 2.
Repozytorium: `C:\Users\DXD\Desktop\projekty\Latex\mathematical_scipts` na Windows,
`/mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts` w Ubuntu.
Kopia robocza samego projektu Lean: `/home/dariusz/atlas-lean-pilot`.
Konto w Ubuntu: `dariusz`. Nie użyto kluczy API ani zmiennych dostawców chmurowych.

## Wykonane i sprawdzone

- Użytkownik włączył składniki Windows `Microsoft-Windows-Subsystem-Linux` oraz
  `VirtualMachinePlatform` i uruchomił komputer ponownie. Odczyt CIM potwierdził
  `InstallState=1` dla obu składników.
- W 32-bitowym PowerShellu użytkownika natywny program WSL jest dostępny przez
  `& "$env:WINDIR\Sysnative\wsl.exe"`. W sesji 64-bitowej użyto
  `C:\Windows\System32\wsl.exe`.
- Użytkownik wykonał aktualizację `wsl --update --web-download`; sprawdzono WSL
  `3.0.5.0` i jądro `6.18.58.1-1`. Ubuntu-24.04 przekonwertowano poleceniem
  `wsl --set-version Ubuntu-24.04 2`. `wsl --list --verbose` pokazało wersję 2,
  a `uname -r` zwróciło `6.18.58.1-microsoft-standard-WSL2`.
- W Ubuntu pobrano oficjalny instalator elan do
  `/home/dariusz/elan-init.sh` i wykonano:

  ```sh
  sh /home/dariusz/elan-init.sh -y --no-modify-path
  ```

- Do `/home/dariusz/atlas-lean-pilot` skopiowano z `application/lean/`
  `lakefile.toml`, `lean-toolchain`, `mathlib-source-lock.json`, `src/` i
  `checks/`. W tym katalogu wykonano:

  ```sh
  /home/dariusz/.elan/bin/lake --version
  /home/dariusz/.elan/bin/lake update
  git -C .lake/packages/mathlib rev-parse HEAD
  /home/dariusz/.elan/bin/lake env lean --version
  ```

  Wynik: Lake `5.0.0` z Lean `4.26.0`, Mathlib
  `2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`. `lake update` pobrał i
  rozpakował 7727 plików cache Mathlib, zakończył się sukcesem. Lokalny
  `lake-manifest.json` powstał w kopii WSL, nie w repozytorium Windows.
- W tej kopii wykonano także `lake env lean` na krótkim dowodzie
  `example (p : Prop) : p -> p := by exact id`. Proces zakończył się kodem 0.
- Uruchomiono `lake env lean src/LST01_SyntaxValuations.lean`, lecz po ponad
  32 minutach bez wyniku przerwano proces. To **nie jest** zaliczona kompilacja
  tego pliku. Podczas próby proces odczytał ponad 80 GB danych, a na hoście
  z 8 GB RAM pozostało około 0,5 GB wolnej pamięci.
- W WSL, z katalogu `application` w bieżącym repozytorium Windows, wykonano
  `python3 -m unittest tests.test_lean_ci_audit -v`: 18 testów, `OK`.
  To test rejestru i audytora CI, bez kompilacji Mathlib.
- Eksperymentalna kopia LST-02 z `import Mathlib.Data.Nat.Basic` w katalogu
  tymczasowym zakończyła się kodem 1 bez diagnostyki Lean przy małym zapasie
  pamięci hosta. Nie zmieniono importu w projekcie i nie uznano próby za test
  poprawności formalizacji.

## Polecenia do samodzielnego powtórzenia

W 32-bitowym PowerShellu sprawdź dystrybucję i uruchom Ubuntu:

```powershell
& "$env:WINDIR\Sysnative\wsl.exe" --list --verbose
& "$env:WINDIR\Sysnative\wsl.exe" -d Ubuntu-24.04
```

W powłoce Ubuntu ustaw ścieżkę w bieżącej sesji i sprawdź przypięte środowisko:

```sh
export PATH="$HOME/.elan/bin:$PATH"
cd /home/dariusz/atlas-lean-pilot
lean --version
lake --version
git -C .lake/packages/mathlib rev-parse HEAD
lake env lean src/LST01_SyntaxValuations.lean
```

Ostatnia komenda jest rzeczywistą kompilacją formalizacji i może być kosztowna
na tym komputerze. Lokalna próba z 12.12.2026 została przerwana; przed
ponowieniem sprawdź dostępną pamięć i aktualność plików skopiowanych z repo.
Sama instalacja Lean, pobranie cache i prosty dowód testowy nie nadają statusu
`verified` ani certyfikatu zgodności z polskim źródłem LaTeX.

## LA-01: lokalna kompilacja szkicu (wykonano 12.12.2026)

W WSL Ubuntu 24.04 wykonano poniższe polecenia. Kopia środowiska Lean znajduje
się w `/home/dariusz/atlas-lean-pilot`; ścieżkę źródła repozytorium trzeba
dostosować, jeżeli repo przeniesiono.

```sh
cp /mnt/c/Users/DXD/Desktop/projekty/Latex/mathematical_scipts/application/lean/src/LA01_ScalarConsequences.lean /home/dariusz/atlas-lean-pilot/LA01_ScalarConsequences.lean
cd /home/dariusz/atlas-lean-pilot
~/.elan/bin/lake env lean LA01_ScalarConsequences.lean
```

Kompilacja zakończyła się kodem 0; Lean 4.26.0, Mathlib commit
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`. Osobno wykonano z katalogu
`application` repozytorium:

```sh
python3 -m unittest tests.test_lean_ci_audit -q
```

Wynik: 19 testów, OK. Przed powtórzeniem kompilacji skopiuj aktualny plik
Lean i sprawdź wersję oraz commit Mathlib. Wykonanie tych poleceń nie
potwierdza jeszcze niezależnej zgodności semantycznej z LaTeX.

## Ograniczenia

Przy uruchamianiu zwykłego użytkownika WSL zgłaszał ostrzeżenie o nieudanym
starcie sesji użytkownika systemd. Polecenia Linuksa działały; przyczyny
ostrzeżenia nie naprawiono w ramach instalacji Lean. Kopia WSL jest odrębna od
bieżącej gałęzi Git; przed przeniesieniem wyników formalizacji trzeba ponownie
sprawdzić aktualne bloby źródeł i zgodność rejestru.
