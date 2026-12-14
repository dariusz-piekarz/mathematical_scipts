# AP-13 — preview migracji i pakiet przekazania 04

Baza odniesienia d7562040b4159f1dc9e9eff4a8aae68cc9aa2031 (AP-12 scalony). AP-13 odebrany lokalnie R3/S3 10/10 na 6f94b4be566c2eaeb61267d2771c7e36b4518936; nie zmieniano tego źródła. ALG-16 donor 9a550408185710ac8361c158683d2cd7cbcfe3c4; nieaktywny preview ap13-migration-preview/ALG-16.tex.txt, blob 80260d8e18d356e6af76ad1a9ee2968e150d240b, commit c6bb26565102bd75a47d55905022567811b394dc.

Porównanie bloków proof/przyklad z donorem: 73 -> 63 etykiety, dokładnie 10 zaplanowanych przeniesiono; 34 -> 28 dowodów, 25 dosłownie identycznych i 3 różniące się wyłącznie odsyłaczami; 14 -> 13 przykładów, 11 identycznych i 2 różniące się wyłącznie odsyłaczami. Po normalizacji wyłącznie tych odsyłaczy 28/28 dowodów i 13/13 przykładów identycznych. Bez usuwania pozostałych argumentów, rysunków ani matematyki. Dodano przypomnienia definicji, addytywności i twierdzeń oraz kwalifikowane odsyłacze przed użyciem. Lokalny ref do przenoszonej etykiety w preview: 0. Zmiana kontekstu wymaga jeszcze celowanego potwierdzenia, nie powtórnego E3/DG-01.

## Importerzy i aliasy

Na przypiętej bazie sprawdzono 25/25 aktywnych rozdziałów ALG (11 tom I, 11 tom II, 3 tom III) oraz 12/12 AP. W partii 03 odczytano ALG-16/17/18; tutaj 22 pozostałe ALG i 12 AP. Oprócz 5 lokalnych odsyłaczy pozostających w ALG-16 oraz jednego przeniesionego razem z dowodem odnaleziono cztery kwalifikowane wystąpienia:
- ALG-17, blob 257c3866d21f16ccfe49d2858435dc97717d8c5e, w.561: ga:thm:proj-hilbert-polynomial;
- ALG-18, blob 9a1303d5795b1211279f6f327da18776f2b2b74d, w.376: ten sam cel;
- ALG-19, blob cf28b282a59d8fd69a521ee7f6c4c79951541b5b, w.778: ga:lem:proj-graded-prime-filtration;
- ALG-24, blob a882b4e434f2489d6eaab7e4a839c5bb09291572, w.813: ga:lem:proj-veronese-generation.
Brak trafień w AP i pozostałych 20 ALG. Pełny skan pozostałych książek i globalny resolver otwarte; jeden zbiorczy odczyt 37 plików przekroczył limit narzędzia, wykonano mniejsze partie.

Projekt 10 bezpośrednich kwalifikowanych aliasów w 2026-12-13-AP-13-alias-proposal-04.json, commit 4aa3c59, baza konfiguracji 1a6d9702c6478a412e478c818e7c89f065efbfb6: 3971 kwalifikowanych i 31 źródłowych, brak istniejących trafień do/ze wszystkich 10 etykiet w tablicach konfiguracji. Nie zmieniano konfiguracji produkcyjnej. Master AP af5a93b ma 12 wejść, master ALG II 6a14442 bez konieczności zmiany kolejności; generator manifestów 732c703 już obsługuje AP i ALG-II. Test migracyjny c25b3e2 ma testy do AP-12; dodać test 10 celów, nieobecności duplikatów i zachowania 63 etykiet. Master, katalog, oba manifesty, rejestry i archiwum z dokładnym starym blobem wymagają aktualizacji atomowej.

## Ograniczony pakiet przekazania — oczekuje na potwierdzenie

Plan ALG docs/pl/plan_geometrii_algebraicznej.md blob 81f4042cb8e264b80b7f283b1304d7f48a9bc7f7 zachowuje historyczne przydziały migracyjne tylko do wcześniejszych AP i wskazuje ALG-16 jako właściciela wielomianu Hilberta. Nie ma jawnego przekazania AP-13. Proponowany ograniczony zakres: przeniesienie dokładnie 10 jednostek z ALG-16, niezbędne przypomnienia i odsyłacze w ALG-16, cztery kwalifikowane odsyłacze w ALG-17/18/19/24 (bez ingerencji w ich matematykę), archiwum, aliasy, metadane, testy i CI. Pozostałe przydziały zachować. Przed aktywacją odświeżyć bloby i uzgodnić ewentualnych innych importerów; nie przyznawać sobie nieograniczonego prawa do ALG.

Żadnej zmiany aktywnych źródeł, statusów, CI/PDF/resolvera. Następnie uzyskać potwierdzenie ograniczonego przekazania, rozliczyć globalnych importerów i kontekst preview, utworzyć atomowego kandydata z aktualnej ITER6. Bez powtarzania odebranej matematyki AP-13.
