# AT-00–36 — domknięcie S w zakresie AT, odroczenie DG (15.12.2026)

Decyzja użytkownika: wydzielić DG jako osobną, odroczoną kampanię, zob. [#77](https://github.com/dariusz-piekarz/mathematical_scipts/issues/77). Zakres tego odbioru to AT wraz z już udokumentowanymi rzeczywistymi zależnościami; odroczona jest redakcja po stronie DG i wspólne rozliczenie właścicielskie, nie matematyczna ważność odsyłaczy. Nie jest to pełny odbiór międzytomowy AT/DG ani odbiór DG.

## Przeniesienie dowodów

Przypięta baza b9bd1f5010bb7bda6b58cf09aa61435d3f1bba0c; porównanie od b8426a2a235242fc8cc502b0acf147c7ff3a1694: 15 commitów naprzód, zero zmian aktywnych źródeł AT/DG, wspólnych TeX i źródeł wcześniejszych zależności; zmiany poza planem i grafem AT dotyczą AZ I, RTPC oraz wspólnych katalogów/rejestrów. Nie ponawiano odczytu matematyki. Porównanie całych uporządkowanych rekordów AT między tymi migawkami: katalog 37/37, audit_registry 37/37, example_detail_audit 37/37, global_detail_audit 37/37, global_library_inventory 37/37; łącznie 185/185 identycznych rekordów. Aktualne bloby odpowiednio f1a0f1abf5d6d32024e86a042c319b49acfe56c0, a220d41774f233024c61b6f5596f98633edfcb05, f54e8763262c2e836eae9c3559c343f1cf01f9ac, e68d2775d3aa2c9c7a953fad68d4dfc55d248abb, d52153dd897ae4bc127f09468cb37c1b4db77e04. Zachować udokumentowane 37/37 CI/PDF/E3/DG-01 oraz 287/287 zapisanych relacji rozdziałowych. Źródłowy plan 4f6d619be5e6555976054a3f0f3a6407e1bcc878 zawiera końcowy odbiór i otwartą decyzję DG. Nie nadajemy R/J/O.

## Delta grafu

Graf 2026-12-15-AT-critical-proof-dependency-extension-36.json (przed korektą b59a90582460cf28997167631df668e51bea2050) zawierał 218 wpisów węzłowych, ale 217 różnych węzłów: powtórzenie AT-06 lem:hep-cw. Obie krawędzie do tego węzła (AT-06, AT-13) zachowano. Usunięto wyłącznie powtórzony wpis w nodes i poprawiono validation.unique_nodes na 217. Po korekcie blob 0c0fd8d3f801b5ab432085c8819ed93c3558cc04, commit bf0b820d912f218df13b6c6b8265c3aaf3331dcb: 217 różnych węzłów, 221 identycznych krawędzi, 221 świadectw, 0 cykli, 0 brakujących końców, 0 duplikatów krawędzi. Kolejność prerequisites_first_order (217 unikatowych wpisów) zachowana. 41 pinów rozdziałowych i trzy piny wspólnych modułów zachowane. Graf pozostaje udokumentowanym grafem krytycznym, nie twierdzeniem o wyczerpaniu wszystkich zależności niejawnych.

## Odroczona granica

15 relacji AT→DG (10 bezpośrednich dowodowych, 1 fragment dowodu, 1 wynik zewnętrzny, 2 konteksty historyczne i 1 kontekst), 1 wewnętrzna DG→DG — wszystkie zachowane. Odroczono uzgodnienie właścicieli DG-06–10/17 vs AT-03–06/09/11 i redakcję powtórzenia Künnetha w DG-17:2616–2633 na blobie 11e21d14486676e9f61a332fdf096daf7a652231. Docelowo TOP-08::thm:at-kunneth-cohom-field z warunkiem skończoności wymiarów homologii. Nie zmieniano DG, nie usuwano teorii ani zależności. Wznowienie wyłącznie na osobne polecenie użytkownika.

## Decyzja

Odbiór lokalnego zakresu S AT-00–36: zakończony, z zachowaniem wcześniejszych dowodów i jawnym odroczeniem właścicielskim DG. Pełny S w rozumieniu AGENTS §7 (w tym nierozliczona redakcja międzytomowa) pozostaje otwarty w #77; nie wolno utożsamiać lokalnego wyniku z bezwarunkowym globalnym PASS. W centralnym rejestrze zachować odrębność wyniku lokalnego i pełnego S: status in_progress z dowodem zakończonego zakresu AT, nie pass bez kwalifikacji. Nie otwierać ponownie prac AT tylko dla oczekiwania na DG. Nie uruchomiono CI/PDF, resolvera ani E3/DG-01, nie zmieniono źródeł TeX ani kontraktu routingu. Techniczne rozdzielenie wspólnych workflow należy do koordynatora; rzeczywiste wymagane bramki nie są pomijane.
