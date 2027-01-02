# AZ1-29 — druga stabilizacja, partia 2: sekcja 3, część 1

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Przypięty commit bcda0086f7f31daeb7cc02dfd841c4ff4d3349b2, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob 81efe0826139ec9f8112a9b6bcc4b476bf02b4e8. Odrębny drugi odczyt wierszy 794–1283, 9 jednostek, 6 dowodów i tekst ciągły. Zakres bajtowo identyczny z pierwszym odczytem na 59879a58a8c2fc5baa05437019d0bcc8f429b5e9. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan i zgodne bloby standardów i rejestrów.

| Jednostka | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|
| az1:def:crosscut | PASS | PASS | Ciągła iniekcja na zwartym przedziale, wnętrze w obszarze, dwa różne końce na brzegu, domknięcie i względna domkniętość, niezależność końców od parametryzacji. |
| az1:lem:prime-radial-limits | PASS | PASS | Skończoność energii przez rzeczywisty jakobian, nierówność radialna z 1<=2r, kryterium Cauchy'ego i wykluczenie granicy we wnętrzu. Dodatnia funkcja harmoniczna log(M/|f-p|), średnia, Fatou, mierzalność podzbiorów zbioru zerowego i okresowość. |
| az1:lem:prime-small-preimages | PASS | PASS | Podciąg par o dodatniej odległości, granice różnych końców na okręgu, jednolita kontrola obrazów, spójność rzutów i dwa ustalone łuki rozdzielone od końców; wybór jednego łuku na podciągu daje dodatnią miarę radialnego włókna, sprzeczność. |
| az1:lem:prime-crosscut-preimage | PASS | PASS | Zstępujące zwarte domknięcia ogonów i zanik średnic, opuszczenie zwartych dysków, granice końców na okręgu. Dwie krzywe o tym samym końcu w dysku mają równe granice obrazów przez wybór punktów na wspólnych małych okręgach; parametry dążą do zera przez dodatnie minimum na [delta,1]. Różnowartościowość i rozłączność domknięć. |
| az1:lem:crosscut-separation | PASS* | PASS | Przeniesienie do dysku przez Riemanna i poprzedni lemat; dwie krzywe Jordana, ograniczone składowe we wnętrzu dysku i ich rozłączność, suma z przekrojem względnie domknięta. Lokalny model prostokąta biegunowego przez Schoenfliesa zapewnia otwartość w każdym punkcie przekroju i pokrycie dysku. Względne brzegi przenoszone przez homeomorfizm. |
| az1:def:null-chain | PASS | PASS | Jednoznaczność wyboru składowej nie zawierającej a, rozłączne domknięcia kolejnych przekrojów, zstępujące odcięte obszary i średnice przekrojów (nie obszarów). |
| az1:lem:prime-chain-escapes | PASS | PASS | Pusty K osobno, skończone pokrycie i drogi od a dają zwarty spójny L, dodatnia odległość od dopełnienia, małe przekroje nie przecinają L, otwarta składowa zawierająca a nie przecina domknięcia V_n. |
| az1:def:prime-end | PASS | PASS | Zbiór łańcuchów jako podzbiór potęgi zbioru potęgowego, dwa niezależne indeksy współkońcowości dla każdego m, klasa równoważności przy ustalonym a. |
| az1:lem:prime-chain-equivalence | PASS | PASS | Zwrotność, symetria, obie inkluzje przechodniości ze złożenia współkońcowości; rosnący podciąg pod warunkiem bycia łańcuchem, ogon zachowuje wszystkie warunki definicji. |

* Lokalny PASS przy jawnie przyjętym twierdzeniu Jordana–Schoenfliesa. Kwerenda właściciela wyniku i archiwów otwarta. Bez nowych defektów i bez zmian źródła.

## Zależności i kontrola statyczna
7 wystąpień atlasref do 7 celów, bloby zgodne z pierwszym odczytem: AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb (multiple-change, multiple-polar, multiple-tonelli), AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf (harmonic-log-modulus, harmonic-mean-value), ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b (fatou), AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271 (riemann-mapping). 10 lokalnych ref do 8 celów; small-boundary-arcs i jordan-closed-disk-model odebrane w poprzedniej partii drugiej stabilizacji na tym samym blobie. Cały rozdział: 50 unikatowych etykiet, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Ręczny odczyt API, bez checkoutu i produkcyjnego resolvera. CI/PDF nie uruchamiano.

## Punkt wznowienia
Pierwsza stabilizacja 44/44 jednostek, 35/35 dowodów. Druga stabilizacja 19/44 jednostek, 15/35 dowodów, 2/5 pełnych sekcji i pierwsza partia sekcji 3. Następnie druga stabilizacja sekcji 3, część 2 (od az1:def:prime-end-impression do az1:lem:prime-end-basepoint włącznie, 6 jednostek, 4 dowody). Sceptyczny odbiór, kwerenda archiwalna, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
