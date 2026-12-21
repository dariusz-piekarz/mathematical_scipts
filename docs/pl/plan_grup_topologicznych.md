# Grupy topologiczne — plan skryptu i szkic do recenzji

Cel: samodzielny rdzeń teorii grup topologicznych. Miara Haara,
reprezentacje i struktura grup Liego nie należą do rdzenia.

[Skład szkicu](../../books/pl/topological_groups_draft.tex) używa
szkieletu składu samodzielnego rozdziału [GT-24](../../books/pl/general_topology_ch24.tex).
Treściowym szkieletem dalszych rozdziałów jest
[kanoniczny GT-24](../../chapters/pl/general_topology/24-grupy-topologiczne-i-przestrzenie-jednorodne.tex).
Nie wycinamy go z Topologii ogólnej i nie zmieniamy jego etykiet.
Do czasu decyzji o aktywacji skrypt nie jest wpisany do katalogu produkcyjnego.

| Nr roboczy | Zakres | Źródło i dalsza praca |
|---|---|---|
| 01 | Algebra potrzebna dalej: podgrupy i translacje, warstwy i normalność, rozkład homomorfizmu przez jądro, orbity i stabilizatory. | [Szkic](../../drafts/pl/topological_groups/01-algebra-potrzebna-w-teorii-grup-topologicznych.tex) na podstawie AA‑01/02/03/06; do recenzji Sol. |
| 02 | Topologia przy jedynce: mnożenie, odwracanie, translacje, sprzężenia, warunki lokalne i ciągłość homomorfizmów. Domknięcia podgrup oraz podgrupy otwarte. | [Szkic](../../drafts/pl/topological_groups/02-topologia-grup-przy-jedynce.tex) na podstawie GT‑24, sekcje 1–3; zależności GT‑03/04/05, bez części jednostajnej. |
| 03 | Przestrzeń warstw, topologia ilorazowa, grupa ilorazowa, działania ciągłe. Otwarta projekcja, Hausdorffowość, przejście od orbit do przestrzeni jednorodnych. | [Szkic](../../drafts/pl/topological_groups/03-przestrzenie-warstw-i-ilorazy.tex) na podstawie GT‑24, sekcja 4. Przykłady rozdzielają normalność od domkniętości oraz topologię warstw od topologii orbity. |
| 04 | Zwartość, zwartość lokalna i spójność. Podgrupy domknięte, iloczyny i przestrzenie warstw; składowa jedynki i całkowicie niespójny iloraz. | GT‑24, końcówka sekcji 4 i sekcja 5; GT‑07/08/14. Dla iloczynów lokalnie zwartych jawnie rozróżnić przypadek skończony od nieskończonego. |
| 05 | Lewa i prawa struktura jednostajna, metryzowalność Birkhoffa–Kakutaniego i zupełność lokalnie zwartych grup Hausdorffa. | GT‑24, sekcje 6–7; GT‑12/13. Uzupełnić krótki dowód przez ogon sieci Cauchy'ego w przesuniętym zwartym otoczeniu. Bez konstrukcji ogólnych uzupełnień. |

Po rdzeniu: odesłania do ME‑23 (Haar), HA‑25 (splot i reprezentacja
regularna) oraz TR (reprezentacje grup zwartych). Nie kopiować dowodów tych
wyników do rdzenia. Kolejne numery oznaczają plan, nie napisane rozdziały.

## Przekazanie do recenzji Sol

Zakres recenzji: tylko rozdział 01. Zweryfikować cztery rozróżnienia:
niepusty podzbiór a podgrupa; warstwy a grupa ilorazowa; normalność a
późniejsza domkniętość; bijekcja orbity a przyszły homeomorfizm.
Sprawdzić, czy skróty z AA nie wprowadzają materiału zbędnego dla
rozdziałów 02–05. Dalsza praca przed aktywacją: odbiór zgodnie z
AGENTS.md i decyzja o routingu. Obecny szkic nie nadaje E3/DG‑01 ani S3/R3.

Kontrola techniczna szkicu: osiem odsyłaczy AA prowadzi do istniejących
i jednoznacznych etykiet w źródłach AA‑01/02/03/06; odsyłacze wewnętrzne
i składnia środowisk są spójne. Niezależnie sprawdzono przykład działania
S₃ na wszystkich permutacjach. Dwa lokalne przebiegi pdfLaTeX
(5 stron A4, polskie wzorce dzielenia); przegląd układu wszystkich stron.
Gałąź recenzencka, bez wpisu do katalogu i bez deklaracji formalnych odbiorów.

## Rozdział 02 — lokalna kontrola szkicu

Materiał wyprowadzono z sekcji 1–3 GT‑24. Dodano jawny opis
zbiorów otwartych przez otoczenia jedynki, rozpisano iterację
warunku małego iloczynu i sprawdzono przejście od małych
domkniętych otoczeń do regularności. Fragment o strukturach
jednostajnych pozostaje w planowanym rozdziale 05.
Rozdział 01 zachowano bajtowo bez zmian; jego recenzja pozostaje
odrębnym etapem. Sprawdzono skład dwukrotnym pdfLaTeX,
odsyłacze AA/GT i wewnętrzne, oraz układ wspólnego PDF 01–02.
Nie zmieniono GT‑24 ani katalogu.

Uzupełnienia 02 po przeglądzie: GT‑24 opisuje odzyskanie otwartych
zbiorów z otoczeń w już danej grupie topologicznej; GT‑06/09 rozwijają
ogólny język baz i filtrów. W sprawdzonym materiale ITER6 nie znaleziono
dowodu odwrotnej konstrukcji dla abstrakcyjnej grupy. Dodano go w 02
jako krótki wariant dla symetrycznej bazy wraz z kryterium Hausdorffa;
por. [K. Bruña Iturbe, *Topological groups*, rozdz. 2, Prop. 2.2–2.3](https://addi.ehu.es/bitstream/handle/10810/18039/Topological%20Groups.pdf?sequence=2#page=11).
Dodano również kontrprzykład \(\mathbb R\) z dwiema topologiami
oraz jawne uzasadnienia ograniczenia działań do podgrupy i
przenoszenia domknięcia przez sprzężenie.

Po krytycznej recenzji 02 doprecyzowano definicję grupy paratopologicznej.
Dodano topologię Sorgenfreya jako kontrprzykład dla ciągłości odwracania
oraz grupę Kleina z topologią dyskretną, jedyną topologią Hausdorffa
na jej zbiorze. Rozdział 01 bez zmian.

## Rozdział 03 — zakres szkicu

Otwarta projekcja na przestrzeń warstw i kryterium Hausdorffa dla
dowolnej podgrupy; ciągłość działań na ilorazie normalnym; pierwsze
twierdzenie o izomorfizmie z warunkiem otwartości na obraz; działania
ciągłe i warunki identyfikacji topologii orbity. Przykłady:
\(S_3/\{\mathrm{id},(12)\}\), \(\mathbb R/\mathbb Z\),
\(\mathbb R/\mathbb Q\) oraz orbita z topologią ściśle słabszą
od topologii warstw. Ogólne wyniki o zachowaniu zwartości i zwartości
lokalnej przez przestrzenie warstw należą do 04. Rozdziały 01–02 bez
zmian; 03 pozostaje szkicem recenzenckim, bez formalnych odbiorów.
