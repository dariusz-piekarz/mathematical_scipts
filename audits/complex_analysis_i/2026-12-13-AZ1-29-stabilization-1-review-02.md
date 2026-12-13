# AZ1-29 — pierwsza stabilizacja, partia 2: sekcja 3, część 1

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Przypięty commit 59879a58a8c2fc5baa05437019d0bcc8f429b5e9, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob fc102c20998ce0b7408077fa4008fea15b5f1ce0. Wiersze 794–1283, 9 jednostek, 6 dowodów i tekst ciągły. Porównanie z 275da8f886c1f2cd767a92e50223191c8aa1798d: cały zakres identyczny bajtowo z zakresem po audycie naprawczym. Odczyt AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), aktualny plan, zgodne bloby standardów, inwentaryzacji i rejestrów.

| Jednostka | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| az1:def:crosscut | PASS | PASS | Ciągła iniekcja na domkniętym przedziale; końce różne i należące do brzegu, domknięcie obrazu, względna domkniętość w Omega, niezależność końców od parametryzacji. |
| az1:lem:prime-radial-limits | PASS | PASS | Jakobian rzeczywisty, skończona całka pola, Tonelli i 1<=2r, radialne kryterium Cauchy'ego; granica nie może należeć do wnętrza. Harmoniczność logarytmu modułu, średnia dla ciągłej funkcji na okręgu (całki Riemanna i Lebesgue'a zgodne), Fatou, zerowość włókien i zupełność miary. |
| az1:lem:prime-small-preimages | PASS | PASS | Podciąg par odległych, zwartość domknięć, wspólna granica obrazów na brzegu, spójność rzutów radialnych, dwa ustalone łuki i stabilność ich położenia wobec zbieżnych końców, wybór jednego łuku na podciągu, sprzeczność z radialnym włóknem miary zero. |
| az1:lem:prime-crosscut-preimage | PASS | PASS | Zstępujące zbiory o małych średnicach, opuszczanie zwartych poddysków, istnienie i jednoznaczność końców na okręgu, wspólny punkt okręgu dla dwóch łuków daje wspólną granicę obrazów przez wybór punktów na małych łukach o tych samych promieniach; rozłączność końców i domknięć. |
| az1:lem:crosscut-separation | PASS* | PASS | Riemann, dwie krzywe Jordana, ograniczone składowe wewnątrz dysku, rozłączność, względna domkniętość sumy z przekrojem; lokalny prostokąt biegunowy w modelu Schoenfliesa, otwartość sumy, spójność dysku, przeniesienie względnych brzegów. |
| az1:def:null-chain | PASS | PASS | Istnienie i jednoznaczność składowej nie zawierającej a, warunki dla sąsiednich domknięć i zstępowania, średnice przekrojów zamiast średnic odciętych obszarów. |
| az1:lem:prime-chain-escapes | PASS | PASS | Skończone pokrycie K, drogi od a, zwarty spójny L, dodatnia odległość od dopełnienia, małe przekroje omijają L; otwarta składowa zawierająca a jest rozłączna również z domknięciem V_n. |
| az1:def:prime-end | PASS | PASS | Zbiór wszystkich łańcuchów, obustronna współkońcowość z j,k zależnymi od m, iloraz względem relacji uzasadnionej w następnym lemacie. |
| az1:lem:prime-chain-equivalence | PASS | PASS | Zwrotność i symetria, obie inkluzje w przechodniości; warunkowy podciąg będący łańcuchem i równoważność każdego ogona bez utożsamiania indeksów. |

* Lokalny PASS przy jawnie przyjętym twierdzeniu Jordana–Schoenfliesa, którego właściciel i kwerenda archiwalna pozostają otwarte. Brak nowych defektów wymagających zmiany źródła; bez zmian źródła.

## Zależności i kontrola statyczna
7/7 wystąpień atlasref do 7 celów, rzeczywiste kontrakty i 4/4 bloby zgodne z raportem naprawczym 02:
- AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb: ma2:thm:multiple-change, ma2:eq:multiple-polar, ma2:thm:multiple-tonelli.
- AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf: az1:cor:harmonic-log-modulus, az1:thm:harmonic-mean-value.
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b: thm:fatou.
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: az1:thm:riemann-mapping.
Lokalne zależności small-boundary-arcs i jordan-closed-disk-model odebrane w poprzedniej partii stabilizacji na tym samym blobie. Cały rozdział: 50 etykiet unikatowych, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Ręczny odczyt przez API, nie produkcyjny resolver; bez checkoutu i CI/PDF.

## Punkt wznowienia
Pierwsza stabilizacja 19/44 jednostek, 15/35 dowodów, 2/5 pełnych sekcji i pierwsza partia sekcji 3. Następnie sekcja 3, partia 2 (od az1:def:prime-end-impression do az1:lem:prime-end-basepoint włącznie, 6 jednostek, 4 dowody). Druga stabilizacja, sceptyczny odbiór, kwerenda archiwalna, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
