# DG-04–05 — podział istniejącego materiału

30.12.2026. **DG-04 złożony, nieaktywny — stan historyczny przed odczytem naprawczym.** Przypięty odczyt `16928e6703aa76b29396f6f5300163408d0b9f17`, baza zapisu `17aa3e757c658e927303d62bffa0d071df46126c`. Przed zapisem sprawdzono 35 ścieżek: wszystkie bloby zgodne. Właściciel: kontynuacja podstawowego DG. [Mapa](routing.json).

## DG-04 — pola tensorowe, formy różniczkowe i rachunek Cartana

[Kandydat](DG-04-pola-tensorowe-formy-i-rachunek-Cartana.tex), blob `dd6efa99b734ffe849be4fce62fc561854699beb`. Powstał przez rozdzielenie zastanego materiału, nie napisanie nowego kursu.

| Sekcje | Pochodzenie |
|---|---|
| Tensory w punkcie rozmaitości; pochodna Liego pól tensorowych | Stary DG03, w. 1810–2355, 14/14 jednostek DG03-u48–u61 |
| Definicje form; iloczyn zewnętrzny, cofnięcie, różniczka i Cartan | AT09, w. 18–611; odpowiedniki starszego DG10 |
| Formy zamknięte i dokładne, lemat Poincarégo, okresy | AT09, w. 612–1043; odpowiedniki starszego DG10 wraz z istniejącymi dodatkowymi rozstrzygnięciami AT09 |

AT09 jest dokładniejszym źródłem i ma formalne E3/verified na zgodnym blobie `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` — zachowujemy dowód na jego wejściach. Stary DG03 i DG10 pozostają E0/pending; LA10/11 mają historyczne odbiory, ale bieżące bloby różne od reviewed_blob (szczegóły w mapie). Nie przenosimy automatycznie statusu na złożony rozdział.

- Zachowano wszystkie 37 etykiet z wybranych zakresów starego DG03/DG10; 43 etykiety kandydata, 0 duplikatów. Przywrócono dawną `prz:formy-rachunek-r3`, indeksy oraz dwa lokalne oznaczenia tensorowe `eq:typ-tensora`, `eq:endo-tensor`.
- 28 środowisk merytorycznych, 10 dowodów, 11 przykładów, 3 oryginalne bloki TikZ. 8/10 dowodów byte-identycznych ze źródłami DG03 i AT09, 2/10 zmienione wyłącznie w odsyłaczach. 9/11 przykładów identycznych z wybranymi źródłami; w dwóch zachowano nowsze sformułowania AT09 i przywrócono szczegółowe rachunki dawnego DG10 (dα, dβ na R³, funkcja pierwotna z lematu Poincarégo). 3/3 bloki TikZ identyczne; bez nowych przykładów i rysunków.
- Uzupełniono krótkie przypomnienie konwencji tensorów mieszanych i kontrakcji C_{a,b} z istniejącego źródła, przekierowując teorię do LA10/11. Zachowano konwencję normalizacji E_k = k! j_k (stary DG03). Przy przepływie przy brzegu jawnie zachowano założenie styczności do brzegu zgodne z AT09 i DG03 docelowym, oraz związano pochodną Liego form z wcześniejszą pochodną pól tensorowych.
- 45 zwykłych wystąpień odsyłaczy (8 różnych zewnętrznych celów — wszystkie w DG01–03); 20 kwalifikowanych, 16 różnych celów, wszystkie znalezione w przypiętych źródłach. Zmieniono historyczny odsyłacz DG-02 do lokalnego przepływu na DG-03, a twierdzenia topologiczne na AT-04. Bilans środowisk czysty. To kontrola źródłowa, nie rzeczywisty resolver ani kompilacja.

## Rozdzielenie zakresu

Stara liniowa teoria tensorów i potęg zewnętrznych pozostaje w LA; DG04 zachowuje jedynie oznaczenia i zastosowania do wiązek oraz pól. Kanoniczny właściciel orientacji, całkowania i abstrakcyjnego Stokesa: DG05; gładki podział jedności należy rozliczyć tam, z wykorzystaniem istniejącego dowodu AT09. Niezmienniczość kohomologii przez homotopię (AT09 w. 1044–1082) oraz teoria kohomologii, Mayera–Vietorisa i porównanie singularne pozostają w AT09; DG05 może dać pomost, bez drugiego pełnego dowodu. AM2-38–40 pozostają właścicielem wersji euklidesowej i klasycznych twierdzeń całkowych. Stare etykiety rozdziałów i pozostałe etykiety liniowe rozliczy centralny routing; brak kasowania starych rozdziałów i odsyłaczy na tym etapie.

**Następnie:** odczyt naprawczy DG-04, w tym weryfikacja rzeczywistych delt między wersjami, niepokryte geometryczne jednostki, kontekst scalania i zależności. Nie powtarzać zgodnych dowodów i rachunków odebranego AT09 bez konkretnej potrzeby; nie przyznawać kandydatowi formalnych statusów przed domknięciem dowodów, DK-01, techniki i centralnych bramek. DG05 później. DG-01–03 zamrożone do centralnego odbioru; nie zmieniano aktywnego AT/LA/AM2/DG ani DG4/TD4/TD/TG3.

## Odczyt naprawczy DG-04 — 31.12.2026

[Raport](DG-04-audyt-naprawczy.md); aktualny blob `b3ddd8267b89ccdd4ac15ab3df10164e2277badc` (poprzedni `dd6efa99b734ffe849be4fce62fc561854699beb`). Pięć sekcji (28 jednostek), 10 dowodów, 11 przykładów, 3/3 bloki TikZ i wszystkie 43 etykiety zachowane. Naprawiono oznaczenia, kocykl produktu wiązek, hipotezy przy brzegu, normalizację form, zerowe stopnie i odsyłacz do jednospójności. Porównano 11 odpowiedników DG10 oraz 12 potrzebnych celów LA10/11 na historycznych i aktualnych blobach. 49 zwykłych i 22 kwalifikowane wystąpienia odsyłaczy: wszystkie cele znalezione źródłowo; lokalne skanery bez naruszeń. **Następnie:** wspólny E3/DG-01 dla zakresu geometrycznego i rzeczywistych delt; potem S3/R3 (DK-01) i technika. Formalne bramki oraz aktywacja pozostają otwarte; bez powtórnego pełnego audytu zgodnego AT09 i bez zmian aktywnych źródeł.

## Wspólny E3/DG-01 DG-04 — 31.12.2026

[Raport](DG-04-E3-DG01.md). Wspólny lokalny E3/DG-01 zakończony: 14/14 jednostek geometrycznych bezpośrednio oraz 14/14 jednostek form na podstawie porównania delty i zgodnego AT09; DG-01 28/28, 10/10 dowodów, E3 11/11 (6 direct_e3_review, 2 delty, 3 zgodne świadectwa), 3/3 TikZ. 13 lokalnych grup doprecyzowań; blob `c5a51daf67f013a759e3f16ef30837e8907d9fdc`. Zachowano 43 etykiety, 71 odsyłaczy, wszystkie jednostki i ilustracje; oba self-testy PASS, 0 naruszeń. Bez nowych przykładów i bez powtórnego pełnego audytu AT09. Następnie S3/R3 z DK-01, izolowana technika, przekazanie centralne; DG05 później. Formalne bramki, CI/PDF i aktywacja otwarte.

## Wspólny S3/R3 z DK-01 DG-04 — 31.12.2026

[Raport](DG-04-DK01.md). Wspólny S3/R3 z DK-01 lokalnie zakończony: S3 28/28, R3 28/28, 5/5 sekcji wraz z tekstem ciągłym, 10/10 dowodów, 11/11 przykładów. 66 lokalnych zastąpień tekstu, blob `0f909e7429893843cd07cf2b622add80a1709f3f`. 43/43 etykiety, 3/3 TikZ, 71 wcześniejszych odsyłaczy i jeden nowy lokalny; 50/50 zwykłych i 22/22 kwalifikowanych źródłowo rozliczone. Oba self-testy PASS, 0 naruszeń. Zachowano wcześniejszy E3/DG-01, bez powtarzania odebranych rachunków. Dalej izolowany odbiór techniczny i przekazanie centralne; DG05 później. Docelowy CI/PDF, resolver i aktywacja otwarte.

## Izolowany odbiór techniczny DG-04 — 31.12.2026

[Raport](DG-04-odbior-techniczny-lokalny.md). Izolowany odbiór techniczny DG-04 zakończony: 11/11 przypiętych zależności zgodnych, 174 unikatowe etykiety DG01–04, 43/43 etykiety DG04 w aux, 50/50 zwykłych i 22/22 kwalifikowanych wystąpień rozliczone źródłowo (18 różnych celów). Dwa przebiegi składu, kod 0, 134 strony z kontekstem, DG04 str. 116–134 (19 stron), zero overfull, jeden niekrytyczny underfull w DG04 i cztery wcześniej znane nierozwiązane odsyłacze DG01–03. Kontrola automatyczna 134 stron oraz wzrokowa 19/19 stron DG04 i trzech rysunków w powiększeniu; bez zmian kandydatów. Blob DG04 `0f909e7429893843cd07cf2b622add80a1709f3f`. Zakres DG04 zamrożony i przekazany centralnie; formalne statusy, kanoniczny routing, rzeczywisty resolver, bramka regresji, docelowy CI/PDF, rejestry i aktywacja pozostają otwarte. Następnie DG-05 — podział istniejącego materiału: orientacja, podział jedności, całkowanie form i Stokes, pomost de Rhama; bez ponawiania DG01–04.

## DG-05 — złożenie istniejącego materiału (01.01.2027)

[Raport](DG-05-zlozenie.md), [kandydat](DG-05-orientacja-calkowanie-i-Stokes.tex). DG-05 złożony na istniejącym materiale DG10/AT09, blob `ff8b0ab0277d923f52375e8e4ed883c47173564d`: 4 sekcje, 16 jednostek, 8 dowodów, 5 przykładów, 3/3 zachowane TikZ, 3/3 indeksy historyczne. 19/19 starych jednostek DG10-u13–u31 rozliczonych: 15 fizycznie w DG05, 4 klasyczne twierdzenia/wzory kanonicznie AM2-40. 25/25 historycznych etykiet (21 fizycznych, 4 wymagają aliasów do AM2-40), 24 etykiety kandydata, 0 kolizji DG01–04; 36/36 zwykłych, 11/11 kwalifikowanych wystąpień źródłowo rozliczone, oba self-testy PASS, 0 naruszeń. AT09 ma zgodny odebrany blob; zachowano dowody i delta do odczytu. DG01–04 zamrożone; bez zmian aktywnych skryptów i centralnych rejestrów. Następnie odczyt naprawczy DG05; formalne E3/DG-01, DK-01, resolver, CI/PDF i aktywacja otwarte.

## DG-05 — odczyt naprawczy (01.01.2027)

[Raport](DG-05-audyt-naprawczy.md). 31 lokalnych zastąpień tekstu; blob `49e1a7c01315a7440b07bd9809eab1c63fa864fa`. Zachowano 4 sekcje, 16 jednostek, 8 dowodów, 5 przykładów, 3/3 TikZ, 3/3 indeksy, 24/24 etykiety. 19/19 jednostek historycznych rozliczonych (15 fizycznie, 4 w AM2-40); 41/41 zwykłych i 11/11 kwalifikowanych wystąpień, 13/13 zależności zgodnych, oba self-testy PASS, 0 naruszeń. Użytkownik zatwierdził zasadę zastępowania słabszego materiału DG pełniejszą zgodną wersją istniejącą w innych skryptach, z zachowaniem niepokrytych treści, etykiet i kanonicznego routingu. DG05 abstrakcyjnie na pełniejszym AT09; AM2-38–40 kanonicznie klasyczne/euklidesowe. Następnie wspólny E3/DG-01 dla rzeczywistych delt i niepokrytego zakresu, później S3/R3 z DK-01 i odbiór techniczny. Formalne bramki, resolver, CI/PDF oraz aktywacja otwarte. DG01–04 zamrożone.

## DG-05 — wspólny lokalny E3/DG-01 (01.01.2027)

[Raport](DG-05-E3-DG01.md). DG-01 16/16 jednostek, 8/8 dowodów, 4/4 sekcje; E3 5/5 przykładów jawnych i 8/8 dodatkowych jednostek przykładowych/mostów. Zachowano zgodne świadectwo AT09, rozliczono delty, bez ponawiania rachunków. 18 lokalnych zastąpień, blob `68911cb8d3cd59e13373a1f33e3b99c9b66ae70b`, 24/24 etykiety, 3/3 indeksy i TikZ. 41/41 zwykłych, 12/12 kwalifikowanych odsyłaczy, 14 przypiętych źródeł (13 zgodnych, 1 nowy cel AM2-21), skanery 0 naruszeń. Mapa leksykalna 71 segmentów, bez diagnostyk. S3/R3 z DK-01 następny, później techniczny odbiór i przekazanie. Formalne bramki, rzeczywisty resolver, docelowy CI/PDF i aktywacja otwarte. DG01–04 zamrożone.

## DG-05 — wspólny S3/R3 z DK-01 (01.01.2027)

[Raport](DG-05-DK01.md). Lokalny wspólny S3/R3 z DK-01 zakończony: S3 16/16, R3 16/16, 8/8 dowodów, 4/4 sekcje i tekst ciągły, 5/5 przykładów, 3/3 rysunki semantycznie. 41 lokalnych zastąpień, blob `9c9a41142e20da7c6c9ad1193e8287a0a922244e`. 24/24 etykiety, 3/3 TikZ, 3/3 indeksy; zachowano 53 wcześniejsze odsyłacze i dodano jeden zwykły. 42/42 zwykłych, 12/12 kwalifikowanych rozliczone źródłowo, 14/14 zależności zgodnych. Self-testy PASS, 71 segmentów, 0 diagnostyk/naruszeń. Zachowano wcześniejszy E3/DG-01 i odczyty AT09, bez nowych przykładów i powtarzania odebranych rachunków. Dalej izolowany odbiór techniczny i przekazanie centralne; formalne bramki, resolver, docelowy CI/PDF i aktywacja otwarte. DG01–04 zamrożone.

## DG-05 — izolowany odbiór techniczny i przekazanie centralne (01.01.2027)

[Raport](DG-05-odbior-techniczny-lokalny.md). 14/14 zależności zgodnych, 24/24 etykiety DG05 w aux, 198 unikatowych etykiet DG01–05, 42/42 zwykłych oraz 12/12 kwalifikowanych wystąpień rozliczone źródłowo (11 celów). Dwa przebiegi końcowego składu, kod 0: 150 stron z kontekstem, DG05 str. 135–150 (16 stron), zero overfull, zero underfull DG05, cztery wcześniej znane odsyłacze tylko w kontekście DG01–04. Kontrola automatyczna 150 stron, wzrokowa 16/16 DG05 i 3/3 rysunki. Usunięto jedno przepełnienie wiersza i trzy bliskości etykiet TikZ (bez zmian semantycznych). Blob końcowy `4feeca669a6b94d654b70f02288a8ba2fed3502b`. DG01–05 zamrożone; DG05 przekazany centralnie wraz z czterema aliasami klasycznymi, odsyłaczami przychodzącymi i otwartymi bramkami produkcyjnymi. Formalne statusy, rzeczywisty resolver, CI/PDF, rejestry i aktywacja pozostają otwarte. Następnie DG-06 — złożenie istniejącego DG11, z porównaniem pełniejszych innych skryptów.
