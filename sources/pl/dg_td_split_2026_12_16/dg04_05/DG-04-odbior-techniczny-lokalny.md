# DG-04 — izolowany odbiór techniczny i przekazanie centralne

31.12.2026. **Lokalny PASS z udokumentowanymi ostrzeżeniami kontekstu; nie jest to formalny odbiór produkcyjny.** Odczyt `8be317e4a983b2ff5c3ce1c95ac26d209fe7b53f`, baza zapisu `89b925b3872e35fbc84c7853b26166a622e5545e`. Przed zapisem odczytano deltę jednego równoległego commitu TD4-07 (4 ścieżki); 39/40 wejść bez zmian, w tym 11/11 zależności i wszystkie pliki zapisu. Jedyna wspólna ścieżka to nadrzędny plan: dopisany niezależny etap 101, poprzedni tekst w całości zachowany, blob `27e9a4f7f720c70d6e51e66ecd8a44145120cd80` → `de045d9f69373af952235d6371594be7108aa06c`. Brak zmian merytorycznych lub technicznych wejść DG04. Blob DG04 `0f909e7429893843cd07cf2b622add80a1709f3f` niezmieniony po [DK-01](DG-04-DK01.md). Poprzednie [E3/DG-01](DG-04-E3-DG01.md) i S3/R3 z DK-01 pozostają dowodami lokalnymi; nie ponawiano odbiorów merytorycznych.

## Wejścia i kontrola źródłowa

- 11/11 zależności z routing.json zgodnych; 40 odczytanych ścieżek z aktualnymi blobami w wpisie `technical_acceptance.verified_paths`. 31 wcześniejszych wejść DK-01 identycznych, cztery zmienione kontrolowanie przez sam DK-01; pięć dodatkowych ścieżek odczytanych na potrzeby techniki. Źródła kontekstowe DG01–03 identyczne z [poprzednim odbiorem](../dg01_03/DG-01-03-odbior-techniczny-lokalny.md).
- `8903ab26a5e4b474c284344ea41f1a7b850bcde7` — sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex
- `d8907d0d22b035d655d53da89b276927eb9a89e0` — sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex
- `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc` — sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-pola-wektorowe-i-przeplywy.tex
- 174 etykiety razem (59 + 26 + 46 + 43), zero duplikatów. Wszystkie 43 etykiety DG04 obecne w aux. 230 zwykłych wystąpień w DG01–04, w tym 50 DG04 i zero braków w DG04; jedynie cztery wcześniej znane braki kontekstu. 22 wystąpienia kwalifikowane DG04, 18/18 różnych celów znalezionych w przypiętych źródłach LA10/11, DG01/03 i AT04 (pełna mapa w routing.json). To sprawdzenie źródeł, nie uruchomienie produkcyjnego resolvera. 28 jednostek, 10 dowodów, 11 przykładów, 3 TikZ bez modyfikacji.
- Lokalnie oba self-testy PASS; scan/context_scan i kontrola terminologii map dla DG01–04: zero wskazań. Nie jest to globalna bramka standardów.

## Izolowany skład

Preambuła i początek/koniec dokumentu z mastera `032f7312468b17391d7219f6505833eb9cdaa47d`; lokalna kopia ma wyłącznie inputy czterech kandydatów. Plik listings `272631f441b09f5b53048026970490ebcef0d39d`. SHA-256 lokalnego mastera `7bd5787e7a66c52fa59bc70bf3e2f4d00dc1c5270e95aeebe8d1e87557c4ff46`. Ponownie użyto izolowanego formatu pdflatex i mapy fontów z wcześniejszego odbioru; SHA-256 formatu `e05bead918b1e2647be5ac03f8047fbc6d92fba6c7341e5bcb004ad89ca4d690`, mapy `f8444b62d47539982e9ba064e2b727a96f4507e5de7c0e8d55ea7835c8cdc69f`. Lokalna konfiguracja TEXMF/TEXFORMATS/TEXFONTMAPS, bez zmian infrastruktury repozytorium.

Polecenie: `latexmk -pdf -g -interaction=nonstopmode -halt-on-error -file-line-error candidate.tex`. Dwa przebiegi, kod 0, 134 strony, 1 264 674 bajty; SHA-256 PDF `1ddcef34636bde2623c3488a3843ccbf2216ade2b2a9e903b04b04606b54c9e7`. DG04 zajmuje 19 stron (116–134). Zero overfull; pięć underfull, w tym jeden nowy na str. 122 (w. 620–626, badness 1371), dwa stare ostrzeżenia h→ht. Nie zmieniano poprawnego matematycznie tekstu dla tego niekrytycznego odstępu. Automatyczna kontrola 134 stron: brak stron pustych, U+FFFD, tekstu i wektorów poza stroną (tolerancja 1 pt). DG04: brak znaczników ??, każda strona zawiera tekst; kontrola wzrokowa wszystkich stron DG04 na planszach kontaktowych, rysunki 4.1, 4.2, 4.3 na stronach 119, 121, 125 w powiększeniu 1,5×: czytelne i zgodne z podpisami, bez obcięć; w oryginalnym rysunku 4.1 etykieta osi y blisko oznaczenia pochodnej kątowej (niekrytyczne, zachowano oryginalny TikZ). Nie ponawiano pełnego odbioru wzrokowego DG01–03. PDF jest wyłącznie plikiem roboczym do testu.

## Znane ostrzeżenia odsyłaczy

| Nierozwiązana etykieta zwykła w izolacji | Cel docelowy | Strona |
|---|---|---:|
| `sec:kolnierz-15` | TD-04 | 12 |
| `sec:uchwyt-morse-17` | TD-06 | 12 |
| `thm:poincare-hopf-16` | AT-11 | 84 |
| `thm:holonomia-lokalny-produkt` | DG-11 | 90 |

Zbiór zgodny z poprzednim odbiorem DG01–03. DG04 nie wnosi nierozwiązanych zwykłych odsyłaczy. Nie otwierano wcześniejszych kandydatów ani nie obchodzono bramek przez sztuczne etykiety.

## Przekazanie

DG04 lokalnie domknięty na dokładnym blobie powyżej, zamrożony wraz z DG01–03 do odbioru centralnego; nie powtarzać audytów bez zmian wejść. Centralnie: uzgodnienie kanonicznych właścicieli, aliasów i etykiet, rzeczywisty resolver/indeks oraz bramka regresji, docelowy CI/PDF, rejestry i formalne statusy, następnie aktywacja. Nie zmieniano aktywnego AT/LA/AM2/DG, DG4/TD4, TD, TG3 ani centralnych rejestrów.

Następny lokalny zakres: DG05, na zastanym materiale DG10, AT09 i powiązanych źródłach; orientacja, gładki podział jedności, całkowanie form, Stokes; pomost do kohomologii de Rhama bez powtórnego pełnego dowodu kanonicznie należącego do AT09. Zachować ciągłość etykiet orientacji istotnych dla DG01 i rozliczyć własność wersji euklidesowej w AM2.
