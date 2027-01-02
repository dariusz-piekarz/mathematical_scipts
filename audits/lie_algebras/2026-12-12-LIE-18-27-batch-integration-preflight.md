# LIE-18–27 — zbiorcze przygotowanie integracyjne (12.12.2026)

Właściciel zakresu: LIE-owner (kontynuacja przydziału w planie). Migawka odczytu 9cb3ebd09e3757e290f4b21521e6da5ceecb6519, drzewo 68e177d2d68e2f496fa1aa739e39497cd03c7916, 8003 wpisy bez obcięcia. Ponowna kontrola drzewa na b9ba31bffa9270aa44db16628eed42379d53f0f2: 10/10 źródeł, plan, entry point, preambuła i workflow bez zmian. AGENTS odczytany; pobrano standardy DG-01, terminologii, CI, E3, plan globalny, instrukcje pilotażu i rejestry. Odczyt przez API bez checkoutu i bez uruchamiania repozytoryjnych CLI. Nie ponawiano odbiorów matematycznych.

## Szkice, graf i rejestry

| LIE | Blob | label | proof | ref/eqref/atlasref/pageref | Zależności szkicowe (cele jawnych ref) |
|---|---|---:|---:|---:|---|
|18|9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a|15|9|42|—|
|19|cd88310719b98fd2386f6784a38ce08e8b934d7b|17|9|50|—|
|20|874dc9a53b47c5ff7da00e20798862e61823222a|23|17|91|19|
|21|30750381649f75e60a4021df88bd50b8494d25b1|14|12|53|18,20|
|22|3581d3b675c49809f6590b6f228e3fc5ba1f09fe|23|17|63|—|
|23|6c246c658e8882623793daf84f165ef25b3be5c5|20|18|71|22|
|24|3734c30e487ae00a694d1b50faf1248debc34ab4|34|19|65|18|
|25|ea3399199936356d087948cc7cd398e89395a12d|45|30|113|24|
|26|14e272903e489cd17c496f6e70ac4f75dfcd7bfa|40|20|117|19,20,24,25|
|27|529363acdb346e009dc490e226074c33fd4d2047|56|50|286|18,19|

287/287 unikatowych etykiet, wszystkie z prefiksem lie:; 201 środowisk proof, 951 wystąpień skanowanych poleceń, w tym 9 atlasref. Skan leksykalny po pominięciu komentarzy (nie pełny parser TeX). Odczytano 17/17 aktywnych źródeł LIE: żadna etykieta nie ma prefiksu lie:, więc nie ma kolizji nowych etykiet z nimi. 12 krawędzi grafu jawnych odsyłaczy między szkicami, wszystkie od późniejszego rozdziału do wcześniejszego; kolejność 18–27 zachować. To nie jest pełna kontrola zależności logicznych ani globalnego resolvera. 10/10 reviewed_blob w global_detail_audit.json drafts zgodne z aktualnymi szkicami. Rejestry example_detail_audit.json i audit_registry.json nie mają wpisów tych szkiców; nie nadano statusów. Katalog książek, manifest i entry point zawierają 17 rozdziałów.

## Archiwa

Skan słów kluczowych w treści 88/88 plików TeX pod sources/pl (porównanie 88 blobów z drzewem). Szukano m.in. PBW, BGG, Chevalley/Eilenberg, Whitehead, Levi, Ado, Kac/Moody, Virasoro, Verma, Bruhat, Szapowałow, Jantzen, wolnej algebry Liego i uniwersalnej algebry obwiedniej. Nie jest to dowód semantycznego braku duplikacji ani pełny skan historii Git, shared lub wszystkich aktywnych źródeł. Znaczący wynik: sources/pl/algebraic_topology_candidate/32-wymierna-teoria-homotopii.tex, def:at-rat-free-lie, fact:at-rat-quillen-model, lem:at-rat-one-lie-generator; sprawdzono też aktywne AT-32 (e2cdf7f63efe65a10c48575f8749165a9555afc1). Gradacja znakowa i różniczka w AT różnią się od zwykłej gradacji algebry Liego w LIE-24; CE z różniczką w modelowaniu Quillena nie jest po prostu zwykłym kompleksem LIE-19. Nie przenosić i nie scalać bez osobnego uzgodnienia. Inne trafienia obejmują Whiteheada w topologii, Eilenberga–Zilbera, Feynmana–Kaca i Bernsteina–von Misesa. Wymaga dalszego globalnego sprawdzenia właścicieli i odsyłaczy przychodzących; nie stwierdzono podstaw do usuwania archiwów.

## Importy i CI

15/15 różnych zwykłych celów AL odnaleziono po etykietach w LA-01,10,11,14,15. Dwa dodatkowe cele atlasref w LA-10 i jeden w LA-11 istnieją. Zwykłe cele AA: aa:tw:tensor-universal w AA-18, aa:def:nc-free-associative w AA-15. Dziewięć kwalifikowanych celów atlasref znaleziono w źródłach TOP-03 (AT-03), TR-03, TG-10 (2), LA-10 (2), LA-11, AA-13 i KAT-22. AA-13 jest rzeczywistym właścicielem w tej migawce; przyszła migracja AP wymaga uzgodnienia aliasu. Nie zalicza to produkcyjnego resolvera.

books/pl/lie_algebras.tex i application/config/preambles/LIE.tex mają tylko externaldocument{representation_theory}; brak samodzielnej definicji atlasref. Do samodzielnej książki LIE potrzebne externaldocument{abstract_algebra}, externaldocument{linear_algebra} i providecommand atlasref zgodne z aktualnym standardem (jak w AL). Zachować TR. Importy i aktualność preambuły uzgodnić z centralnym właścicielem; generator.py usuwa źródłowe externaldocument z szablonu, sam dodaje providecommand atlasref i generuje prefiksowane importy wybranych modułów, więc makro Atlasu jest już obsługiwane; zweryfikować eksport wykonawczo, nie powielać mechanizmu. latex_parser.py rozpoznaje LIE i atlasref, build_database indeksuje rekursywnie przekazany katalog, a audit_topology_resolver.py używa chapters/pl. Statyczny odczyt tych miejsc nie zastępuje testu importu. tools/audit_chapter_dependencies.py porównuje katalog z entry point i plikami oraz skanuje aktywne, wspólne i książkowe źródła. Nie wykonano CLI.

aa-tg-validation.yml (e6b9636d0eacc3f7078bb33697da67cd8e43fcf2): kompiluje AA/TG/DA/TR/LIE do stabilizacji aux/toc (maks. 8 obiegów), kontroluje logi i publikuje PDF. Nie kompiluje AL. Propozycja techniczna do uzgodnienia: dodać AL do kompilacji, sprawdzania stabilności i logów (sprawdzić też komplet zależności AL), do manifest checks oraz artefaktów; zachować wszystkie dotychczasowe bramki i testy. Sprawdzić routing zmian AL oraz aktywacji LIE, skorzystać z workflow_dispatch albo osobnego znacznika zgodnego z CI_ZADANIA_ODBIORU. algebra-books-manifests.yml i generator manifestów już obsługują LIE; aktualizacja danych po dołączeniu 10 rozdziałów. Bez zmian wspólnego workflow w tej partii.

## Punkt wznowienia

Wszystkie 10 szkiców pozostają nieaktywne. Nie zmieniano źródeł, rejestrów formalnych ani statusów matematycznych; nie uruchamiano CI/PDF. Najpierw uzgodnić z centralnym właścicielem konfigurację AA/AL i zakres CI, domknąć skan globalny etykiet i importerów, aktualnych odsyłaczy przychodzących oraz właścicieli; następnie przygotować atomowe przeniesienie 10 blobów, aktualizację katalogu, entry point, manifestu, preambuły, rejestrów i metadanych. Po zmianie sprawdzić właściwy resolver, testy, CI i PDF. P2 otwarte; bez fikcyjnego zaliczenia CLI. Zachować wszystkie udokumentowane odczyty na zgodnych wejściach.
