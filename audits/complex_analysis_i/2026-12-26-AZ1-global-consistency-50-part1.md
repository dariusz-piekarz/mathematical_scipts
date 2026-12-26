# AZ I — globalny S 50 rozdziałów, etap 1 (punkt kontrolny)

Data: 26.12.2026. **Status globalny S: OTWARTY.** Nie jest to odbiór końcowy ani nowe oznaczenie PASS w rejestrach.

## Wejścia i zakres

- Porównanie z formalnym S 43 pozycji na `477e0c03887093e903b2999b7c2e97c7ee60ec8e` i raportem `2026-12-17-AZ1-global-consistency-43.md`.
- Kandydat bieżącego przeglądu: `7abd9b7028f02bb08f52e35d3799b129d25be38d`, tree `324bf7ad33a4cbd13e09c664bd02cf541c9bcfd5`.
- Przy zapisie gałąź przesunęła się na `d87bb63e3470b099593de81983a7922b5676d605`; delta obejmuje HA-25 (poza zbiorem właścicieli AZ), raport i plan HA oraz dwa rejestry. Rekordy AZ I w obu zmienionych rejestrach są identyczne. Brak zmian właściwych wejść tego etapu.
- Nie ponawiano E3/DG-01 ani kompilacji: formalne świadectwa obu bramek są zgodne z 50/50 aktywnych blobów. Zachowano zasadę rewalidacji zmienionych wejść.

## Struktura i graf

Master, manifest, cztery rejestry i 50 źródeł: zgodność zakresu, kolejności, blobów, rozmiarów i skrótów kontrolnych. Po usunięciu wyłącznie siedmiu nowych wierszy input (AZ1-40–46) z mastera, tekst mastera jest identyczny z S43. Zachowano kolejność dydaktyczną:

`01,02,03,05,06,08,09,10,11,07,12,13,14,15,16,17,18,04,25,26,27,28,19,20,21,22,23,24,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50`.

Lokalny parser na kopiach 50 źródeł zweryfikowanych skrótami: 1080/1080 unikalnych etykiet, 1242 odsyłacze lokalne z celem w tym samym dokumencie, 1692 wystąpienia odsyłaczy kwalifikowanych, w tym 1184 wewnętrzne AZ oraz 508 zewnętrznych (82 różnych właścicieli); 324 różne krawędzie wewnętrzne, 0 brakujących celów wewnętrznych, 0 odsyłaczy do późniejszych pozycji dydaktycznych, graf acykliczny.

Wcześniejszy techniczny kandydat `283a18a36e3a9217262eaf0cdb50488d14505fdf`: CI 51968274189 90/90, resolver 51968274094 (1154 dokumentów, 25527 etykiet, 0 brakujących i niejednoznacznych odsyłaczy). Porównano jego wejścia z kandydatem obecnym w zakresie AZ: źródła AZ i parser bez zmian, zmiany kwalifikowanych aliasów (260 dodanych/209 usuniętych, ME28–30/GMT05–12) bez przecięcia z rzeczywistymi celami AZ. Zmiany niezwiązane z AZ nie uzasadniają powtarzania resolvera dla tego etapu; nie jest to nowy globalny PASS całego repozytorium.

27 plików archiwum i 20 historycznych szkiców AZ: te same ścieżki i bloby co na S43. Nowe rozdziały 40–46 aktywowane, ich nieaktywne kopie audytowe wycofane. Zachowana wcześniejsza kwerenda; nie powtarzano przeglądu wszystkich gałęzi, nie dowodzi to wyczerpania wszystkich możliwych archiwów.

## Delta S43 → S50

Z 43 wcześniejszych rozdziałów 42 mają identyczne źródło, AZ1-48 zmienił się (formalny E3/DG-01 już aktualny). 500 historycznych przypisań zależności: 423 identyczne, 43 zmiany mastera rozliczone strukturalnie, 34 pozostałe przypisania zmienione (w tym AZ1-50 → AZ1-48). Poza masterem 30 dawnych rozdziałów nie wymaga odnowienia kontraktów; 13 wymagało rewalidacji. Siedem nowych rozdziałów oczekuje pierwszego końcowego S.

### Kontrakty już rozliczone (4 z 34)

- AZ1-26 → DG-13: sześć używanych etykiet `eq:odleglosci-modele-hiperboliczne`, `def:geodezyjna`, `prz:geodezyjne-hiperboliczne`, `prop:geodezyjna-dane-poczatkowe`, `eq:geodezyjna-dysk-okrag`, `eq:geodezyjna-dysk-radialna` bez zmian treści. Delta właściciela to dopisany przykład torusa, bez zmiany geometrii hiperbolicznej.
- AZ1-26 → DG-14: treść `prop:krzywizna-trzy-modele-hiperboliczne` bez zmian. W porównanym dowodzie jedyna różnica to „Wzory na Ricciego i skalar” → „Wzory na tensor Ricciego i krzywiznę skalarną”; bez zmiany wzoru czy argumentacji. Kontrakt K=-1 zachowany.
- AZ1-32 → ALG-04: całe środowisko `def:stalk` bez zmian; aktualizacje innych fragmentów właściciela nie zmieniają użytego pojęcia kiełka/źdźbła. Użycia w AZ1-32 pozostają zgodne.
- AZ1-37 → AA-02: `aa:tw:iloraz` identyczne; jedyna zmiana to dopisanie etykiety `aa:prz:z12-subgroups` w innym przykładzie. Iloraz grupy funkcji meromorficznych przez normalną podgrupę zachowuje kontrakt.

### Ścisła kolejka zmienionych plików

| Właściciel / źródło | Rozdziały AZ | Blob poprzedni → nowy | Stan |
|---|---|---|---|
| `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex` | AZ1-12, AZ1-20, AZ1-21, AZ1-22, AZ1-23, AZ1-24, AZ1-29 | `f3b6b0a687891c507585dabd9738ef8acad83c7b` → `98bb6fac30fac913fe86c6f7f9a803ff56a1adff` | otwarte |
| `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex` | AZ1-12 | `5909ede35bd1d0a5aede12c5c994003fd69d88a2` → `b5263b2aac32c63e13a0a3a2ba36f54d4d685284` | otwarte |
| `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | AZ1-12, AZ1-21, AZ1-22, AZ1-23, AZ1-24 | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` → `936b0af4f84192cf46584ecc78cd2e3daaf3da88` | otwarte |
| `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex` | AZ1-26 | `b4b63a78e859a905f7fb728a2bc930c16c8afc87` → `f5709468c5d9b0cf15dd436f8feacd606f147a33` | rozliczone |
| `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex` | AZ1-26 | `733cfb374101c82466412d60486491dfbe409581` → `3273de577f24aadcc87866a52cd897c5c8ceb80f` | rozliczone |
| `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex` | AZ1-20, AZ1-30 | `1a7fa377890d71689fdbe270fa29398d9e6c90a8` → `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` | otwarte |
| `chapters/pl/harmonic_analysis/20-przestrzenie-hardyego.tex` | AZ1-20 | `af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa` → `f423edc06ac094a4ca56131885f96f527031658c` | otwarte |
| `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex` | AZ1-20, AZ1-21, AZ1-22, AZ1-30 | `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` → `6b0e77b8ac1d839b145264d567d787fd24c26bc9` | otwarte |
| `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex` | AZ1-22, AZ1-23, AZ1-24 | `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c` → `d99c0a234b78c65477587b9043a67a012b19db11` | otwarte |
| `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex` | AZ1-22, AZ1-23, AZ1-24, AZ1-30 | `87a497048f3ffde0bffb4898d00dfe6e92eb80be` → `9f219d4462f70a91f8f366b125c2c8ff21ea5954` | otwarte |
| `chapters/pl/measure_theory/22-zbieznosc-miar-twierdzenie-portmanteau-i-zwartosc-prochorowa.tex` | AZ1-24 | `a4cda3335f8ff83488f3a147a5094bb644135d38` → `3c58cff0b475c68c09d68aa9ddae2329639a6d7e` | otwarte |
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | AZ1-32 | `e21bc360346f01fa53ff216487b6ef694849feb3` → `35888fbcc5b7415a0c06d763b76573ee37be49d3` | rozliczone |
| `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex` | AZ1-37 | `add7183ff44a6b951818109fc2b00bd92425c367` → `cb3d478899fd0afae96504df9464c98d9243dfa7` | rozliczone |
| `chapters/pl/complex_analysis_i/48-funkcja-dzeta-riemanna.tex` | AZ1-48, AZ1-50 | `4243185a48ab1836fd493dd08ea35715b680f5a4` → `1f114e7d41a2110b93c340ff5b17e753be8f4d3f` | źródło AZ1-48 i zależność AZ1-50 — otwarte |
| `chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex` | AZ1-48 | `79b9e0493e4cde850a7070c0b2dda3591d7180a5` → `ef6e61bf4675a8ebfe18e37388ed8f814aa0f25d` | otwarte |

Łącznie: 4/34 przypisania zmienionych zależności rozliczone, 30/34 nadal otwarte; dodatkowo zmienione źródło AZ1-48 (rozliczyć w S w zakresie zmiany, nie ponawiać formalnego E3/DG-01). 33 z 43 historycznych rozdziałów mają zachowane lub już rozliczone kontrakty; pozostaje 10 historycznych (12,20,21,22,23,24,29,30,48,50) i siedem nowych (40–46). Nie nadano jeszcze nowych statusów S.

## Następny etap

ME-04, 08, 12, 13, 20, 21, 22: grupowanie po właścicielach, porównanie konkretnych etykiet i użyć; następnie HA-03, 06, 20 i delta AZ1-48/50. Osobno nowy zakres AZ1-40–46: kontrakty, niedublowanie i umiejscowienie materiału; końcowa aktualizacja rejestru dopiero po rozliczeniu całości. Bez ponawiania zgodnych bramek, bez generowania PDF.
