# AZ2-01 — izolowany odbiór techniczny i przekazanie centralne

27.12.2026. Właściciel AZ2-owner. Przypięta baza: `817c6305ffa372c50745179d5a498754a44b1d36`. Szkic `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex`, blob `e792f462da2ac7adbf29e8196e36826fc8cae4a3` (699 wierszy), identyczny z końcowym DK-01 z commitu `1f9fb87ab36df83e017bd3272e6655f3d5e25f57`. Raporty przygotowania, naprawczy, E3/DG-01 oraz DK-01 zachowują moc na podanych wejściach; nie powtarzano odczytów matematycznych.

## Izolowany master i zależności

Kandydat `drafts/pl/complex_analysis_ii/az2-01-master.tex` (blob `0cc2ce85e9897f3bf3dfd4f2d3b5d85a369acfac`), uruchamiany z katalogu szkicu; nie jest aktywnym entrypointem. Preambuła zaczerpnięta z `books/pl/complex_analysis_i.tex` (blob `bb2f344208c1d5e9601bcd9da4e898fbf636b171`), z osobnym tytułem, oznaczeniem szkicu i pojedynczym wejściem AZ2-01. Blok listings zgodny znakowo z `latex/pl/code-listings.tex` (blob `272631f441b09f5b53048026970490ebcef0d39d`). Kwalifikowane odsyłacze używają standardowego tekstowego makra atlasref; kompilacja nie sprawdza działania aplikacyjnego resolvera. Nie dodano żadnej wspólnej konfiguracji, katalogowej aktywacji ani fikcyjnych etykiet.

Wszystkie 12/12 bezpośrednio odczytanych blobów właścicieli zgodne z przygotowaniem, 12/12 aktywne w bieżącym katalogu. Zależności:

| ID | Ścieżka | Blob na bazie |
|---|---|---|
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| AT-04 | `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| AZ1-01 | `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` |
| AZ1-02 | `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` |
| AZ1-04 | `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` |
| AZ1-09 | `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` |
| AZ1-49 | `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` |
| DG-01 | `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` |
| GT-05 | `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `462acd8f3e1e350478d921429118ec19ac7f4ca8` |
| GT-07 | `chapters/pl/general_topology/07-zwartosc.tex` | `68938a73015cb1857de29369f0d6939d0420fb18` |
| GT-09 | `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `f483271af93842198c094c95f73a68584e835215` |
| AZ1-15 | `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` |

Odczyt aktualnych rejestrów i inwentaryzacji: `catalog/audit_registry.json` `918213f572803e249cccffe5fbeaaf41eaa90e0f`, `catalog/example_detail_audit.json` `66fdc921f07ebfbb08c573d348da958368271dcc`, `catalog/global_detail_audit.json` `3b1e586ae558c67df610fd31ebe601f7352a9f84`, `catalog/global_library_inventory.json` `4f1c9892302bcc856093a0fd4010671f9e27d292`. AZ II nie jest aktywną książką. W inwentaryzacji dwa historyczne bloby różne od rzeczywistych, niezmienionych wejść: ALG-04 `e21bc360346f01fa53ff216487b6ef694849feb3`, AT-04 `eb4d962024b86989c7e160b49131c2ff0c53524a`; aktualnych źródeł nie podmieniano, zgłoszono rozbieżność centralnie. Nie zmieniano statusów właścicieli.

## Wyniki techniczne

- Lokalna statyczna kontrola: 18/18 etykiet unikalnych, 12/12 wystąpień lokalnych z celami, 25/25 wystąpień kwalifikowanych, 22/22 różne cele w odpowiednich przypiętych źródłach (jednoznaczne deklaracje). To nie jest wykonawczy resolver.
- Standardowy master: próba pdfLaTeX 1.40.26 początkowo nieudana z powodu brakującego formatu `pdflatex.fmt` oraz wiszących symlinków TeX Live do /var/lib/texmf. Po lokalnym wygenerowaniu formatu e-TeX i przywróceniu wyszukiwania rzeczywistych zasobów nadal brak `polish.ldf`; dokładny master kończy działanie w babel.sty:4138: Unknown option 'polish'. Nie jest to błąd treści rozdziału. Brak standardowego PDF.
- Oddzielna kompilacja diagnostyczna: w niepublikowanej kopii mastera zmieniono jedynie opcję Babel na `polish,provide=*` (blob kopii `4326eb76e391c6188017d4a5160a6107229fa355`); rzeczywisty blob rozdziału bez zmian. Użyto dostępnego locale Babel i lokalnie odtworzonego formatu/map fontów. Reguły dzielenia wierszy dla języka polskiego pochodzą z angielskiego w tej diagnostyce; nie zastępuje to standardowego składu. Trzy udane przebiegi, pliki AUX/TOC/OUT identyczne po drugim i trzecim. Ostatni log: brak ostrzeżeń LaTeX, niezdefiniowanych odsyłaczy, missing character, overfull/underfull. Diagnostyczny PDF: 10 stron A4, 285441 bajtów, SHA-256 `cc01b87ad10a09a113d195a4f5868ed657ff4ba4c570bd1004d9dbc6f19d78f0`. Przejrzano render wszystkich 10 stron w zestawieniu; brak widocznego przycięcia/nałożenia; kontrola ekstrakcji bloków tekstu: 0 poza stroną, 0 znaków „??”. Nie jest to kontrola końcowego PDF; nie publikowano diagnostycznego artefaktu jako wersji książki.
- CI: w drzewie workflow brak izolowanego AZ2 i brak bezpiecznego istniejącego workflow kompilującego ten szkic. `complex-analysis-i-ch01.yml` dotyczy AZ I, `atlas-content-validation.yml` indeksuje wyłącznie `chapters/pl`, więc jego ewentualny PASS nie obejmowałby AZ2-01. Nie uruchomiono niezwiązanego workflow ani nie zmodyfikowano wspólnej infrastruktury.

## Przekazanie

AZ2-01 merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. **Bramki otwarte (właściciel centralny):** (1) właściwy izolowany/zakresowy CI z kompletnym TeX Live (także polska konfiguracja Babel), standardowy master i kontrola faktycznego PDF; (2) indeks/resolver na uzgodnionym przypiętym kandydacie z aktywowanym zakresem oraz zgodność aktualnego katalogu/inwentaryzacji. Dwa wskazane historyczne wpisy inventory rozliczyć w ramach centralnej aktualizacji, bez ponawiania matematyki AZ2-01. Dopiero po tych dowodach formalne E3, DG-01 i scalenie. Właściciel AZ2 zwalnia przydział merytoryczny AZ2-01, pozostawia gotowy kandydat bez aktywacji. Następne zadanie merytoryczne: AZ2-02 — rozpoznanie istniejącej lokalnej teorii odwzorowań, krotności i meromorficzności, bez zmiany wejść AZ2-01.

Uzgodnienie zapisu: 817c6305ffa372c50745179d5a498754a44b1d36 → 58486191626cc10321514fc8a51d44478cfad204, jeden równoległy commit HA (raport, plan HA i trzy rejestry), bez zmian źródła AZ2, jego zależności, mastera wzorcowego, katalogu ani planu AZ II. Ponownie odczytano rejestry: `catalog/audit_registry.json` `77870f9b7ec8968ad1d168d02327314c82fa3762`, `catalog/example_detail_audit.json` `ed23679173bf14551ca13ec643491d4b852eb1d3`, `catalog/global_detail_audit.json` `e26c8ae1e41506d3af51ed1218a40916c47a1838`; we wszystkich 12/12 rekordów właścicieli bez zmian. Brak aktywnego AZ II. Zachowano wszystkie zmiany HA.
