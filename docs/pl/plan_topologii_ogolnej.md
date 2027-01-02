# Topologia ogólna — plan rozdziałów i audytów

**Obowiązująca procedura i aktualność:** [AGENTS.md](../../AGENTS.md) określa aktualne zasady audytów, stabilizacji, integracji i CI/PDF. Dawne instrukcje proceduralne oraz datowane statusy poniżej są zapisem historycznym; nie ustanawiają dodatkowych bramek ani nie zastępują aktualnych rejestrów [E3](../../catalog/example_detail_audit.json) i [DG-01](../../catalog/global_detail_audit.json). Aktualną numerację i aktywne źródła należy ustalać z katalogu książek. Zachować szczególne zatwierdzone wymagania tematyczne i techniczne, o ile nie kolidują z nowszymi decyzjami.


Stan: 22 listopada 2026. Źródłem prawdy dla rozdziałów włączonych do książki jest `catalog/books.json`, a dla wyników kompilacji i testów: GitHub Actions na gałęzi `biblioteka-matematyczna-iteracja-6`.

## Zakres i kolejność

| Nr | Zakres | Stan |
| --- | --- | --- |
| 01 | Przestrzenie topologiczne | po audytach |
| 02 | Operacje topologiczne na zbiorach | po audytach |
| 03 | Odwzorowania ciągłe | po audytach |
| 04 | Konstrukcje przestrzeni topologicznych | po audytach |
| 05 | Aksjomaty oddzielania | po audytach |
| 06 | Zbieżność topologiczna, sieci i filtry | po audytach |
| 07 | Zwartość, twierdzenie Tychonoffa, zanurzanie w kostkę | po audytach |
| 08 | Spójność i spójność łukowa | po audytach |
| 09 | Aksjomaty przeliczalności i własność Lindelöfa | po audytach |
| 10 | Metryzowalność i twierdzenie Urysohna | po audytach |
| **11** | **Zupełność, kategoria i twierdzenie Baire'a (wersja metryczna)** | **stabilny — audyt 6** |
| **12** | **Przestrzenie jednostajne, jednostajna ciągłość, ciągi, sieci i filtry Cauchy'ego** | **stabilny — audyt 3** |
| **13** | **Zupełność jednostajna i uzupełnienia metryczne/jednostajne** | **stabilny — audyt 05** |
| **14** | **Zwartość lokalna, twierdzenie Baire'a, podprzestrzenie, iloczyny, przeliczalność w nieskończoności i wyczerpania zwarte** | **stabilny — audyt 03** |
| **15** | **Parazwartość, lokalnie skończone pokrycia i podziały jedności; związki z metryzowalnością** | **stabilny — audyt 06; twierdzenia Stone’a i Nagaty–Smirnowa z pełnymi dowodami** |
| **16** | **Topologia wyznaczona przez funkcje, przestrzenie całkowicie regularne, uzwarcenia i ich równoważność** | **stabilny — audyt 03** |
| **17** | **Uzwarcenie Aleksandrowa i uzwarcenie Čecha–Stone’a: konstrukcje, własności uniwersalne, minimalność, maksymalność i przykłady** | **stabilny — audyt 03; pełne dowody konstrukcji i własności uniwersalnych** |
| **18** | **Przestrzenie odwzorowań, topologia zwarto-otwarta, zbieżność jednostajna na zbiorach zwartych, ewaluacja, prawo wykładnicze, metryzacja i zupełność** | **stabilny — audyt 03; pełne dowody i walidacja CI/PDF** |
| **19** | **Przestrzenie polskie, podprzestrzenie G-delta, zbiory borelowskie i hierarchia indeksowana przeliczalnymi liczbami porządkowymi** | **stabilny — audyt 03; CI/PDF PASS; 590 unikatowych etykiet i 138 poprawnych odsyłaczy w książce** |
| **20** | **Zbiory analityczne, rzuty zbiorów domkniętych, operacja Suslina, zbiór nieborelowski analityczny** | **stabilny — audyty 05–07 (2/2 + 1); kodowanie drzewa 1/2 poprawione; CI/PDF PASS** |
| **21** | **Topologie na rodzinach podzbiorów: Vietoris, metryka Hausdorffa, zupełność, zwartość, Fell, zbieżność i porównanie** | **stabilny — audyty 03–05 (2/2 + 1); CI/PDF PASS** |
| **22** | **Zbieżność Kuratowskiego, topologia Wijsmana i topologia Attoucha–Wetsa; związek z Fellem, właściwość przestrzeni, kontrprzykłady** | **stabilny — audyty 02–04 (2/2 + 1); CI/PDF PASS** |
| **23** | **Wymiar topologiczny: wymiar pokryciowy Lebesgue’a, wymiary ind/Ind, charakterystyka wymiaru 0, wymiar odcinka i sześcianu, nerwy pokryć** | **stabilny — audyty 04–06 (2/2 + 1), CI 45051754287 PASS, osobny PDF 9 stron** |
| **24** | **Grupy topologiczne, otoczenia elementu neutralnego, podgrupy, przestrzenie warstw i grupy ilorazowe, składowa neutralna, struktury jednostajne, twierdzenie Birkhoffa–Kakutaniego** | **stabilny — audyty 02–04 (2/2 + 1), CI 45053429106 i końcowy 45053945600 PASS, PDF 10 stron** |
| **25** | **Continua i podcontinua, nieprzywiedlność, granice odwrotne, nierozkładalne continuum Knastera, solenoid dyadyczny, surjekcje Peana** | **stabilny — audyty 02–04 (2/2 + 1), CI 45056802863 i końcowy 45057529499 PASS, PDF 8 stron** |
| **26** | **Twierdzenie Hahna–Mazurkiewicza: jednostajna lokalna spójność, małe drogi, surjekcja odcinka przez pętle, metryzowalność i lokalna spójność obrazów odcinka** | **stabilny — audyty 07–09 (2/2 + 1), CI 45062871304 i końcowy 45063338871 PASS, PDF 6 stron** |

Zakresy 12–13 oraz 16–17 są rozdzielone według tematyki, żeby unikać powtarzania dowodów. Zgodnie z zasadą projektu nowe rozdziały nie oznaczają automatycznie ich stabilności.

## Historyczna procedura (zastąpiona przez AGENTS.md)

Dla każdego nowego rozdziału: (1) przygotowanie samodzielnego tekstu z motywacją, przykładami i dowodami bez nieuzasadnionych przeskoków; (2) matematyczny i redakcyjny audyt, także terminologii i odsyłaczy; (3) kontrola rysunków i układu; (4) testy źródeł i kompilacja samodzielnego PDF oraz całej książki; (5) powtarzanie kontroli do uzyskania stabilnej wersji, następnie dopiero przejście dalej. Każda iteracja dokumentuje status poszczególnych rozdziałów. Nie dopisujemy twierdzeń do audytowanych rozdziałów bez szczególnego uzasadnienia.

## Konwencje terminologiczne

- Używamy **uzwarcenie**, nie **zwartościowanie** (również: uzwarcenie Aleksandrowa i uzwarcenie Čecha–Stone’a).
- Używamy **topologia zbieżności jednostajnej na zbiorach zwartych**, nie skrótu „topologia zbieżności zwartej”.
- Przestrzeń **spełnia pierwszy/drugi aksjomat przeliczalności**, nie jest „pierwszo-/drugoprzeliczalna”.
- Angielskie *chart* tłumaczymy jako **mapa**, *sequence* jako **ciąg**; *net* jako **sieć**.
- Wymagamy precyzyjnie sformułowanych twierdzeń i uzasadnionych nietrywialnych przejść (w tym wskazania właściwego wcześniejszego wyniku, jeśli jest użyty).

## Zamknięcie rozdziału 19 (2026-11-22)

Niezależny [audyt 03](../../audits/general_topology/19-przestrzenie-polskie-iteracja-03.md) potwierdził poprawność uzupełnionych dowodów dotyczących podprzestrzeni typu G-delta, przykładów polskich przestrzeni, śladu sigma-algebry borelowskiej oraz skończonej i pozaskończonej hierarchii borelowskiej. Źródło: blob `dd05dd723a4e92756d1e339309079c68a4580485` — bez zmian podczas audytu 03. [GitHub Actions 45019373792](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45019373792) completed/success na tym samym blobie, a w audycie 02 wizualnie sprawdzono 6 stron PDF. Przejście do rozdziału **20** nie wymaga dalszych poprawek rozdziału 19, o ile jego źródło pozostaje niezmienione.


## Rozdział 20 — decyzja po kontroli powtórzeń

Porównano źródła skryptu \`Logika matematyczna i teoria mnogości\`,
zwłaszcza rozdział 30 \`30-gry-nieskonczone-i-aksjomat-determinacji.tex\`,
z rozdziałem 19 topologii i planem rozdziału 20.
W rozdziale 30 logiki występują definicja zbioru analitycznego,
wprowadzenie do klas projektywnych, aksjomatu determinacji,
własności regularności oraz redukcji Wadge’a.
Pełne dowody równoważności reprezentacji analitycznej,
operacji Suslina i konstrukcji nieborelowskiego zbioru
analitycznego **nie** stanowią tam osobnego wykładu.
Wprost przywołano jako zewnętrzny wynik
uniwersalną mierzalność zbiorów analitycznych.

Aby nie powielać materiału, rozdział 20 topologii obejmuje
tylko brakujące podstawy topologiczne z dowodami:
ciągłe obrazy przestrzeni Baire’a, rzuty zbiorów domkniętych,
przeliczalne działania na zbiorach analitycznych, operację Suslina
i zbiór analityczny nieborelowski przez uniwersalny rzut.
Nie zawiera dowodów determinacji, teorii gier, redukcji Wadge’a
ani twierdzeń o regularności z rozdziału 30 logiki.
Teoremat o uniwersalnej mierzalności **nie** został tu wykazany
i nie jest deklarowany jako pokryty.

Źródło: \`chapters/pl/general_topology/20-zbiory-analityczne-i-operacja-suslina.tex\`.
Testy: \`tools/tests/test_general_topology_ch20.py\`;
punkt wejścia \`books/pl/general_topology_ch20.tex\`.
Do czasu zakończenia audytów i zielonego CI
**nie** oznaczać rozdziału 20 jako stabilnego.

## Audyt 20/02 i zgodność definicji (2026-11-22)

Po audycie 01 dodano dowód zgodności analityczności jako ciągłego
obrazu \(\mathbb N^{\mathbb N}\) z definicją przez rzuty borelowskich
podzbiorów \(\mathbb R^{n+1}\), stosowaną w rozdziale 30 skryptu logiki.
Nowy blob rozdziału 20:
\`73de106461510c1be14419882d3b617602cca177\`.
Drugi raport: [20-zbiory-analityczne-iteracja-02.md](../../audits/general_topology/20-zbiory-analityczne-iteracja-02.md).
Pierwsza **czysta** kontrola nowego bloba: **1/2**;
raport 01 dotyczy pierwotnego bloba i nie zalicza się do stabilizacji
po zmianie. W testach i kompilacji samodzielnej
doprecyzowano import czterech odsyłaczy do rozdziału 19 przez
\`xr-hyper\` w punkcie wejścia rozdziału 20.
Dalszy etap: niezależny audyt 03 tego samego bloba oraz pełny
zielony workflow, w tym kontrola PDF i logów.

## CI dla rozdziału 20 (2026-11-22)

[General topology chapter validation 45022608046](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45022608046)
ma wynik **completed/success**, a zweryfikowany blob rozdziału 20
to \`73de106461510c1be14419882d3b617602cca177\`.
Wszystkie kroki: testy, pełna książka, samodzielny PDF 20 i
kontrola logów LaTeX zakończyły się sukcesem.
Samodzielny punkt wejścia importuje etykiety poprzedniego rozdziału
przez \`xr-hyper\`, bez powielania treści 19.
Status pozostaje **1/2**, ponieważ po uzupełnieniu źródła
o równoważność definicji analityczności wykonano dotąd
jedną niezależną czystą kontrolę.

## Audyt rozdziału 20/03 — 2026-11-22

- Audyt 03 był **korekcyjny**: w podsumowaniu błędnie pominięto przypadek pustego zbioru analitycznego oraz błędnie uogólniono ścisłość klasy analitycznej nad borelowską na wszystkie przestrzenie polskie. Obie poprawki: [commit e9ce798](https://github.com/dariusz-piekarz/mathematical_scipts/commit/e9ce798ade43ff453229f916019686a424917316).
- Nowy blob źródła: `c7644dae32a49ae9ac1403f4932018d440586e9b`. Licznik czystych audytów po zmianie: **0/2**.
- Raport: [20-zbiory-analityczne-iteracja-03.md](../../audits/general_topology/20-zbiory-analityczne-iteracja-03.md), [commit 5ff70fc](https://github.com/dariusz-piekarz/mathematical_scipts/commit/5ff70fcbc8f9daecbbe2f9a8ad145b8c1fc4a33c).
- Dla **poprzedniego** bloba audytor pobrał realny PDF z [zielonego CI 45022608046](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45022608046), wyrenderował i obejrzał wszystkie 6 stron A4 bez zastrzeżeń do składu. Po poprawce trzeba potwierdzić CI i wizualnie zweryfikować nowy PDF, a nie przenosić wyniku CI poprzedniego bloba.
- Następnie **audyt 04 rozdziału 20** (nie rozdział 21), zgodnie z zasadą kolejnych czystych audytów tego samego źródła. Zakres rozdziału pozostaje ograniczony do brakujących topologicznych dowodów, bez powielania teorii gier i determinacji ze skryptu logiki.


## Zamknięcie rozdziałów 20 i 21 (2026-11-22)

Rozdział 20: po audycie 03 znaleziono dodatkowy błąd kodowania
uniwersalnego drzewa (predykat dodatniości nie rozróżnia par,
gdy liczby naturalne są dodatnie). Poprawiono kod na wartości 1 i 2.
Audyty 05, 06 oraz dodatkowy 07 są czyste dla bloba
2607376331f94935063107dee49148b45cc1679f.
Potwierdzono ukończone pomyślnie [CI 45040786110](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45040786110)
i poprawność samodzielnego PDF rozdziału 20.

Rozdział 21: wprowadzono rozdział o hiperprzestrzeniach,
naprawiono kolizję etykiet, niejednoznaczność zapisu
przykładu oraz błędy składni LaTeX (\mathscr i podwójne indeksy dolne).
Audyty 03, 04 oraz dodatkowy 05 są czyste dla bloba
a8e0c4dbcf3c3100bf6b3c9e067b6fce0ddaa73b.
[CI 45042413561](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45042413561)
ukończone sukcesem, zbudowano całą książkę i osobny PDF rozdziału 21.
Sprawdzono wizualnie wszystkie siedem stron, w tym rysunek
oraz dowód zwartości Fella. Status książki 1.21: rozdziały 01–21 stabilne.


## Zamknięcie rozdziału 22 (2026-11-22)

Rozdział 22 zawiera dowody wszystkich głównych relacji
między zbieżnością Kuratowskiego, topologiami Fella, Wijsmana
i Attoucha–Wetsa, z precyzyjnym rozróżnieniem założeń
lokalnej zwartości i właściwości przestrzeni metrycznej.
W audycie 01 dodano ogólny dowód zawierania
topologii Fella w topologii Wijsmana na niepustych
zbiorach domkniętych i doprecyzowano niepuste
ograniczone zbiory w definicji zbieżności AW.
Następne audyty 02, 03 i dodatkowy 04 są czyste
dla niezmienionego bloba
`33765c2bb1b3065f4ad32596795c3d1981b48dda`.
Zielona [walidacja 45047289481](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45047289481)
zbudowała całą książkę oraz samodzielny rozdział 22.
Pobrano i wizualnie sprawdzono wszystkie 7 stron PDF
bez kolizji elementów, ostrzeżeń LaTeX i osieroconego akapitu.
Raporty: [02](../../audits/general_topology/22-zbieznosc-zbiorow-iteracja-02.md),
[03](../../audits/general_topology/22-zbieznosc-zbiorow-iteracja-03.md),
[04](../../audits/general_topology/22-zbieznosc-zbiorow-iteracja-04.md).
Końcowa walidacja 45047835224 (https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45047835224)
zakończyła się completed/success po aktualizacji strony tytułowej
i testów regresyjnych. Pobraną pełną książkę 1.22
(156 stron A4) sprawdzono pod kątem zgodności tytułu,
paginacji końcowego rozdziału i poprawności PDF.

## Zatwierdzony dalszy plan po rozdziale 22

Użytkownik zatwierdził kolejne etapy 1–5 w dniu 22 listopada 2026:

1. **Globalny audyt 01–22**: zależności twierdzeń, pełne dowody,
   terminologia, stabilność LaTeX/PDF, porównanie z innymi skryptami.
   Pierwsza kontrola przekrojowa:
   [audyt 00/01](../../audits/general_topology/00-globalny-audyt-01.md).
   Pełne przejrzenie każdego z dowodów i wszystkich rysunków
   jest oddzielnym zadaniem; nie deklarować go wykonanym na
   podstawie testów strukturalnych.
2. **Rozdział 23: Wymiar topologiczny** — wymiar pokryciowy
   Lebesgue'a, definicje małego i dużego wymiaru indukcyjnego,
   przykłady, niezmienniczość, porównanie wymiaru zero,
   podstawowe oszacowania i twierdzenia z dowodami.
   Najpierw przygotować tekst, potem 2/2 czyste audyty +
   jeden potwierdzający na niezmienionym blobie oraz CI/PDF.
3. **Grupy topologiczne** — działania ciągłe, otoczenia jedynki,
   domknięte podgrupy, ilorazy, przykłady; przed rozpoczęciem
   sprawdzić, które wyniki są już w algebrze abstrakcyjnej
   i topologii algebraicznej.
4. **Continua / przestrzenie continuum** — continua,
   spójność lokalna, struktura i kontrprzykłady.
   Rozdział 08 dostarcza podstaw; nie powielać go.
5. **Zbieżność Mosco i zbieżność epigraficzna**
   — materiał przypisany roboczo do analizy
   funkcjonalnej/wariacyjnej (po sprawdzeniu
   zbieżności zbiorów w rozdziale 22).
   W topologii ogólnej tylko odsyłacze, nie
   duplikacja pełnego wykładu.

**Mapa nakładek dla etapów 23–25 i Mosco/epi:** [zobacz mapę](mapa_nakladek-topologia-ogolna-23-26-i-zbieznosc-wariacyjna.md). Istniejące dowody twierdzenia Brouwera (topologia algebraiczna, rozdział 19) i konstrukcji miary Haara (teoria miary, rozdział 23) nie powinny być duplikowane.

**Reguła kolejności:** audytować już istniejący materiał,
następnie tworzyć i stabilizować dokładnie jeden nowy rozdział.
Wykryte merytoryczne błędy poprawiać; rozszerzenia już zatwierdzonych
rozdziałów przedstawiać osobno jako propozycje.

## Zamknięcie rozdziału 23 (2026-11-22)

Rozdział 23 ma stabilny blob `9dc1ed4784d929b405d00a3216865418f240a37c`.
Zawiera pełny dowód wymiaru sześcianu `dim[0,1]^n=n`,
wykorzystując twierdzenie Brouwera dostępne w AT-19 oraz własność
Poincarégo–Mirandy, a także pełny argument triangulacyjny
na górne oszacowanie dla zwartych podzbiorów przestrzeni euklidesowych.
Audyty [04](../../audits/general_topology/23-wymiar-topologiczny-iteracja-04.md),
[05](../../audits/general_topology/23-wymiar-topologiczny-iteracja-05.md),
[06](../../audits/general_topology/23-wymiar-topologiczny-iteracja-06.md)
były kolejno czyste na identycznym blobie, bez zmian źródła.
[CI 45051754287](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45051754287)
ukończyło się sukcesem. Pobrano artefakt 14766071024,
obejrzano wszystkie 9 stron osobnego PDF, w tym rysunek i końcowe
podsumowanie. Brak ostrzeżeń LaTeX oraz osieroconej strony.
Po aktualizacji oznaczenia książki i regresji należy wykonać
jeszcze kontrolę CI dla tej integracyjnej zmiany.

## Przekrojowy audyt globalny 01–22 — pierwsza seria

Wykonano pierwszą serię pięciu audytów tematycznych
obejmujących wszystkie rozdziały 01–22:
[01 — struktura i zależności](../../audits/general_topology/00-globalny-audyt-01.md),
[02 — podstawy 01–06](../../audits/general_topology/00-globalny-audyt-02-blok-01-06.md),
[03 — zwartość, metryzowalność, Baire 07–11](../../audits/general_topology/00-globalny-audyt-03-blok-07-11.md),
[04 — struktury jednostajne i uzwarcenia 12–17](../../audits/general_topology/00-globalny-audyt-04-blok-12-17.md),
[05 — przestrzenie odwzorowań i zbieżność zbiorów 18–22](../../audits/general_topology/00-globalny-audyt-05-blok-18-22.md).

Test globalny skryptów sprawdza na każdej walidacji
zgodność importów z katalogiem, unikatowość wszystkich etykiet,
rozwiązanie odsyłaczy, bilans środowisk i konwencje terminologiczne.
**Granice audytu:** przeanalizowano wybrane centralne dowody
we wszystkich blokach, ale nie dokonano jeszcze indywidualnego,
w pełni niezależnego przeglądu wszystkich 261 środowisk dowodów
w 01–22, jak również wszystkich ilustracji w kompletnej książce.
Nie przedstawiać tej serii jako ukończonego
całościowego audytu matematycznego.
Przed zamknięciem fazy globalnego audytu
kontynuować kontrolę rozdział po rozdziale
i porównania z innymi skryptami.


## Zamknięcie rozdziału 24 (2026-11-22)

Rozdział `24-grupy-topologiczne-i-przestrzenie-jednorodne.tex`
ma stabilny blob `4b72d373d98eab0c1cc4563b72a6bb8fa62170b6`.
Zawiera szczegółowe dowody regularności grup, kryterium
Hausdorffowości G/H, otwartości projekcji G→G/H,
ciągłości działania na przestrzeni warstw,
topologicznego twierdzenia o izomorfizmie,
normalności składowej spójnej oraz całkowitej
niespójności G/G^0, lewych i prawych struktur
jednostajnych i twierdzenia Birkhoffa–Kakutaniego
z konstrukcją lewostronnie niezmienniczej metryki łańcuchowej.

Audyt [01](../../audits/general_topology/24-grupy-topologiczne-iteracja-01.md)
był korekcyjny: uzupełniono pełny dowód metryzowalności
i ciągłości działania na G/H, a także przykład nienormalnej
podgrupy S3.
Audyty [02](../../audits/general_topology/24-grupy-topologiczne-iteracja-02.md),
[03](../../audits/general_topology/24-grupy-topologiczne-iteracja-03.md)
i dodatkowy [04](../../audits/general_topology/24-grupy-topologiczne-iteracja-04.md)
są czyste na identycznym blobie. Kontrola
[CI 45053429106](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45053429106)
zakończyła się sukcesem: samodzielny rozdział ma 10 stron,
cała książka 175 stron. Pobrano oryginalny artefakt
GitHub Actions ID 14766264355, wyrenderowano i obejrzano
wszystkie 10 stron, a strony 6 (rysunek ilorazu)
i 10 (końcowe podsumowanie) sprawdzono indywidualnie.
Brak ostrzeżeń Overfull/Underfull i LaTeX Warning.

Po zmianie strony tytułowej na „Wersja 1.24 —
rozdziały 01–24 stabilne” wykonano końcową
[walidację CI 45053945600](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45053945600):
**completed/success**. Pobrany artefakt ID 14766796640
zawiera pełną książkę 175 stron oraz osobny rozdział
24 liczący 10 stron. Potwierdzono tekst strony tytułowej
i kompletność PDF. Następny etap:
**rozdział 25 o continuach**, ze szczególną uwagą
na brak powtarzania podstaw spójności z rozdziału 08.


## Zamknięcie rozdziału 25 (2026-11-22)

Źródło: `chapters/pl/general_topology/25-continua-i-ich-struktura.tex`;
stabilny blob `7b772123870296af95d3ce951ccddb65685af7aa`.
Zawiera pełne dowody przecięć zstępujących
i łańcuchów podcontinuów, istnienia minimalnego
continuum między punktami (Kuratowski–Zorn),
nierozkładalności continuum Knastera
z granicy odwrotnej odwzorowania namiotowego,
braku lokalnej spójności solenoidu dyadycznego,
surjekcji ze wspólnego przedziału na skończone
grafy spójne oraz surjekcji Peana
\([0,1]\to[0,1]^n\) przez kodowanie
Cantora i twierdzenie Tietzego.

Audyty:
[01 — korekcyjny](../../audits/general_topology/25-continua-iteracja-01.md),
[02 — czysty](../../audits/general_topology/25-continua-iteracja-02.md),
[03 — czysty](../../audits/general_topology/25-continua-iteracja-03.md),
[04 — nadmiarowy, czysty](../../audits/general_topology/25-continua-iteracja-04.md).
Ostatnie trzy odnoszą się do tego samego niezmienionego
bloba źródła (2/2+1).
[GitHub Actions 45056802863](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45056802863)
completed/success na tym blobie.
Pobrano artefakt 14767733188, rzeczywiście
wyrenderowano i obejrzano wszystkie
8 stron rozdziału; stronę 6 z rysunkiem
i stronę 8 z dowodem Peana skontrolowano
oddzielnie. Cała książka miała 183 strony;
w logach brak Overfull, Underfull,
LaTeX Warning i Missing character.

Ogólne twierdzenie Hahna–Mazurkiewicza
jest wskazane jako dalszy temat do pełnego
opracowania, a nie przedstawione jako
rzekomo udowodnione. Pełne dowody
zawarte w rozdziale dotyczą
konkretnych twierdzeń wymienionych powyżej.

Po aktualizacji tytułu do wersji 1.25
(01–25 stabilne) wykonano
[końcowe CI integracyjne 45057529499](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45057529499):
**completed/success**. Pobrany artefakt 14767913017
zawiera pełną książkę liczącą 183 strony
oraz samodzielny rozdział 25 liczący 8 stron.
Zweryfikowano poprawny tytuł wersji 1.25,
brak ostrzeżeń w obu logach i zgodność plików.

Dalszy plan: osobne rozwinięcie
twierdzenia Hahna–Mazurkiewicza
po kontroli pokrycia z innymi skryptami
oraz zbieżność Mosco i epigraficzna
w analizie funkcjonalnej, a nie jako
duplikat topologii ogólnej.


## Zamknięcie rozdziału 26 (2026-11-22)

Kanoniczny plik
`chapters/pl/general_topology/26-twierdzenie-hahna-mazurkiewicza.tex`,
stabilny blob `161d04d779ae86554f81c11bb24daa842c8dd363`.
Rozdział daje pełny, samodzielny dowód obu kierunków
twierdzenia Hahna–Mazurkiewicza dla niepustych
przestrzeni Hausdorffa: ciągły obraz [0,1]
to dokładnie przestrzeń zwarta, spójna,
lokalnie spójna i metryzowalna.

Dodatkowe lematy z pełnymi dowodami:
jednostajna lokalna spójność kompaktów metrycznych,
istnienie δ-łańcuchów w zbiorach spójnych,
konstrukcja małych dróg przez coraz drobniejsze
podziały, uzupełnienie obrazu drogi skończonymi
zbiorami przez pętle oraz dowód
surjektywności granicy jednostajnej.
Kierunek konieczny wykorzystuje
skończone sumy zbiorów bazowych odcinka,
zwartość włókien i twierdzenie Urysohna
z rozdziału 10; lokalną spójność wykazano
osobno przez spójne obrazy przedziałów.

Audyty korekcyjne:
[01](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-01.md),
[03](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-03.md),
[06](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-06.md).
Kolejne audyty:
[07](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-07.md),
[08](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-08.md),
[09](../../audits/general_topology/26-hahn-mazurkiewicz-iteracja-09.md)
są czyste na **identycznym, niezmienionym blobie**
(2/2 + 1). Skorygowano początkowy błąd
o lokalnej spójności zbioru Cantora,
następnie usunięto przykład grafów i sześcianów
powielający rozdział 25 oraz skorygowano skład
ostatniej strony.

[CI 45062871304](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45062871304)
zakończyło się sukcesem; wszystkie 63 kroki PASS.
Pobrano artefakt 14769903315,
obejrzano wyrenderowane **wszystkie 6 stron**
osobnego PDF (z rysunkiem pętli na stronie 4
i pełnym podsumowaniem na stronie 6).
Cała książka liczy 190 stron.
W logach brak Overfull/Underfull,
Missing character i LaTeX Warning.
Osierocona strona 7 została usunięta.
Po zmianie statusu i testów wersji 1.26
wykonano końcowe
[CI integracyjne 45063338871](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/45063338871):
**completed/success** (63 poprawne kroki).
Pobrano artefakt ID 14769809528;
sprawdzono stronę tytułową „Wersja 1.26 —
rozdziały 01–26 stabilne”,
pełną książkę 190 stron i rozdział 26
6 stron oraz brak ostrzeżeń LaTeX
w obu logach. Blob matematyczny
rozdziału 26 pozostał niezmieniony.

**Dalszy plan:** przekrojowy i szczegółowy audyt
wcześniejszych rozdziałów, w szczególności
dowodów nieuwzględnionych jeszcze w
pierwszej serii globalnej 01–22.
Dalsze prace wariacyjne (zbieżność Mosco
i epigraficzna) prowadzić w analizie
funkcjonalnej, bez powielania topologii ogólnej.


## Globalny audyt 06–07 (23–26 oraz filtracja Cauchy'ego)

Kontynuując raporty globalne 01–05, wykonano:

- [audyt 06, rozdziały 23–26](../../audits/general_topology/00-globalny-audyt-06-blok-23-26.md)
  — sprawdzenie 64 środowisk dowodu pod kątem ich struktury
  oraz niezależny przegląd najtrudniejszych zależności:
  wymiar sześcianu przez lemat Poincarégo--Mirandy
  i twierdzenie Brouwera, ilorazy i metryzowalność grup,
  nierozkładalność Knastera, konstrukcja Peana
  i pełny dowód Hahna--Mazurkiewicza;
- [audyt 07, rozdział 13](../../audits/general_topology/00-globalny-audyt-07-rozdzial-13-filtry-cauchyego.md)
  — szczegółowa kontrola minimalnych filtrów
  Cauchy'ego, jednostajnej struktury uzupełnienia,
  gęstości kanonicznego zanurzenia,
  dowodu zupełności i lematu o przedłużeniu.

Do workflow dodano test
`tools/tests/test_general_topology_cross_dependencies.py`,
który wykrywa brakujące odsyłacze,
użycie w rozdziałach 23–26
twierdzeń z późniejszych rozdziałów,
sprawdza obecność twierdzenia
Brouwera w topologii algebraicznej
oraz modeluje minimalizację filtrów
w skończonych przestrzeniach jednostajnych.
Skończone modele nie zastępują
ogólnych dowodów matematycznych.

**Stan:** rozdziały 01–26 pozostają stabilne.
Globalny audyt całości jest nadal **otwarty**:
raporty 01–07 zawierają szczegółowe kontrole
wybranych trudnych argumentów,
ale nie poświadczają niezależnego
sprawdzenia wszystkich dowodów 01–26.
Kontynuować etapami pozostałe dowody,
szczególnie techniczne fragmenty
rozdziałów 12–18, oraz pełną
kontrolę rysunków książki.


## Globalny audyt 08 — twierdzenie Nagaty--Smirnowa

[Audyt 08](../../audits/general_topology/00-globalny-audyt-08-rozdzial-15-nagata-smirnow.md)
obejmuje szczegółową niezależną weryfikację
twierdzenia Nagaty--Smirnowa w stabilnym rozdziale 15
(blob `82e0fb5be75489017c8ea1844c698c87ce580901`).
Sprawdzono konieczność przez twierdzenie Stone'a,
konstrukcję normalności z bazy będącej
przeliczalną sumą rodzin lokalnie skończonych,
funkcje o zadanym zbiorze dodatniości,
ciągłość odwzorowania
\(F:X\to\ell^\infty(J)\)
przy potencjalnie nieprzeliczalnym J
oraz homeomorfizm na obraz.
Nie znaleziono brakujących hipotez
ani błędów w skontrolowanym dowodzie.
Nie zmieniono stabilnego źródła rozdziału.

Globalny audyt całej książki pozostaje otwarty:
nie wszystkie pozostałe dowody
przeszły niezależny audyt dowód po dowodzie.


## Globalne audyty 09–11 — dowody 12–18 i rysunki

- [Audyt globalny 09](../../audits/general_topology/00-globalny-audyt-09-blok-12-18.md):
  niezależna kontrola trudniejszych dowodów z 12, 14,
  16, 17 i 18 (struktury jednostajne produktu,
  zwartość lokalna nieskończonego iloczynu,
  funkcyjna charakteryzacja całkowitej regularności,
  własności uzwarceń i topologie przestrzeni odwzorowań).
  W skontrolowanych wynikach nie znaleziono
  nowych błędów matematycznych.
- [Audyt globalny 10](../../audits/general_topology/00-globalny-audyt-10-rysunki-i-sklad.md):
  przegląd rzeczywistego artefaktu 190-stronicowego
  wydania. **27 rysunków w 17 rozdziałach**.
  Początkowa inwentaryzacja 25/16
  została poprawiona po odnalezieniu
  dwóch rysunków rozdziału 01 w pełnym PDF.
  W CI dodano
  `tools/tests/test_general_topology_figure_sources.py`
  wymuszający jeden podpis i unikatową
  etykietę dla każdego rysunku.
- [Audyt globalny 11](../../audits/general_topology/00-globalny-audyt-11-korekta-skladu-03-04.md):
  rzeczywista kontrola ostatnich stron
  ujawniła nadmiernie puste strony końcowe
  w samodzielnych PDF-ach 03 i 04.
  Wprowadzono wyłącznie redakcyjne
  scalenia powtórzeń w obu źródłach.
  Wszystkie etykiety i odpowiednio 15
  oraz 17 dowodów zachowano.
  **Korekta jest w rewalidacji**:
  wymaga świeżych PDF i audytów 2/2+1
  na nowych blobach.

Globalny audyt wszystkich dowodów 01–26
pozostaje otwarty. Częściowe kontrole
konkretnych argumentów nie zastępują
niezależnego sprawdzenia każdego
środowiska dowodowego.


## Globalny audyt 09–10 — wybrane dowody rozdziałów 12–18

- [Audyt 09](../../audits/general_topology/00-globalny-audyt-09-blok-12-18-kontrole-niezalezne.md):
  produkty przestrzeni jednostajnych (12),
  lokalna zwartość dowolnych iloczynów
  i wyczerpanie zwarte (14),
  przedłużanie właściwych odwzorowań
  i minimalność uzwarcenia Aleksandrowa (17),
  prawo wykładnicze i ciągłość ewaluacji,
  metryzacja i zupełność przestrzeni
  \(C_k(X,Y)\) (18).
  Raporty 07 i 08 obejmują odpowiednio
  uzupełnienia jednostajne (13)
  i twierdzenie Nagaty--Smirnowa (15).
- [Audyt 10](../../audits/general_topology/00-globalny-audyt-10-rozdzial-16-uzwarcenia-funkcyjne.md):
  funkcjonalna charakterystyka
  całkowitej regularności T1 (16),
  istnienie uzwarcenia Hausdorffa,
  jednoznaczność rozszerzeń
  i porządek na klasach
  równoważności uzwarceń.

Zatwierdzone źródła 12–18 pozostawiono
bez zmian. W indywidualnie sprawdzonych
dowodach nie wykryto błędów wymagających
korekty. **Globalny audyt całej książki
pozostaje otwarty**; wymaga jeszcze
systematycznej kontroli wszystkich
pozostałych dowodów i inspekcji
rysunków całego 190-stronicowego
wydania. Testy strukturalne i CI
nie zastępują tych kontroli.


## 28 XII 2026 — ponowne otwarcie zakresu
Po zakończeniu RRC i AMM rozpoczęto uzupełnianie TOP. Plan: [2026-12-28-TOP-plan-uzupelnien.md](../../audits/general_topology/2026-12-28-TOP-plan-uzupelnien.md). Pierwsza partia 06–07: [2026-12-28-TOP-06-07-uzupelnienia-ciagowosc-zwartosc.md](../../audits/general_topology/2026-12-28-TOP-06-07-uzupelnienia-ciagowosc-zwartosc.md). Historyczne audyty nie są automatycznie nowymi odbiorami na zmienionych źródłach.

Druga partia 05, 08, 14–15, 17–20: [2026-12-28-TOP-05-08-14-15-17-20-uzupelnienia.md](../../audits/general_topology/2026-12-28-TOP-05-08-14-15-17-20-uzupelnienia.md). Zakres rozszerzony o pełną teorię rozdzielania i mierzalności zbiorów analitycznych; dalsze uzupełnienia i odbiór oczekują.

Trzecia partia TOP-23/24 oraz naprawy CI: [2026-12-28-TOP-23-24-wymiar-grtop-i-naprawa-CI.md](../../audits/general_topology/2026-12-28-TOP-23-24-wymiar-grtop-i-naprawa-CI.md). Zakres równości trzech wymiarów na razie zwarty metryzowalny; pełne audyty pozostają.

Czwarta partia TOP-23: [2026-12-28-TOP-23-pelna-teoria-wymiaru-i-inwentarz-historyczny.md](../../audits/general_topology/2026-12-28-TOP-23-pelna-teoria-wymiaru-i-inwentarz-historyczny.md). Pełne twierdzenie o równości wymiarów ośrodkowych metryzowalnych wraz z dowodem opublikowane; rozpoczęto audyt na poziomie jednostek.


## 28 XII 2026 — końcowy odbiór po uzupełnieniach
26/26 rozdziałów, 366 dowodów, 144 przykłady, 27 rysunków, produkcyjny tom 222 stron. DG-01, E3, S3, R3 i globalny odbiór oraz CI/PDF zakończone. Raport [końcowy](../../audits/general_topology/2026-12-28-TOP-globalny-odbior-koncowy.md) rozlicza odpowiadające dokładnie źródła, każdy zakres i wcześniejsze audyty.
