# L1.5.8b — profil lokalnego runtime (faza A, część 1)

**Aktualizacja zasad rozwoju 29.11.2026:** [kanoniczny plan Atlasu](ATLAS_DEVELOPMENT_ROADMAP.md) zastępuje wymóg 2+1 i obowiązkowych osobnych iteracji A/B dla kodu aplikacji. Jeden adekwatny CI i przegląd; dla bezpieczeństwa dodatkowa kontrola sceptyczna i negatywne testy. Dawne wpisy dziennika pozostają historyczne. Nie zmienia się audytu matematycznego, wymogów rzeczywistego Lean w odpowiednim zakresie, formalnego niezależnego odbioru ani blokad wykonania/certyfikacji.


Poprzedni kandydat L1.5.8a dbb9127e4849f345dcbd49f371e0e432ee6cdb5a ma techniczne 3/3 PASS ([CI #46191415757](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191415757)), 1154 testy / 11 sklasyfikowanych pominięć w każdej rundzie; niezależna recenzja nadal pending.

Pierwsza część nowego etapu: czysty walidator deklaratywnego profilu Ollama (bez instalacji i I/O). Własny kod Atlasu nie jest modelem. Jedyny dopuszczony na razie endpoint to literalne http://127.0.0.1:11434/v1/responses. Bez DNS, dowolnego URL, kluczy, fallbacku. Profil zawiera deklarowane wersję runtime, nazwę modelu, SHA-256 artefaktu wag, identyfikator licencji i limity RAM/CPU/czasu/wejścia/wyjścia. Limity są konserwatywnym zakresem walidacji schematu, nie pomiarem sprzętu ani egzekwowaniem zasobów. SHA profilu obejmuje dokładne bajty JSON. Brak pliku konfiguracji użytkownika w repo.

Przejście walidacji oznacza wyłącznie profile_validated. Wszystkie flagi dostępności, weryfikacji offline, modelu, licencji, egzekwowania limitów, wywołania, transferu i wykonania pozostają false. Adapter L1.5.8a nadal blokuje local_model. Lokalny endpoint nie dowodzi braku ruchu wychodzącego. Nie zakładamy, że deklarowane SHA identyfikuje faktycznie załadowane wagi ani że wpisana licencja jest prawdziwa.

Kolejny fragment po stabilizacji: rzeczywisty lokalny preflight w izolacji, kontrola artefaktu i wersji, licencji oraz egzekwowalnych limitów i braku egress. Dopiero potem ograniczony bezstanowy transport Responses bez narzędzi, a następnie pilot LeanFlow/Lemex. Żadne źródło nie jest wysyłane, żadna waga pobierana i żaden model uruchamiany przez ten moduł.

Testy: poprawny profil bez nadania uprawnień, wadliwe bajty i JSON, duplikaty kluczy, ścisły endpoint, typy, limity i nieznane pola. Dane testowe są atrapami, nie zweryfikowanym modelem.

Faza B: wymagamy jawnego tagu modelu (bez niejawnego wyboru domyślnego) i składni trzyczęściowej wersji runtime, opcjonalnie z oznaczeniem wydania przedpremierowego lub kompilacji. To deklaracje, nie dowód pochodzenia; tag może się zmieniać i nie zastępuje SHA. Regresje obejmują również obie domknięte granice limitów i dokładny limit 4096 bajtów.

## Kolejny fragment — kontrola artefaktu wag (faza A)

L1.5.8b: kandydat d1d6db3555c486d58566e67b6b0e2bcafa672f52 uzyskał techniczne 3/3 PASS ([CI #46195101970](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46195101970)): 1162 testy, 11 sklasyfikowanych pominięć i 0 nierozliczonych pominięć w każdej rundzie. Formalna niezależna recenzja nadal pending.

Nowy moduł lean_local_artifact wykonuje rzeczywisty strumieniowy odczyt i SHA-256 pojedynczego lokalnego artefaktu, porównany z deklaracją profilu. Przyjmuje wyłącznie deskryptor zwykłego pliku otwartego wcześniej przez zaufanego lokalnego wywołującego (binarny, tylko do odczytu, offset zero, wyłączna kontrola deskryptora); nie przyjmuje ścieżek z GUI, nie otwiera plików sam, nie łączy się z Ollama. Limit artefaktu maks. 64 GiB, blok odczytu 1 MiB, kontrola zmiany metadanych i pozycji, kooperatywny limit czasu z profilu. Zablokowany odczyt systemowy może przekroczyć termin; to nie jest twarda izolacja zasobów. Nie zapewniamy niezmienności pliku po zakończeniu kontroli ani bezpiecznego otwarcia ścieżki przez przyszłego wywołującego.

Wynik artifact_integrity_verified oznacza wyłącznie zgodność odczytanych bajtów z zadeklarowanym SHA, nie identyfikację rzeczywistego modelu załadowanego do Ollama, licencji, formatu GGUF, manifestu, wersji binarki ani kompletności wieloplikowego modelu. Żadna flaga uprawnień, dostępności, izolacji, wykonania ani certyfikacji nie zmienia się na true. Następny etap: powiązanie artefaktu z lokalnym manifestem, bezpieczne otwieranie i uruchamianie w izolacji oraz weryfikacja rzeczywistego runtime. Testy na syntetycznych plikach nie stanowią uruchomienia modelu.

Faza B: samodzielny CI #46197641250 na d6c5eac zaliczył 1169 testów, 11 sklasyfikowanych pominięć, w tym 7/7 testów artefaktu. Dodano próbę EOF (maksymalnie jeden dodatkowy bajt, niehaszowany), kontrolę terminu po końcowym fstat i lseek oraz regresje rzeczywistego dopisania bajtu podczas odczytu i przekroczenia terminu po końcowej kontroli. Istniejący szybki workflow uruchamia teraz testy profilu i artefaktu także na Windows i Linux; nie dodano osobnego workflow ani harmonogramu. Wyniki nowych regresji wymagają CI. Deskryptor binarny pozostaje obowiązkiem zaufanego wywołującego; nie zmieniamy jego trybu na Windows. Żaden wynik nie dowodzi niezmienności po kontroli ani izolacji.

## Manifest Ollama — faza A

Weryfikator artefaktu 4d0993418cbf631fdebe8a913cbaa7c67990424f: [CI #46200713205](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46200713205), 3/3 technicznych PASS, 1171 testów i 11 sklasyfikowanych pominięć na rundę, brak problemów; formalna recenzja pending.

Nowy lean_local_manifest jest czystym walidatorem ograniczonego wariantu legacy manifest v2, z pojedynczą warstwą model i znanymi warstwami metadanych. Źródła formatu: [manifest Ollama](https://github.com/ollama/ollama/blob/main/manifest/manifest.go), [typy warstw](https://github.com/ollama/ollama/blob/main/manifest/layer.go). Celowo nie obsługuje manifest list, wielu wag, adapterów, projektorów, safetensors, dodatkowych pól deskryptorów (w tym from), zewnętrznych URL ani nieznanych typów. To ograniczenie pilota, nie ogólna zgodność z Ollama. Limit manifestu 64 KiB, 32 warstwy, 16 MiB na deskryptor metadanych, 64 GiB łącznie. Niezależnie zadeklarowany SHA manifestu wiąże jego dokładne bajty; SHA warstwy model musi odpowiadać profilowi. Walidator zwraca uporządkowane deskryptory config i layers; nie otwiera plików, nie sprawdza jeszcze treści wszystkich blobów ani ścieżki manifestu, nie wiąże nazwy z rzeczywistym rejestrem Ollama. Zgodność deklaracji nie oznacza autentyczności ani zatwierdzenia licencji. Wszystkie flagi dostępności i wykonania pozostają false. Kolejny krok: rzeczywisty odczyt i sprawdzenie wszystkich blobów oraz powiązanie ze środowiskiem. Testy syntetyczne, bez modelu.

Faza B: pilot odrzuca wielokrotne warstwy tego samego typu template/system/params/messages o różnych skrótach, ponieważ nie definiuje reguł pierwszeństwa. Różne warstwy license są dozwolone (bez weryfikacji prawnej). Testy obejmują granice rozmiaru manifestu i liczby warstw, brak warstwy model, głęboko zagnieżdżony JSON i niejednoznaczne metadane. Istniejący szybki workflow Linux/Windows obejmuje moduł manifestu i uruchamia się także po zmianach profilu, artefaktu lub manifestu. Brak nowych workflow i harmonogramów. Wyniki oczekują CI; formalna recenzja niezależna nadal otwarta.

Regresja CI #46204339646: Windows PASS, Linux odrzucił głęboki JSON poprawnie, ale z innym kodem błędu (invalid_manifest_fields), ponieważ limit dekodera zależy od środowiska. Dodano jawny limit ośmiu poziomów zagnieżdżenia kontenerów przed dekodowaniem, z obsługą napisów i escape. Testy graniczne nie zależą już od limitu rekurencji interpretera. Oczekuje ponownej walidacji.

## Wszystkie bloby manifestu — faza A

Kandydat manifestu 8d3b07ad2a981c2ab9699347a503cac436fdded5: [CI #46204549910](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46204549910), 3/3 technicznych PASS, 1182 testy i 11 sklasyfikowanych pominięć na rundę, zero problemów. Niezależna formalna recenzja pending.

lean_local_blobs sprawdza dokładny komplet deskryptorów config i layers względem ponownie zwalidowanego manifestu oraz SHA profilu. Wszystkie deskryptory należą do zaufanego wywołującego (binarny, tylko do odczytu, offset zero, wyłączna kontrola). Sprawdza rozmiary, typ pliku, powtórzenia tożsamości plików, strumieniowe SHA-256, EOF i ponownie metadane wszystkich plików po odczycie. Jeden kooperatywny termin od rozpoczęcia I/O dla całego kompletu. Nie otwiera ścieżek, nie uruchamia modelu, nie weryfikuje prawdziwości licencji ani pochodzenia modelu. Nie gwarantuje niezmienności po kontroli ani przerwania blokującego odczytu. Wszystkie flagi wykonania, dostępności, certyfikacji i izolacji pozostają false. Testy syntetyczne. Kolejny krok: audyt sceptyczny i bezpieczne otwieranie lokalnego magazynu.

Faza B: sprawdzamy i wykorzystujemy tę samą kopię mapowania SHA→deskryptor, zamiast walidować mapowanie przed jego kopiowaniem. Dodano regresje dwóch deskryptorów tego samego pliku, potoku, wzrostu pliku podczas odczytu, końcowego terminu i przedwczesnego EOF. 12 metod testowych modułu w istniejącym szybkim CI Linux/Windows (również wyzwalanym zmianą modułu lub testu). Nie dodano workflow ani harmonogramu. Wyniki oczekują CI; formalna recenzja niezależna nadal otwarta. Warunek zaufanego wywołującego i wyłącznej kontroli deskryptorów pozostaje niezmieniony.

## Dostęp do magazynu lokalnego — faza A

Weryfikator wszystkich blobów 3f27c93808c5b701c51d73fe5749047957bcf326: [CI #46236860790](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46236860790), 3/3 technicznych PASS, 1195 testów i 11 sklasyfikowanych pominięć w każdej rundzie, brak problemów. Formalna recenzja niezależna pending.

lean_local_store: pierwsza implementacja wyłącznie Linux, z wcześniej otwartym i zaufanym deskryptorem katalogu models (nie przyjmuje ścieżek z GUI ani nie wyszukuje OLLAMA_MODELS). Ograniczony wariant legacy: manifests/registry.ollama.ai/library/model/tag oraz blobs/sha256-HEX, zgodnie z [manifest/paths.go Ollama](https://github.com/ollama/ollama/blob/main/manifest/paths.go). Wyłącznie małe litery w modelu/tagu, bez nazw kwalifikowanych, manifests-v2 i fallbacku. Każdy element ścieżki otwierany względnie do deskryptora katalogu z O_NOFOLLOW; zwykłe pliki z jednym dowiązaniem, kontrola fstat względem stat bez podążania za symlinkiem, O_NONBLOCK i O_CLOEXEC. Manifest czytany w ograniczonym rozmiarze i z niezależnym SHA, wszystkie bloby weryfikowane dotychczasowym modułem, ponowna kontrola manifestu i terminu. Zaufany wywołujący musi kontrolować katalog i jego potomków przed złośliwymi współbieżnymi zapisami; nie zapewniamy odporności na wrogie przemontowanie, niezmienności ścieżek ani twardego terminu systemowego. Moduł nie dowodzi, że Ollama korzysta z tego katalogu lub wybierze legacy zamiast v2. Windows jawnie blocked do czasu osobnej bezpiecznej implementacji (reparse points/uchwyty). Nie uruchamia modelu, nie pobiera plików i nie nadaje uprawnień. Testy syntetyczne, bez modelu. Następnie audyt i stabilizacja.

Faza B: wspólny kooperatywny termin obejmuje otwieranie manifestu i blobów oraz ich odczyt (outer_deadline może tylko skrócić termin weryfikatora blobów). Ponowna kontrola tożsamości katalogów i wpisów blobów po haszowaniu wykrywa zamiany nazw w czasie kontroli; nadal wymagamy zaufanego katalogu bez wrogich współbieżnych zapisów, nie gwarantujemy niezmienności po powrocie. 11 metod testowych store, w tym 10 natywnych Linux i test jawnej blokady Windows; istniejący szybki CI uruchamia te testy. Wyniki oczekują CI. Nie dodano workflow ani harmonogramu.

## Integralność binarki runtime — faza A

Magazyn Linux, kandydat a57d8a331414602b060f604a6293666787d8f169: [CI #46247038024](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46247038024), wszystkie 18 zadań (3 przebiegi aplikacji, fast Linux/Windows i Lean/Mathlib, przygotowanie, bramka sceptyczna i agregacja) completed/success. Formalna niezależna recenzja nadal pending.

Nowy lean_local_runtime_binary sprawdza SHA-256 pojedynczej binarki runtime względem osobnego, zaufanego pinu (nie SHA wag), na wcześniej otwartym przez zaufanego wywołującego deskryptorze binarnym, tylko do odczytu, offset zero. Maks. 512 MiB na binarkę (ograniczenie pilota), odczyt blokowy, próba EOF, metadane i kooperatywny termin. Nie dowodzi formatu binarki, prawdziwej wersji, autentyczności pinu, uruchomienia tego samego pliku, licencji, izolacji ani niezmienności po kontroli. Nie wykonuje procesu i nie nadaje uprawnień. Windows weryfikuje bajty przekazanego deskryptora; natywne bezpieczne otwieranie magazynu nadal zablokowane. Osiem syntetycznych testów, dołączonych do istniejącego fast CI na Linux/Windows. Wyniki oczekują walidacji. Następnie kontrola sceptyczna oraz powiązanie faktycznego runtime i wersji z zaufanym pinem w izolacji.

Faza B: sprawdzono 3/3 technicznej stabilizacji generatora i wcześniejszej binarki w #46250579955 (1216 testów, 11 sklasyfikowanych pominięć), a odrębny fast #46249474799 i aplikacja #46249474807 PASS dla binarki. Kontrola sceptyczna wykryła nieweryfikowany warunek trybu deskryptora tylko do odczytu. POSIX sprawdza F_GETFL i O_ACCMODE przed odczytem; na Windows nadal obowiązuje zaufany wywołujący. Regresje: deskryptor do zapisu, rzeczywiste dopisanie podczas odczytu i termin po końcowym sprawdzeniu. Nie jest to dowód niezmienności ani izolacji, nie uruchamia binarki/modelu. Nowy kandydat wymaga CI i 2+1.

## Tożsamość obserwowanego procesu Linux — faza A

Binarka runtime d2116341747f18546989bb4e896b17afac18763f: [CI #46256523751](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46256523751), 18/18 zadań i 3/3 rund PASS, 1220 testów (11 sklasyfikowanych pominięć), 0 problemów; niezależna recenzja pending. Nowy lean_local_process_identity używa pidfd oraz /proc/PID/exe w zaufanej przestrzeni PID/procfs, haszuje rzeczywiście obserwowany plik wykonywalny przez istniejący weryfikator i powtarza kontrolę tożsamości oraz żywotności. Nie uruchamia procesu; PID i pin pochodzą od zaufanego nadzorcy, nie GUI. Windows i brak pidfd jawnie blocked. Nie wykrywa dowolnego exec pomiędzy próbkami ani zmian po powrocie, nie potwierdza wersji, bibliotek, modelu, licencji, izolacji ani egress. Wszystkie flagi uprawnień pozostają false. Test rzeczywisty własnego procesu Python na Linux, ujemne kontrole pinu, wyjścia i zmiany tożsamości (dwie ostatnie symulowane), Windows kontrola blokady; bez pobierania lub uruchamiania modelu. Następny krok: CI, sceptyczna kontrola i 2+1, potem kontrola izolowanego uruchomienia i wersji.

Faza B: szybkie CI Windows #46259219985, job 141334800613, PASS (196 testów, 19 pominięć), trzy metody modułu procesu ok; natywna ścieżka Linux nie jest tym wynikiem potwierdzona. Sceptyczna kontrola wykryła restart budżetu czasu przez wewnętrzny weryfikator binarki. Teraz przekazuje się wspólny monotoniczny termin, który może tylko skrócić limit profilu, odrzucając niefinitywne/niepoprawne wartości; dodatkowe kontrole przed otwarciami i wspólny kod timeout. Testy graniczne oraz rzeczywisty proces potomny Python zakończony po odczycie binarki, bez symulowania zdarzenia pidfd. Brak twardego przerwania blokującego I/O. Nowy kandydat wymaga CI i 2+1; bez wykonania Ollama i bez nadawania uprawnień.

## Kontrakt odpowiedzi wersji runtime — faza A

Proces i wspólny termin: kandydat 47ee809746512e6a252402610ddc02186d312fb3, CI #46264458081 18/18 zadań, 3/3 rund po 1230 testów (11 sklasyfikowanych pominięć), 0 problemów, review pending, certificate=false. Nowy lean_local_runtime_version waliduje ograniczony kontrakt GET /api/version (źródła: https://github.com/ollama/ollama/blob/main/docs/api.md#version oraz https://github.com/ollama/ollama/blob/main/api/client.go): HTTP 200, JSON UTF-8 maks. 1024 B, dokładnie pole version, bez duplikatów, błędnych kodowań, dodatkowych pól i niejawnego dopasowania wersji. SHA wiąże dokładne bajty odpowiedzi i profilu, ale NIE pochodzenie odpowiedzi. status version_reply_matches_profile nie oznacza runtime_version_verified. Bez HTTP, połączeń, uruchamiania binarki/modelu i nadawania uprawnień. Siedem metod syntetycznych w istniejącym fast CI Linux/Windows. Następny etap dopiero po stabilizacji: zaufany transport wersji związany z nadzorowanym izolowanym procesem; nie wolno uznać odpowiedzi dowolnego localhost za dowód. Faktyczna wersja runtime pozostaje niezweryfikowana.

Faza B: fast #46286164929 completed/success na 1be3c95d8638bcb67ade2e793d71f4c0dfd9086d, wszystkie 7 metod RuntimeVersionTests na obu systemach, Linux 322 testy/7 skip, Windows 207/19 skip. Pełne CI #46286164912 jeszcze pending przy pierwszym odczycie. Sceptyczna kontrola: jawny limit ośmiu poziomów zagnieżdżenia przed dekodowaniem, niezależny od limitu rekurencji interpretera; escape w napisach nie wpływa na głębokość. Typ mediów ograniczony do ASCII. Dwie dodatkowe metody obejmują granice głębokości, głęboko zagnieżdżony JSON, escape w kluczach, wykrycie duplikatu po dekodowaniu i niedozwolone Unicode w metadanych. Bez zmiany kontraktu uprawnień, bez HTTP/modelu. Nowy kandydat wymaga CI i 2+1.


## Odczyt HTTP wersji na przekazanym połączeniu — faza A

Kandydat walidatora 6d31d20e9058e1ca6d1a251890fe97049e983492: [CI #46286898627](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46286898627), 18/18 zadań, 3/3 rund po 1252 testy (11 sklasyfikowanych pominięć), 0 nierozliczonych pominięć. Formalna niezależna recenzja pending, certificate=false.

lean_local_version_transport: pierwszy fragment warstwy przewodowej na świeżym, połączonym gnieździe TCP przekazanym na wyłączność przez zaufanego nadzorcę. Wymaga IPv4 loopback i portu 11434, wysyła wyłącznie stałe GET /api/version, zamyka gniazdo, nie wykonuje connect, DNS, proxy, przekierowań ani uruchomienia procesu/modelu. Jeden monotoniczny budżet send/recv, limit nagłówka 4096 B, treści 1024 B, pojedynczy Content-Length i EOF; odrzuca chunking, kodowanie, duplikaty i dodatkowe bajty. Konserwatywny podzbiór HTTP, nie ogólny klient Ollama. Połączenie lokalne nie dowodzi izolacji ani tożsamości respondenta; nadzorca, utrzymanie tożsamości procesu i izolacja pozostają niewdrożone. Wszystkie flagi uprawnień pozostają false. Siedem metod testowych z rzeczywistymi lokalnymi gniazdami TCP i syntetycznym serwerem (bez Ollama), dołączone do istniejącego fast CI Linux/Windows. Wyniki oczekują CI; potem sceptyczny audyt i 2+1. Bez zmian main i harmonogramu.


Faza B: audyt własny wykrył restart budżetu przy przejściu od nadzorcy do HTTP. Opcjonalny skończony outer_deadline może tylko skrócić termin profilu; błędny lub upłynięty termin blokuje wysłanie żądania, a przekroczenie terminu sprawdzamy także po zamknięciu gniazda. Dodano trzy metody regresji (łącznie 10): błędny/upłynięty termin, skrócenie i zakaz wydłużenia budżetu oraz dokładne granice nagłówka i ciała. Zaufany nadzorca nadal odpowiada za własność i tryb gniazda, w tym brak blokującego zamykania; nie jest to twarde przerwanie operacji systemowych ani dowód izolacji. Wyniki CI kandydata A niedostępne w odczycie workflow dla commitu (tylko pominięte AM1/AM2); nie zaliczono testów. Kandydat B wymaga CI i 2+1.


Odbiór fazy B: fast #46295138211 PASS (10/10 metod transportu Linux/Windows), pełne CI #46295376963 PASS na kandydacie 6b4d4d1b06a8f6298f8b424b86e7cece812b0b3a z niezmienionym transportem i testami runtime; 1271 testów (11 sklasyfikowanych pominięć), 0 unreviewed. Zlecono 2+1 na tym SHA, niezależna recenzja pending. Nie uruchomiono Ollama ani modelu.


## Obserwacja procesu podczas odczytu wersji — faza A

[CI #46296188527](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46296188527) na 6b4d4d1b06a8f6298f8b424b86e7cece812b0b3a: 18/18, 3/3 rund po 1271 testów (11 sklasyfikowanych pominięć), 0 problemów, review pending.

lean_local_process_version utrzymuje jeden pidfd przed, w czasie i po odczycie, sprawdza pin binarki przed i po, używa wspólnego terminu dla obserwacji i HTTP, odrzuca odpowiedź po wykrytym zakończeniu procesu lub błędzie drugiej obserwacji. Linux wyłącznie, zaufany wywołujący przekazuje PID i świeże gniazdo na wyłączność. To korelacja czasowa dwóch obserwacji, NIE powiązanie gniazda z procesem: peer_process_bound=false, także przy sukcesie; nie wykrywa wszystkich exec między próbkami. Nie dowodzi izolacji, pochodzenia odpowiedzi, licencji, modelu ani egress. Wszystkie flagi uprawnień false. Trzy metody nowego modułu, w tym rzeczywiste zakończenie obserwowanego potomka podczas syntetycznego HTTP; dodatkowa regresja terminu w module tożsamości. Istniejący fast CI rozszerzony. Wyniki oczekują CI; potem sceptyczny audyt i 2+1. Kolejny etap: obserwacja rzeczywistego właściciela połączenia i izolowany nadzorca. Bez Ollama/modelu, main i harmonogramu.


Faza B: fast #46298287179 PASS na 20e4749 (Linux 338 testów/7 skip, Windows 223/19 skip; wszystkie trzy metody ProcessVersionTests i regresja terminu). Pełne app #46298287110 pending przy odczycie. Kontrola sceptyczna wykryła, że porównanie SHA i rozmiaru nie rozróżnia kopii identycznej bajtowo na innym inode. Weryfikator tożsamości zwraca wewnętrzny snapshot metadanych (dev, inode, mode, size, mtime_ns, ctime_ns), który jest porównywany przed i po HTTP; nie jest to dowód nieprzerwanego braku exec. Dwie dodatkowe metody regresji (łącznie pięć ProcessVersionTests) symulują zmianę metadanych przy identycznym SHA i rozmiarze oraz błąd drugiej obserwacji, z rzeczywistym TCP. W obu przypadkach dowód wersji ma zostać odrzucony. Nowy kandydat wymaga CI i 2+1; peer_process_bound=false, bez zmian uprawnień, uruchomienia Ollama/modelu, main i harmonogramu.


Odbiór fazy B: fast #46298560336 PASS, pięć metod ProcessVersionTests na obu systemach (Windows blokuje ścieżkę natywną); pełne app #46298863895 PASS na 998cc69fce0a8c9778c4fbdffcf6c5228cb10b60, 1280 testów (11 sklasyfikowanych pominięć), 0 unreviewed, niezmienione moduły runtime i testy. Zlecono 2+1 na tym SHA, review pending; peer_process_bound=false, bez uruchomienia Ollama/modelu.


## Obserwacja deskryptora TCP procesu — faza A

[CI #46299967567](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46299967567) na 998cc69fce0a8c9778c4fbdffcf6c5228cb10b60: 18/18, 3/3 po 1280 testów (11 sklasyfikowanych pominięć), 0 problemów, review pending.

lean_local_tcp_peer: samodzielna obserwacja Linux procfs, bez HTTP. Zaufany wywołujący przekazuje PID i świeże gniazdo TCP, pozostaje właścicielem gniazda. Utrzymywany pidfd, sprawdzenie obu odwrotnych krotek IPv4 w /proc/PID/net/tcp w stanie ESTABLISHED wraz z inode gniazda klienta, obserwacja socket:[inode] w /proc/PID/fd i powtórzenie kontroli. Limit tabeli 1 MiB, 4096 wpisów fd, kooperatywny termin profilu. Nie dowodzi wyłączności deskryptora (może być współdzielony), ciągłej własności, autorstwa odpowiedzi, izolacji ani niezmienności po zwrocie; peer_process_bound=false, wszystkie uprawnienia false. Windows blocked. Trzy metody testów: rzeczywisty TCP i negatywny żywy PID, walidacja i ograniczenia parsera. Istniejący fast CI rozszerzony. Wyniki oczekują CI; potem sceptyczny audyt i 2+1, integracja obserwacji z nadzorcą dopiero po stabilizacji. Bez uruchomienia Ollama/modelu, main i harmonogramu.


29.11.2026 — aktualny odbiór TCP: fast #46302132325 PASS na fc917de, 3/3 TcpPeerTests na obu systemach (natywna obserwacja Linux; Windows blocked), Linux 343/7 skip, Windows 228/19 skip. Pełne CI tego SHA anulowane; nie zaliczono. Sceptyczny przegląd ujawnił restart terminu przy integracji z nadzorcą; dodano skończony outer_deadline (może wyłącznie skrócić budżet), blokadę przed pidfd i ponowne porównanie pełnego snapshotu lokalnego gniazda. Czwarta metoda regresji sprawdza niepoprawne i upłynięte terminy. Wymagany jeden czysty pełny CI i właściwy fast po zmianie, bez automatycznego 2+1. peer_process_bound=false, brak dowodu izolacji i brak uprawnień. Kolejny krok: integracja obserwacji przed HTTP, z zachowaniem ograniczeń po EOF; nie uruchamiać modelu.


## Integracja obserwacji TCP z odczytem wersji (29.11.2026)

Odbiór poprzedniego fragmentu: fast #46302756260 i pełne app #46302756298 PASS na 3f0c86015342af2b61422a1c746bb71618658073, 1286 testów (11 sklasyfikowanych pominięć), 673 rozdziały, 1100/1100 odsyłaczy, 0 JS errors. Bez 2+1 według nowej polityki. observe_version wymaga teraz pozytywnej obserwacji deskryptora TCP przed wysłaniem HTTP, po pierwszej kontroli binarki, ze wspólnym terminem i pidfd nadzorcy. Po EOF pozostaje druga kontrola binarki i żywotności, nie deklaruje ponownego stanu ESTABLISHED. Zwraca wyłącznie dowód próbki przed żądaniem (peer_descriptor_observed_before_exchange, peer_socket_inode) po wszystkich kontrolach; błąd zeruje dowody. Nie dowodzi autorstwa odpowiedzi, wyłączności ani ciągłej własności, izolacji ani uprawnień, peer_process_bound=false. Testy: rzeczywisty TCP z synchronizacją accept, żywy niewłaściwy PID blokuje przed HTTP, błąd obserwacji, wspólny termin i symulowana utrata żywotności po faktycznej wymianie; wcześniejsze regresje zmian binarki zachowane. Oczekuje na CI i dodatkowy przegląd bezpieczeństwa. Bez modelu.


29.11.2026 — sceptyczna kontrola integracji: fast #46303771901 PASS (346 testów/7 skip Linux, 231/19 skip Windows, 7/7 metod ProcessVersionTests; Windows blokuje natywną ścieżkę). Pełne #46303771987 cancelled, zastępcze #46303916065 w toku na c173288 (porównanie bez zmian runtime/testów). W starszym #46303591038 na 05ceafd cztery niezależne regresje migracji FA-32/33: graf AL/FA, graf FA/PDE oraz dwa inwentarze konsumentów; nie wyłączać testów i nie nadpisywać równoległej migracji. Dodano rzeczywisty test odrębnego procesu: dziedziczony listener i prywatny kanał synchronizacji, gniazdo zaakceptowane wyłącznie w dziecku, EOF przed drugą obserwacją procesu, brak deklaracji wyłączności/autorstwa i wszystkie uprawnienia false. Nowy test oczekuje jednego właściwego fast/pełnego CI. Bez modelu.


## Obserwacja przestrzeni sieciowej nadzorowanego procesu (29.11.2026)

Integracja TCP z osobnym procesem: fast #46304271418 PASS (347/7 skip Linux, 232/19 Windows), pełne #46305059817 PASS na 7c5a635 (1289/11 skip, 0 unreviewed, 672 rozdziały, 0 JS errors); porównanie bez zmian modułów runtime/testów TCP względem 7abc667. Późniejsze #46305500012 failure dotyczy terminologii AT, nie runtime. Następny fragment lean_local_network_namespace: Linux, dwa zaufane deskryptory namespace (host i oczekiwany runtime), pin przez dup, typ NS_GET_NSTYPE=CLONE_NEWNET, różne dev/inode, pidfd i dwie próbki /proc/PID/ns/net przy wspólnym kooperatywnym terminie. Nie jest to dowód egress ani izolacji wszystkich wątków, procesów potomnych, socketów, interfejsów, uprawnień lub reguł firewall; nie uruchamia namespace ani Ollama. Cztery metody testów (natywna blokada tej samej przestrzeni i złego typu, syntetyczny pozytywny i zmieniony identyfikator, walidacja i deadline). Rzeczywista pozytywna próba osobnego namespace pozostaje do wykonania. Windows blocked; offline_verified=false, execution_allowed=false, certificate=false. Jeden właściwy fast/pełne CI i sceptyczny przegląd; bez 2+1.


29.11.2026 — fast #46306547735 PASS na 0d30cb2: Linux 351/7 skip, Windows 236/19 skip, 4/4 NetworkNamespaceTests (Windows blokuje ścieżkę natywną). Pełne #46306547719 cancelled, #46306787939 failure na 7197aeb (1293 testy/11 skip, 18 failures, 2 errors; równoległe migracje RTPC/FSG oraz terminologia AT, nie runtime; porównanie bez zmian modułów namespace). Nie uznawać pełnego CI za zaliczone. Dodano do istniejącego fast Linux obowiązkową rzeczywistą próbę namespace: sudo -n unshare --net, setpriv przed Pythonem (uid/gid użytkownika, brak grup dodatkowych i capabilities, no-new-privs); nadzorca nieuprzywilejowany odczytuje prawdziwe deskryptory i PID, wymaga pozytywnej obserwacji dziecka oraz odrzucenia PID hosta, zamyka kanał kontrolny i czeka na zakończenie. Brak uprawnień do wykonania modelu i brak dowodu egress; test nie pomija niedostępnego środowiska CI. Oczekuje rzeczywistego wyniku. Nie zmieniono kodu produkcyjnego ani skryptów matematycznych.


29.11.2026 — rzeczywisty #46308185050 PASS na 2835b4b: Linux 351/7 skip, Windows 236/19 skip, rzeczywisty marker ATLAS_NATIVE_NETNS_OBSERVED (odrębny namespace, odrzucony host); pełne #46308185091 cancelled, zastępcze #46308226146 pending przy odczycie. W CI-only lean_native_netns_ci.py rozszerzono kontrolę o rzeczywisty /proc/PID/status (wszystkie cztery UID/GID, brak grup dodatkowych, pięć zerowych masek capabilities, NoNewPrivs=1), /proc/PID/net/dev (wyłącznie lo) i ponowną tożsamość przypiętego namespace. Oczekuje marker ATLAS_NATIVE_NETNS_RESTRICTED_SNAPSHOT; nie deklaruje się dowodu braku egress, kontroli wszystkich wątków i potomków, odziedziczonych socketów ani uprawnień użytkownika. Nie uruchomiono Ollama/modelu; kod produkcyjny bez zmian.


29.11.2026 — #46308458964 PASS na 2dcabfa, Linux 351/7 skip, Windows 236/19 skip, natywny ATLAS_NATIVE_NETNS_RESTRICTED_SNAPSHOT. Pełne #46308459045 cancelled, nowsze przebiegi pending/in_progress; nie zaliczono pełnego CI. Próba CI-only rozszerzona o rzeczywisty proces potomny tego samego nieuprzywilejowanego interpretera, odrębny PID, potwierdzony PPid, pidfd, obserwację tego samego namespace, identyczną kontrolę UID/GID/capabilities/NoNewPrivs/interfejsów oraz potwierdzony exit po zakończeniu nadzorowanego rodzica. Oczekuje marker ATLAS_NATIVE_NETNS_DESCENDANT_OBSERVED w faktycznym CI. To pojedynczy ustalony potomek, nie dowód dla dowolnych wątków i procesów Ollama, nie kontrola odziedziczonych gniazd/egress. Bez uruchomienia modelu i kodu produkcyjnego.


29.11.2026 — #46308788865 PASS na 5a72a7d (351/7 skip Linux, 236/19 skip Windows), rzeczywisty ATLAS_NATIVE_NETNS_DESCENDANT_OBSERVED; pełne #46308788864 cancelled; późniejsze #46309900840 FAIL (18 failures, 2 errors; integracja skryptów/terminologia). CI-only rozszerzono o ograniczoną inwentaryzację /proc/PID/fd obu oczekujących procesów, odrzucanie socketów, kontrolowany listener hosta na 127.0.0.1 z pozytywną próbą z hosta i celowo przekazanym deskryptorem do sudo; po zrzuceniu uprawnień dziecko próbuje połączenia z tym samym lokalnym adresem i portem w swoim namespace, wymagana odmowa/brak trasy oraz brak połączenia po stronie hosta. Nie używa Internetu, DNS ani modelu. Dowód ograniczony do tej próby: nie gwarantuje braku późniejszych socketów, IPC z hostem, egress ani izolacji dowolnego procesu. Oczekuje marker ATLAS_NATIVE_NETNS_HOST_SOCKET_REJECTED, bez zmian produkcyjnych.


29.11.2026 — #46310862982 PASS na 14c276f, Linux 351/7 skip, Windows 236/19 skip, rzeczywisty ATLAS_NATIVE_NETNS_HOST_SOCKET_REJECTED; pełne #46310862975 FAIL (18 failures, 2 errors integracji skryptów, reader-ui PASS). Rozszerzenie CI-only: w osobnym namespace podniesienie wyłącznie lo przez ip przed setpriv; po zrzuceniu uprawnień utrzymana negatywna próba hosta i rzeczywisty TCP 127.0.0.1:11434 z syntetycznym serwerem GET /api/version, dokładny request, limitowane I/O, rzeczywisty lean_local_version_transport i dopasowanie wersji 0.1.2. Wszystkie uprawnienia false; po próbie zamknięte gniazda, poprzednie kontrole fd i potomka zachowane. Marker ATLAS_NATIVE_NETNS_HTTP_OBSERVED dopiero po CI. Nie uruchomiono Ollama/modelu, nie dowodzi egress ani autorstwa prawdziwego runtime. Kolejny krok: integracja nadzorcy i rzeczywisty pin procesu w namespace.


## Nadzorca zasobów, preflight i wykonanie ELF (29.11.2026)

Potwierdzone fast CI (Linux i Windows; ścieżka natywna tylko Linux):

| SHA | Fast CI | Potwierdzony zakres |
| --- | --- | --- |
| b33aee8 | #46315972903 | Próbki namespace przed i po rzeczywistym TCP, pin binarki fixture; odpowiedź syntetyczna |
| cc03514 | #46316204615 | Natywny odczyt członkostwa cgroup v2, memory.max, memory.swap.max=0, memory.oom.group=1 |
| 79ea3aa | #46317131670 | Wspólny test namespace i RAM procesu i potomka |
| 9b82852 | #46317611616 | Natywna konfiguracja i odczyt cpu.max i cpu.max.burst=0 |
| c5b732d | #46317795074 | Próbki RAM i CPU przed i po HTTP w odrębnym namespace |
| aa5cbf9 | #46318068554 | Wspólny termin preflight binarki, manifestu i blobów; syntetyczne artefakty |
| dd0d382 | #46318490258 | Deklaracja argv i środowiska bez dziedziczenia konfiguracji użytkownika |
| dbc0cd3 | #46318876920 | Prymityw execve na deskryptorze; regresje blokad |
| 5e67bc2 | #46319015772 | Rzeczywiste execve syntetycznego ELF, odmowa złego SHA-256, próbki tożsamości i limitów po exec |
| 5575ca8 | #46319299156 | Regresje standardowe; opcjonalny tryb Ollama nie jest częścią standardowego fast |

CPU oznacza budżet czasu procesora (cpu_threads w profilu mapowany na równoważnik rdzeni), nie liczbę wątków. Brak limitu GPU. Mechanizm exec_pinned_ollama jest wewnętrzny i wymaga zaufanego jednowątkowego procesu nadzorcy, przygotowanych prywatnych katalogów, zaufanego systemu plików i bibliotek, odrębnej przestrzeni sieciowej i cgroup, braku niebezpiecznych dziedziczonych deskryptorów. Sama kontrola SHA-256 nie uwierzytelnia wydawcy ani bibliotek. Próbki nie dowodzą ciągłej izolacji ani autorstwa odpowiedzi. Nie ma autoryzacji inferencji, ścieżki GUI ani automatycznego fallbacku. Pełne CI aplikacji nie zostało zaliczone dla tych zmian (anulowane lub w toku; wcześniejsze błędy migracji skryptów); nie zmieniać testów migracji w tym strumieniu.

### Pierwsza próba oficjalnej dystrybucji

13cd352: dedykowany workflow .github/workflows/ollama-pinned-version-smoke.yml pobiera ustalony artefakt Ollama v0.40.18 linux-amd64, weryfikuje zapisany digest archiwum, wyprowadza pin binarki i uruchamia wyłącznie próbę GET /api/version w pustym magazynie modeli. [Przebieg #46319747610](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46319747610): w chwili odczytu in_progress, krok pobrania w toku. Nie jest to zaliczenie rzeczywistego Ollama. Digest archiwum z oficjalnego wydania nie jest podpisem kryptograficznym wydawcy.

Przed inferencją: (1) rzeczywisty wynik smoke i zamknięcie procesu wraz z potomkami, (2) rozstrzygnięcie ograniczeń bibliotek, systemu plików, dziedziczonych deskryptorów, IPC i dostępu do urządzeń GPU, (3) jawny wybór lokalnego modelu, pin manifestu i blobów, licencja, zgodność faktycznego magazynu z preflight, (4) ograniczony transport inferencji z limitami wejścia/wyjścia i czasu, walidacja odpowiedzi bez automatycznego wykonywania kodu, (5) rzeczywisty test bez zewnętrznego transferu, (6) dopiero potem kontrolowane udostępnienie użytkownikowi. Nie deklarować offline_verified, model_verified, limits_enforced, available, execution_allowed ani certificate na podstawie samego smoke wersji.

29.11.2026 — rzeczywisty smoke #46320223335 PASS na fa2452c (Ollama 0.40.18, binarka 44 995 632 B, pin 73af1097ab335a18600a3937b4e41f16fd29ee341978fa5b3b9ef220f3ec04cd). Pierwsza próba #46319747610 wykazała poprawny digest dystrybucji i błąd startowy; #46319973426 ujawnił konflikt portu 11434. Rozdzielenie namespace fixture i Ollama pozwoliło zaliczyć rzeczywisty GET /api/version. Log: cloud disabled, listener 127.0.0.1:11434, marker ATLAS_NATIVE_OLLAMA_VERSION_OBSERVED, pusty magazyn, zamknięcie procesu i kontrola cgroup. Fast #46320223375 PASS Linux/Windows, Linux 366/8 skip, dwa dodatkowe testy natywne. Regresja odziedziczonego socketu i deskryptora bez CLOEXEC zaliczona. Pełne #46320223334 pending przy odczycie. Nadal nie wykonano inferencji ani nie udowodniono offline/pełnej izolacji.

Kolejny fragment CI-only: systemd PrivateDevices=yes dla odrębnego smoke, kontrola nieobecności typowych ścieżek GPU w /dev przed startem i w /proc/PID/root/dev podczas próby. Marker ATLAS_NATIVE_OLLAMA_GPU_PATHS_ABSENT wymaga nowego rzeczywistego CI; nie jest to dowód kontroli każdego urządzenia ani limitu VRAM, nie zmienia uprawnień produkcyjnych.

## Powiązanie magazynu z deklarowaną ścieżką uruchomienia (03.12.2026)

`verify_store(..., models_path=...)` otwiera wszystkie składniki bezwzględnej
ścieżki bez podążania za dowiązaniami i wymaga tego samego dev/inode co
zaufany `root_fd`. Utrzymuje deskryptory rodziców podczas weryfikacji manifestu
i blobów, następnie ponownie sprawdza każdą nazwę. Wynik
`store_launch_path_observed` jest wyłącznie dowodem tych próbek; nie zapewnia
niezmienności po zwrocie ani faktycznego załadowania wag przez Ollama.

Wewnętrzny `exec_pinned_ollama` przyjmuje parę `model_root_fd` oraz
`expected_manifest_sha256`. Jeśli ją podano, sprawdza magazyn pod dokładnym
`OLLAMA_MODELS` ze swojego planu, we wspólnym terminie z kontrolą binarki,
a następnie ponownie kontroluje metadane i ścieżkę binarki. Niepełna para
lub nieudana kontrola blokuje exec. Pominięcie obu argumentów zachowuje
wcześniejszy prymityw próby wersji i nie dostarcza dowodu magazynu modeli.
Zaufany nadzorca nadal musi wykluczyć zmiany plików, nazw i montowań podczas
kontroli i dalszego użycia; nie ma ochrony przed wszystkimi zmianami między
próbkami. Nadal brak autoryzacji inferencji, weryfikacji licencji i bibliotek,
certyfikacji offline oraz poświadczenia niezależnej recenzji.

Próba natywna używa wyłącznie syntetycznego manifestu i trzech krótkich
blobów; uruchomiony ELF czyta syntetyczny blob przez `OLLAMA_MODELS`, a zły
pin manifestu ma zablokować start. Nie jest to próba załadowania modelu.
Wyniki odbioru są zapisywane z dokładnym SHA w dzienniku Atlasu.

## Ochrona magazynu i mapowania kodu (03.12.2026)

Wariant exec z przygotowanym magazynem wymaga teraz `require_read_only=True`:
`verify_store` sprawdza flagę montowania ST_RDONLY katalogu, katalogów
manifestu, manifestu i wszystkich blobów przed i po hashowaniu. Sprawdza
również montowanie ścieżki OLLAMA_MODELS. Zapisywalne podmontowanie blokuje
start; uprawnienia plików 0444 nie zastępują tej kontroli.

Próba natywna tworzy prywatną przestrzeń montowań i bind mount magazynu
tylko do odczytu przed zrzuceniem uprawnień. ELF po exec wymaga odmowy EROFS przy
dopisywaniu blobu i tworzeniu pliku; nadzorca ponownie weryfikuje manifest,
bloby i flagi montowań przez /proc/PID/root działającego procesu. Jest to
próbka rzeczywistej ochrony przed zapisem z tego montowania. Wrogie zapisy
na hoście przez inne montowanie, otwarte wcześniej deskryptory zapisu,
alternatywne ścieżki i uprzywilejowane zmiany montowań nadal muszą być
wykluczone przez zaufanego nadzorcę. Nie deklarujemy pełnej niezmienności.

Oddzielna kontrola CI odczytuje ograniczony /proc/PID/maps prawdziwej Ollama
przed i po HTTP: odrzuca mapowania wykonywalne z zapisem i anonimowe
(z wyjątkiem vdso/vsyscall jądra), dopasowuje dev/inode plików i wymaga
montowań tylko do odczytu. Nie hashuje bibliotek, nie uwierzytelnia wydawcy,
nie obejmuje całej przyszłej aktywności procesu ani wszystkich bibliotek
potencjalnie ładowanych podczas inferencji. Piny i pochodzenie bibliotek
pozostają otwarte. Brak autoryzacji modelu, inferencji i certificate.

## Kontrola bajtów zależności w próbie wersji (03.12.2026)

Przed startem Ollama smoke mierzy SHA-256 binarki i zamkniętego zestawu
hostowych bibliotek CPU pod /usr/lib/x86_64-linux-gnu. Pomiar sprawdza
rozmiar, metadane pliku i ścieżki, EOF oraz wspólny deadline. Log
ATLAS_DEPENDENCY_BASELINE zapisuje dokładne ścieżki i digesty przed startem.
Każda późniejsza wykonywalna mapa plikowa musi należeć do tego zestawu.
Przed i po HTTP weryfikowane są jej rzeczywiste dev/inode, montowanie ro
i SHA-256 pliku w katalogu głównym procesu. Niezgodność lub dodatkowa
biblioteka blokuje próbę; kernelowe vdso/vsyscall pozostają wyjątkiem.

To lokalna kontrola integralności względem zaufanej instalacji hosta,
nie niezależne poświadczenie wydawcy ani gotowy produkcyjny lock bibliotek.
Pochodzenie pakietów systemowych, wszystkie przyszłe biblioteki inferencji,
sterowniki i wykluczenie wrogich zapisów przez hosta pozostają w kontrakcie
zaufanego środowiska. Nie deklarujemy potwierdzenia pamięci już załadowanej
przez linker ani ciągłej niezmienności między próbkami.

## Wewnętrzna kontrola mapowań procesu (10.12.2026)

`lean_local_runtime_maps.observe_executable_maps` jest odrębnym składnikiem
przyszłego nadzorcy. Przyjmuje PID oraz niezależnie przypiętą listę ścieżek
i SHA-256, utrzymuje pidfd i otwarty katalog procesu, a pliki odczytuje przez
jego przytrzymany katalog główny. Wszystkie składniki ścieżek plikowych
otwierane są bez podążania za dowiązaniami. Kernelowe `/proc/PID/root`
stanowi jawny wyjątek; na końcu sprawdzana jest tożsamość tego katalogu.
Wymagane są zaufany procfs, wybrany proces i piny oraz wykluczenie wrogich
pisarzy hosta. Moduł nie pozyskuje automatycznie zaufanych pinów od procesu.

Limit inwentarza wynosi 1 MiB i 4096 wierszy, najwyżej 128 plików oraz
128 MiB łącznie hashowanych plików. Każde wykonywalne mapowanie plikowe
wymaga zgodności dev/inode i pełnego SHA-256 oraz montowania tylko do
odczytu przed i po hashowaniu. Zapisywalny kod, pliki usunięte, nieznane
zależności, niejednoznaczne ścieżki i anonimowy kod są odrzucane. Wyjątki
kernelowe ograniczono do `[vdso]` i `[vsyscall]` z zerowym offsetem/dev/inode.
Nazwy zakodowane sekwencjami ucieczki procfs są nieobsługiwane. Wykonywalna
część inwentarza jest ponownie odczytywana przed zwrotem. Wspólny termin
może tylko skracać limit profilu; twarda terminacja nadal należy do nadzorcy.

Wynik `executable_maps_snapshot_observed` dotyczy tylko odczytanych plików
i próbek mapowań wskazanego procesu. Nie potwierdza wydawcy bibliotek,
prywatnie zmienionych stron pamięci, potomków, niewykonywalnych wag ani
ciągłej niezmienności. Nieużyte piny nie są weryfikowane. Wszystkie flagi
dostępności, izolacji, modelu, wykonania i certyfikacji pozostają false.
Moduł jest podłączony do wewnętrznego obserwatora HTTP zgodnie z kontraktem
poniżej; nie jest podłączony do adaptera ani API.

`scripts.lean_runtime_maps_probe` sprawdza wyłącznie własny zaufany proces
Python pod nieuprzywilejowanym użytkownikiem i rzeczywistymi montowaniami
tylko do odczytu, a także odrzucenie błędnego SHA. Nie uruchamia modelu.
Regresje obejmują rzeczywiste pliki/PID na Linux i jawnie syntetyczne flagi
montowań; odrębna próba systemd kontroluje rzeczywiste flagi. Wyniki i bloby
znajdują się w dzienniku Atlasu. Pełny nadzorca, jego integracja z obserwatorem,
kontrola potomków i wymagany niezależny odbiór nadal pozostają otwarte.

## Obowiązkowe mapowania przed i po HTTP (10.12.2026)

`lean_local_inference_observer.observe_response` wymaga `dependency_pins`:
zamkniętej listy kanonicznych ścieżek i SHA-256 pochodzącej od zaufanego
nadzorcy. Brak lub błąd listy blokuje żądanie i zamyka przekazane gniazdo.
Obserwator kopiuje piny przed kontrolami; zmiana słownika wywołującego
podczas wymiany nie zmienia punktu odniesienia. Każda kontrola dostaje
osobną kopię. Pinów nie pobiera się z odpowiedzi HTTP lub modelu.

Przed wysłaniem HTTP i po kompletnej odpowiedzi obserwator wywołuje
`observe_executable_maps` dla tego samego PID i tych samych pinów, we
wspólnym terminie całej wymiany. Wynik musi zawierać pozytywną obserwację,
pełny skrót próbki i dodatnie liczniki w limitach kontrolera. Skrót i oba
liczniki są częścią porównywanych próbek razem ze źródłami, binarką,
namespace, cgroup i magazynem. Błąd przed wysłaniem blokuje HTTP; błąd
lub zmiana po odpowiedzi usuwa tekst i zwraca blocked. Gniazdo jest
zamykane również po odmowie. Nie ma ścieżki pominięcia kontroli bibliotek.

Integracja pozostaje wewnętrznym składnikiem, bez uruchamiania modelu,
wywołania adaptera lub zmiany execution_allowed/certificate. Wciąż nie
poświadcza zawartości prywatnych stron pamięci, bibliotek potomków,
faktycznie użytych wag ani ciągłej izolacji. Rzeczywista inferencja,
nadzorca i niezależny odbiór bezpieczeństwa pozostają otwarte.

## Skład nadzorowanej grupy przed i po HTTP (10.12.2026)

`lean_cgroup.observe_process_memory_group` odczytuje teraz również skład
dedykowanej grupy z `cgroup.procs`: najwyżej 4096 B i 256 różnych,
dodatnich PID w zakresie 1–2147483647. Wymaga kanonicznego zapisu ASCII
z końcem wiersza LF i obecności obserwowanego PID. Powtórzone lub
niepoprawne identyfikatory blokują próbę; jest to celowo konserwatywny
podzbiór, także jeśli jądro zwróci przejściowo powtórzone PID.
Posortowane krotki `member_pids` i `member_count` są zwracane wyłącznie
po dwóch zgodnych odczytach. Kolejność wierszy nie wpływa na porównanie.

Kontrola wymaga grupy bez podgrup: ograniczone przeglądanie otwartego
katalogu (najwyżej 512 wpisów) odrzuca podkatalogi i dowiązania.
`cgroup.procs` nie obejmuje rekurencyjnie podgrup, więc taki przypadek
pozostaje blocked. Zaufany nadzorca nadal kontroluje montowanie,
uprawnienia, pisarzy i czas życia grupy.

Obserwator HTTP wymaga kompletnego inwentarza z kontrolera i porównuje
go przed i po wymianie. Brak danych blokuje wysłanie; zmiana składu,
podgrupa lub błąd po odpowiedzi usuwa cały tekst. Uruchomienie pracownika
podczas HTTP również blokuje bieżącą próbę. Przyszły nadzorca musi jawnie
obsłużyć przygotowanie i weryfikację pracowników przed takim przebiegiem.

Są to próbki przynależności procesów, nie spis wątków, dowód pokrewieństwa,
poświadczenie kodu potomków ani dowód ciągłej izolacji. Krótkotrwałe
procesy, migracje i ponowne użycie PID między próbkami mogą pozostać
niewykryte; inwentarz nie zastępuje pidfd poszczególnych pracowników,
kontroli ich kodu, namespace, limitu zadań i twardego zakończenia grupy.
Nie zmieniono flag wykonania lub certyfikacji ani podłączenia adaptera.

## Tożsamość i kod pracowników podczas HTTP (10.12.2026)

Obserwator przyjmuje teraz `worker_pins`: słownik PID → specyfikacja
z dokładnie dwoma polami `runtime_sha256` i `dependency_pins`. Są to
niezależne zaufane piny binarki i mapowanych plików każdego pracownika,
dostarczone przez przyszłego nadzorcę, nie przez GUI lub odpowiedź modelu.
Specyfikacje są kopiowane wraz ze słownikami bibliotek przed I/O.
Brak argumentu lub pusty słownik pozwala wyłącznie na grupę zawierającą
sam proces główny. Zbiór PID grupy musi być dokładnie zgodny z przypisaniami.

Pilot obsługuje najwyżej ośmiu pracowników obok procesu głównego. Każdy
ma odrębny `pidfd` otwarty przed obserwacjami i utrzymany podczas HTTP
aż do końcowych kontroli. Wyjście dowolnego przypisanego procesu blokuje
próbę. Dla każdego pracownika przed i po HTTP wymagane są obserwacje
binarki, jej metadanych i SHA-256, wykonywalnych mapowań z osobnymi pinami,
tej samej oddzielnej przestrzeni sieciowej i tej samej grupy pamięci/CPU
o zgodnym składzie. Wynik binarki musi być kompletny, a metadane,
digesty i liczniki bibliotek są porównywane między próbkami.

Wszystkie kontrole dzielą termin całej wymiany; nie restartują limitu.
Obowiązują dotychczasowe limity na binarkę (512 MiB) i mapowania (128 MiB)
każdego procesu, stąd maksymalny koszt rośnie z liczbą pracowników.
Nie ma wspólnego cache ani pomijania kontroli między próbkami. Błąd
preflight blokuje wysłanie, błąd lub zmiana po odpowiedzi usuwa tekst;
gniazdo i własne uchwyty są zamykane także przy odmowie.

Ta integracja sprawdza wskazane procesy w próbkach, nie ich pokrewieństwo,
wszystkie wątki, zawartość prywatnych stron pamięci ani nieprzerwany brak
exec/migracji. Piny i pochodzenie pracowników ustala zaufany nadzorca.
Pełny nadzorca, twarde zakończenie, limit zadań, rzeczywiste przygotowanie
pracowników modelu i niezależny odbiór pozostają otwarte. Nie uruchomiono
modelu, nie podłączono adaptera/API i nie nadano execution_allowed/certificate.

## Limit zadań jądra w cgroup (11.12.2026)

`ProcessGroup.create(..., task_limit=N)` opcjonalnie wymaga delegowanego
kontrolera `pids` i ustawia `pids.max=N`, a następnie odczytuje przyjętą
wartość. Zakres pilota: całkowite N od 1 do 4096; bool, brak delegacji,
błąd zapisu lub niezgodny odczyt blokują żądanie. Produkcyjny konstruktor
nie włącza kontrolerów w grupie rodzica. Dotychczasowy runner zarejestrowanych
plików Lean zachowuje swoją ścieżkę bez tego opcjonalnego argumentu.

Zgodnie z [dokumentacją jądra Linux](https://docs.kernel.org/admin-guide/cgroup-v2.html#pid)
kontroler liczy zadania/TID, w tym wątki. Nie utożsamiamy jego licznika
ze spisem procesów `cgroup.procs` ani z budżetem CPU. Przekroczenie limitu
przez fork/clone jest odrzucane, ale zmiana organizacji grup lub obniżenie
limitu może pozostawić `pids.current > pids.max`; ten stan jest tu blokowany.

`observe_process_memory_group(..., task_limit=N)` przy obu odczytach wymaga
`pids.max=N` i kanonicznego dodatniego `pids.current` nie mniejszego od liczby
obserwowanych procesów i nie większego od N. Każdy odczyt pliku jest ograniczony
do 32 B. Zwraca `task_limit` i ostatni `task_count`; nie nadaje uprawnień.

Wewnętrzny obserwator HTTP wymaga jawnego `expected_task_limit` od zaufanego
nadzorcy; brak argumentu blokuje wysłanie i zamyka gniazdo. Sprawdza kontrolę
dla lidera i każdego pracownika przed i po HTTP. Limit jest częścią porównania
próbek; liczba zadań może zmieniać się wewnątrz limitu. Brak danych, inny limit
lub licznik poza zakresem blokują próbę i wycofują kompletny tekst odpowiedzi.
Profil CPU nie jest źródłem domyślnego limitu wątków. Przyszły nadzorca musi
użyć tej samej wartości przy tworzeniu i obserwacji grupy; nie pochodzi ona z GUI.

Natywna próba wykorzystuje dedykowaną delegację i limit dwóch zadań: proces
Python z jednym dodatkowym wątkiem. Wymaga rzeczywistej odmowy następnego
fork i następnego wątku oraz wzrostu licznika `pids.events`, zgodnej obserwacji
limitu/licznika i odrzucenia innego limitu. Bootstrap CI włącza `pids` wyłącznie
w swojej prywatnej delegacji i wymaga 3/3 testów bez pominięć.

Próbki nie zapewniają ciągłej niezmienności konfiguracji ani braku migracji;
zaufany nadzorca musi kontrolować pisarzy i uprawnienia do cgroup, utrzymywać
izolację oraz twardy termin i zakończenie. Sam limit zadań nie domyka pełnego
nadzorcy i niezależnego odbioru. Bez modelu/inferencji, adaptera/API i zmian
execution_allowed/certificate.

## Limit zadań przed deskryptorowym exec (11.12.2026)

`exec_pinned_ollama` wymaga teraz jawnego `expected_task_limit` od zaufanego
nadzorcy, także w próbie samej wersji bez magazynu modelu. Brak lub wartość
spoza 1–4096 blokuje kontrolę przed hashowaniem binarki i magazynu; bool
nie jest liczbą dopuszczalną w tym kontrakcie.

Kontroler cgroup otrzymuje tę samą wartość przy pierwszej kontroli i ponownie
po kontroli magazynu oraz deskryptorów, bezpośrednio przed exec. Każdy wynik
musi potwierdzać obserwację, tożsamość grupy, dokładny limit i dodatnią liczbę
zadań nieprzekraczającą limitu. Brak danych, błąd lub zmiana tożsamości grupy
zatrzymują start; wzrost liczby zadań w granicach limitu nie jest sam w sobie
błędem. Wspólny termin pozostaje kontrolowany również po drugiej obserwacji.

Natywna próba CI używa jawnego limitu 128 w swojej prywatnej grupie. Błędne
oczekiwanie 129 musi zatrzymać testowy ELF przed exec. Dodatnia próba wymaga
wykonania rzeczywistego deskryptorowego exec i odczytu limitu po starcie;
dotychczasowe odmowy złego pinu binarki i manifestu pozostają wymagane.
Próba rzeczywistej Ollama nadal dotyczy tylko wersji i pustego magazynu.

To powiązanie limitu z próbkami przed startem, nie pełny nadzorca, twardy
termin lub niezależny odbiór. Zaufany wywołujący musi wykluczyć zmianę
konfiguracji i migracje po odczycie. Brak autoryzacji modelu/inferencji,
adaptera/API i zmian execution_allowed/certificate.

## Jednorazowy nadzór obserwacji i zakończenia grupy (11.12.2026)

`lean_local_supervisor.supervise_response` nadzoruje jedną wymianę dla już
przygotowanego i osobno autoryzowanego runtime. Nie uruchamia serwera/modelu,
nie tworzy izolacji i nie jest wywoływany przez adapter lub API.
Zaufany wywołujący przekazuje na wyłączność połączone gniazdo i prywatną
`ProcessGroup` oraz słownik argumentów obserwacji. Ścieżka grupy wynika
wyłącznie z przekazanego obiektu; nie można jej podmienić argumentem HTTP.
Wymagany dedykowany jednowątkowy nadzorca Linux poza grupą runtime,
zaufany procfs/montowanie i brak innych pisarzy/zarządców grupy.
Sam tekst wejścia jest ograniczany przed fork zarówno liczbą znaków,
jak i bajtów UTF-8. Pełną kopertę żądania nadal sprawdza istniejący protokół.

Przed przejęciem grupy weryfikowane są platforma, jednowątkowość, ustawienie
SO_LINGER i kanoniczna prywatna ścieżka pod punktem montowania cgroup.
Grupa zawierająca nadzorcę lub będąca jego przodkiem jest odrzucana.
Stan `cleanup_status=not_owned` oznacza, że własność nie została przejęta
i dalsze sprzątanie pozostaje obowiązkiem wywołującego. Gniazdo jest zużywane
i zamykane także przy odmowie; katalog i deskryptory namespace pozostają
własnością wywołującego.

Rodzic uruchamia przez fork stały proces obserwatora w odrębnej sesji.
Proces ten zamyka inne odziedziczone deskryptory, kieruje stdio do /dev/null
i wywołuje istniejący `observe_response`, zachowując wskazane deskryptory
modelu, namespace oraz gniazdo. Nie przyjmuje dowolnego callbacku ani polecenia
z zewnątrz. Wynik płynie ograniczonym kanałem (najwyżej 512 KiB, z marginesem
na sekwencje ucieczki JSON), odczytywanym nieblokująco przez rodzica.
PID obserwatora jest utrzymany przez pidfd; wynik wymaga EOF, zakończenia
procesu z kodem 0 i potwierdzonego zebrania dziecka. Termin jest wspólny dla
całej obserwacji i może jedynie skrócić limit profilu. Wynik zauważony dopiero
po terminie jest odrzucany. Proces lub potomek trzymający kanał nie wydłuża
czasu oczekiwania: rodzic kończy sesję i obserwatora przez SIGKILL.

Po każdej przejętej próbie, także przy błędzie argumentów lub timeout,
osobny stały proces sprzątania ponownie sprawdza tożsamość grupy i wywołuje
istniejące `kill_and_remove`. Ma jawny odrębny budżet 2 s; odebranie/zebranie
każdego dziecka ma dodatkowo co najwyżej 1 s. To czas sprzątania, nie ponowiona
inferencja ani restart jej budżetu. Błąd, przekroczenie czasu, podmiana grupy
lub niepotwierdzone zebranie dziecka oznaczają `cleanup_status=unconfirmed`
i brak tekstu. Zakończenie nawet poprawnej obserwacji nie wystarcza do wyniku.

Dopiero potwierdzone usunięcie grupy pozwala zwrócić ograniczony tekst
UTF-8 ze statusem `untrusted_text_after_cleanup` i pinem żądania.
Wynik obserwatora nie może nadać uprawnień lub certyfikacji. Próbki źródeł
dotyczą chwili obserwacji; przed użyciem szkicu nadal obowiązuje sprawdzenie
przypiętego źródła. Nie ma poświadczenia ciągłej izolacji, kodu prywatnej
pamięci ani faktycznego załadowania modelu.

Te ograniczenia dotyczą oczekiwania i zatrzymywania procesów w działającym
nadzorcy; nie są gwarancją systemu czasu rzeczywistego. Planista jądra,
operacje nieprzerywalne oraz awaria/SIGKILL samego nadzorcy wymagają zewnętrznego
zarządcy cyklu życia. Wywołujący nadal odpowiada za uprawnienia, brak migracji,
izolację, start runtime i niezależny odbiór. Model/inferencja i adapter/API
pozostają niewłączone, execution_allowed=false, certificate=false.

## Zewnętrzny cykl życia — próba natywna, 11.12.2026

`scripts/lean_native_lifecycle_ci.py` jest wyłącznie próbą CI, nie produkcyjnym
launcherem. Zaufany sterownik root tworzy losowo nazwaną, krótkotrwałą usługę
systemd; cała praca testowa ma jawny niezerowy UID/GID. Kontroler znajduje się
w podgrupie client, runtime i jego potomek w oddzielnej prywatnej grupie
utworzonej przez istniejący ProcessGroup (512 MiB, CPU=1, pids.max=8).
Potomek tworzy osobną sesję; obydwa procesy ignorują SIGTERM. Żaden z nich
nie uruchamia modelu ani połączenia sieciowego.

Jawne właściwości: Type=exec, ExitType=main, Restart=no,
KillMode=control-group, KillSignal=SIGTERM, TimeoutStopSec=1s,
SendSIGKILL=yes, FinalKillSignal=SIGKILL, RuntimeMaxSec=8,
Delegate=yes, NoNewPrivileges=yes. Sterownik odczytuje ich rzeczywiste
wartości, MainPID, przynależność wszystkich procesów, UID/GID i NoNewPrivs;
przed zwolnieniem kontrolera utrzymuje trzy pidfd. Osobno sprawdza
zwykłe wyjście z kodem 0, samobójczy SIGKILL i zablokowanie kontrolera.
W każdej próbie wymagane są zakończenie trzech przypiętych procesów,
usunięcie całej cgroup usługi i brak restartu. Kod kontrolera nie sprząta.
Brak systemd, delegacji albo uprawnień jest błędem próby, nie skip/PASS.

Po zwykłym wyjściu kontrolera ExecMainCode=1/ExecMainStatus=0, lecz
Result=timeout, ponieważ oporni potomkowie wymuszają eskalację po
TimeoutStopSec. Po SIGKILL jest signal/2/9, a po RuntimeMaxSec timeout/2/9.
Ten oczekiwany błąd usługi testowej nie jest niepowodzeniem sprzątania
ani sukcesem inferencji. Dokumentacja mechanizmu:
[systemd.kill](https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html)
i [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html).

Dowód dotyczy stałej, zaufanej próby, systemd i cgroup v2 na badanym hoście.
To nie dowód pełnej izolacji modelu ani produkcyjnego powiązania launchera
z usługą. Zaufane pozostają checkout, Python, procfs, zarządca i wyłączne
uprawnienia do usługi/grup; nie dopuszczamy wrogich migracji, zmian montowań,
uprawnień ani konfiguracji zarządcy. Nie gwarantujemy czasu rzeczywistego
lub obsługi awarii samego systemd/jądra. Budżet 8 s obejmuje życie całej
usługi testowej, a 1 s eskalację zatrzymania; tolerancja sterownika nie
wydłuża tych limitów. W przyszłej integracji budżet musi objąć także start,
izolację i obserwację. Produkcyjny nadzorca nadal wymaga zewnętrznego
właściciela cyklu życia przed dopuszczeniem uruchomienia. Model/inferencja,
adapter/API i uprawnienia pozostają niewłączone; niezależny odbiór pending,
execution_allowed=false, certificate=false.


## Spójna próba ELF/HTTP — integracja CI, 11.12.2026

`scripts/lean_supervised_exec_fixture.py` łączy istniejące elementy w stałej
próbie CI. `lean_native_netns_ci.py --supervised` przygotowuje syntetyczny
magazyn i źródło, niezależne piny ELF/manifestu/bibliotek oraz termin monotoniczny
przed startem przestrzeni izolowanej. Uprzywilejowana część tworzy prywatne
montowania i namespace sieci z samym loopback; magazyn, ELF i /usr/lib są
montowane tylko do odczytu. Po setpriv kontroler i jego dzieci mają niezerowy
UID/GID, puste grupy dodatkowe, zerowe capabilities i NoNewPrivs=1. Nie zmieniamy
montowań hosta: propagacja jest prywatna. Zaufane checkout, systemd/procfs,
binarki narzędzi i wyłączność zapisów nadal stanowią warunki próby.

Kontroler pozostaje poza prywatną grupą runtime. Dziecko trafia do nowej
ProcessGroup (512 MiB/CPU1/pids128) i wykonuje deskryptorowy exec_pinned_ollama
z tym samym limitem oraz terminem, który następnie otrzymuje supervise_response.
Gotowość ELF jest czytana nieblokująco i w ograniczonym rozmiarze. Połączenie TCP
oraz pidfd należą do konkretnego nowo uruchomionego procesu. Obserwator rzeczywiście
sprawdza źródło, magazyn i jego ścieżkę, pliki wykonywalnych mapowań na montowaniach
ro, namespace, RAM/CPU/pids i członków cgroup, gniazdo peer oraz protokół przed/po
wymianie. Żadna z tych kontroli nie jest atrapą. Jedynie serwer, bajty magazynu,
źródło i odpowiedź są stałymi danymi testowymi: ELF nie ładuje modelu.

Pięć scenariuszy: dodatni, błędny pin ELF, niezgodny limit zadań, zmieniony pin
wejścia i brak odpowiedzi do terminu. Pierwsze dwie odmowy startu wymagają
zakończenia launchera z kodem 23 przed sprzątaniem; pozostałe obejmuje istniejący
nadzorca. Każdy scenariusz wymaga usunięcia swojej grupy oraz zebrania własnego
procesu. Dodatni wynik jest tylko niezaufanym tekstem po sprzątaniu; w odmowach
tekst musi być None, execution_allowed=false i certificate=false.

Przygotowany termin 20 s obejmuje start namespace i całą serię pięciu krótkich
prób, bez restartu pomiędzy exec a HTTP. Ostatni scenariusz ma dodatkowo wcześniej
ustalony krótszy termin 0,8 s wspólny dla jego startu i obserwacji. Osobne budżety
sprzątania istniejącego nadzorcy pozostają jawne. Otaczająca całą suitę delegacji
usługa CI ma Type=exec, ExitType=main, Restart=no, KillMode=control-group,
TimeoutStopSec=1, SendSIGKILL=yes i RuntimeMaxSec=120; ten limit obejmuje także
inne próby tego zadania, nie nadaje dodatkowego czasu ani prawa do późnego tekstu.
Odrębne trzy testy utraty głównego kontrolera nadal weryfikują zewnętrzny systemd.

To spójny prototyp wykonawczy w CI, nadal nie produkcyjny launcher ani API.
Nie potwierdza rzeczywistego modelu, licencji, autorstwa odpowiedzi lub pełnej
izolacji dowolnego wrogiego procesu. Zgodność semantyczna szkicu, prawdziwy Lean
oraz niezależny odbiór pozostają odrębne. Włączenie modelu, adaptera i uprawnień
nadal zablokowane; execution_allowed=false, certificate=false.


## Wewnętrzny kontroler przygotowanego startu — 11.12.2026

`backend/lean_local_launcher.py:run_prepared` jest wewnętrznym elementem
zaufanej usługi, bez wywołania z adaptera/API. Wymaga już przygotowanej izolacji
systemowej, dedykowanego jednowątkowego kontrolera Linux i zewnętrznego zarządcy
kończącego całą usługę. Nie tworzy namespace ani montowań i nie nadaje zgody
na uruchomienie modelu. Zaufany etap przygotowania dostarcza niezmienne bajty
opisu żądania i ich niezależny SHA oraz trzy pożyczone deskryptory: katalogu
magazynu, namespace hosta i namespace runtime. Deskryptory są duplikowane;
wywołujący zachowuje oryginały.

Opis ma najwyżej 256 KiB i dokładny schemat v1, bez dodatkowych pól: SHA profilu,
binarki, manifestu i pełnego wejścia, trzy ścieżki stałego planu, piny źródeł
oraz bibliotek, limit zadań, termin monotoniczny i ścieżkę/tożsamość usługi.
Nie akceptuje argv, env, shell, callbacku ani nieprzypiętych workerów. Parser
odrzuca duplikaty kluczy, nadmierną głębokość, niepełne typy/piny i niezgodne
wejście przed fork. Termin pochodzi z tego samego zegara monotonicznego hosta;
profil i outer_deadline mogą go tylko skrócić. Nie jest restartowany po exec
lub połączeniu. Błędne przygotowanie nie uprawnia do naprawienia go danymi modelu.

Kontroler sprawdza własne UID/GID, grupy, capabilities, NoNewPrivs i liczbę
wątków. Przypięta usługa musi istnieć pod cgroup system.slice, mieć zgodne
urządzenie/inode, zawierać kontroler dokładnie w client i być faktycznym
rodzicem delegacji. Członkostwo jest powtarzane po utworzeniu grupy, przed HTTP
i po obserwacji. **Nie potwierdza to KillMode, RuntimeMaxSec, konfiguracji
systemd ani autoryzacji**: ustawienia i ich ciągłe egzekwowanie nadal należą do
zaufanego zewnętrznego zarządcy. Próby CI oddzielnie sprawdzają mechanizm
zakończenia całej usługi po utracie głównego kontrolera.

Stałe dziecko w nowej sesji zamyka inne odziedziczone deskryptory, kieruje stdio
do /dev/null, trafia do prywatnej grupy RAM/CPU/pids i wywołuje wyłącznie
exec_pinned_ollama. Odmowa biegnie ograniczonym kanałem, którego zamknięcie
CLOEXEC i żywotność pidfd poprzedzają nieblokujące łączenie z ustalonym loopback.
Samo TCP nie poświadcza peer: przed żądaniem właściwy observe_response ponawia
wszystkie dotychczasowe kontrole PID/binarki/mapowań/namespace/magazynu/cgroup/
źródeł/gniazda i protokołu. Zakres kontrolera początkowo obejmuje tylko leader,
bez nieznanych procesów roboczych. Nie ma fallbacku do innego endpointu.

W każdej przejętej próbie wymagane są sprzątanie tej samej grupy oraz zebranie
własnego dziecka. Brak pidfd nie omija zebrania własnego, jeszcze nieodebranego
PID. Podmiana grupy, nieznana jej tożsamość lub niepotwierdzone sprzątanie
wycofują tekst; nie wolno zabijać innego celu. Tekst jest wycofywany również
przy błędzie zebrania dziecka po poprawnej obserwacji. Budżety sprzątania i
zbierania pochodzą z istniejącego nadzorcy i są odrębne od terminu żądania.
Operacje jądra nie są gwarancją czasu rzeczywistego; awaria kontrolera nadal
wymaga zarządcy. Wrogie zapisy, migracje i zmiany montowań pozostają wykluczone.

Próba supervised korzysta teraz z tego backendu i sześciu scenariuszy: dodatni,
zły pin ELF, zmieniony opis, zmienione wejście, podmieniona tożsamość usługi
i timeout. Bazowe dane próby są haszowane na hoście przed namespace, a pin
przekazywany odrębnie; celowe warianty ujemne tworzy wyłącznie zaufany fixture.
To stały ELF i syntetyczne dane, bez modelu. Kontrola pids przed exec pozostaje
w odrębnej istniejącej próbie natywnej. Niezależny odbiór i produkcyjne wejście
zarządcy nadal otwarte; model/adapter/API pozostają niewłączone,
execution_allowed=false, certificate=false.
