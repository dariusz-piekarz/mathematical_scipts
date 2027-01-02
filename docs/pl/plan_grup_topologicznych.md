# Grupy topologiczne — plan skryptu i szkic do recenzji

Cel: samodzielny skrypt z teorii grup topologicznych, nie kurs
przygotowawczy do grup Liego ani teorii reprezentacji. Własności
topologiczne badamy razem z ich konsekwencjami algebraicznymi.
Definicje, potrzebne fakty pomocnicze, dowody głównych wyników
oraz przykłady i kontrprzykłady umieszczamy w skrypcie; odsyłacze
do AA i GT prowadzą do szerszego omówienia, a nie zastępują
argumentów potrzebnych w głównym toku. W rozdziałach 01–02
podajemy wymagane minimum algebry i topologii ogólnej przy
pierwszym użyciu; dłuższe fakty ogólne można zebrać w dodatku.

[Skład szkicu](../../books/pl/topological_groups.tex) używa
szkieletu składu samodzielnego rozdziału [GT-24](../../books/pl/general_topology_ch24.tex).
Treściowym szkieletem dalszych rozdziałów jest
[kanoniczny GT-24](../../chapters/pl/general_topology/24-grupy-topologiczne-i-przestrzenie-jednorodne.tex).
Nie wycinamy go z Topologii ogólnej i nie zmieniamy jego etykiet.
Wpis katalogowy wprowadzono na gałęzi recenzenckiej w ramach migracji Haara; nie oznacza to odbioru produkcyjnego ani E3/DG-01.

| Nr roboczy | Zakres | Źródło i dalsza praca |
|---|---|---|
| 01 | Algebra potrzebna dalej: podgrupy i translacje, warstwy, normalność i podgrupy charakterystyczne, normalny rdzeń, rozkład homomorfizmu przez jądro, orbity i stabilizatory. | [Szkic](../../chapters/pl/topological_groups/01-algebra-potrzebna-w-teorii-grup-topologicznych.tex) na podstawie AA‑01/02/03/06; do recenzji Sol. |
| 02 | Topologia przy jedynce: mnożenie, odwracanie, translacje, sprzężenia, warunki lokalne i ciągłość homomorfizmów. Domknięcia podgrup oraz podgrupy otwarte. | [Szkic](../../chapters/pl/topological_groups/02-topologia-grup-przy-jedynce.tex) na podstawie GT‑24, sekcje 1–3; zależności GT‑03/04/05, bez części jednostajnej. |
| 03 | Przestrzeń warstw, topologia ilorazowa, grupa ilorazowa, działania ciągłe. Otwarta projekcja, Hausdorffowość, przejście od orbit do przestrzeni jednorodnych. | [Szkic](../../chapters/pl/topological_groups/03-przestrzenie-warstw-i-ilorazy.tex) na podstawie GT‑24, sekcja 4. Przykłady rozdzielają normalność od domkniętości oraz topologię warstw od topologii orbity. |
| 04 | Zwartość, zwartość lokalna i spójność. Podgrupy domknięte, iloczyny i przestrzenie warstw; składowa jedynki i całkowicie niespójny iloraz. | [Szkic](../../chapters/pl/topological_groups/04-zwartosc-i-spojnosc.tex): zwartość w obie strony dla warstw, kryterium dla dowolnych produktów, składowa jedynki i własność jej ilorazu. |
| 05 | Lewa, prawa i dwustronna struktura jednostajna; metryzowalność Birkhoffa–Kakutaniego; zupełność i uzupełnienie Raikova. | [Szkic](../../chapters/pl/topological_groups/05-struktury-jednostajne-i-zupelnosc.tex): pełny dowód metryzowalności, rozróżnienie zupełności i konstrukcja uzupełnienia dwustronnego. |
| 06 | Struktura grup lokalnie zwartych: własność Baire’a i twierdzenie o otwartym homomorfizmie; twierdzenie van Dantziga; grupy proskończone. | [Szkic](../../chapters/pl/topological_groups/06-grupy-lokalnie-zwarte-i-proskonczone.tex): normalny rdzeń z 01 i skończone ilorazy dyskretne z 03 wykorzystano w opisie zwartej grupy całkowicie niespójnej. |
| 07 | Miara Haara i funkcja modularna. | [Rozdział przeniesiony z ME-23](../../chapters/pl/topological_groups/07-miara-haara-na-grupach-lokalnie-zwartych.tex); źródło i etykiety mają jednego właściciela. |

| 08 | Rozszerzenia grup topologicznych, sekcje i iloczyny półproste. | Włączony do tomu na gałęzi kandydata GRTOP-08, bez scalenia z ITER6. |
| 09 | Działania właściwe, topologia przestrzeni orbit i właściwość działania na przestrzeni warstw. | [Szkic](../../chapters/pl/topological_groups/09-dzialania-wlasciwe-i-przestrzenie-orbit.tex) na osobnej gałęzi, bez włączenia do tomu. |
| 10 | Grupy lokalnie zwarte abelowe: grupa charakterów z topologią zwarto-otwartą, duale grup standardowych, dualność Pontriagina. | Propozycja zakresu. Zacząć od przykładów i twierdzeń dowodzonych wewnątrz tomu, następnie rozliczyć zależności pełnej dualności. |
| 11 | Grupy zwarte widziane przez reprezentacje: rozdzielanie punktów oraz konsekwencje twierdzenia Petera–Weyla dla samej grupy. | Propozycja zakresu. Wprowadzić potrzebne minimum reprezentacji; nie powielać osobnego kursu ani całej analizy harmonicznej. |
| 12 | Struktura grup lokalnie zwartych: generowanie zwarte, część spójna i iloraz całkowicie niespójny, przykłady i granice twierdzeń strukturalnych. | Propozycja domknięcia tomu. Wykorzystać van Dantziga z 06 bez ponownego dowodu; związek z grupami Liego jako dalszy kierunek, nie założenie rdzenia. |

Rdzeń 01–07 jest samodzielny; rozdziały 08–09 go rozwijają.
Rozdziały 10–12 to robocza propozycja domknięcia teorii.
Grupy Liego, analiza harmoniczna i reprezentacje nie zastępują
głównego toku topologicznego.

## Rozdział 07: migracja miary Haara

Zgodnie z decyzją autora całość dawnego ME-23 przenosimy
do Grup topologicznych jako **GRTOP-07**. Zachowujemy istniejące
etykiety (także końcówkę -23) oraz treść i dowody. Odwołania
do wcześniejszych rozdziałów ME są teraz kwalifikowane.
Teoria miary kończy się na ME-22, bez renumeracji 01–22.
Rozdział ma jedno kanoniczne źródło, a dotychczasowe kwalifikowane
odsyłacze obsługują aliasy. Odbiór produkcyjny pozostaje odrębny.

### Naprawy po audytach GRTOP-07

Poprawiono pierwsze użycia symboli i zakres hipotez, podano lokalne
dowody istnienia funkcji odcinającej i końcowego kroku jednoznaczności,
rozdzielono ciągłość od zamiany kolejności całkowania w lokalnym
lemacie Fubiniego i wskazano dowód zwartości produktu w 04.
Uzgodniono modele torusa oraz współrzędne grupy afinicznej z 05.
Części o grupach Liego oznaczono jako uzupełnienia. Wszystkie
40 etykiet i aliasy po migracji zachowano.

Po ponownym odczycie przeniesiono definicję miary Radona przed
definicję Haara, objaśniono części dodatnią i ujemną funkcji,
rozpisano oszacowania dla obu kolejności całkowania oraz wskazano
normalizację miary na grupie macierzy odwracalnych.

Doprecyzowano, że normalizacja przez całkę z funkcji wyznacza
jedyną lewostronną miarę Haara, oraz zapisano wagę inwersji
jawnie jako odwrotność wartości funkcji modularnej.

Blob źródła: `5d42007401a9858ca0df57b5495945613e932105` (poprzednio
`57bb647d7e381948f4a801d4154a152a594f2e6e`).
Odświeżono manifest GRTOP, nie zmieniono źródeł ani manifestu ME.
To naprawa na gałęzi recenzenckiej, bez formalnego odbioru
E3/DG-01/S3/R3 i bez scalenia z ITER6.

### Przygotowanie techniczne do ITER6

Próbne scalenie źródeł GRTOP-01–07 z ITER6
(`3f807857e3b1cf26e440d290dbc02a59acaceea5`) nie wykazało
konfliktów tekstowych. Zachowano równoległą zmianę AZ1 w katalogu
i strukturę ME-01–22. Na połączonej wersji oba manifesty były
zgodne i przeszło 30 testów źródeł oraz regresji.

Przypisano dziewięć dotąd nierozpoznanych wejść do kontroli
Haara, Readera lub globalnego indeksu. Zmiana wspólnego parsera
nadal wymaga pełnej kontroli odsyłaczy i nie jest sama w sobie
wejściem kompilacji TeX. Próba routingu nie zgłosiła już
nieprzypisanych ścieżek (74 testy routera i trzy regresje Readera,
w tym eksport GRTOP-07). Regresje, manifesty i PDF dla migracji
uruchamiają się również na PR do ITER6. Nie nadano formalnego
statusu odebrania ani nie scalono zmian.

### Korekta terminologii na potrzeby odbioru

W GRTOP-02 i 05 doprecyzowano odpowiednio topologię podprzestrzeni
oraz odwzorowanie z liczb wymiernych w rzeczywiste. W HA-02, 09,
18–21 rozliczono 12 zgłoszeń: 8 precyzyjniej opisanych relacji lub
sformułowań i 4 jawne dziedziny całkowania. Zweryfikowano równoważność
zmienionych zdań oraz zachowano etykiety, odsyłacze i historyczne
świadectwa audytu. Bez ponawiania dowodów GRTOP-07 i bez nadawania
nowych formalnych statusów.

| Rozdział | Blob przed korektą | Blob po korekcie |
|---|---|---|
| `02-jadro-dirichleta-i-zbieznosc-punktowa.tex` | `d0f3cb2e53911529135109194540d3de30f644d0` | `d0a2ba6a40e9ff33c64211748a21e45bd8732d9c` |
| `09-operator-maksymalny.tex` | `3a512c37ff793c7773f9a18733521964ec11a80c` | `071b2dfc846354d1cd5675363f63e7813e63cf0f` |
| `18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex` | `dcafa8e332c40318c60bfdd3c256f1d92c549043` | `1c8207cc9a1089b2665bde6e3e60bb2934c64084` |
| `19-przestrzenie-lorentza-i-interpolacyjne.tex` | `f053958a5358b7a6cb548c6b2d3b34a9da0493ed` | `4e3628a9627a81a0fb48a0ad02ebb8e64722849f` |
| `20-przestrzenie-hardyego.tex` | `24d1f6ac1e2288b1a3fcb3c7505369ed71cbc816` | `f423edc06ac094a4ca56131885f96f527031658c` |
| `21-bmo-i-dualnosc.tex` | `672a4fa3198e0dc025978f5b5cf942660f8edd7e` | `77eeb272579a7c18d59e7a44e08909e27f395a5d` |
| `02-topologia-grup-przy-jedynce.tex` | `bd0ebd2b7771453cb0a814d7790d76f1ef7750a4` | `0cbc1cd074d81c17b8a3f4178b9b44e8f9efd09c` |
| `05-struktury-jednostajne-i-zupelnosc.tex` | `4e0fd7ff98522d890e9c309110223b87a19ef242` | `e331ee04e3d61e5cd421e642bc731f4c004d5225` |

Po korekcie terminologii lokalny odczyt na połączonym drzewie
(`e6f487c9e49f0e9cea126e59acbe6fb92cdf3fc5`) przeszedł
routing, pełną bramkę odsyłaczy i terminologię (zero blokad).
Skład HA ujawnił trzy wcześniejsze brakujące importy AUX z DT.
Uzupełniono listę importów w masterze HA. Nie zmieniono etykiet
ani tekstu rozdziałów w tej poprawce technicznej. Odbiór
produkcyjny i statusy formalne pozostają odrębne.

Materiały porównawcze do 06: [L. Kramer, *Topological Groups*, sekcja o grupach lokalnie zwartych](https://www.uni-muenster.de/AGKramer/content/ch1.pdf)
oraz [G. Willis, wykłady o twierdzeniu van Dantziga](https://www.fields.utoronto.ca/programs/scientific/13-14/harmonicanalysis/slides/Lec1.pdf#page=4).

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

### GRTOP-01 — odczyt i naprawa DG-01

Domknięto uwagi do bijekcji warstw i do kryterium podgrupy
dla jądra oraz obrazu. Zakres kontroli i dokładne bloby zapisano
w [raporcie E3/DG-01](../../audits/topological_groups/2026-12-21-GRTOP-01-E3-DG01.md).
[Wspólny S3/R3](../../audits/topological_groups/2026-12-21-GRTOP-01-S3-R3.md)
zakończono lokalnie: związano parametry obu wzorów i rozpisano
aksjomaty działania w przykładzie S₃. Odbiór produkcyjny pozostaje osobny.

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

Po recenzji 03 dodano uniwersalny iloraz Hausdorffa
\(G/\overline N\) wraz z zastosowaniem do \(\mathbb R/\mathbb Q\)
oraz kryteria otwartości i domkniętości podgrup ilorazu. Na potrzeby
rozdziału 06 dodano wniosek: iloraz przez podgrupę normalną otwartą
jest dyskretny, a w przypadku grupy zwartej także skończony.

Po przeglądzie oznaczeń w 01–03 objaśniono wcześniej translacje
zbiorów, identyczność i transpozycje oraz podstawowy język topologii.
Rozpisano krok potęgowania małych otoczeń, także dla jednego
kroku iteracji, a przed użyciem zwartości zebrano potrzebne fakty.
W przykładzie okręgu jawnie sprawdzono ciągłość działań.

## Rozdział 04 — zakres szkicu

Materiał oparto na GT‑24 (koniec sekcji o ilorazach i sekcja
o składowych). Uzupełniono go o dowód zwartości grupy przy
zwartej podgrupie i zwartej przestrzeni warstw, kryterium zwartości
lokalnej dowolnego produktu wraz z potrzebnym dowodem Tichonowa
oraz dowód całkowitej niespójności ilorazu przez składową jedynki
i jego własność uniwersalną. Kluczowe kontrprzykłady to
\(\mathbb R^{\mathbb N}\) i \(V_4^{\mathbb N}\).
Rozdziały 01–03 bez zmian; 04 pozostaje szkicem recenzenckim.

## Uzupełnienie rozdziału 01 — normalność

Dodano definicję podgrupy charakterystycznej, kontrprzykład w grupie
Kleina oraz normalny rdzeń z dowodem zachowania skończonego indeksu. W przykładzie
stabilizatora w \(S_3\) obliczono rdzeń. W 06 skończone przecięcie
sprzężeń posłuży do znalezienia otwartej podgrupy normalnej w zadanej
otwartej podgrupie grupy zwartej.

Po recenzji 04 rozpisano zastosowanie lematu Zorna i konstrukcję
ultrafiltrów na czynnikach, doprecyzowano włókna ograniczonej
projekcji oraz zapis uniwersalnego rozkładu przez składową jedynki.
W przykładach wyjaśniono niezwartość prostej i wskazano wcześniejszą
definicję dyskretnej grupy Kleina.

Po powtórnej recenzji 02–04 doprecyzowano pierwsze użycia domknięcia,
warunku T1 i odwzorowania otwartego oraz konwencję oznaczeń w 04.

## Rozdział 05 — zakres szkicu

Trzy struktury jednostajne i ich wspólna topologia; dowód
Birkhoffa–Kakutaniego przez metrykę łańcuchową; zupełność
lokalnie zwartych grup i przykład rozróżniający lewą zupełność
od dwustronnej. Uzupełnienie jednostajne skonstruowano jako
domknięcie w iloczynie uzupełnień metrycznych. W dowodzie
Raikova oddzielono przedłużenie działań od identyfikacji
struktury uzupełnienia z dwustronną strukturą grupową.
Źródło porównawcze: [E. C. Nummela, *The completion of a topological group*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5191CBEAAF93CB66E4B3639AD7B31DCA/S0004972700006250a.pdf).
Rozdziały 01–04 bez zmian; 05 pozostaje szkicem recenzenckim.

Po audycie 05 doprecyzowano typ pseudometryki i wybór ogniwa,
rozpisano niezależność odległości od reprezentantów oraz
dowód aksjomatów grupy po przedłużeniu działań. W przykładzie
wymiernym jawnie wskazano bazę relacji bliskości.

## Rozdział 06 — zakres szkicu

Własność Baire’a grup lokalnie zwartych i twierdzenie o otwartym
homomorfizmie (dziedzina lokalnie zwarta i σ-zwarta, przeciwdziedzina
Baire’a). Dowód van Dantziga obejmuje lemat o otwarto-domkniętych
otoczeniach i konstrukcję stabilizatora zwartego otwartego zbioru.
W przypadku zwartym normalny rdzeń daje bazę otwartych podgrup
normalnych, a argument ze skończonymi przecięciami prowadzi do granicy
odwrotnej. Przykłady: produkt grup Kleina, addytywne liczby całkowite
p-adyczne oraz lokalnie zwarta, całkowicie niespójna grupa niezwarta.
Materiał porównawczy do otwartych homomorfizmów:
[D. Dikranjan, *Introduction to Topological Groups*, §7](https://users.dimi.uniud.it/~dikran.dikranjan/ITG.pdf#page=54).
Rozdziały 01–05 bez zmian; 06 pozostaje szkicem recenzenckim.

Po audycie 06 odróżniono własność Baire’a od używanej w dowodzie
konsekwencji o pokryciu całej przestrzeni. Rozpisano ciągłość mapy
do granicy odwrotnej i wykazano, że rzuty grupy addytywnej liczb
całkowitych p-adycznych dają wskazane skończone ilorazy topologiczne.

### GRTOP-02: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-02-E3-DG01.md) dokumentuje sprawdzenie rozdziału i trzy lokalne poprawki: bazę Sorgenfreya, miejsce przekątnej w dowodzie o centralizatorach oraz kontekst sekcji o podgrupach. Nie zmieniono twierdzeń ani odsyłaczy. Następnie jeden wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

[Odczyt S3/R3](../../audits/topological_groups/2026-12-21-GRTOP-02-S3-R3.md) i lokalna kontrola pięciu poprawek zakończone. Definicje otoczenia, bazy i regularności są jawne; kontekst i kwantyfikatory doprecyzowano bez zmiany twierdzeń. Następnie GRTOP-03, wspólny E3/DG-01. Odbiór techniczny i formalne statusy po integracji pozostają otwarte.

### GRTOP-03: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-03-E3-DG01.md) dokumentuje odczyt rozdziału i trzy lokalne poprawki: zmianę reprezentanta w przykładzie S3, opis okręgu jako ilorazu oraz aksjomaty działania na warstwach. Bez zmiany twierdzeń. Następnie jeden wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

[Odczyt S3/R3](../../audits/topological_groups/2026-12-21-GRTOP-03-S3-R3.md) i lokalna kontrola czterech zakresów zakończone. Doprecyzowano typy map ilorazowych i działań, przeciwdziedzinę homomorfizmu na obraz oraz topologię orbity. Następnie GRTOP-04, wspólny E3/DG-01. Odbiór techniczny i formalne statusy po integracji pozostają otwarte.

### GRTOP-04: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-04-E3-DG01.md) dokumentuje odczyt rozdziału i trzy lokalne poprawki: jawne użycie wyboru w dowodzie Tichonowa, status topologiczny ilorazu przez składową jedynki i przykład okręgu pomnożonego przez grupę Kleina. Bez zmiany twierdzeń. Następnie jeden wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

[Odczyt S3/R3](../../audits/topological_groups/2026-12-21-GRTOP-04-S3-R3.md) i lokalna kontrola czterech zakresów zakończone. Doprecyzowano topologie na przestrzeniach warstw, oznaczenia i bazę produktu, rodzinę zbiorów domkniętych i definicję ultrafiltru oraz topologie przy spójnych przeciwobrazach. Następnie GRTOP-05, wspólny E3/DG-01. Odbiór techniczny i formalne statusy po integracji pozostają otwarte.

### GRTOP-05: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-05-E3-DG01.md) dokumentuje odczyt rozdziału i trzy lokalne poprawki: domknięcie sekcji relacji, zagnieżdżenie relacji w pseudometryce łańcuchowej oraz oszacowanie całego ogona sieci przy przejściu od metrycznej zupełności dla ciągów do zupełności dla sieci. Bez zmiany twierdzeń. Następnie jeden wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

### GRTOP-05: S3/R3 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-05-S3-R3.md) zamyka lokalny odczyt czterech zakresów: relacje i topologie domknięć, sieci Cauchy'ego, konstrukcja uzupełnienia oraz porównanie dwóch jednostajności w dowodzie Raikova. Oba manifesty zgodne, 30 testów zaliczonych, lokalny PDF ma 59 stron. Następnie GRTOP-06, wspólny E3/DG-01. Bez formalnego odbioru i scalenia.

### GRTOP-06: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-06-E3-DG01.md) obejmuje przykłady, dowody i cztery lokalne poprawki: kolejność definicji, jawne założenie Hausdorffa w twierdzeniu o otwartym homomorfizmie, otoczenia otwarto-domknięte oraz projekcje i zgodność w granicy odwrotnej. Oba manifesty zgodne, 30 testów zaliczonych; lokalny PDF ma 60 stron. Następnie wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

### GRTOP-06: S3/R3 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-06-S3-R3.md) zamyka lokalne doprecyzowania zakresu twierdzeń, topologii i oznaczeń. W szczególności twierdzenie charakteryzacyjne definiuje układ skończonych ilorazów wraz z mapami przejścia przed podaniem izomorfizmu. Oba manifesty zgodne, 30 testów zaliczonych, lokalny PDF ma 60 stron. Następnie GRTOP-07, wspólny E3/DG-01. Formalny odbiór i scalenie pozostają otwarte.

### GRTOP-07: wspólny E3/DG-01 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-07-E3-DG01.md) obejmuje dowody, przykłady i lokalną kontrolę czterech poprawek: konwencja regularności i pokrycia, doprecyzowanie dowodu jednoznaczności, hipotezy o topologii w przykładach oraz obliczenia trygonometryczne i radialne. Oba manifesty zgodne, 30 testów zaliczonych; lokalny PDF ma 60 stron. Następnie wspólny S3/R3 (DK-01). Bez formalnego odbioru i scalenia.

### GRTOP-07: S3/R3 i odczyt poprawek

[Raport](../../audits/topological_groups/2026-12-21-GRTOP-07-S3-R3.md) zamyka lokalne poprawki definicji, dziedzin, warunków całkowalności oraz kontekstu wzorów i przykładów. Oba manifesty zgodne, 30 testów zaliczonych; lokalny PDF ma 61 stron. Następnie odbiór techniczny GRTOP i migracji dawnego ME-23 względem ITER6, z odsyłaczami, manifestami i artefaktami. Bez ponawiania matematyki niezmienionych jednostek i bez scalenia przed przejściem bramek.

## GRTOP-08 — rozszerzenie skryptu po rdzeniu 01–07

[Rozszerzenia grup topologicznych i iloczyny półproste](../../chapters/pl/topological_groups/08-rozszerzenia-i-iloczyny-polproste.tex). Przydział: Cody, na osobnej gałęzi rozdziału 08. Bez zmian w PR #83, aktywnym spisie rozdziałów ani w manifestach. Punkt wyjścia: iloraz i otwartość projekcji z GRTOP-03, algebraiczne rozszczepienie z AA-06 i model afiniczny z GRTOP-07. Rozdział rozdziela ciągłą sekcję, która daje współrzędne przestrzeni, od ciągłego homomorfizmu-sekcji, który wyznacza mnożenie półproste. Przypadek bez rozszczepienia korzysta z istniejącego ilorazu liczb rzeczywistych przez całkowite. Por. też [A. Iozzi, wykład ETH o iloczynach półprostych](https://metaphor.ethz.ch/x/2025/fs/401-3225-00L/sc/lecture-20.02.pdf#page=4).

[Audyt naprawczy i odczyt poprawek](../../audits/topological_groups/2026-12-21-GRTOP-08-audyt-naprawczy.md): rozdzielono rodzaje sekcji, dopisano kroki konstrukcji iloczynu półprostego i doprecyzowano zapis obu przykładów. Próbna kompilacja poprawionego składu 01–08: 65 stron. Nie nadawano formalnych statusów.

Kompilacja próbna wspólnego składu 01–08: 64 strony, bez brakujących odsyłaczy i przepełnień. Blob szkicu: `f7fc9ce1f60d0ab6e3768b92abc22de8a7837820`; baza rozdziałów 01–07: `5b33c655e5046f76eb1853d6c8f3f6c1d702c99c`. Użyte 6 lokalnych celów i kwalifikowany cel AA-06 sprawdzono przed zapisem.

[Wspólny E3/DG-01 i odczyt dwóch poprawek](../../audits/topological_groups/2026-12-21-GRTOP-08-E3-DG01.md): rozwinięto uzasadnienie ciągłości obu operacji i podano właściwy odsyłacz dla otwartości projekcji. Odczyt zmienionych miejsc zakończony. Próbna kompilacja: 65 stron. Bez formalnego odbioru.

[Odczyt S3/R3 i sprawdzenie poprawek](../../audits/topological_groups/2026-12-21-GRTOP-08-S3-R3.md): jawne topologie i warunki rozszerzenia w obu przykładach. Sprawdzono tylko zmienione miejsca; lokalna kontrola kompletności domknięta. Następnie: oddzielny odbiór techniczny GRTOP-08, z kompilacją i weryfikacją odsyłaczy na aktualnym blobie. PR #83 bez zmian.

[Kandydat włączenia](../../audits/topological_groups/2026-12-21-GRTOP-08-kandydat-wlaczenia.md): kanoniczne źródło bez zmian, spis główny i katalog zgodne, lokalne testy zakresowe zaliczone. Nie scalono z ITER6. PR #83 pozostaje oddzielny.


## GRTOP-09 — działania właściwe i przestrzenie orbit

Przydział Cody. [Szkic rozdziału](../../chapters/pl/topological_groups/09-dzialania-wlasciwe-i-przestrzenie-orbit.tex) na odrębnej gałęzi, oparty na kandydacie 08 `fae1baed48b6b59428c64c1aed68c88d11b869a4`; nie zmienia PR #83, gałęzi 08, mastera ani manifestów. W GRTOP-03 pozostają definicja działania i podstawowe porównanie topologii orbity z przestrzenią warstw (blob `249306a5db8fd10e5b9928f0481bc92c5e200ddf`). Kanoniczny GT-24 nie ma tu zastępować rozwiniętej teorii działań właściwych. Za materiał porównawczy posłużył [L. Kramer, *Locally Compact Groups and Lie Groups*, rozdział 2](https://www.uni-muenster.de/AGKramer/content/ch2.pdf#page=12).

Szkic daje otwartość projekcji orbit, kryterium Hausdorffa przez domkniętość relacji orbit, kryterium właściwości dla par zwartych zbiorów, konsekwencje przy zwartości lokalnej przestrzeni działania oraz równoważność właściwości działania na przestrzeni warstw ze zwartością stabilizatora. Przykłady: translacje całkowite, obroty płaszczyzny i działanie przez niewymierny obrót okręgu. Lokalna próba parsera Reader: 6/6 odsyłaczy rozpoznano. Bez kompilacji, formalnych statusów ani aktywacji. [Audyt naprawczy i odczyt poprawek](../../audits/topological_groups/2026-12-21-GRTOP-09-audyt-naprawczy.md): ujednoznaczniono konwencje, uzupełniono dowód dla przestrzeni warstw i doprecyzowano trzy przykłady. Następnie: wspólny E3/DG-01.

[Odczyt E3/DG-01 i poprawki](../../audits/topological_groups/2026-12-21-GRTOP-09-E3-DG01.md): doprecyzowano ciągłość, kryterium właściwości i miejsce użycia lokalnej zwartości w twierdzeniu o orbitach. Obie zmiany sprawdzone lokalnie. Następnie: wspólny S3/R3, bez formalnego odbioru.

[Odczyt S3/R3 i sprawdzenie poprawek](../../audits/topological_groups/2026-12-21-GRTOP-09-S3-R3.md): doprecyzowano wnętrze otoczenia, zwarte zbiory reprezentantów oraz kwantyfikację w przykładzie obrotu. Następnie: odbiór techniczny GRTOP-09, bez zmian PR #83 i aktywnego spisu.


## Decyzja o kolejności integracji i początek GRTOP-10

Najpierw kończymy cały skrypt, według roboczego planu 01–12.
Nie scalamy osobno GRTOP-01–07, 08 ani 09 i nie rozszerzamy otwartego
PR #83 w trakcie pisania. Na końcu przygotujemy jednego kandydata
względem aktualnego ITER6 i rozliczymy wspólne bramki wyłącznie
na rzeczywistych wejściach. Zależne szkice przygotowujemy na
osobnych gałęziach, bez zmian produkcyjnych.

[Szkic GRTOP-10](../../chapters/pl/topological_groups/10-charaktery-i-dualnosc-grup-abelowych.tex) na gałęzi draft/grtop-10-dualnosc-abelowa,
opartej na `ed1dee8060c5819fc5586f6a8e7314704bfec08b`; przydział Cody. Pierwsza część definiuje
charaktery i topologię dualu oraz wyprowadza duale liczb całkowitych,
okręgu i prostej. Topologia zwarto-otwarta pozostaje materiałem
ogólnym GT-18 (blob `763d3fc7d3cd54aebbed88657e7de20f9310ee48`); potrzebny tu przypadek
okręgu otrzymał własny krótki dowód w samodzielnym skrypcie.
Materiał porównawczy: [notatki MIT o dualności](https://math.mit.edu/classes/18.785/2019fa/LectureNotes18.pdf#page=13).
Druga część dowodzi, że grupa dualna grupy dyskretnej jest zwarta,
a grupa dualna grupy zwartej jest dyskretna; wprowadza odwzorowania dualne
oraz dowodzi ciągłości kanonicznego odwzorowania do podwójnej grupy dualnej.
Trzecia część dowodzi lokalnej zwartości grupy dualnej metodą
produktową i identyfikuje grupę dualną ilorazu z anihilatorem.
Czwarta część dowodzi rozdzielania punktów dla grup dyskretnych
(przedłużanie charakteru z podgrupy) i zwartych (miara Haara,
zwarty operator splotowy i twierdzenie spektralne).
Piąta część domyka dowód dualności Pontriagina: dowodzi dualności
w przypadkach zwartego i dyskretnego, następnie właściwości i
otwartości ograniczenia charakterów do podgrupy otwartej i składa
iniektywność, surjektywność oraz otwartość odwzorowania kanonicznego.
Dowód używa zasady strukturalnej: otwarta podgrupa izomorficzna z
iloczynem przestrzeni euklidesowej i grupy zwartej. Wynik przywołano
jako niezależną zależność; por. [Clausen i Scholze, wykład IV](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf#page=24).
Po audycie naprawczym dodano przed twierdzeniem osobny blok strukturalny: domknięcie podgrupy cyklicznej, dyskretna podgrupa ze zwartym ilorazem, rozdzielanie punktów w przypadku ogólnym, a następnie wydzielenie części euklidesowej i rozszczepienie zwartego jądra. Dowód używa jedynie wcześniej udowodnionej dualności zwarte–dyskretne, nie ogólnej dualności Pontriagina. Por. [Dikranjan, Introduction to Topological Groups, §9.2 i §11.3](https://users.dimi.uniud.it/~dikran.dikranjan/ITG.pdf#page=79). Nowy blok wymaga własnego odczytu naprawczego przed wspólnym E3/DG-01; bez scalenia.
Następnie: audyt naprawczy GRTOP-10. Nie traktujemy
ciągłości odwzorowania ewaluacyjnego jako dowodu jego bijektywności.
Na tym etapie nie przypisuje się rozdziałowi pełnej dualności,
formalnego odbioru ani aktywacji. Rozdziały 11–12 pozostają w planie.

## Konwencja terminologiczna tomu

W całym GRTOP zwykłą funkcję między przestrzeniami nazywamy odwzorowaniem, np. odwzorowaniem ilorazowym, właściwym lub dualnym. Terminu „mapa” używamy wyłącznie w sensie mapy rozmaitości. Na roboczej gałęzi całego tomu poprawiono 62 użycia w rozdziałach 03–09, zachowując 14 użyć dotyczących lokalnych map rozmaitości w rozdziale 07. Rozdział 10 poprawiono osobno. Zachowano wszystkie etykiety, odsyłacze, środowiska i wzory; sprawdzono manifest GRTOP wygenerowany z aktualnych źródeł. Bez ponawiania dowodów, zmiany PR #83 i scalenia do ITER6.

[Audyt bloku strukturalnego i poprawki](../../audits/topological_groups/2026-12-21-GRTOP-10-audyt-bloku-strukturalnego.md): zakończono lokalne poprawki w całym GRTOP-10, w tym w przejściu od rozszczepienia algebraicznego do topologicznego. HA-25 pozostaje równoległym dowodem analitycznym, nie zależnością. Następnie: wspólny E3/DG-01.

[Audyt E3/DG-01 i odczyt poprawek GRTOP-10](../../audits/topological_groups/2026-12-21-GRTOP-10-E3-DG01.md): zapisano rachunek samosprzężoności operatora i rozpisano niezależność od mianownika w globalnym podniesieniu. Następnie wspólny S3/R3.

[Audyt S3/R3 i sprawdzenie poprawek GRTOP-10](../../audits/topological_groups/2026-12-21-GRTOP-10-S3-R3.md): poprawiono zapis części rzeczywistej, kontekst topologiczny restrykcji i typ odwzorowania przy rozszczepieniu. Następnie odbiór techniczny w próbnym składzie 01–10; bez scalenia do ITER6.


## GRTOP-11 — reprezentacje grup zwartych

[Szkic](../../chapters/pl/topological_groups/11-reprezentacje-grup-zwartych.tex) na gałęzi draft/grtop-11-reprezentacje-zwartych, przydział Cody.
Baza źródeł: `b586f843804df1c399e354896b571b0a4a2d0870`; późniejszy lokalny raport techniczny GRTOP-10
nie zmienia źródeł. Rozdział nie jest włączony do mastera i nie
zmienia manifestów. Własności miary Haara pozostają w GRTOP-07.
TR-01 i TR-02 są właścicielami klasycznej teorii reprezentacji
skończonych; tu uogólniamy uśrednianie na zwarte grupy topologiczne
i określamy konsekwencje dla topologii grupy. GRTOP-10 pozostaje
właścicielem charakterów i dualności abelowej. Materiał porównawczy:
[P. Etingof, Representations of Compact Topological Groups](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/mit18_755_s24_lec11_pdf/).

Części rozdziału: reprezentacje ciągłe, unitarność z uśredniania
miarą Haara, pełna redukowalność, lemat Schura i ortogonalność
współczynników; przykład O(2); rozdzielanie punktów przez reprezentacje,
twierdzenie Petera–Weyla w postaci współczynnikowej oraz odzyskanie
topologii zwartej grupy z reprezentacji. W kroku spektralnym
uwzględnia się nieprzemienność, nie przenosi jednoczesnej
diagonalizacji z GRTOP-10. Następnie audyt naprawczy GRTOP-11.
Bez scalenia do ITER6.
