# LIE-26 — kontrola integracyjna i LIE-27 — przegląd materiałowy (10.12.2026)

Właściciel LIE-owner. Migawka odczytu 2e83e2628ee32f0c783b48c55d0296852187fb4c. Zakończone merytorycznie 26/27 rozdziałów; aktywne 17/27. Bez ponawiania dowodów na zgodnych blobach.

## Gotowość LIE-18–26

| Rozdział | Aktualny blob zgodny z dowodem odbioru | Bezpośrednie odsyłacze do innych szkiców LIE |
|---|---|---|
| 18 | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | — |
| 19 | cd88310719b98fd2386f6784a38ce08e8b934d7b | — |
| 20 | 874dc9a53b47c5ff7da00e20798862e61823222a | 19 |
| 21 | 30750381649f75e60a4021df88bd50b8494d25b1 | 18, 20 |
| 22 | 3581d3b675c49809f6590b6f228e3fc5ba1f09fe | — |
| 23 | 6c246c658e8882623793daf84f165ef25b3be5c5 | 22 |
| 24 | 3734c30e487ae00a694d1b50faf1248debc34ab4 | 18 |
| 25 | ea3399199936356d087948cc7cd398e89395a12d | 24 |
| 26 | 14e272903e489cd17c496f6e70ac4f75dfcd7bfa | 19, 20, 24, 25 |

9/9 zgodnych źródeł; 231 unikatowych etykiet w dziewięciu szkicach, bez kolizji wzajemnych i bez odsyłaczy ref/eqref do późniejszych szkiców. Dla LIE-26 osobno 11/11 zależności zgodnych z raportem sceptycznym 03, 66 celów ref/eqref i dwa kwalifikowane odsyłacze LA-10. Dowody pokrycia z 2+1 zachowane, nie otwierano ich ponownie. Zaktualizowano wyłącznie DG-01 drafts dla LIE-26: in_progress, baseline_blob jako pierwszy rejestrowany blob szkicu, reviewed_blob aktualny, dowód 2+1 i R3/S3, brak przykładów. Formalny DG-01/E3 nie nadany. Pozostałe wpisy rejestru zachowane dokładnie semantycznie.

Entry point books/pl/lie_algebras.tex c8246932f4b9c279479c617ba08bbac48d0c4238 nadal 17 rozdziałów, z externaldocument representation_theory; manifest catalog/lie_algebras_manifest.json 581cd08584d40df070b7ebdc883b67c2bfb8c575 nadal aktywny zakres. Nie można aktywować samego LIE-26 przed jego zależnościami szkicowymi 19,20,24,25. Kolejność numerowa 18–26 jest zgodna z kontrolowanym grafem odsyłaczy. Uzgodnienie importów AA/AL (w tym LA-10 w LIE-26), kompilacji AL i workflow aa-tg-validation z właścicielem infrastruktury nadal otwarte. Nie zmieniano entry point, manifestu, workflow ani źródeł; nie uruchamiano CI raportowego. Kontrola odsyłaczy między szkicami nie zastępuje produkcyjnego resolvera ani sprawdzenia pełnego grafu zależności i etykiet po przeniesieniu.

## LIE-27 — uzgodniony zakres

Plan lokalny: „Kategoria O, rezolucje BGG, dalsza teoria reprezentacji”; zależności 10–18,19. Celowany odczyt 8 aktywnych rozdziałów 10–17 i dwóch szkiców 18–19 (sekcje, etykiety, słowa kluczowe BGG, Bernstein, Gelfand, Bruhat, kategoria O, charakter centralny) nie wykazał istniejącego właściciela właściwej kategorii O ani rezolucji BGG w tym zakresie. Pełne przeszukanie pozostałych aktywnych i archiwalnych źródeł pozostaje otwarte; drzewo repo bez ścieżki LIE-27 lub nazw BGG/category-o nie dowodzi braku treści w monolitach. Przed tworzeniem konkretnego wyniku sprawdzić jego właściciela w archiwach i pozostałych źródłach. Bez nadania statusu rozdziału.

Właściciele istniejących wyników, których nie powielać:
- LIE-10: aa:def:lie-module-weight, aa:lem:lie-highest-cyclic, aa:tw:lie-highest-uniqueness; kontrolować zakres skończonego wymiaru, nie stosować do dowolnych obiektów O bez uzasadnienia.
- LIE-11 i 15: aa:def:lie-casimir, aa:lem:weyl-casimir-eigenvalue; zweryfikować hipotezy przed użyciem w nieskończonym wymiarze.
- LIE-12: aa:tw:verma-universal, aa:lem:verma-simple-quotient, aa:tw:lie-highest-classification; zachować istniejących właścicieli, nie utożsamiać klasyfikacji skończenie wymiarowej z klasyfikacją prostych O.
- LIE-13–17: charaktery formalne, rho i długość Weyla (aa:lem:weyl-rho), mianownik i wzór charakterów Weyla, funkcja partycji Kostanta. Dla nieskończonego nośnika potrzebny jawnie określony zakres formalnych sum i uzasadnienie mnożenia; nie zakładać, że pierścień grupowy skończonych sum zawiera charaktery Verma.
- LIE-18: lie:def:enveloping, lie:thm:pbw, lie:thm:induced-pbw, lie:thm:verma-induced, lie:cor:verma-pbw-weights.
- LIE-19: algebraiczne kołańcuchy i różniczka CE; nie utożsamiać bez dowodu z rezolucją BGG.

Roboczy podział na pięć grup w ramach uzgodnionego zakresu (nie dodaje opcjonalnych twierdzeń):
1. Kategoria O dla skończenie wymiarowej półprostej zespolonej algebry Liego i ustalonego rozkładu trójkątnego: skończone generowanie nad U(g), rozkład wagowy względem h, lokalna skończoność działania U(n_+). Skończenie wymiarowe przestrzenie wagowe, ograniczenie nośnika skończoną sumą stożków, abelowość (w szczególności noetherowskość U(g) z PBW i twierdzenia Hilberta, jeśli stosowane, z istniejącym właścicielem).
2. Moduły Verma w O, proste obiekty i ich najwyższe wagi, skończona długość i formalne charaktery; rozdzielić wyniki istniejące od nowych, nie zakładać całkowitej dominującej wagi dla dowolnego prostego O. Uzasadnić skończoną długość odrębnie.
3. Działanie przesunięte grupy Weyla i porządek Bruhata, homomorfizmy i zanurzenia modułów Verma potrzebne w BGG; nie wyprowadzać twierdzenia o zanurzeniach jedynie z uniwersalności Verma. Określić zakres całkowitości i regularności, a w razie braku dowodu wskazać osobną lukę.
4. Rezolucja BGG prostego modułu skończenie wymiarowego o dominującej całkowitej wadze lambda: składniki w stopniu k jako sumy M(w dot lambda) po l(w)=k, konstrukcja różniczek z odpowiednio zgodnymi znakami, d²=0, augmentacja, dokładność. Nie utożsamiać tożsamości charakterów z dowodem dokładności; rozdzielić dowód BGG od konsekwencji Eulerowskich. W razie braku pełnego dowodu etap otwarty, bez formalnego odbioru.
5. Konsekwencje reprezentacyjne BGG i wzór charakterów jako konsekwencja rezolucji, przez odsyłacz do kanonicznego dowodu w LIE-15; powiązanie z istniejącą teorią CE tylko w zakresie udowodnionej zależności.

Bez nowych przykładów, bez rozszerzenia do teorii grup Liego, wielomianów Kazhdana–Lusztiga czy równoważności bloków bez odrębnej zgody. Robocza ścieżka drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, plik jeszcze nieutworzony. Pełny skan archiwów, produkcyjny resolver, P2, aktywacja LIE-18–26 i CI/PDF nadal otwarte. Następny krok: celowany przegląd właścicieli wyników grupy 1 w źródłach aktywnych i archiwalnych, następnie pisanie grupy 1 z R3/S3.
