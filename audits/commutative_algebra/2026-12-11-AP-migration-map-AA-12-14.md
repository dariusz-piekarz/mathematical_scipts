# AP — mapa migracyjna AA-12–14

AP-owner; projekt v2 (22 rozdziały), odczyt na c538b26f7dc7889e6fd7067adb4dd369a1376f58. Etap projektowy: bez przenoszenia źródeł, aktywacji AP, zmian rejestrów i aliasów. 82 unikatowe etykiety, 41 bloków proof, 23 historycznie odebrane przykłady, 30 jawnych wystąpień odsyłaczy w trzech źródłach. Nie jest to nowy audyt dowodów.

## Źródła i odbiory

| AA | Aktualny blob | Reviewed blob M/E i historycznego CI/PDF | E/M | Zgłoszenia R3/S3 | CI/PDF |
|---|---|---|---|---:|---|
| AA-12 | 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e | 3b434de8c555b8ed7c86141e4f25947a94a77f74 | E3/verified | 6/6 | stale/stale |
| AA-13 | 8745f0b833ee65bba44655ce8f905f966d85a425 | b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 | E3/verified | 5/5 | stale/stale |
| AA-14 | d84ca5e5115dc8455d5a306845e085b260f85e7e | 68b8a9a6a5e45767d19f72b2d3af2e955952ac21 | E3/verified | 5/5 | stale/stale |

Dowody historyczne: 2026-12-05-AA-10-13-skeptical-and-technical-acceptance.md (16+10 dowodów; 10+7 przykładów; CI 47525432803, artefakt 15934659135, strony fizyczne 115–130) oraz 2026-12-05-AA-14-17-skeptical-and-technical-acceptance.md (15 dowodów, 6 przykładów; CI 47528567118, artefakt 15935963932, strony 131–138). Raporty w audits/abstract_algebra. R3/S3: 2026-12-09-AA-09-12-R3-S3-local-revalidation.md i 2026-12-09-AA-13-16-R3-S3-local-revalidation.md potwierdzają dokładnie obecne bloby; 16 zgłoszeń PASS po lokalnym odczycie, bez pełnego nowego DK-01. Trzy rejestry: catalog/example_detail_audit.json, global_detail_audit.json i audit_registry.json. Nie utożsamiać starych reviewed_blob z nowym źródłem i nie awansować statusów AP.

## Podział i zachowanie treści

| AP | Etykiety | Źródło i zakres |
|---|---:|---|
| AP-01 | 10 | AA-12 w.9–273; pierwiastnik, nilradykał, rozłączność ze zbiorem multiplikatywnym, przecięcie ideałów pierwszych, przykłady. Zbiór multiplikatywny z AP-02 potrzebny przed lematem: definicję lub jej pełne przypomnienie zapewnić w AP-01, bez cyklu dowodowego. |
| AP-02 | 22 | AA-12 w.274–860 i etykieta rozdziałowa; konstrukcja, własność uniwersalna, nasycenie, lokalne ideały, ciało reszt i diagram TikZ. |
| AP-03 | 20 | AA-12 w.861–951; AA-13 w.7–228,277–455 oraz etykieta rozdziałowa. ACC, maksymalny element, ilorazy i lokalizacje, podmoduły, Hilbert, skończone algebry. |
| AP-04 | 25 | AA-14 w całości, w tym wszystkie wersje Nakayamy i kontrprzykład bez skończonego generowania. |
| AP-05 | 2 | AA-13 w.229–276, skończone prezentacje i Z/6Z; odwołanie do AP-03 i AA-16. |
| AP-10 | 3 | AA-13 w.456–528: definicja, pierwiastnik pierwszy i przykład; nie przypisywać tej partii ogólnego Laskera–Noethera. |

Wybór: aa:def:multiplicative-set fizycznie proponowany w AP-02, lecz lemat AP-01 wymaga wcześniejszego pełnego określenia S (aktualny AA-12 definiuje S w tekście przed lematem, a później etykietuje). Przed ostatecznym scaleniem rozważyć przeniesienie etykietowanej definicji do AP-01; nie dodawać zależności AP-01 → AP-02. Dwie definicje noetherowskości zachować jako dwa historyczne identyfikatory (jedna jednostka kanoniczna po porównaniu hipotez, bez kolizji). Ogólny moduł, homomorfizm, dokładność i tensor pozostają AA-16/18; tutaj kontekst przemienny/noetherowski. Lemat o podmodułach wolnych i twierdzenie o podmodułach skończenie generowanych pozostają w AP-03, bo używa ich dowód skończonej algebry modułowej w w.394. Przeniesienie tych tez do AP-05 wytworzyłoby zależność wsteczną. Nakayama i minimalna liczba generatorów pozostają AP-04. aa:ch:lokalizacja → AP-02, aa:ch:noether-hilbert → AP-03, aa:ch:artin-local → AP-04; dla podzielonego dawnego rozdziału dodać w przyszłości informację nawigacyjną o pozostałych AP, nie wieloznaczny alias. Uwagi o dalszej kolejności w AA-12/14 wymagają aktualizacji kontekstu. Odsyłacze do geometrii (ALG-01, ALG-03) i KAT-09 są lekturą/interpretacją, nie przesłankami dowodów; przed integracją sprawdzić, czy nie wymagają przeniesienia do późniejszego AP-08 lub jawnego rozdzielenia krawędzi lekturowych. Nie usunąć rysunku ciała reszt (AA-12 w.768–782).

## Pełna mapa etykiet (projekt; stare etykiety zachowane)

| Stary rozdział | Wiersz | Etykieta | Docelowy rozdział |
|---|---:|---|---|
| AA-12 | 4 | `aa:ch:lokalizacja` | AP-02 |
| AA-12 | 28 | `aa:def:ideal-radical` | AP-01 |
| AA-12 | 41 | `aa:tw:radical-ideal` | AP-01 |
| AA-12 | 78 | `aa:tw:radical-product` | AP-01 |
| AA-12 | 95 | `aa:st:nilradical-reduced` | AP-01 |
| AA-12 | 117 | `aa:prz:radical-examples` | AP-01 |
| AA-12 | 139 | `aa:prz:nilradical-z12` | AP-01 |
| AA-12 | 169 | `aa:lem:prime-avoid-S` | AP-01 |
| AA-12 | 211 | `aa:tw:radical-intersection-primes` | AP-01 |
| AA-12 | 241 | `aa:uw:radical-geometry` | AP-01 |
| AA-12 | 257 | `aa:prz:real-zero-set-not-radical` | AP-01 |
| AA-12 | 276 | `aa:def:multiplicative-set` | AP-02 |
| AA-12 | 294 | `aa:prz:naive-local-relation` | AP-02 |
| AA-12 | 310 | `aa:def:localization` | AP-02 |
| AA-12 | 329 | `aa:tw:localization-well-defined` | AP-02 |
| AA-12 | 399 | `aa:st:local-zero-kernel` | AP-02 |
| AA-12 | 421 | `aa:prz:local-z` | AP-02 |
| AA-12 | 446 | `aa:tw:localization-universal` | AP-02 |
| AA-12 | 479 | `aa:def:ideal-extension-local` | AP-02 |
| AA-12 | 492 | `aa:lem:local-ideal-is-ideal` | AP-02 |
| AA-12 | 509 | `aa:lem:local-ideal-membership` | AP-02 |
| AA-12 | 533 | `aa:tw:localization-saturation` | AP-02 |
| AA-12 | 560 | `aa:prz:localization-saturation-z` | AP-02 |
| AA-12 | 573 | `aa:tw:localization-radical` | AP-02 |
| AA-12 | 607 | `aa:prz:localization-radical-example` | AP-02 |
| AA-12 | 632 | `aa:tw:prime-local-correspondence` | AP-02 |
| AA-12 | 680 | `aa:def:local-ring` | AP-02 |
| AA-12 | 693 | `aa:tw:localization-at-prime` | AP-02 |
| AA-12 | 723 | `aa:tw:localization-residue-field` | AP-02 |
| AA-12 | 784 | `aa:prz:z-local-five` | AP-02 |
| AA-12 | 799 | `aa:prz:local-kxy` | AP-02 |
| AA-12 | 842 | `aa:uw:localization-zerodivisors` | AP-02 |
| AA-12 | 863 | `aa:def:noetherian-ring-intro` | AP-03 |
| AA-12 | 873 | `aa:tw:noetherian-acc` | AP-03 |
| AA-12 | 914 | `aa:prz:noetherian-example` | AP-03 |
| AA-12 | 940 | `aa:uw:ring-further` | AP-03 |
| AA-13 | 3 | `aa:ch:noether-hilbert` | AP-03 |
| AA-13 | 29 | `aa:def:noether-full` | AP-03 |
| AA-13 | 41 | `aa:lem:noether-max-ideal-family` | AP-03 |
| AA-13 | 59 | `aa:tw:noether-quotients` | AP-03 |
| AA-13 | 79 | `aa:tw:noether-localizations` | AP-03 |
| AA-13 | 101 | `aa:prz:noether-local-ring` | AP-03 |
| AA-13 | 155 | `aa:def:noether-fg-module` | AP-03 |
| AA-13 | 166 | `aa:lem:noether-submodules-free` | AP-03 |
| AA-13 | 194 | `aa:tw:noether-submodules-fg` | AP-03 |
| AA-13 | 214 | `aa:prz:noether-need` | AP-03 |
| AA-13 | 230 | `aa:tw:noether-finite-presentation` | AP-05 |
| AA-13 | 258 | `aa:prz:noether-finite-presentation-z6` | AP-05 |
| AA-13 | 281 | `aa:tw:hilbert-basis` | AP-03 |
| AA-13 | 352 | `aa:wn:hilbert-finite-vars` | AP-03 |
| AA-13 | 370 | `aa:prz:hilbert-not-pid` | AP-03 |
| AA-13 | 381 | `aa:tw:noether-module-finite-algebra` | AP-03 |
| AA-13 | 408 | `aa:prz:noether-cusp-algebra` | AP-03 |
| AA-13 | 433 | `aa:prz:noether-leading-coefficients-example` | AP-03 |
| AA-13 | 458 | `aa:def:primary-ideal` | AP-10 |
| AA-13 | 467 | `aa:lem:primary-radical-prime` | AP-10 |
| AA-13 | 486 | `aa:prz:primary-decomposition-explicit` | AP-10 |
| AA-14 | 3 | `aa:ch:artin-local` | AP-04 |
| AA-14 | 19 | `aa:def:artinian-ring` | AP-04 |
| AA-14 | 30 | `aa:prz:artin-basic` | AP-04 |
| AA-14 | 48 | `aa:lem:artin-quotient` | AP-04 |
| AA-14 | 65 | `aa:tw:artin-domain-field` | AP-04 |
| AA-14 | 83 | `aa:wn:artin-primes-maximal` | AP-04 |
| AA-14 | 99 | `aa:def:jacobson-radical` | AP-04 |
| AA-14 | 127 | `aa:tw:jacobson-unit-criterion` | AP-04 |
| AA-14 | 155 | `aa:tw:local-nonunits` | AP-04 |
| AA-14 | 183 | `aa:prz:local-artin-examples` | AP-04 |
| AA-14 | 215 | `aa:tw:artin-finite-maximals` | AP-04 |
| AA-14 | 243 | `aa:tw:artin-jacobson-nilpotent` | AP-04 |
| AA-14 | 283 | `aa:wn:artin-semisimple-quotient` | AP-04 |
| AA-14 | 306 | `aa:tw:artin-local-product` | AP-04 |
| AA-14 | 374 | `aa:prz:artin-z12` | AP-04 |
| AA-14 | 424 | `aa:lem:artin-mod-over-fields` | AP-04 |
| AA-14 | 457 | `aa:tw:artin-implies-noether` | AP-04 |
| AA-14 | 515 | `aa:tw:nakayama-local` | AP-04 |
| AA-14 | 551 | `aa:wn:nakayama-submodule` | AP-04 |
| AA-14 | 572 | `aa:tw:nakayama-minimal-generators` | AP-04 |
| AA-14 | 609 | `aa:prz:nakayama-example` | AP-04 |
| AA-14 | 636 | `aa:tw:nakayama-jacobson-general` | AP-04 |
| AA-14 | 664 | `aa:prz:nakayama-non-fg-counterexample` | AP-04 |
| AA-14 | 698 | `aa:prz:nakayama-two-generators-square-zero` | AP-04 |
| AA-14 | 734 | `aa:uw:artin-to-modules` | AP-04 |

## Wszystkie 30 wychodzących wystąpień

Docelowy właściciel dla 82 etykiet wynika z mapy; inne cele pozostają na razie bez zmiany. \ref między skryptami wymaga rzeczywistego importu LaTeX lub kwalifikowanego odsyłacza zgodnie z konwencją; alias aplikacyjny nie jest importem PDF.

| Źródło | Wiersz | Makro | Cel przed migracją | Nowe źródło | Cel po migracji |
|---|---:|---|---|---|---|
| AA-12 | 10 | ref | `aa:ch:wielomiany` | AP-01 | aa:ch:wielomiany |
| AA-12 | 253 | atlasref | `ALG-01::tw:radical-correspondence` | AP-01 | ALG-01::tw:radical-correspondence |
| AA-12 | 443 | atlasref | `KAT-09::cat:ex:localization-rep` | AP-02 | KAT-09::cat:ex:localization-rep |
| AA-12 | 548 | ref | `aa:lem:local-ideal-membership` | AP-02 | AP-02::aa:lem:local-ideal-membership |
| AA-12 | 594 | ref | `aa:lem:local-ideal-membership` | AP-02 | AP-02::aa:lem:local-ideal-membership |
| AA-12 | 646 | ref | `aa:lem:local-ideal-membership` | AP-02 | AP-02::aa:lem:local-ideal-membership |
| AA-12 | 739 | ref | `aa:lem:fracfield-well-defined` | AP-02 | aa:lem:fracfield-well-defined |
| AA-12 | 755 | ref | `aa:tw:localization-at-prime` | AP-02 | AP-02::aa:tw:localization-at-prime |
| AA-12 | 759 | ref | `aa:tw:localization-residue-field` | AP-02 | AP-02::aa:tw:localization-residue-field |
| AA-12 | 857 | ref | `aa:def:localization` | AP-02 | AP-02::aa:def:localization |
| AA-12 | 927 | ref | `aa:def:multi-polynomial` | AP-03 | aa:def:multi-polynomial |
| AA-13 | 33 | ref | `aa:tw:noetherian-acc` | AP-03 | AP-03::aa:tw:noetherian-acc |
| AA-13 | 125 | ref | `aa:lem:local-ideal-membership` | AP-03 | AP-02::aa:lem:local-ideal-membership |
| AA-13 | 247 | ref | `aa:lem:noether-submodules-free` | AP-05 | AP-03::aa:lem:noether-submodules-free |
| AA-13 | 278 | atlasref | `ALG-01::tw:hilbert-basis` | AP-03 | ALG-01::tw:hilbert-basis |
| AA-13 | 373 | ref | `aa:prz:two-polynomials-not-pid` | AP-03 | aa:prz:two-polynomials-not-pid |
| AA-13 | 394 | ref | `aa:tw:noether-submodules-fg` | AP-03 | AP-03::aa:tw:noether-submodules-fg |
| AA-13 | 474 | ref | `aa:tw:radical-ideal` | AP-10 | AP-01::aa:tw:radical-ideal |
| AA-14 | 91 | ref | `aa:lem:artin-quotient` | AP-04 | AP-04::aa:lem:artin-quotient |
| AA-14 | 276 | ref | `aa:tw:jacobson-unit-criterion` | AP-04 | AP-04::aa:tw:jacobson-unit-criterion |
| AA-14 | 399 | ref | `aa:tw:artin-local-product` | AP-04 | AP-04::aa:tw:artin-local-product |
| AA-14 | 464 | ref | `aa:tw:artin-jacobson-nilpotent` | AP-04 | AP-04::aa:tw:artin-jacobson-nilpotent |
| AA-14 | 466 | ref | `aa:wn:artin-semisimple-quotient` | AP-04 | AP-04::aa:wn:artin-semisimple-quotient |
| AA-14 | 495 | ref | `aa:lem:artin-mod-over-fields` | AP-04 | AP-04::aa:lem:artin-mod-over-fields |
| AA-14 | 540 | ref | `aa:tw:local-nonunits` | AP-04 | AP-04::aa:tw:local-nonunits |
| AA-14 | 569 | atlasref | `ALG-03::tw:zariski-tangent-formula` | AP-04 | ALG-03::tw:zariski-tangent-formula |
| AA-14 | 603 | ref | `aa:wn:nakayama-submodule` | AP-04 | AP-04::aa:wn:nakayama-submodule |
| AA-14 | 655 | ref | `aa:tw:jacobson-unit-criterion` | AP-04 | AP-04::aa:tw:jacobson-unit-criterion |
| AA-14 | 713 | ref | `aa:tw:local-nonunits` | AP-04 | AP-04::aa:tw:local-nonunits |
| AA-14 | 723 | ref | `aa:tw:nakayama-minimal-generators` | AP-04 | AP-04::aa:tw:nakayama-minimal-generators |

## Odsyłacze przychodzące — zakres sprawdzony na aktualnych źródłach

Historyczny graf ALG z 07.12 wskazał 22 odsyłaczy; ponownie odczytano wszystkie jego trafione rozdziały i AA-23/DA-02/DA-10. Poniżej 30 aktualnych wystąpień w 12 sprawdzonych plikach. Ponadto celowany skan 15 rozdziałów AA-09–11/15–26: tylko AA-23 ma jawne trafienia w tej mapie; AA-21 w.419 i AA-23 w.577 przywołują konstrukcję wielomianów w nieskończonej rodzinie z AA-12 (AP-03, aa:prz:noetherian-example), AA-23 w.169/191 powołuje AA-12 (AP-02), AA-24 w.618 konwencję n=0 z AA-13 (AP-03). Nie jest to pełny skan wszystkich aktywnych skryptów Atlasu; próba rozszerzenia skanu jednym wywołaniem przekroczyła limit narzędzia. Globalny resolver i kontrola wszystkich niejawnych zależności pozostają bramką przed migracją.

| Plik źródłowy | Wiersz | Makro | Stary cel | Nowy właściciel |
|---|---:|---|---|---|
| 01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | 291 | atlasref | `AA-12::aa:tw:radical-intersection-primes` | AP-01 |
| 01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | 533 | atlasref | `AA-13::aa:tw:hilbert-basis` | AP-03 |
| 03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex | 57 | atlasref | `AA-12::aa:def:localization` | AP-02 |
| 03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex | 132 | atlasref | `AA-14::aa:tw:nakayama-minimal-generators` | AP-04 |
| 04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | 34 | atlasref | `AA-12::aa:tw:localization-universal` | AP-02 |
| 11-schematy-sklejanie-i-wlasnosci-lokalne.tex | 721 | atlasref | `AA-12::aa:tw:radical-intersection-primes` | AP-01 |
| 11-schematy-sklejanie-i-wlasnosci-lokalne.tex | 1480 | atlasref | `AA-13::aa:tw:noether-localizations` | AP-03 |
| 11-schematy-sklejanie-i-wlasnosci-lokalne.tex | 1576 | atlasref | `AA-12::aa:tw:radical-intersection-primes` | AP-01 |
| 11-schematy-sklejanie-i-wlasnosci-lokalne.tex | 1672 | atlasref | `AA-13::aa:tw:noether-localizations` | AP-03 |
| 11-schematy-sklejanie-i-wlasnosci-lokalne.tex | 2016 | atlasref | `AA-13::aa:tw:hilbert-basis` | AP-03 |
| 13-snopy-quasi-koherentne-i-koherentne.tex | 812 | atlasref | `AA-13::aa:tw:noether-submodules-fg` | AP-03 |
| 14-kohomologia-snopow.tex | 2205 | atlasref | `AA-13::aa:tw:hilbert-basis` | AP-03 |
| 14-kohomologia-snopow.tex | 2228 | atlasref | `AA-13::aa:tw:noether-submodules-fg` | AP-03 |
| 14-kohomologia-snopow.tex | 2279 | atlasref | `AA-13::aa:tw:noether-submodules-fg` | AP-03 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 14 | atlasref | `AA-14::aa:tw:nakayama-minimal-generators` | AP-04 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 289 | atlasref | `AA-13::aa:tw:hilbert-basis` | AP-03 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 298 | atlasref | `AA-13::aa:tw:noether-submodules-fg` | AP-03 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 449 | atlasref | `AA-14::aa:tw:nakayama-jacobson-general` | AP-04 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 808 | atlasref | `AA-12::aa:tw:radical-intersection-primes` | AP-01 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 857 | atlasref | `AA-12::aa:def:ideal-radical` | AP-01 |
| 18-rodziny-plaskie-degeneracje-deformacje.tex | 460 | atlasref | `AA-14::aa:tw:nakayama-minimal-generators` | AP-04 |
| 24-geometryczna-teoria-niezmiennikow.tex | 216 | atlasref | `AA-13::aa:tw:hilbert-basis` | AP-03 |
| 23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex | 168 | ref | `aa:tw:prime-local-correspondence` | AP-02 |
| 23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex | 191 | ref | `aa:def:localization` | AP-02 |
| 23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex | 223 | ref | `aa:lem:local-ideal-membership` | AP-02 |
| 02-pierscienie-i-wielomiany-rozniczkowe.tex | 128 | ref | `AA-aa:def:ideal-radical` | AP-01 |
| 02-pierscienie-i-wielomiany-rozniczkowe.tex | 145 | ref | `AA-aa:tw:radical-ideal` | AP-01 |
| 02-pierscienie-i-wielomiany-rozniczkowe.tex | 179 | ref | `AA-aa:prz:radical-examples` | AP-01 |
| 02-pierscienie-i-wielomiany-rozniczkowe.tex | 189 | ref | `AA-aa:def:localization` | AP-02 |
| 10-zbiory-charakterystyczne-pseudodzielenie-i-redukcja.tex | 468 | ref | `AA-aa:tw:localization-saturation` | AP-02 |

## Aliasy i warunki atomowej integracji

Konfiguracja ALIASY_PO_SCALENIACH.json: 3760 qualified_label_aliases, 24 label_aliases; brak już istniejącego aliasu kwalifikowanego z/do AA-12–14, pięć aliasów źródłowych DA. Projekt: 82 nowe bezpośrednie aliasy `{old_document: AA-xx, old_label: l, target_document: AP-yy, target_label: l}` według pełnej mapy, po usunięciu starych właścicieli. Resolver (application/backend/label_registry.py) preferuje istniejący kwalifikowany cel, wymaga dokładnie jednego nowego właściciela, nie śledzi łańcuchów. Testy application/tests/test_label_registry.py dokumentują te przypadki, nie były uruchamiane. Pięć istniejących aliasów należy przepiąć bezpośrednio, nie dodawać równoległych wpisów:

| Źródło | Historyczny zapis | Nowy właściciel |
|---|---|---|
| DA-02 | `AA-aa:def:ideal-radical` | AP-01::aa:def:ideal-radical |
| DA-02 | `AA-aa:tw:radical-ideal` | AP-01::aa:tw:radical-ideal |
| DA-02 | `AA-aa:prz:radical-examples` | AP-01::aa:prz:radical-examples |
| DA-02 | `AA-aa:def:localization` | AP-02::aa:def:localization |
| DA-10 | `AA-aa:tw:localization-saturation` | AP-02::aa:tw:localization-saturation |

Przed integracją: porównać hipotezy i dowody z ALG-00/01/04, wykryć duplikaty etykiet i właścicieli globalnie, uzgodnić aktywny przydział AA, wprowadzić AP do katalogu i masterów, zweryfikować aliasy aplikacji oraz importy xr-hyper DA i AA. Uzgodnić pełny graf dowodowy (także niejawne przesłanki) i odsyłacze lekturowe, nie nadawać PASS bez rzeczywistych testów. Materiał niezmieniony zachowuje dowody odbiorów; istotne nowe wyniki i zmienione dowody podlegają odpowiedniej ścieżce, tylko dotknięte zależności ponownie czytane. DK-01 nie wynika z historycznego E3. CI/PDF i rejestry pozostają bez zmian. Następnie mapa AA-22–24 oraz porównanie czysto algebraicznych jednostek ALG-00/01/04 z tą mapą.
