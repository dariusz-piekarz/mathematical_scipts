# RTPC — plan i stan migracji (29.11.2026)

Źródło: d29eaba62338388c331201a4c46f020b13818eb5. Kandydat: [skrypt](../../books/pl/extended_differentiation_integration.tex), [manifest](../../catalog/extended_differentiation_integration_migration.json). Nie zarejestrowano w Atlasie. Zachowano 12 jednostek źródłowych i 402 różnych etykiet; duplikaty wewnętrzne: 0. Odsyłacze bez celu lokalnego: 9; wymagają ustalenia właściciela, kompilacji i kontroli. Dodano roboczy rozdział o całkach ułamkowych.

## Docelowa kolejność

1. Pochodne klasyczne i uogólnione: Dini, aproksymatywna, BV/AC, różniczkowanie miar (ME25), Rademacher (ME28). Rozdzielić wyniki skalarne i wektorowe.
2. Całki skalarne: AM I 36–43, KH, McShane, Denjoy wąska/szeroka, Perron, Riemann–Stieltjes, Kurzweil–Stieltjes, rachunek całek cechowanych. AM I zachowuje Riemanna, Darboux, Lebesgue'a w wymiarze 1, elementarne BV/AC i całki niewłaściwe.
3. Wielowymiarowe całki cechowane: zwykła KH, Mawhina (interpretacja niejednoznacznego zapisu użytkownika), Pfeffera. ME26/29 zachowują miarę Hausdorffa i zbiory o skończonym obwodzie; w RTPC wyłącznie wymagane pomosty i dowody swoiste. Literatura: W. F. Pfeffer, Derivation and Integration, Cambridge Tracts 140; J. Mawhin, The origin and developments of Kurzweil's generalized Riemann integral, doi:10.21136/CMJ.2023.0196-23. Nie utożsamiać różnych wariantów wielowymiarowych całek.
4. AF14–15: rachunek Gâteaux/Frécheta/Bastianiego, wyższe pochodne, twierdzenia lokalne. Nowsze polecenie użytkownika wskazuje RTPC jako miejsce rachunku; FSG kandydacki zachować, uzgodnić granicę: RTPC rachunek, FSG geometria rozmaitości i odsyłacze zamiast powtarzania dowodów.
5. AF15A/B: całki Riemanna, Bochnera, Birkhoffa, Pettisa, Dunforda, Gelfanda, całki w przestrzeniach lokalnie wypukłych. Uzgodnić AM II 10/25 i ME30, zachować w ME miary wektorowe, wariację, półwariację i RNP, w AM II elementarny lemat przyrostu. ME32 pozostaje właścicielem konstrukcji Daniella–Stone'a; RTPC porównania.
6. Rachunek ułamkowy: całki i pochodne Riemanna–Liouville'a, Caputo, Grünwalda–Letnikova, Riesz, zakresy równoważności. Rozdział roboczy rozpoczyna własność półgrupową całek; wymaga audytu i odsyłaczy do funkcji gamma/beta i Tonellego.

## Warunki odbioru

Rozliczyć archiwalne IT i testy; wyodrębnić wspólne twierdzenia bez utraty dowodów; zachować oryginalne etykiety; zastąpić historyczne odsyłacze kwalifikowane AM1/AF/ME po rejestracji; sprawdzić zależności AM II/FSG/DT/ME. Audyt każdego rozdziału do stabilizacji i audyt kontrolny; kompilacja PDF, kontrola wizualna, indeks i CI; dopiero potem usunięcie starych aktywnych jednostek i aktualizacja katalogu/inwentarza. Wersja kandydacka ma świadomie zachowane źródła, nie stanowi zakończonej migracji.

## Iteracja 2 — uogólnione pochodne

Wydzielono część I: cztery pochodne Diniego, relacje z pochodną zwykłą i przykład; przeniesiono bez zmiany etykiet cały blok pochodnej aproksymatywnej z szerokiej całki Denjoya (definicja, jednoznaczność, liniowość, reguły rachunku i kontrprzykład). Definicja Perrona odsyła do nowej części; zachowano historyczne etykiety definicji i lematu Perrona. Dodano pomost ME25/28: punkty Lebesgue'a, odtworzenie pochodnej pierwotnej, różniczkowanie dwóch miar, przykład atomu, Rademacher. Pełne dowody miarowe pozostają w ME. BV/AC i ACG/ACG* nadal wymagają rozdzielenia, audyt i kompilacja nie wykonane.

## Iteracja 3 — BV, AC, ACG i ACG*

W części I dodano wspólny rozdział o oscylacji i wahaniu, rozkładzie Jordana, reprezentacji AC przez całkę Lebesgue'a, przestrzeniach Banacha BV/AC oraz klasach ACG/ACG*. Przeniesiono definicje i dowody z AM I 36–38 i 41. Rozdzielono kryterium AC od jego konsekwencji dla KH; historyczne etykiety zachowano przy twierdzeniu w części KH, a podstawowe twierdzenie otrzymało nową etykietę. W części Denjoya pozostawiono dowody wymagające wcześniej zbudowanej teorii całek. Nie usunięto źródeł aktywnych; brak kompilacji i pełnego audytu.

## Iteracja 4 — osobna część całek Stieltjesa

Wydzielono część Riemann–Stieltjes, Lebesgue–Stieltjes, Kurzweil–Stieltjes, następnie rachunek całek skalarnych (zależny od KS). Nowy rozdział LS: konwencja końców, atomy, miary ze znakiem dla prawostronnie ciągłych BV, rozkład na część bezwzględnie ciągłą, osobliwą bezatomową i atomową, całkowanie przez części z poprawką skokową, porównania i kontrprzykłady. Konstrukcja miary pozostaje w ME04. Uzupełnienia do wykonania: podstawienie LS, wersje wektorowe, kontrola odsyłaczy i pełny audyt.

## Iteracja 5 — podstawienie LS i całki Stieltjesa wektorowe

Dodano zmianę parametryzacji LS dla rosnącego homeomorfizmu, zgodność miar wahania, podstawienie przez ciągłą ściśle rosnącą funkcję całkującą i kontrprzykład skokowy. Nowy rozdział po AF15B: sumy RS/KS w przestrzeni Banacha, istnienie dla ciągłej funkcji podcałkowej i BV, zgodność Bochner–KS, całkowanie skalarne względem miary wektorowej o skończonej wariacji, konstrukcja miary wektorowej Stieltjesa i równość jej wariacji z miarą wahania, zgodność KS z całką miarową. Całki słabe odróżniono od granic sum w normie. Nie wykonano kompilacji, CI ani pełnego audytu. Miary o nieskończonej wariacji nie są objęte tym rozszerzeniem.

## Iteracja 6 — wielowymiarowa KH i Mawhin

Dodano osobną część: KH na prostopadłościanach, Cousin, kryterium Cauchy'ego, liniowość, zgodność z Lebesgue'em z dowodem dla L1. Drugi rozdział: regularność boków, M_alpha i M w konwencji Kurzweila–Jarníka (1992), regularny Cousin, zgodność z KH, pełny dowód wzoru Gaussa dla wszędzie różniczkowalnego pola na otoczeniu prostopadłościanu. Wskazano niepełną własność sklejania M i literaturę. Pfeffer na BV, modyfikacje addytywne i dalsze twierdzenia pozostają otwarte. Brak kompilacji, CI i pełnego audytu.

## Iteracja 7 — Pfeffer i zbiory BV

Dodano osobny rozdział: Pf i wPf na prostopadłościanach, równoważność z przedłużeniem M przez zero (twierdzenie przywołane z pracy 1992), funkcje zbioru typu charge, ciągłość względem zbieżności BV, definicje R i R*, zgodność R z Lebesgue'em i dowód Gaussa–Greena dla wszędzie różniczkowalnych pól z odsyłaczami do ME29, silna regularność i kontrprzykład dwóch kul. Przywołano twierdzenia o jednoznaczności, addytywności i Gaussie–Greenie z osobliwościami (Malý–Pfeffer 2016). Pełne dowody lematu prawie wypełniającego, równoważności Pf i silniejszych twierdzeń R* oraz kompilacja/CI pozostają otwarte.

## Iteracja 8 — weryfikacja źródłowa i rachunek Pfeffera

Sprawdzono definicje Pf/M w pracy Kurzweila–Jarníka (1992) oraz R/R* w pracy Malý'ego–Pfeffera (2016), poprawiono numery odsyłaczy (addytywność 3.14, wymiar jeden 3.6), rozróżniono sklejanie od addytywności charge. Wyodrębniono lemat prawie wypełniający jako wynik z literatury i podano dowód jednoznaczności R*, liniowości, dodatniości, warunkowego przechodzenia do granicy przy wspólnym cechowaniu, postaci Stokesa na zbiorach BV. Przywołano dokładne twierdzenie o podstawieniu bi-Lipschitzowskim. Nadal brak pełnych dowodów geometrycznych, ogólnego podstawienia i silniejszego Gaussa–Greena, kompilacji oraz CI.

## Iteracja 9 — geometria kostek i dodatniość charge

Dodano samodzielny dowód izoperymetryczności kostek (nierówność Poincarégo L1 przez odcinki współrzędnych, oszacowanie śladu, aproksymacja splotem we wnętrzu i dolna półciągłość wariacji), aproksymację kostkową zbiorów BV z jednostajnie ograniczonym obwodem (średnie siatkowe, przesunięcia BV, wybór poziomu), oraz dowód kryterium dodatniości charge na kostkach. W lemacie prawie wypełniającym pozostaje przywołany wynik dla cechowania o zbiorze zer sigma-skończonej miary Hausdorffa. Zweryfikowano treść lematów 2.4, 3.1 i propozycji 3.4 w tekście pracy Malý–Pfeffer 2016; podgląd obrazów stron PDF zwrócił błąd 502. Brak kompilacji, CI i pełnego audytu.

## Iteracja 10 — pełny dowód prawie wypełniającej rodziny na kostce

Uzupełniono brakującą część lematu rtpc:lem:rstar-fill samodzielnym dowodem dyadycznym: rozbicie zbioru zer cechowania na warstwy o skończonej mierze Hausdorffa, pokrycia z ograniczoną sumą pól ścian i dowolnie małą objętością, kontrola charge dla sumy kostek każdej warstwy, skończone podpokrycie i maksymalne kostki dyadyczne. Domknięto tym samym zależność w dowodach jednoznaczności i dodatniości R*. Dodano niezmienniczość względem zmian na zbiorach sigma-skończonej miary Hausdorffa kowymiaru jeden dla dowolnej charge G. Źródło: Malý–Pfeffer 2016, prop. 3.4 i Pfeffer 2001, lem. 2.6.4; odrębny dowód, nie transkrypcja. Podgląd obrazu strony PDF ponownie niedostępny (502). Brak kompilacji, CI i pełnego audytu. Nadal otwarte pełne dowody podstawienia i silniejszego Gaussa–Greena.

## Iteracja 11 — podstawienie bi-Lipschitzowskie R*

Dodano dowód globalnej zgodności R* z L1 dla funkcji o ograniczonym nośniku i niezmienniczości względem zmian na dowolnym zbiorze lambda_n-zerowym dla całki względem objętości; składanie całek względem charge z warstwowaniem |u|; zachowanie silnej regularności przez bi-Lipschitzowskie homeomorfizmy; dowód zmiany zmiennych przez globalne charge z odcięciem na otwartym zbiorze poliedralnym, wraz z odwrotną implikacją. Jawne zależności: twierdzenie Federera o brzegu istotnym (AFP 3.59, 3.61), Rademacher i zwykły wzór na pole; nie są tutaj dowodzone. Porównano z Malý–Pfeffer 2016, prop. 3.22, lem. 3.23, tw. 3.24; obraz strony PDF niedostępny (502). Brak kompilacji, CI i pełnego audytu. Nadal otwarty dowód Gaussa–Greena z osobliwościami oraz pełna lokalizacja R*.

## Iteracja 12 — lokalizacja i Gauss–Green przy punktowej lipschitzowskości

Dodano dowody: cienkości zbioru dodatniej górnej gęstości obwodu, kontroli obwodu mniejszej części komórki, kontroli sum błędów przecięcia (grupowanie znaków charge, bez mnożenia składnika +1 przez liczbę komórek), lokalnego kryterium R* i sklejania na ograniczonych dopuszczalnych zbiorach BV, względnej różniczkowalności prawie wszędzie przez kawałki Lipschitzowskie oraz Gaussa–Greena z osobliwościami. Dowód ostatni bezpośredni, przez lokalne kryterium R*, nie wymaga udowodnienia ogólnej inkluzji R w R*. Jawne zależności: lemat 5r, Federer, Rademacher, Tietze, De Giorgi i globalna nierówność izoperymetryczna; porównano z Malý–Pfeffer 2016, lem. 3.7–3.8, tw. 3.14, 3.17, 3.19. Tekst PDF dostępny, obraz strony 502. Brak kompilacji, CI i pełnego audytu. Nadal otwarty pełny dowód R subset R*, równoważności Pf i wPf oraz całki niewłaściwe R*.

## Iteracja 13 — inkluzja R w R* i całkowanie niewłaściwe

Dodano dowód zachowania regularności przecięcia komórki z ustalonym zbiorem BV poza cienkim zbiorem wyjątkowym, dowód R subset R* ze zgodnością charge, lemat cienkości reszty wyczerpania BV (względna nierówność izoperymetryczna, pokrycie 5r), dowód twierdzenia o całce niewłaściwej przy wspólnej charge oraz przykład radialny warunkowo zbieżny poza L1. Porównano z Malý–Pfeffer 2016, wniosek 3.18 i twierdzenie 3.20; obraz PDF zwrócił 502. Jawne zależności: Federer, względna nierówność izoperymetryczna i lemat 5r. Pozostaje dowód równoważności Pf i wPf, audyt poprawności i kompilacja/CI. Nie dokonano migracji źródeł aktywnych.

## Iteracja 14 — równoważność Pf, wPf i przedłużenia Mawhina

Dodano lokalność M_alpha i lemat Saksa–Henstocka dla częściowych podziałów oraz kontrolę sum na zbiorach zerowych. Uzupełniono dowód równoważności dla ustalonego alpha, przez przecięcie z Q i algebraiczne rozkłady regularnych prostopadłościanów na większym L, oraz dowód sklejania Pf. Źródło: Kurzweil–Jarník 1992, tw. 1–2, prop. 1–4 (DOI 10.21136/CMJ.1992.128325); odczytano tekst i poprawnie wyświetlono obraz strony 370. Dowody opracowane w notacji skryptu. Pozostaje audyt stabilizacyjny, kompilacja i CI.

## Iteracja 15 — pierwsze przejście audytu części wielowymiarowej

Dodano dowód jednowymiarowej równoważności R* i KH, korekty zapisu modułów i rozłączności modulo zbiory zerowe, odsyłacz do dowodu sklejania Pf. Potwierdzono 4 etykiety ME-29 w źródle; lokalnie 50 etykiet, zero duplikatów i nierozwiązanych zwykłych odsyłaczy, środowiska poprawnie zagnieżdżone. Raport: audits/extended_differentiation_integration/01-multidimensional-stabilization-2026-11-29.md. Brak kompilacji i CI; konieczny dalszy audyt matematyczny i wizualny.

## Iteracja 16 — infrastruktura kompilacji kandydata

Dodano test strukturalny tools/tests/test_rtpc_candidate.py oraz osobny workflow .github/workflows/rtpc-candidate.yml na gałęzi rtpc-migracja-kandydat. Test obejmuje kompletność wejść, etykiety, zwykłe odsyłacze i importy, odsyłacze ME-29 części wielowymiarowej i środowiska. Workflow kompiluje książki zależne dla plików aux, następnie RTPC i sprawdza diagnostykę; zachowuje PDF i logi jako artefakt. Wstępnie odczytano 21 plików, 478 etykiet w trzech grupach, bez duplikatów wewnątrz grup. Pełny test i kompilacja nie są jeszcze potwierdzone. Nie aktywowano katalogu i nie modyfikowano źródeł AM/AF/ME.

## Iteracja 17 — pierwsza kompilacja i poprawki diagnostyki

Run 46246978417: test statyczny PASS, kompilacja RTPC PASS i artefakt 15304531194, diagnostyka FAIL (powtórzone page.i oraz Overfull hbox 2.92207pt w nagłówku sekcji Pfeffera), kompilacja zależności FAIL na AMII, rozdz. 36, linia 186, TeX capacity exceeded main memory size=5000000 (PGFPlots). Sprawdzono wszystkich dziewięć importów: cztery pochodzą z AMI29/32, pięć z AF07/12/16. AMII nie jest potrzebna do pliku aux RTPC; wyłączono ją z kompilacji zależności i listy importów kandydata, bez zmieniania AMII ani ukrywania jej błędu. Wyłączono kotwicę strony tytułowej do jej wysłania i skrócono nagłówek sekcji. Ponowny wynik CI pozostaje do sprawdzenia. Błąd AMII wymaga osobnego naprawienia na właściwej gałęzi.

## Iteracja 18 — rachunek ułamkowy: całki Lp, pochodne RL i Caputo

CI 46247626735 dla f0a287a: pełny PASS. Rozbudowano rozdział całek RL o Lp, prawostronną całkę, wzór dualności i injektywność. Dodano rozdział pochodnych RL i Caputo z dziedzinami W^{m,1}, obiema odwrotnościami RL, jądrem i obrazem, wzorem Newtona–Leibniza Caputo, porównaniem dziedzin, kontrprzykładem lewej odwrotności Caputo bez zerowych śladów i wersjami prawostronnymi. Nowy materiał wymaga ponownego CI i audytu; dalej Grünwald–Letnikov, całkowanie przez części, równania i Riesz. Nie zmieniono źródeł aktywnych.

## Iteracja 19 — różnice Grünwalda–Letnikova i całkowanie przez części

Dodano rozdział z definicją GL, tożsamością sum częściowych wag i asymptotyką gamma, dowodem zbieżności w L1 i p.w. dla AC przy 0<alpha<1 (punktowo wszędzie dla C1), wersją wyższego rzędu w L1 przy zerowych śladach do m-2, aproksymacją Caputo po odjęciu wielomianu początkowego oraz wzorami całkowania przez części dla RL i Caputo na jawnie określonych dziedzinach. Zaktualizowano master i manifest. CI iteracji 18 w toku w chwili kontroli; nowy rozdział wymaga testów, kompilacji i audytu. Nie zmieniono źródeł aktywnych.

### Korekta diagnostyki iteracji 18

Run 46248533411: statyczny PASS, kompilacja zależności i RTPC PASS, końcowa diagnostyka FAIL z jedynym Overfull hbox 12.04608pt w nagłówku rozdziału RL (linia 38). Skrócono nagłówek; ponowna kompilacja wymagana.

## Iteracja 20 — Marchaud, Riesz i Fourier

CI 46249050446 dla 08660c9: pełny PASS. Dodano rozdział: Marchaud na całej prostej, zgodność z RL dla AC i zerowego przedłużenia oraz z Caputo dla stałego przedłużenia po właściwej stronie, symbole Fouriera, potencjały Riesza dla 0<alpha<n (normalizacja przez jądro Gaussa i dowód dystrybucyjny), ułamkowy laplasjan 0<s<1 (mnożnik, całka symetryczna, PV, jawna stała), związek z Marchaudem w wymiarze 1 i forma energii. Rozróżniono konwencje znaku pochodnej Riesza oraz realizacje na ograniczonych obszarach. Zakres dowodów: AC na przedziale i Schwartz na całej przestrzeni; nie twierdzimy ogólnego HLS ani równoważności dowolnych dziedzin. Nowy materiał wymaga ponownego CI i audytu. Dalej równania ułamkowe i przegląd rachunku ułamkowego.

## Iteracja 21 — równania ułamkowe

CI 46250038815 dla 2386007: pełny PASS. Dodano funkcje Mittag–Lefflera, całkowitość i wzór całkowania ułamkowego, liniowe zagadnienie Caputo z dowodem regularności W^{m,1}, rezolwentę i wymuszenie w L1 (rozwiązanie całkowe), wystarczający warunek klasycznej regularności dla 0<alpha<1 i g w W^{1,1}, globalne twierdzenie o punkcie stałym dla równania Volterry, ułamkową nierówność Gronwalla i stabilność względem danych początkowych. Jawnie rozdzielono rozwiązania całkowe i klasyczne. Nowy materiał wymaga ponownego CI i audytu. Nie zmieniono źródeł aktywnych.

## Iteracja 22 — audyt rachunku ułamkowego I i rysunki

Dodano trzy rysunki TikZ (całki stałej, RL i Caputo dla funkcji afinicznej, relaksacja Mittag–Lefflera), przykład i dowód tożsamości E_{1/2}. Kontrola pięciu rozdziałów: 53 etykiet, 36 odsyłaczy, brak powtórzeń/brakujących odsyłaczy wewnętrznych, poprawne środowiska. Raport audits/extended_differentiation_integration/02-fractional-calculus-stabilization-2026-11-29.md. CI iteracji 21 było w toku w chwili pierwszej kontroli; nowa wersja wymaga kompilacji i wizualnego audytu. Nadal konieczna migracja i uzgodnienie materiałów AMII/ME/AF.

## Iteracja 23 — migracja AMII 10 i 25

CI 46250833454 dla 5eac165: pełny PASS. Włączono dwa rozdziały migracyjne AMII: granice całek i pochodnych wektorowych (bez ogólnej zamiany granic oraz powtórzonych fragmentów skalarnych AMI) i wektorowe funkcje pierwotne. Zachowano 30 etykiet; trzy etykiety pozostawiono wyłącznie w źródłach w tym etapie (ogólna zamiana granic oraz dwa wyniki skalarne). Odsyłacze AMII do różniczkowania zastąpiono lokalnymi odsyłaczami AF14 i krótkimi uzasadnieniami. Dwa wykresy PGFPlots zamieniono na lekkie TikZ z punktami z wzorów, zachowując etykiety; trzeci rysunek pozostawiono. Wszystkie lokalne odsyłacze obu rozdziałów rozwiązano względem znanych etykiet/importu. Nie usunięto żadnej treści z aktywnych książek. Konieczny ponowny CI i audyt, następnie uzgodnienie ME30 i ME32.

## Iteracja 24 — rozdzielenie całek wektorowych i uzgodnienie ME-30

CI 46251537645 dla 3cd0fc8: pełny PASS. AF-15B podzielono na siedem rozdziałów: Bochner i mierzalność, Birkhoff, Dunford, Pettis, Gelfand, miary i porównania całek, różniczkowanie i RNP. Zachowano wszystkie 118 etykiet, dodano dwie (Bochner dla dowolnej miary, wariacja miary generowanej). Mapa 23 odpowiedników ME-30 w docs/pl/rtpc_me30_reconciliation.md; hipotezy wymagają jeszcze szczegółowego uzgodnienia przed wycofaniem powtórzeń. Źródła aktywne niezmienione. Nowy układ wymaga ponownego CI i wizualnego audytu.

## Iteracja 25 — Daniell–Stone i konsekwencje operatorowe

CI 46252009280 dla 647eec9: pełny PASS. Dodano rozdział porównawczy: uzupełnienie kraty w normie Daniella, gęstość w Lp dla 1<=p<infty (także wektorowym), rozszerzenie do operatora Bochnera, identyfikacja miary dla całki Riemanna i RS z niemalejącym prawostronnie ciągłym integratorem, kontrprzykład dla L-infty i ograniczenia konstrukcji wobec KH. Sprawdzono rzeczywiste etykiety ME-32. Pełna konstrukcja Daniella–Stone'a pozostaje w ME-32, bez powielania dowodu reprezentacji. Źródła aktywne niezmienione. Nowy materiał wymaga ponownego CI i audytu.

## Iteracja 26 — audyt rozdziałów 1–3

CI 46252584919 dla 65be674: pełny PASS. Audyt pierwszej części: uzupełniono mierzalność pochodnych Diniego i aproksymatywnych, powiązano dowód AC z lokalnym dowodem różniczkowania całki. Zweryfikowano 13 odsyłaczy kwalifikowanych; dodano regresję dla rozdziałów 1–3 i ME-32. Raport audits/extended_differentiation_integration/03-chapters-01-03-audit-2026-11-29.md. Nowa wersja wymaga CI, niezależnej kontroli i wizualnego audytu. Źródła aktywne niezmienione.

## Iteracja 27 — audyt KH i McShane'a (rozdziały 4–5)

CI 46254389941 dla bab46e5: pełny PASS. Poprawiono odsyłacz w przykładzie funkcji Cantora do klasycznego twierdzenia AC, zmieniono tytuł rozdziału McShane'a po wydzieleniu BV/AC i powiązano dowód mierzalności KH z rozdziałem 1. Dodano twierdzenie KH o wspólnym cechowaniu i jednostajnej zbieżności funkcji pierwotnych, wniosek o granicy jednostajnej i kontrprzykład dla granicy punktowej. Zweryfikowano siedem kwalifikowanych odsyłaczy ME, rozszerzono regresję. Raport audits/extended_differentiation_integration/04-chapters-04-05-audit-2026-11-29.md. Pierwszy audyt całościowy: rozdziały 1–5 z 34. Ponowne CI i kontrola niezależna pozostają otwarte.

## Iteracja 28 — audyt zasadniczy Denjoy/Perron (6–8)

CI 46254704153 dla 1ac783d: pełny PASS. Wspólny ogólny dowód przedłużenia afinicznego AC(E) przeniesiono do rozdziału wąskiej całki; szczególny AC*(E) odsyła do niego. Zachowano etykiety, naprawiono odsyłacze do klasycznego kryterium AC, zastąpiono powtórzenie mierzalności wynikiem rozdziału 1. Dodano jednostajną aproksymację pierwotnej Perrona przez funkcje porównawcze oraz monotoniczność różnic. Sprawdzono 15 różnych odsyłaczy ME i rozszerzono test. Raport audits/extended_differentiation_integration/05-chapters-06-08-audit-2026-11-29.md. Audyt rozdziałów 6–8 obejmuje zasadnicze dowody; końcowe przykłady parametryczne i pozostałe szczegóły wymagają osobnego przejścia, nowa wersja wymaga CI.

## Iteracja 29 — domknięcie pierwszego audytu Denjoy/Perron

CI 46256757644 dla 428f317: pełny PASS. Sprawdzono pozostałe dowody i przykłady rozdziałów 6–8; poprawiono odsyłacz do rozdziału BV/AC i dodano kontrprzykład dla zbieżności KH mimo jednostajnej zbieżności pierwotnych. Raport audits/extended_differentiation_integration/05-chapters-06-08-audit-2026-11-29.md. Pierwsze przejście 8/34; dalej Stieltjes. Nowe zmiany wymagają CI i audytu kontrolnego.

## Iteracja 30 — audyt RS i LS (9–10)

CI 46257502317: pełny PASS. Wzmocniono tożsamość wahania miary LS i udowodniono kryterium RS dla prawostronnie ciągłych integratorów BV ze znakiem. Sprawdzono 7 odsyłaczy kwalifikowanych, rozszerzono test, raport audits/extended_differentiation_integration/06-chapters-09-10-audit-2026-11-29.md. Pierwsze przejście 10/34; dalej KS, w tym normalizacja i defekty punktowe. Nowa wersja wymaga CI.

## Iteracja 31 — audyt KS, część I

CI 46258055643: pełny PASS. Sprawdzono definicję, lokalność, kryteria miarowe, defekt wahania, impulsy i granice miarowe. Dodano kryterium impulsów przy przeliczalnym zbiorze skupienia, odsyłacz do tożsamości LS-BV oraz etykietę regulowania. Zweryfikowano 11 odsyłaczy ME, rozszerzono regresję. Raport audits/extended_differentiation_integration/07-chapter-11-audit-2026-11-29.md. Rozdział 11 pozostaje w audycie; ukończone pierwsze przejście 10/34. Ponowny CI i niezależny audyt otwarte.

## Iteracja 32 — domknięcie audytu KS

CI 46258468958 dla 0a09dbd: pełny PASS. Sprawdzono pozostałe dowody rozdziału 11, poprawiono odsyłacz AC i terminologię. Dodano wniosek o jednostajnej zbieżności pierwotnych KS dla ograniczonego integratora przy wspólnym cechowaniu i dokładny wzór utraty wahania po prawostronnej normalizacji. Raport audits/extended_differentiation_integration/07-chapter-11-audit-2026-11-29.md. Pierwsze przejście 11/34, dalej rachunek całek cechowanych i Daniell–Stone. Ponowny CI i niezależna kontrola pozostają otwarte.
