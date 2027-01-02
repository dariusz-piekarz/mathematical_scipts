# AZ2-03 — przygotowanie materiałowe i szkic (28.12.2026)

Właściciel `AZ2-owner`, wyłącznie zakres `drafts/pl/complex_analysis_ii/03-nakrycia-monodromia-i-powierzchnie-funkcji-wielowartosciowych.tex`, ten raport i lokalny plan `docs/pl/plan_analizy_zespolonej_ii.md`. Baza rozpoznania `01e1f91711e544bcc3ebfc2e9c16e234215c0a36`; rodzic zapisu `c6979a561380704237072aa0f1ff4e519a10ebbb`. Bez modyfikacji AZ2-01/02, wspólnych rejestrów, katalogu, preambuł i parsera.

## Rozpoznanie pokrycia

- Plan AZ II (blob `d9ba8a30d4f7110d32ea0c9150010e340ef4068e`) zatwierdza przygotowany zakres. W aktualnym drzewie brak aktywnego lub roboczego AZ2-03. W historycznym drzewie `az1-integration-2026-12-08` (`4464cf9cc1fad2c7545b73e0989e438f362168c0`) odnaleziono plan `53950fd0eb4f924255377af4437ed0a135350b86`, nie odnaleziono źródła AZ1-52; nie ma materiału do przeniesienia 1:1.
- AT-04: istnieją definicja nakrycia, podnoszenie dróg i homotopii, konstrukcja z klas dróg, kryterium podnoszenia, grupa podstawowa okręgu, pośrednie nakrycia. Kanoniczny identyfikator resolvera **TOP-04**, nazwa skryptu AT. Nie powtarzamy topologicznych dowodów. Nowy zakres to przeniesienie atlasu, przeliczalność grupy podstawowej powierzchni, automorfizmy holomorficzne, transport i realizacja skończonych danych monodromii.
- AZ1-32: istnieje pełna płaska teoria kiełków, kontynuacji i twierdzenie o monodromii. Nowa konstrukcja przestrzeni kiełków (Hausdorffa, brak przeliczalnej bazy całej przestrzeni), osiągalnej składowej i kanonicznej funkcji wartości; kryterium nakrycia za pomocą już odebranego płaskiego twierdzenia.
- AZ1-03/07: istnieją wykładnicza, gałęzie logarytmu i własności indeksu. Nowy zakres to konkretne powierzchnie, transport na włóknie, grupy automorfizmów oraz uzupełnienie modelu potęgowego. AZ1-07 odczytano jako kontekst (blob `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`), bez nowego odsyłacza: generator pętli rozliczony przez AT-04.
- AZ1-09: istnieją lokalna postać potęgowa i zasada identyczności (blob `a4d65eb2a4b36b2d7c34be313b291b8da818c559`), tutaj używane przez AZ2-02. Nie odtwarzamy płaskich dowodów.
- AZ2-01/02: przyjmujemy definicje powierzchni, maksymalnego atlasu, krotności, właściwości, lokalne modele i stopień. Dopiero tutaj powstaje uzupełnienie skończonego nakrycia i twierdzenie o realizacji rozgałęzionej; wzór Riemanna–Hurwitza pozostaje w AZ2-04; nie twierdzimy algebraiczności.

## Wejścia i kontrakty

| Właściciel | Blob wejścia | Bezpośrednie cele kwalifikowane |
|---|---|---|
| AZ2-01 | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | `az2:def:riemann-surface`, `az2:prop:maximal-atlas` |
| AZ2-02 | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | `az2:thm:local-power-form`, `az2:def:local-multiplicity`, `az2:def:proper-map`, `az2:def:degree`, `az2:thm:constant-degree`, `az2:cor:regular-fibers`, `az2:thm:identity-principle` |
| TOP-04 | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | `def:nakrycie`, `thm:podnoszenie-nakrycie`, `thm:uniwersalne-nakrycie`, `thm:kryterium-podnoszenia`, `thm:pi1-okragu` |
| AZ1-32 | `abfa9578f951373863ff1da15a8992cc4c457990` | `az1:def:holomorphic-germ`, `az1:def:continuation-along-path`, `az1:thm:monodromy` |
| AZ1-03 | `6a7235de1819226b60878f91af8cbda40b2aefe2` | `ma2:thm:log-branches`, `ma2:thm:log-derivative`, `ma2:thm:complex-exp` |
| AM1-19 | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | `ma1:cor:complex-nth-roots` |

Cztery rejestry odczytane według dokładnych ścieżek: 
- `catalog/audit_registry.json` — `c14efa782ed4045dd658a9874639cf51fe4db996`
- `catalog/example_detail_audit.json` — `3dae9a7df8b8e54d6125c5dc513690476a794cba`
- `catalog/global_detail_audit.json` — `510062f6b8f9d2eba420e087b6141416ae907bc7`
- `catalog/global_library_inventory.json` — `4a722b476acf7c62ebc217e6d657a20a0137cd54`

AZ2-01/02 są nadal kandydatami poza aktywnym katalogiem, merytorycznie odebranymi na wskazanych blobach według planu lokalnego; odbiory centralne otwarte. TOP-04, AZ1-03 i AZ1-32 mają zgodne merytoryczne rekordy E3/DG-01 na bieżących blobach oraz właściwe CI/PDF; TOP-04 S in_progress, R unknown; nie nadano nowych statusów. AM1-19 ma bieżące CI/PDF/S na blobie `dde8ad26b80227af2527d142bc1c42bb00f629a4`, E3/DG-01 formalnie na starszym `86d78d009448c7fd734a7bd1c85c22112aa5c95a`; użyty kontrakt o pierwiastkach na bieżącym blobie odczytano, zgodność używanego materiału rozliczona już przy AZ2-02; nie awansowano statusów AM1-19. Inwentaryzacja nie jest dowodem formalnego odbioru.

## Szkic przygotowawczy

Blob `e7a8145cd1d5666b7b4c62f9a0bbddb8851297f2`: 913 wierszy, 5 sekcji, 6 definicji, 5 twierdzeń, 4 stwierdzenia, 1 wniosek, 10 dowodów, 3 przykłady (logarytm, pierwiastek, przeszkoda biegunowa w kontynuacji). Zakres:
1. Przeniesienie struktury zespolonej i warunki topologiczne, nakrycie uniwersalne, grupa automorfizmów.
2. Transport wzdłuż drogi (konwencja najpierw lewa droga), homomorfizm przez transport odwrotnej pętli, warunek przechodniości, konstrukcja ilorazu i jednoznaczność realizacji.
3. Właściwe nakrycia rozgałęzione, usunięcie wartości krytycznych, cykle transportu nad przebitym kołem, dodanie punktu do każdej składowej, dowody własności Hausdorffa, drugiego aksjomatu przeliczalności, właściwości, stopnia i jednoznaczności; realizacja Riemanna w wersji topologiczno-analitycznej.
4. Modele logarytmu i pierwiastka, rzeczywiste podniesienia pętli, brak globalnych gałęzi (pierwiastek: n>1), przypadek n=1, automorfizmy i uzupełnienie nad zerem.
5. Przestrzeń wszystkich kiełków, osiągalna składowa, przeliczalność przez skończone łańcuchy otoczeń, lokalny biholomorfizm, funkcja wartości, kryterium nakrycia i przykład 1/z.

Wstępna kontrola statyczna: 25/25 etykiet unikatowych, 12/12 lokalnych i 25/25 kwalifikowanych wystąpień (21 różnych celów) jednoznacznie w źródłach przypiętych powyżej. Parser lexical-0.2: 59 segmentów, pełne pokrycie 39732/39732 znaków, self-test 21/21, 0 diagnostyk. Obie kontrole terminologiczne na kopii roboczej pod ścieżką chapters/pl: 1 plik, 0 naruszeń. Nie jest to jeszcze audyt merytoryczny, wykonawczy resolver ani formalny odbiór techniczny. Nie uruchomiono CI ani kompilacji PDF; centralna blokada AZ2 (mapowanie identyfikatorów kategorii, polskie środowisko TeX i routing) pozostaje z poprzednich etapów. Nie ma nowych ilustracji ani zmian aktywnego katalogu.

## Wznowienie

Następnie pierwszy pełny odczyt matematyczny AZ2-03 (wszystkie 5 sekcji, 10 dowodów, 3 przykłady), zwłaszcza orientacja działania monodromii i zgodność ilorazu, warunki uzupełnienia i jednoznaczność, wyczerpanie włókien, przeliczalność składowej kiełków. Dalej stabilizacja zgodnie z obecnym trybem, wspólny E3/DG-01 i DK-01; nie ponawiać odebranych zakresów AZ2-01/02. 
Uzgodnienie zapisu `01e1f91711e544bcc3ebfc2e9c16e234215c0a36` → `c6979a561380704237072aa0f1ff4e519a10ebbb`: 6 równoległych commitów DT i DG/TD4 (21 zmienionych ścieżek, żadna nie koliduje z AZ2, jego wejściami, planem, rejestrami, parserem i walidatorami). Zachowano wszystkie zmiany.

Dalsze uzgodnienie przed zapisem: `c6979a561380704237072aa0f1ff4e519a10ebbb` → `f4d0273812d126981cd76664fedc43fb278e826c`, jeden równoległy commit DT-12–13, bez kolizji z wejściami i zakresem AZ2-03. Pierwsza aktualizacja gałęzi odrzucona, nie wymuszono zapisu; zachowano wszystkie zmiany. Rzeczywisty rodzic zapisu `f4d0273812d126981cd76664fedc43fb278e826c`.
