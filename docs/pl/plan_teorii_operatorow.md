# Teoria operatorów (OP) — zatwierdzony zakres i plan migracji

**Obowiązująca procedura i aktualność:** [AGENTS.md](../../AGENTS.md) określa aktualne zasady audytów, stabilizacji, integracji i CI/PDF. Dawne instrukcje proceduralne oraz datowane statusy poniżej są zapisem historycznym; nie ustanawiają dodatkowych bramek ani nie zastępują aktualnych rejestrów [E3](../../catalog/example_detail_audit.json) i [DG-01](../../catalog/global_detail_audit.json). Aktualną numerację i aktywne źródła należy ustalać z katalogu książek. Zachować szczególne zatwierdzone wymagania tematyczne i techniczne, o ile nie kolidują z nowszymi decyzjami.


29.11.2026. Gałąź robocza biblioteka-matematyczna-iteracja-6. OP jest skrótem roboczym; TO pozostaje topologią ogólną. Bez nowych samodzielnych części o algebrach operatorowych, półgrupach, przestrzeniach operatorowych i teorii modularnej. Potrzebne podstawy algebr Banacha i przemiennych C*-algebr zachować jako narzędzia rachunku funkcyjnego.

## Pierwotny zakres (OP01–28, istniejące rozdziały)

### I. Podstawy
1. Operatory ograniczone, sprzężenie i topologie operatorowe.
2. Operatory samosprzężone, normalne, dodatnie, unitarne i rzuty.
3. Dodatni pierwiastek, izometrie częściowe i rozkład polarny.
4. Operatory zwarte i skończonego rzędu.
5. Operatory Fredholma, indeks i alternatywa Fredholma.
6. Operatory Hilberta–Schmidta i klasy śladowej.
7. Operatory nieograniczone: dziedzina, domknięcie, sprzężenie.
8. Operatory symetryczne, samosprzężone i ich rozszerzenia.

### II. Teoria spektralna
9. Algebry Banacha, widmo, rezolwenta i promień spektralny.
10. Rodzaje widma, widmo istotne i przybliżone widmo punktowe.
11. Teoria Riesza–Schaudera i widmo operatorów zwartych.
12. Holomorficzny rachunek funkcyjny i rzuty Riesza.
13. Ciągły rachunek funkcyjny i przemienne C*-algebry.
14. Miary spektralne, twierdzenie spektralne i rachunek borelowski.
15. Twierdzenie spektralne dla operatorów nieograniczonych.

### III. Dylatacje
16. Kontrakcje, operatory defektu i przesunięcia.
17. Rozkład Wolda.
18. Minimalna dylatacja izometryczna i unitarna; twierdzenie Sz.-Nagy'ego.
19. Nierówność von Neumanna i zbiory spektralne.
20. Podnoszenie komutantu i modele Sz.-Nagy'ego–Foiaşa.
21. Rachunek H-infinity i związki z interpolacją Nevanlinny–Picka.

### IV. Wiele zmiennych
22. Układy komutujące i twierdzenie Andô.
23. Wielowymiarowa nierówność von Neumanna; przykłady Parrotta i Kaijsera–Varopoulosa (odróżnić brak dylatacji od zawodności nierówności).
24. Kompleks Koszula, widmo Taylora i wielowymiarowy rachunek funkcyjny.
25. Przestrzenie Hilberta z jądrem reprodukującym; mnożniki i przestrzenie Hardy'ego.
26. Przestrzeń Drury'ego–Arvesona; kontrakcje wierszowe i dylatacje.
27. Klasa Schura–Aglera, rozkłady Aglera i interpolacja.
28. Nierówności dla kuli i polidysku; macierze skończonego wymiaru (odróżnić normy supremum i mnożnikową).

Kolejność dowodów może wymagać przesunięcia części OP03 (istnienie i jednoznaczność pierwiastka) po OP13 albo niezależnego dowodu bez rachunku spektralnego; nie dopuszczać do cyklu zależności.

## Decyzja użytkownika 27.12.2026 — docelowo OP01–39

Zatwierdzono rozbudowę OP z 28 istniejących rozdziałów do **39 docelowych rozdziałów**. Dotychczasową numerację, źródła, wyniki i dowody zachować. Nie aktywować nowych rozdziałów ani nie przypisywać im statusów przed opracowaniem. Poniższe uzupełnienia i kolejność zastępują wcześniejszy limit 28 rozdziałów oraz odłożenie decyzji o numeracji; historyczne bramki rozliczać według aktualnych AGENTS.md i rejestrów, nie ponawiać odebranych zakresów.

### V. Wielowymiarowa teoria spektralna (priorytet po AZ III)

| ID | Zakres | Pokrycie |
|---|---|---|
| OP-29 | Porównanie widm wspólnych Hartego, Taylora, Słodkowskiego, punktowego i przybliżonego; hipotezy i kontrprzykłady. | Nowe rozwinięcie względem OP24. |
| OP-30 | Wspólne miary spektralne i borelowski rachunek układów normalnych. | Rozwinięcie OP14/24, nie powtarzać istniejącego wspólnego rachunku ciągłego. |
| OP-31 | Ogólny holomorficzny rachunek Taylora; pełny dowód w wybranym ujęciu i ogólne holomorficzne odwzorowanie spektralne. | OP24 zawiera definicje, własność projekcji, wielomianowe odwzorowanie spektralne, dowód na polidysku; ogólne twierdzenie przytoczone z literatury. |
| OP-32 | Wielowymiarowa teoria Fredholma, indeks i istotne widma wspólne. | Nowe rozwinięcie względem OP05, OP10 i OP24. |
| OP-33 | Wielowymiarowe nierówności von Neumanna w skończonym wymiarze, pełne dowody i ostre oszacowania w znanym zakresie. | Rozwinięcie OP28: istnieją redukcje i oszacowania macierzowe, lecz twierdzenia Hartza–Richtera–Shalita i Knese’a są przytoczone bez pełnego dowodu. |

### VI. Zaawansowana teoria operatorów (drugi etap)

| ID | Zakres | Pokrycie |
|---|---|---|
| OP-34 | Klasy Schattena, wartości osobliwe, ślady i wyznaczniki Fredholma. | Rozwinięcie OP06; klasa Hilberta–Schmidta i klasa śladowa już istnieją. |
| OP-35 | Teoria perturbacji operatorów i pseudowidma. | Nowy dział, wykorzystywać lokalne narzędzia z OP07–15. |
| OP-36 | Zbiór wartości numerycznych, promień numeryczny i nierówności Crouzeix. | Nowy dział. |
| OP-37 | Jądra zupełnego Picka i algebry mnożników. | Rozwinięcie OP25–27, bez powtarzania Moore’a–Aronszajna i kryterium mnożników. |
| OP-38 | Pełne zbiory spektralne, dylatacje wymierne i brzeg Szyłowa. | Rozwinięcie OP19, OP22–23; definicja pełnej spektralności już istnieje. |
| OP-39 | Operatory Toeplitza i Hankela. | Nowy dział; wykorzystywać AZ I, AZ III i HA, bez dublowania klasycznej analizy brzegowej. |

Kolejność: zakończyć AZ II → AZ III → domknąć rzeczywiste zależności OP01–28 od AZ I i AZ III (zob. przekrojową kontrolę CA/SCV z 04.12) → OP29–33 → OP34–39. Ostatnie sześć rozdziałów to zatwierdzony drugi etap rozbudowy, nie warunek wstępnego domknięcia dotychczasowych 28 rozdziałów. Przed każdym nowym rozdziałem wykonać lokalną kontrolę pokrycia istniejących tez, dowodów i przykładów.

Właściciel holomorficzności, różniczkowania, wzorów Cauchy’ego, problemu Gleasona, holomorficznych równań Bézouta i potrzebnych narzędzi Dolbeaulta, wypukłości holomorficznej i geometrii interpolacji: [AZ III](plan_analizy_zespolonej_iii.md) (AZ I dla jednej zmiennej). Właściciel kompleksu Koszula operatorów, widm wspólnych, rachunku funkcyjnego, abstrakcyjnych RKHS, mnożników, dylatacji, nierówności von Neumanna: OP. Ustalić zależności pełnego dowodu rachunku Taylora na poziomie konkretnych wyników; nie wymagać całej GAZ. Odsyłacze wprowadzać do faktycznie istniejących celów.

Osobne przyszłe skrypty: algebry C* (GNS, ogólna reprezentacja Gelfanda–Naimarka, całkowita dodatniość, Stinespring, przestrzenie operatorowe), algebry von Neumanna (twierdzenie o bikomutancie, faktory, ślady i wagi, teoria modularna) oraz półgrupy operatorów. OP zachowuje potrzebne podstawy przemiennych algebr C*, twierdzenie Stone’a i podstawy spektralne; nierówności von Neumanna pozostają w OP.

## Priorytet końcowy i odłożona rozbudowa widm wspólnych (29.11.2026 — zapis historyczny)

Decyzja: najpierw zakończyć migrację AF29–33, dokończyć OP28 i odebrać audytowo dotychczasowe 28 rozdziałów. Nie rozpoczynać nowych rozdziałów o widmach wspólnych przed tym odbiorem. Zachować już dodany materiał o układach normalnych w OP24 (00ba76b).

- AF29 i AF30 wydzielone; AF31 w preflight, AF32–33 jeszcze aktywne. Przy usuwaniu zachować kopie archiwalne, aliasy kwalifikowane, odsyłacze LaTeX i Atlasu, regresje oraz sprawdzić pełne pokrycie wypowiedzi, dowodów i przykładów, nie tylko etykiet. Ogólne podstawy przestrzeni Banacha/Hilberta i operatorów liniowych pozostają w AF/AM2. Zachować twierdzenie Stone'a w OP15.
- AF32–33: mapa 16 + 15 etykiet w `catalog/operator_theory_af32_af33_preflight.json`; wszystkie źródłowe etykiety i docelowe cele sprawdzono na aktywnych plikach. Test diagnostyczny `application/tests/test_operator_theory_af32_af33_migration.py` raportuje konsumentów; przed wyłączeniem wymagać ich przekierowania. OP02 i OP03 uniezależniono od AF32. Nie oznacza to jeszcze pełnej migracji, kompilacji ani odbioru.

### Rozszerzenie po odbiorze OP i przygotowaniu AZ/SCV

Nie powtarzać istniejących OP09–15 i OP24: widmo, rezolwenta, wzór Gelfanda, rachunek Dunforda, rachunki ciągły i borelowski, twierdzenie spektralne, kompleks Koszula, kryterium Diraca, projekcja i wielomianowe odwzorowanie spektralne, rachunek holomorficzny na polidysku, ogólny rachunek Taylora przytoczony z literatury oraz wspólny ciągły rachunek normalnych układów.

- AZ (jedna zmienna) powinien być właścicielem twierdzeń Cauchy'ego, całek po cyklach, teorii residuów, twierdzeń Rungego i funkcji holomorficznych; OP wykorzystuje je do rachunku Dunforda, zamiast odtwarzać teorię.
- SCV (wiele zmiennych) powinien być właścicielem holomorficzności, wzorów Cauchy'ego na polidyskach, wypukłości holomorficznej i wielomianowej, dziedzin holomorficzności, problemu Gleasona i potrzebnych wyników dotyczących kompleksów Dolbeaulta, snopów i przestrzeni Steina. Ustal faktyczny zakres narzędzi po wyborze dowodu pełnego rachunku Taylora; nie wymagaj kompletnej geometrii analitycznej zespolonej.
- W OP pozostaną porównanie widm wspólnych (punktowe, przybliżone, Hartego, Taylora, Słodkowskiego), wspólna miara spektralna i borelowski rachunek normalnych układów, wielowymiarowa teoria Fredholma, indeks i widmo istotne oraz pełny dowód ogólnego rachunku Taylora w wybranym ujęciu. Uzupełnienia dokładać do istniejących rozdziałów lub wydzielać dopiero po audycie objętości i zależności.
- Dylatacje, RKHS, mnożniki i interpolacja operatorowa pozostają w OP21–28; geometryczne i funkcjoteoretyczne aspekty interpolacji należą do AZ/SCV, z odsyłaczami zamiast dublowania dowodów.

Rekomendowana kolejność: dokończenie obecnego OP → podstawowy AZ → potrzebny rdzeń SCV → rozbudowa widm wspólnych w OP. Wspólne miary spektralne i Fredholm nie wymagają ukończenia SCV, ale zgodnie z priorytetem odłożyć ich rozbudowę do kolejnego etapu.

## Domknięcie zależności CA (AZ) i SCV — decyzja 04.12.2026

Zachować dotychczasowe odbiory matematyczne OP. Odbiór matematyczny, migracyjny i techniczny nie jest równoznaczny z domknięciem odsyłaczy między skryptami. Dla niżej wymienionych obszarów wprowadza się niezależny status **oczekuje na domknięcie zależności CA/SCV**. CA oznacza analizę zespoloną jednej zmiennej (w starszym planie AZ); ostateczny identyfikator katalogowy ustalić przy aktywacji skryptu. Nie tworzyć fikcyjnych etykiet ani nierozwiązywalnych odsyłaczy.

| OP | Skrypt docelowy | Zakres do sprawdzenia i powiązania |
|---|---|---|
| 09 | CA | Holomorficzność rezolwenty, Liouville, zasada maksimum, twierdzenie Cauchy'ego na pierścieniu. Dowody operatorowe i wektorowe pozostają w OP. |
| 10–11 | CA | Zależności pośrednie przez OP09; w OP11 sprawdzić użycie holomorficzności rezolwenty i lokalnych rozwinięć. Nie mylić nierówności Cauchy'ego–Schwarza z analizą zespoloną. |
| 12 | CA | Całki po krzywych i cyklach, indeks krzywej, wzory Cauchy'ego, Laurent, residua, deformacja konturu; rachunek Dunforda i rzuty Riesza w OP. |
| 13 | CA | Zależność przez OP09 i OP12; sprawdzić wykorzystanie analizy zespolonej w argumentach Gelfanda–Mazura. |
| 19 | CA | Funkcje wymierne, aproksymacja na dysku, rozwinięcia Taylora, automorfizmy dysku. |
| 20–21 | CA | Funkcje Schura, Hardy, H-infinity, granice radialne, mnożniki i interpolacja Nevanlinny–Picka. Model operatorowy, podnoszenie komutantu i dowód operatorowy Picka pozostają w OP. |
| 22–23 | SCV | Bidysk i polidysk: szeregi wielowymiarowe, normy supremum, zasada maksimum; dylatacje i kontrprzykłady pozostają w OP. |
| 24 | SCV | Wielowymiarowe szeregi, wzory Cauchy'ego, wypukłość holomorficzna i narzędzia wybranego dowodu rachunku Taylora; kompleks Koszula operatorów i teoria spektralna w OP. |
| 25 | CA, SCV | Hardy i Bergman, holomorficzność funkcji przestrzeni; ogólna teoria RKHS i kryteria mnożnikowe w OP. |
| 26 | SCV, CA | Kula, rozwinięcia wielomianowe, aproksymacja radialna i jądro Poissona na okręgu; Drury–Arveson i model kontrakcji wierszowej w OP. |
| 27 | SCV | Funkcje Schura na polidysku; rozkłady Aglera, realizacje transferowe i interpolacja operatorowa w OP. |
| 28 | SCV | Automorfizmy kuli, Schwarz–Pick, problem Gleasona, ekstremalne problemy interpolacyjne; nierówności operatorowe i macierzowe w OP. |

Tabela jest mapą roboczą na podstawie przeglądu OP09–28, a nie zweryfikowanym spisem wszystkich miejsc użycia twierdzeń. Dla OP01–08, OP14–18 nie zidentyfikowano na tym etapie osobnej bramki CA/SCV; sprawdzić podczas audytu przekrojowego.

Kolejność obowiązująca:
1. Dokończyć odbiór istniejących OP01–28 i migracji AF29–33. Dopuszczalne poprawki usterek, uzupełnienia dowodów i przykładów potrzebne do odbioru; nie rozszerzać teraz zakresu o nowe działy.
2. Przygotować CA, następnie potrzebny rdzeń SCV. Zdefiniować właścicieli wyników i stabilne etykiety, bez podwójnego rozwijania tych samych teorii.
3. Po aktywacji obu skryptów przeprowadzić audyt na poziomie poszczególnych twierdzeń i miejsc użycia: plik źródłowy, wynik, etykieta docelowa, sposób zastąpienia powtórzenia, zachowanie hipotez. Dodać odsyłacze dopiero do istniejących celów; zachować historyczne aliasy i przykłady.
4. Sprawdzić graf zależności bez cykli, rejestry i manifesty, odsyłacze LaTeX i Atlasu, CI oraz PDF. Ponowne stabilizacje tylko dla rozdziałów, których źródła się zmieniły.
5. Dopiero po tym domknięciu rozszerzać wielowymiarową teorię spektralną i dowody ogólnego rachunku Taylora. Wyniki przytoczone z literatury w OP24/28 nie stają się udowodnione przez samo dodanie odsyłacza.

## Inwentaryzacja wstępna

Źródło: migawka 9442c624777cd7c10689980b9d16f5f7bfd9c016. Odczytano strukturę, etykiety, wybrane fragmenty oraz historyczne raporty 159 i 170; nie zweryfikowano wszystkich dowodów i zgodności wszystkich blobów z raportami. Brak plików o nazwie dylatacji/Wolda/Aglera w drzewie nie dowodzi braku treści w innych plikach.

| Źródło | Blob | Docelowy zakres OP |
|---|---|---|
| AF04 | 21ff42044412aee42b43dc497bcd36e713e9fc4a | topologia punktowa i jednostajna na ograniczonych: AF pozostaje właścicielem ogólnej teorii TVS |
| AF13 | 72a07e6fd1deafa5c928dfaeb10df1728168ad59 | sprzężenie, ortogonalność i reprezentacja Riesza: AF zachowuje podstawy |
| AF29 | 3170f46d2594cc2693678d2425b28a94c95199e8 | 04, 06: zwartość, ideały, Hilbert–Schmidt |
| AF30 | 0f92ee77ec7c17e1ede38cec361ce55667a7f8a4 | 05, 11: Fredholm, Atkinson, Riesza–Schaudera |
| AF31 | 267c801da9af823de5f018ebd9c3e24ffd365e67 | 09, 12, 13: widmo, rachunek holomorficzny, przemienne C*-algebry |
| AF32 | 42164826cae471ebcdbb01f9d76cf23a2be479c9 | 02, 03, 13, 14: normalność, miary, rachunek, rozkład polarny |
| AF33 | 5c288110dfe19f938e73e6a00c181f9018655c6d | 07, 08, 15: domknięcie, rozszerzenia, widmo; zachować istniejące twierdzenie Stone'a |
| RRC12 | c673beaec26ce80dc4af0d4cf1b7bbef9819d43a | sprawdzić pokrycie teorii ogólnej, zachować zastosowania PDE |

AF32: plan dodatniego pierwiastka i raport 159 nie są dowodem tożsamości aktualnego bloba. Zweryfikować rzeczywistą treść i zachować etykiety. AF31 zawiera już przykład przesunięcia jednostronnego. AF29–33 mają historyczne raporty 138–165, globalny 170; nie przenosić statusu automatycznie.

## Stan i bramki

- OP01: rozszerzony rozdział kandydacki w sources/pl/operator_theory_candidate/01-topologie-operatorowe.tex. Obejmuje normę i zupełność, sprzężenie, jądro i obraz, podprzestrzenie niezmiennicze, komutant oraz WOT/SOT/SOT*. Wstępna kontrola statyczna wykonana; aktywacja i niezależny audyt pozostają otwarte.
- Przed aktywacją: pełny cross-check archiwalnych i aktywnych źródeł, sprawdzenie etykiet i zależności; wykonać mapę migracji i utworzyć entrypoint oraz wpis katalogowy dopiero wraz z użytecznym, kompletnym modułem. Nie usuwać AF29–33 i nie dublować ich etykiet.
- Audyt: stabilizacja do zera usterek, niezależna kontrola, testy, CI i rzeczywisty PDF przed odebraniem rozdziału. Na tym etapie brak potwierdzonej kompilacji, CI i PDF OP.

- Raport wstępny OP01: `audits/operator_theory/OP01-audyt-wstepny-2026-11-29.md`.

- OP01, stabilizacja 01: poprawiono identyfikatory Atlasu FA-04/FA-13 oraz luki w uzasadnieniach. 13 etykiet, 4 lokalne i 4 zewnętrzne wystąpienia odsyłaczy sprawdzone statycznie. Nadal kandydat; aktywacja wymaga mapowania OP w parserze i generatorze oraz preambuły eksportowej. Raport `audits/operator_theory/OP01-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP01, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/01-operatory-ograniczone-sprzezenie-i-topologie.tex`; poprzedni kandydat pozostaje migawką archiwalną. Wpis katalogowy, entrypoint, mapowanie parsera/generatora, preambuła i regresje dodane. Status: wersja robocza, nieodebrana; brak potwierdzonego CI/PDF. Audyt zawiera poprawki, licznik czystych stabilizacji nadal 0. AF29–33 bez zmian.

- OP01, stabilizacja 03: pierwsza czysta kontrola na poprawionym blobie e46f702eaadb195e84dbba5efbc6cc237f2e0372; CI OP 46236383713 PASS, pobrany i sprawdzony PDF 7 stron. CI Atlasu 46204804155 PASS na poprzedniej rewizji. Raport `audits/operator_theory/OP01-audyt-stabilizacyjny-03-2026-11-29.md`. Niezależny audyt i cross-check archiwum pozostają otwarte.

- OP01, stabilizacja 04: cross-check ukierunkowany ujawnił pełne powtórzenie dowodu zupełności z AM2-01. Zastąpiono je odsyłaczem przy zachowaniu etykiety OP, dodano odsyłacze LA21 i AF28. W AM2-07 i AF31 istnieją wspólne historyczne etykiety algebr Banacha: rozwiązać przy migracji OP09, nie zmieniać ich teraz. Licznik czystych stabilizacji wyzerowany, nowe CI wymagane. Raport `audits/operator_theory/OP01-audyt-stabilizacyjny-04-2026-11-29.md`.

- OP01, stabilizacja 05: pierwsza czysta stabilizacja po deduplikacji, bez zmian źródła; CI OP 46236946342 PASS, terminologia PASS, 7-stronicowy PDF skontrolowany. CI Atlasu completed/success. Raport `audits/operator_theory/OP01-audyt-stabilizacyjny-05-2026-11-29.md`.

- OP01, stabilizacja 06: druga czysta stabilizacja po deduplikacji na niezmienionym blobie. Odbiór pozostaje otwarty do niezależnego audytu i pełnego cross-checku archiwum. Raport `audits/operator_theory/OP01-audyt-stabilizacyjny-06-2026-11-29.md`.
- OP02: pełny kandydat roboczy `sources/pl/operator_theory_candidate/02-operatory-samosprzezone-normalne-dodatnie-unitarne-i-rzuty.tex`; wykorzystano AF32, AF13, LA14, nie przeniesiono jeszcze etykiet historycznych. Dowody bez twierdzenia spektralnego. Raport `audits/operator_theory/OP02-audyt-wstepny-2026-11-29.md`.

- OP01: kontrola matematyczna po dwóch czystych stabilizacjach bez nowych usterek; raport `audits/operator_theory/OP01-audyt-kontrolny-matematyczny-2026-11-29.md`. Pełny cross-check archiwalny i formalny odbiór nadal otwarte.
- OP02, stabilizacja 01: poprawiono szczegółowość dowodów i dodano potęgi operatorów dodatnich oraz nierówność A² ≤ ||A|| A, przydatną w OP03. Odsyłacze do LA13. Nadal kandydat; raport `audits/operator_theory/OP02-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP02, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/02-operatory-samosprzezone-normalne-dodatnie-unitarne-i-rzuty.tex`; uściślono przypadek przestrzeni zerowej, rozwinięcia iloczynów, potęgi i dowody o rzutach, dodano regresję oraz wpisy master/katalog. AF32 pozostaje właścicielem historycznych etykiet. Kandydat pozostaje migawką archiwalną. CI i PDF jeszcze niezweryfikowane; licznik czystych stabilizacji 0. Raport `audits/operator_theory/OP02-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP02, stabilizacja 03: pierwsza czysta kontrola, bez zmian bloba; CI OP 46246984620 PASS, terminologia i styl PASS; PDF 12 stron sprawdzony. CI Atlasu dla cc3f026 anulowane, nowe testy wymagają potwierdzenia. Raport `audits/operator_theory/OP02-audyt-stabilizacyjny-03-2026-11-29.md`.

- OP02, stabilizacja 04: druga czysta stabilizacja, bez zmian bloba; CI Atlasu 46248495896 PASS na rewizji z OP02 i jego regresją. Audyt kontrolny i migracja otwarte. Raport `audits/operator_theory/OP02-audyt-stabilizacyjny-04-2026-11-29.md`.
- OP03: kandydat `sources/pl/operator_theory_candidate/03-dodatni-pierwiastek-izometrie-czesciowe-i-rozklad-polarny.tex`, konstrukcja pierwiastka szeregiem dwumianowym, izometrie częściowe i rozkład polarny bez twierdzenia spektralnego. Raport `audits/operator_theory/OP03-audyt-wstepny-2026-11-29.md`.

- OP02: kontrola matematyczna po dwóch czystych stabilizacjach bez nowych usterek; raport `audits/operator_theory/OP02-audyt-kontrolny-matematyczny-2026-11-29.md`. Formalny odbiór i migracja otwarte.
- OP03, stabilizacja 01: doprecyzowano zbieżność na brzegu, normową zbieżność i iloczyn Cauchy'ego, przypadek zerowy, charakterystyki izometrii i przedłużenie w rozkładzie polarnym. Raport `audits/operator_theory/OP03-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI i PDF jeszcze niezweryfikowane.

- OP03, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/03-dodatni-pierwiastek-izometrie-czesciowe-i-rozklad-polarny.tex`; doprecyzowano różniczkowanie szeregu, przypadki brzegowe, zbieżność iloczynu, komutowanie i normę izometrii częściowej. Dodano wpisy master/katalog i regresję parsera. Kandydat zachowany w archiwum, AF32 bez zmian. CI/PDF jeszcze niezweryfikowane, licznik czystych stabilizacji 0. Raport `audits/operator_theory/OP03-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP03, stabilizacja 03: pierwsza czysta kontrola, bez zmian bloba; CI OP 46251337202 i Atlasu 46251337193 PASS, terminologia i styl PASS; rzeczywisty PDF 17 stron zweryfikowany. Raport `audits/operator_theory/OP03-audyt-stabilizacyjny-03-2026-11-29.md`.

- OP03, stabilizacja 04: druga czysta stabilizacja na niezmienionym blobie, raport `audits/operator_theory/OP03-audyt-stabilizacyjny-04-2026-11-29.md`. Kontrola matematyczna i migracja otwarte.
- OP04: kandydat `sources/pl/operator_theory_candidate/04-operatory-zwarte-i-skonczonego-rzedu.tex`, na podstawie AF29; rozdzielono materiał OP05/OP06, dodano aproksymację na przestrzeni Hilberta bez ośrodkowości i zwartość sprzężenia. Mapa historycznych etykiet i ograniczenia w `audits/operator_theory/OP04-audyt-wstepny-2026-11-29.md`. AF29 bez zmian.

- OP03: kontrola matematyczna bez nowych usterek; raport `audits/operator_theory/OP03-audyt-kontrolny-matematyczny-2026-11-29.md`. Odbiór globalny i migracja otwarte.
- OP04, stabilizacja 01: poprawiono makra, dowody zwartości i słabej zbieżności, usunięto powtórzenie dowodu MAP/AP przez odsyłacze AF28, dodano związek transpozycji i sprzężenia Hilberta. Raport `audits/operator_theory/OP04-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP04, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/04-operatory-zwarte-i-skonczonego-rzedu.tex`; dodano reprezentację operatora skończonego rzędu, uściślono Volterrę, Schauder, kryterium ogonów i diagonalne, odsyłacz do twierdzenia Riesza. Dodano wpisy master/katalog i regresję. AF29 bez zmian; CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP04-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP04, stabilizacja 03: pierwsza czysta kontrola, bez zmian bloba; CI OP 46256756621 i Atlasu 46256756645 PASS, terminologia i styl PASS; PDF 24 strony, kontrola renderu i logu. Raport `audits/operator_theory/OP04-audyt-stabilizacyjny-03-2026-11-29.md`.

- OP04, stabilizacja 04: druga czysta stabilizacja bez zmian bloba, raport `audits/operator_theory/OP04-audyt-stabilizacyjny-04-2026-11-29.md`. Kontrola matematyczna i migracja otwarte.
- OP05: kandydat `sources/pl/operator_theory_candidate/05-operatory-fredholma-indeks-i-alternatywa.tex`, na podstawie AF30 i lematu AF29; dodano addytywność indeksu, wydzielono materiał OP09/OP11. Mapa historycznych etykiet w `audits/operator_theory/OP05-audyt-wstepny-2026-11-29.md`. AF29/30 bez zmian.

- OP04: kontrola matematyczna bez nowych usterek; raport `audits/operator_theory/OP04-audyt-kontrolny-matematyczny-2026-11-29.md`. Odbiór globalny i migracja otwarte.
- OP05, stabilizacja 01: rozpisano dopełnienia, anihilator, dowody alternatywy i Atkinsona, addytywność indeksu i domkniętość obrazu. Potwierdzono zewnętrzne cele. Raport `audits/operator_theory/OP05-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP05, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/05-operatory-fredholma-indeks-i-alternatywa.tex`; doprecyzowano dopełnienia, rozkłady blokowe i odwracalność; dodano ilorazową postać twierdzenia Atkinsona. Dodano wpisy master/katalog i regresję. AF29/30 bez zmian; CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP05-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP05: po aktywacji CI OP 46259817238 jeszcze nieukończone, CI Atlasu 46259817274 anulowane; nie zaliczono czystej stabilizacji.
- OP06: kandydat `sources/pl/operator_theory_candidate/06-operatory-hilberta-schmidta-i-klasy-sladowej.tex`, klasy S2/S1 i ślad bez twierdzenia spektralnego, na razie ośrodkowe przestrzenie Hilberta. Zachowano dowód AF29 i dodano dokładną normę operatora całkowego. Raport `audits/operator_theory/OP06-audyt-wstepny-2026-11-29.md`.

- OP05, stabilizacja 03: CI OP i późniejszy CI Atlasu dla identycznego źródła i testów PASS; PDF 30 stron sprawdzony; pierwsza czysta stabilizacja. Raport `audits/operator_theory/OP05-audyt-stabilizacyjny-03-2026-11-29.md`.
- OP06, stabilizacja 01: iloczyn skalarny S2, sprzężenie i porównanie norm S1/S2, wariacyjna postać normy śladowej przez ślad, doprecyzowanie dowodów. Raport `audits/operator_theory/OP06-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI/PDF oczekują.

- OP05, stabilizacja 04: ponowna kontrola dowodów na niezmienionym blobie, 2/2 czystych stabilizacji; raport `audits/operator_theory/OP05-audyt-stabilizacyjny-04-2026-11-29.md`. Kontrola matematyczna i migracja otwarte.
- OP06, stabilizacja 02: uogólniono na dowolne zespolone przestrzenie Hilberta, dodano sumy rodzin, zupełność i aproksymację bez ośrodkowości. Aktywacja `chapters/pl/operator_theory/06-operatory-hilberta-schmidta-i-klasy-sladowej.tex`, master, katalog i regresja; CI/PDF niezweryfikowane. Raport `audits/operator_theory/OP06-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP05: kontrola matematyczna bez nowych usterek; raport `audits/operator_theory/OP05-audyt-kontrolny-matematyczny-2026-11-29.md`. Migracja otwarta.
- OP06, stabilizacja 03: CI OP i Atlasu PASS, PDF 37 stron sprawdzony dla wersji wejściowej. Uściślono l2(J;G), język i dodano reprezentację wszystkich operatorów HS na L2 przez jądra kwadratowalne. Zmiana źródła, 0 czystych stabilizacji; nowy CI/PDF oczekuje. Raport `audits/operator_theory/OP06-audyt-stabilizacyjny-03-2026-11-29.md`.

- OP06, stabilizacja 04: ponowny CI OP i Atlasu PASS, PDF 38 stron sprawdzony; 1/2 czystych stabilizacji. Raport `audits/operator_theory/OP06-audyt-stabilizacyjny-04-2026-11-29.md`.
- OP07: kandydat `sources/pl/operator_theory_candidate/07-operatory-nieograniczone-dziedziny-i-sprzezenie.tex` na podstawie AF33; dodano kryterium ciągowe, rdzeń, rozszerzenia i przykłady. OP08 i OP15 przejmą dalsze twierdzenia AF33. Raport `audits/operator_theory/OP07-audyt-wstepny-2026-11-29.md`.

- OP06, stabilizacja 05: druga czysta stabilizacja, bez zmian bloba, wcześniejsze CI/PDF potwierdzone; raport `audits/operator_theory/OP06-audyt-stabilizacyjny-05-2026-11-29.md`. Kontrola matematyczna i migracja otwarte.
- OP07, stabilizacja 01: rozpisano normę wykresową, rezolwentę, sprzężenie, domykalność i przykład diagonalny; potwierdzono odsyłacze AF11/PDE12. Raport `audits/operator_theory/OP07-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI/PDF oczekują.

- OP06: kontrola matematyczna bez nowych usterek; raport `audits/operator_theory/OP06-audyt-kontrolny-matematyczny-2026-11-29.md`. Odbiór globalny i migracja otwarte.
- OP07, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/07-operatory-nieograniczone-dziedziny-i-sprzezenie.tex`; dodano otwartość rezolwenty, tożsamość rezolwenty, ortogonalność obrazu i jądra sprzężenia, zaburzenia ograniczone; master, katalog i regresja. CI/PDF niezweryfikowane. Raport `audits/operator_theory/OP07-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP07, stabilizacja 03: CI OP i Atlasu PASS, PDF 43 strony sprawdzony; pierwsza czysta stabilizacja. Raport `audits/operator_theory/OP07-audyt-stabilizacyjny-03-2026-11-29.md`.
- OP08: kandydat `sources/pl/operator_theory_candidate/08-operatory-symetryczne-i-rozszerzenia-samosprzezone.tex` na podstawie AF33; kryterium samosprzężoności, defekty, rozszerzenia von Neumanna, przykłady różniczkowe i istotna samosprzężoność. Raport `audits/operator_theory/OP08-audyt-wstepny-2026-11-29.md`. AF33 bez zmian.

- OP07, stabilizacja 04: druga czysta stabilizacja bez zmiany bloba, wcześniejsze CI/PDF potwierdzone; raport `audits/operator_theory/OP07-audyt-stabilizacyjny-04-2026-11-29.md`. Kontrola matematyczna i migracja otwarte.
- OP08, stabilizacja 01: rozpisano rozkład wykresowy, formę brzegową, klasyfikację rozszerzeń, przykład różniczkowy i oszacowanie rezolwenty; potwierdzono odsyłacz PDE12. Raport `audits/operator_theory/OP08-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nieaktywny, CI/PDF oczekują.

- OP07: kontrola matematyczna bez nowych usterek; raport `audits/operator_theory/OP07-audyt-kontrolny-matematyczny-2026-11-29.md`. Odbiór globalny i migracja otwarte.
- OP08, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/08-operatory-symetryczne-i-rozszerzenia-samosprzezone.tex`; doprecyzowano klasyfikację rozszerzeń, przykład półprostej i transformację Cayleya w obu kierunkach. Master, katalog i regresja; CI/PDF niezweryfikowane. Raport `audits/operator_theory/OP08-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP08: CI OP PASS, PDF 49 stron sprawdzony; CI Atlasu completed/success; 1/2 czystych stabilizacji. Raport `audits/operator_theory/OP08-audyt-stabilizacyjny-03-2026-11-29.md`.
- OP09: kandydat `sources/pl/operator_theory_candidate/09-algebry-banacha-widmo-i-promien-spektralny.tex`, podstawy algebry przez AM2-07, teoria widma i promienia z AF31, nowe dowody Volterry i wielomianowego odwzorowania widma. Raport `audits/operator_theory/OP09-audyt-wstepny-2026-11-29.md`.

- OP09, stabilizacja 01: doprecyzowano hipotezy, holomorficzność rezolwenty, całkowanie szeregu w dowodzie wzoru na promień spektralny, przykład Volterry i wielomianowe odwzorowanie widma; odsyłacze OP07/AM2-07 potwierdzone. Kandydat nieaktywny, 0 czystych stabilizacji; CI/PDF oczekują. Raport `audits/operator_theory/OP09-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP08, stabilizacja 04: ponowna kontrola rozkładu i rozszerzeń na niezmienionym blobie, wcześniejsze CI/PDF potwierdzone; 2/2 czystych stabilizacji, pełna kontrola matematyczna i migracja otwarte. Raport `audits/operator_theory/OP08-audyt-stabilizacyjny-04-2026-11-29.md`.
- OP09, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/09-algebry-banacha-widmo-i-promien-spektralny.tex`; część II, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP09-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP10: kandydat `sources/pl/operator_theory_candidate/10-rodzaje-widma-i-widmo-istotne.tex`; klasyfikacja widma, dolne oszacowanie, brzeg widma, widmo istotne Fredholma, kryterium Weyla dla normalnych, przykłady przesunięcia i mnożenia. Bez twierdzenia spektralnego; AF30–33 zachowane. Raport `audits/operator_theory/OP10-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP10, stabilizacja 01: rozpisano Hahna--Banacha, brzeg widma, normalność, algebrę ilorazową, kryterium Weyla i przykłady; odsyłacze OP04/05/09/10 sprawdzone. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP10-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP09: CI książki 46269608068 PASS i artefakt PDF dostępny, ale bez kontroli wizualnej; CI Atlasu dla aktywacji anulowany. Czysta stabilizacja jeszcze niezaliczona.

- OP10, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/10-rodzaje-widma-i-widmo-istotne.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów i składu. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP10-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP11: kandydat `sources/pl/operator_theory_candidate/11-teoria-riesza-schaudera-i-widmo-operatorow-zwartych.tex`; twierdzenie Riesza--Schaudera, stabilizacja jąder i obrazów, rozkład topologiczny i lokalna postać rezolwenty, widmo istotne, przykłady diagonalny i Volterry. AF30 zachowane. Raport `audits/operator_theory/OP11-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.
- OP10: CI książki 46270939150 PASS i artefakt PDF dostępny, ale bez kontroli wizualnej; CI Atlasu dla aktywacji anulowany. Czysta stabilizacja jeszcze niezaliczona.

- OP11, stabilizacja 01: doprecyzowano dowody izolowania widma, stabilizacji jąder, rozkładu, rzutu i rzędu bieguna rezolwenty, przykład diagonalny. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP11-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP09/10: późniejszy CI Atlasu 46271060649 PASS przy zgodnych blobach i obecności obu regresji parsera; kontrola wizualna PDF nadal otwarta.

- OP11, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/11-teoria-riesza-schaudera-i-widmo-operatorow-zwartych.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP11-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP12: kandydat `sources/pl/operator_theory_candidate/12-holomorficzny-rachunek-funkcyjny-i-rzuty-riesza.tex`; rachunek Dunforda z AF31, holomorficzne odwzorowanie widma, rzuty Riesza i rozkład spektralny, identyfikacja z OP11, przykład nieortogonalny. AF31 zachowane. Raport `audits/operator_theory/OP12-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.
- OP11: CI książki 46272316684 PASS, terminologia 46272316594 PASS i Atlas 46272316759 PASS dla aktywacji; kontrola wizualna PDF otwarta.

- OP12, stabilizacja 01: rozpisano konstrukcję konturów, normę całki, tożsamość rezolwenty i całkę podwójną, odwzorowanie widma, eksponentę i funkcje wymierne, rozdzielenie części widma i przykład rzutu. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP12-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP12, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/12-holomorficzny-rachunek-funkcyjny-i-rzuty-riesza.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP12-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP13: kandydat `sources/pl/operator_theory_candidate/13-ciagly-rachunek-funkcyjny-i-przemienne-cstar-algebry.tex`; charaktery, Gelfand--Mazur, Gelfand--Naimark w przypadku przemiennym, zgodność widma, ciągły rachunek funkcyjny i zgodność z OP12, dodatniość i rzuty ortogonalne. AF31/32 zachowane. Raport `audits/operator_theory/OP13-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.
- OP12: CI książki 46278918087 PASS i terminologia 46278918107 PASS; CI Atlasu 46278918246 w toku, kontrola wizualna otwarta.

- OP13, stabilizacja 01: usunięto powtórzenie rzeczywistego twierdzenia Stone'a--Weierstrassa z AM2-38, pozostawiono redukcję zespoloną; doprecyzowano charaktery, inwolucję, zgodność widma i konstrukcję rachunku. Odsyłacze AM2-38 i FA-09 sprawdzone. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP13-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP12: CI Atlasu 46278918246 PASS dla aktywacji; kontrola wizualna PDF nadal otwarta.

- OP13, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/13-ciagly-rachunek-funkcyjny-i-przemienne-cstar-algebry.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP13-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP14: kandydat `sources/pl/operator_theory_candidate/14-miary-spektralne-i-borelowski-rachunek-funkcyjny.tex`; miary spektralne, model cykliczny, twierdzenie spektralne, rachunek borelowski, rodzina spektralna, przypadek zwarty; rozkład polarny bez dublowania OP03, przykład mnożenia bez dublowania OP10. AF32 zachowane. Raport `audits/operator_theory/OP14-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.
- OP13: Polish mathematical terminology 46279759078: success; Mathematical library application checks 46279759166: in_progress; Operator theory book 46279759189: success; kontrola wizualna otwarta.

- OP14, stabilizacja 01: doprecyzowano model cykliczny, całkę spektralną i dowody przejścia do granicy, redukujące dopełnienie oraz własności rodziny spektralnej. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP14-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP13: pobrano artefakt PDF 15317482558, 72 strony; kontrola miniatur 49–72 i logu, bez pełnego audytu wizualnego. PDF udostępniono użytkownikowi.

- OP14, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/14-miary-spektralne-i-borelowski-rachunek-funkcyjny.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP14-audyt-stabilizacyjny-02-2026-11-29.md`.
- OP13: regresja parsera PASS w CI Atlasu 46279759166, ale cały workflow FAIL z powodu brakującej konfiguracji HA; nie naprawiano HA w partii OP14.

- OP15: kandydat `sources/pl/operator_theory_candidate/15-twierdzenie-spektralne-dla-operatorow-nieograniczonych.tex`; całka nieograniczona, twierdzenie spektralne samosprzężonych, widmo i rezolwenta, przykład mnożenia i różniczkowania, twierdzenie Stone'a. Odsyłacze do OP08 i OP14 zamiast powtarzania dowodów. AF33 zachowane. Raport `audits/operator_theory/OP15-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.
- OP14: CI książki 46280530275 PASS, terminologia 46280530210 PASS, Atlas 46280530240 cancelled; kontrola wizualna otwarta.

- OP15, stabilizacja 01: rozpisano obcięcia, sprzężenie, dziedziny iloczynów, miarę obrazową i dowód Stone'a. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP15-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP14: Późniejszy CI Atlasu 46281476982 PASS dla niezmienionego źródła OP14 i obecnej regresji parsera (migawka 4095dbb41f53d623457ecbed63f55f99e716cdb7).

- OP15, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/15-twierdzenie-spektralne-dla-operatorow-nieograniczonych.tex`, master, katalog i regresja parsera; dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP15-audyt-stabilizacyjny-02-2026-11-29.md`. Część II aktywna roboczo w całości; następna OP16.

- OP15: CI książki 46282753431 FAIL z powodu nagłówka; skrócono opcjonalny tytuł, pełny tytuł zachowano. Raport `audits/operator_theory/OP15-korekta-naglowka-2026-11-29.md`. Ponowny CI/PDF niepotwierdzony.
- OP16: kandydat `sources/pl/operator_theory_candidate/16-kontrakcje-operatory-defektu-i-przesuniecia.tex`; kontrakcje, defekty i przeplatanie, operator Julii, przesunięcia i tożsamość teleskopowa. Raport `audits/operator_theory/OP16-audyt-wstepny-2026-11-29.md`. Nieaktywny, bez kompilacji i CI.

- OP16, stabilizacja 01: doprecyzowano defekty, przeplatanie, operator Julii, przesunięcia oraz tożsamość teleskopową. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP16-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP15 po korekcie nagłówka: Mathematical library application checks 46283175236: pending; Polish mathematical terminology 46283175230: success; Operator theory book 46283175213: success; kontrola wizualna otwarta.

- OP16, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/16-kontrakcje-operatory-defektu-i-przesuniecia.tex`, część III, master, katalog i regresja parsera. Dodatkowe uściślenia dowodów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP16-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP16: CI książki 46283635698 FAIL (przepełnienie w tożsamości teleskopowej); wzór przeniesiono do osobnego wiersza. Raport `audits/operator_theory/OP16-korekta-skladu-2026-11-29.md`. Ponowny CI/PDF niepotwierdzony.
- OP17: kandydat `sources/pl/operator_theory_candidate/17-rozklad-wolda.tex`; podprzestrzenie wędrujące, rozkład Wolda, czystość, granice rzutów i maksymalność części unitarnej. Raport `audits/operator_theory/OP17-audyt-wstepny-2026-11-29.md`. Nieaktywny, bez kompilacji i CI.

- OP17, stabilizacja 01: doprecyzowano model unitarny, jednoznaczność, kryteria czystości oraz silne granice rzutów. Kandydat nieaktywny, 0 czystych stabilizacji. Raport `audits/operator_theory/OP17-audyt-stabilizacyjny-01-2026-11-29.md`.
- OP16 po korekcie składu: Polish mathematical terminology 46284130696: success; Mathematical library application checks 46284130682: in_progress; Operator theory book 46284130751: success; kontrola wizualna otwarta.

- OP17, stabilizacja 02: aktywne źródło `chapters/pl/operator_theory/17-rozklad-wolda.tex`, master, katalog i regresja parsera. Rozpisano przykład sumy części unitarnej i przesunięcia, przeciwobrazy, granicę silną oraz brak zbieżności w normie operatorowej. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP17-audyt-stabilizacyjny-02-2026-11-29.md`.

- OP17: CI książki 46286129881 i terminologia 46286129905 PASS; Atlas 46286129886 cancelled; kontrola wizualna otwarta, 0 czystych stabilizacji.

- OP18: kandydat `sources/pl/operator_theory_candidate/18-minimalne-dylatacje-i-twierdzenie-sz-nagyego.tex`; definicja dylatacji, konstrukcja izometryczna, momenty i jednoznaczność, rozszerzenie unitarne przez rozkład Wolda, twierdzenie Sz.-Nagy'ego, ujemne potęgi i przykłady. Raport `audits/operator_theory/OP18-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP18, stabilizacja 01 i aktywacja robocza: `chapters/pl/operator_theory/18-minimalne-dylatacje-i-twierdzenie-sz-nagyego.tex`, master, katalog i regresja parsera. Doprecyzowano warunek konieczny, momenty, liniowość przedłużenia i nieskończoność wymiaru; dodano wzór na sprzężenie modelu izometrycznego i dodatnią określoność jądra momentów. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP18-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP19: kandydat `sources/pl/operator_theory_candidate/19-nierownosc-von-neumanna-i-zbiory-spektralne.tex`; nierówność von Neumanna dla wielomianów i funkcji wymiernych, zbiory spektralne i pełne zbiory spektralne, dowód macierzowy przez dodatniość rachunku ciągłego, przykłady nilpotentne. Raport `audits/operator_theory/OP19-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP19, stabilizacja 01 i aktywacja: `chapters/pl/operator_theory/19-nierownosc-von-neumanna-i-zbiory-spektralne.tex`, master, katalog i regresja parsera. Doprecyzowano rachunek wymierny, oszacowania ogona i współczynniki, ograniczoność macierzy operatorów; dodano homomorfizm na zbiorze spektralnym, dostateczny warunek pełnej spektralności przez dylatację normalną i przykład automorfizmu dysku. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP19-audyt-stabilizacyjny-01-2026-11-29.md`.

- OP18: CI książki 46286672610, terminologia 46286672603 i Atlas 46286672608 PASS; PDF otwarty. OP19: CI książki 46287148532 i terminologia 46287148501 PASS; Atlas 46287148536 cancelled; PDF otwarty.

- OP20: kandydat `sources/pl/operator_theory_candidate/20-podnoszenie-komutantu-i-modele-funkcyjne.tex`; konstrukcyjne podnoszenie przeplatającego z lematu jednokrokowego i zgodnych obcięć, przykład niejednoznaczności, model funkcyjny i funkcja charakterystyczna dla $T^{*n}\to0$ silnie, przykład skalarny. Ogólny model całkowicie nieunitarnych pozostaje do uzupełnienia. Raport `audits/operator_theory/OP20-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- OP20, stabilizacja 01: uzupełniono model kontrakcji całkowicie nieunitarnej o dwustronne przedłużenie mnożnika i przestrzeń defektu, identyfikację składnika unitarnego i redukcję do przypadku czystego. Raport `audits/operator_theory/OP20-audyt-stabilizacyjny-01-2026-11-29.md`. Kandydat nadal nieaktywny, CI/PDF niezweryfikowane.

- Migracja AF → OP rusza równolegle z rozbudową OP; pierwsza partia AF29, mapa 23 historycznych etykiet i istniejących celów w OP04/05/06: `audits/operator_theory/AF29-mapa-migracji-2026-11-29.md`. Nie usunięto jeszcze AF29: pozostał pełny cross-check treści, globalnych odsyłaczy i bramki CI/PDF obu książek.

- OP20, stabilizacja 02 i aktywacja: `chapters/pl/operator_theory/20-podnoszenie-komutantu-i-modele-funkcyjne.tex`, master, katalog i regresja parsera. Doprecyzowano kontrakcyjność, przeniesienie podniesienia przez równoważności, pierwiastek rzutu, oszacowanie ogona szeregu i surjektywność identyfikacji składnika unitarnego. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP20-audyt-stabilizacyjny-02-2026-11-29.md`.

- AF29: porównano wypowiedzi wszystkich 22 środowisk twierdzeniowych z celami OP04/05/06, w tym rzeczywisty i zespolony przypadek Banacha, sieci ograniczone, transpozycję, kryteria ogonów i jądro kwadratowalne. Nie stwierdzono brakującego twierdzenia na poziomie wypowiedzi; uwaga końcowa wskazuje OP05. Pozostaje porównanie pełnych dowodów, tekstu poza środowiskami i globalnych odsyłaczy. Raport `audits/operator_theory/AF29-kontrola-hipotez-2026-11-29.md`. AF29 nadal aktywny.

- OP21: kandydat `sources/pl/operator_theory_candidate/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex`; algebra dyskowa, mnożniki Hardy'ego, dwustronne przedłużenie, silny rachunek radialny $H^\infty$ dla kontrakcji całkowicie nieunitarnych, komutant przesunięcia, pełny dowód twierdzenia Nevanlinny--Picka przez podnoszenie komutantu, przykład dwupunktowy. Raport `audits/operator_theory/OP21-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- AF29: zapisano maszynową mapę 23 etykiet w `catalog/operator_theory_migration.json` oraz test preflight `application/tests/test_operator_theory_migration.py`, który na rzeczywistej rewizji CI kontroluje istnienie celów i raportuje konsumentów ze wszystkich rozdziałów katalogu. W AF30 znaleziono 6 bezpośrednich wystąpień odsyłaczy. Nie usunięto AF29; pełny skan nie został jeszcze uruchomiony, pełna kontrola dowodów otwarta.

- AF29: przekierowano sześć odsyłaczy w AF30 oraz dwa odsyłacze w OP04 do właściwych rozdziałów OP04–06. AF29 nadal aktywny; pełny skan konsumentów, porównanie dowodów, testy historyczne i CI/PDF pozostają bramkami usunięcia. Raport `audits/operator_theory/AF29-przekierowania-01-2026-11-29.md`.

- OP21, stabilizacja 01 i aktywacja: `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex`, master, katalog i regresja parsera. Doprecyzowano przedłużenie mnożnika i dodano dowód jednoznaczności oraz wymierności rozwiązania przy osobliwej dodatniej macierzy Picka. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP21-audyt-stabilizacyjny-01-2026-11-29.md`.

- AF29: CI Atlasu 46288922612 PASS, index-and-test 141428374911: test preflight PASS, 1256 testów wykonanych; wykryto 11 konsumentów (6 AF30, 2 OP04, 2 AM2-15, 1 OP06). Ostatnie trzy przekierowano; test preflight wymaga teraz braku konsumentów w aktywnych rozdziałach. AF29 jeszcze aktywny; weryfikacja nowego CI, migracja aliasów, testów historycznych i kontrola PDF otwarte.

- OP22: kandydat `sources/pl/operator_theory_candidate/22-twierdzenie-ando-i-dylatacje-par.tex`; konstrukcyjny dowód twierdzenia Andô, uzgodnienie defektów, komutujące mnożniki, wspólne rozszerzenie unitarne przez granicę induktywną, nierówność na bidysku. Raport `audits/operator_theory/OP22-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF niezweryfikowane.

- CI Atlasu 46289571821: FAIL (jedyna usterka: regresja OP04 oczekiwała historycznych odsyłaczy FA-29 po ich przekierowaniu). Uaktualniono oczekiwane cele w testach OP04 i OP06, poprawiono opis lokalnego odsyłacza OP06. Ponowne CI wymagane. CI AF 46289571680 PASS, CI OP21 46289571640 PASS.

- OP22, stabilizacja 01 i aktywacja: `chapters/pl/operator_theory/22-twierdzenie-ando-i-dylatacje-par.tex`, master, katalog i regresja parsera. Dodano szczegółowy dowód macierzowej nierówności Andô przez kompresję i dodatniość macierzowego rachunku Gelfanda, rozwinięto przedłużenie izometrii i dodano odsyłacze OP13/16/18. CI/PDF niezweryfikowane, 0 czystych stabilizacji. Raport `audits/operator_theory/OP22-audyt-stabilizacyjny-01-2026-11-29.md`.

- AF29 wydzielony z aktywnego AF (master, katalog i katalog rozdziałów). Zachowano oryginalny blob w archiwum, 23 aliasy kwalifikowane i historyczny test; dostosowano inwentaryzację AF, generator kontekstu i workflow AF29 do OP. CI Atlasu 46290426619 PASS przed przełączeniem, OP22 46290540824 PASS, AF 46290540961 PASS. Status migracji active_pending_validation: po przełączeniu wymagane CI AF/OP/Atlas i kontrola PDF, pełny audyt matematyczny pozostaje otwarty. AF30–33 bez usuwania.

- OP23 aktywny: `chapters/pl/operator_theory/23-kontrprzyklady-dla-trzech-kontrakcji.tex`; dodano bezpośredni dowód naruszenia nierówności macierzowej przez przykład Parrotta (norma operatora 3, norma supremum ściśle mniejsza od 3), doprecyzowano hipotezy i skalowanie. Sprawdzono etykiety, odsyłacze i środowiska; CI/PDF otwarte. AF29: audyty AF i migracyjny PASS, naprawiono dwa testy Atlasu w 76353fc. AF30: mapa 16 etykiet w 9e42740, preflight.

- OP24: kandydat `sources/pl/operator_theory_candidate/24-kompleks-koszula-i-widmo-taylora.tex`; algebra zewnętrzna, kompleks Koszula, homologia, kryterium Bézouta, równoważność dokładności i odwracalności operatora Diraca, zwartość widma Taylora, widmo i wielomianowe odwzorowanie spektralne w skończonym wymiarze. Ogólny rachunek Taylora pozostaje do rozwinięcia. Raport `audits/operator_theory/OP24-audyt-wstepny-2026-11-29.md`. Kandydat nieaktywny, CI/PDF otwarte.

- OP24 — rozbudowa ogólna: stożek mapy kompleksów, dokładność i homotopijna odwrotność, własność projekcji przez niezerową algebrę Banacha map kompleksów modulo domknięcie ideału homotopii zerowych, niepustość i pełne wielomianowe odwzorowanie spektralne. 19 etykiet, 17 odsyłaczy, środowiska zbilansowane. Holomorficzny rachunek Taylora nadal otwarty. Kandydat nieaktywny, bez CI/PDF.

- OP24 aktywny: `chapters/pl/operator_theory/24-kompleks-koszula-i-widmo-taylora.tex`; pełny dowód rachunku potęgowego na polidysku i holomorficznego odwzorowania spektralnego w tym zakresie; ogólne twierdzenie Taylora z dokładnym odwołaniem do Acta Math. 125 (1970), 1–38, DOI 10.1007/BF02392329, bez odtwarzania pełnego dowodu. 22 etykiet, 24 odsyłaczy, środowiska poprawne. CI/PDF i niezależny audyt otwarte. AF30: poprawiono regresję PDE–OP05 w 49fafbf, oczekiwanie na CI.

- OP25 — kandydat `sources/pl/operator_theory_candidate/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`: jądra dodatnie, Moore–Aronszajn z konstrukcją ilorazu i uzupełnienia, realizacja cech, mnożniki i ich kryterium jądrowe, interpolacja minimalnej normy również dla osobliwej macierzy Grama, Hardy i Bergman, związek z Pickiem. Kontrola statyczna 16 etykiet, 7 odsyłaczy i bilansu środowisk. Kandydat nieaktywny, bez CI/PDF.

- OP25 aktywny: `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`; dodano operacje na jądrach, kryterium włożenia, jądra operatorowe i macierzowe kryterium mnożnika z pełnymi dowodami. 20 etykiet, 7 odsyłaczy, środowiska poprawne. CI/PDF i niezależny audyt otwarte. OP24: CI książki, terminologii, AF i Atlasu PASS.

- AF30: przygotowano identyczną kopię archiwalną źródła, sprawdzaną przez preflight. CI po przekierowaniach (OP24 46295376963) PASS, CI OP po uzupełnieniu Volterry 46295643720 PASS; Atlas 46295643811 w toku. AF30 pozostaje aktywny; plan wyłączenia obejmuje 16 aliasów, master/katalog, regresje grafu, inwentaryzację AF, generator kontekstu i workflow AF30. Odbiór PDF oraz niezależny audyt otwarte.

- OP26: kandydat `sources/pl/operator_theory_candidate/26-przestrzen-druryego-arvesona-i-kontrakcje-wierszowe.tex`; jądro Drury'ego–Arvesona i baza jednomianowa, przesunięcie i defekt wierszowy, czystość, izometryczny model Poissona, macierzowa nierówność Drury'ego oraz dokładna norma mnożnika z_1z_2. 11 etykiet, 9 odsyłaczy i bilans środowisk sprawdzono statycznie. Kandydat nieaktywny, CI/PDF otwarte. AF30 wydzielony w b80c80c; 16 aliasów, 24 aktywne jednostki AF, nowe CI wymagane.

- OP26 aktywny: `chapters/pl/operator_theory/26-przestrzen-druryego-arvesona-i-kontrakcje-wierszowe.tex`; minimalność modelu Poissona, aproksymacja radialna mnożników z jądrem Poissona na okręgu, silna zbieżność i całkowicie kontrakcyjny rachunek mnożnikowy dla czystych kontrakcji. 14 etykiet, 15 odsyłaczy, środowiska poprawne. CI/PDF i niezależny audyt otwarte. OP25 i AF30: pełne CI PASS. AF31: mapa 19 etykiet i trzy kolizje AM2-07, preflight w e614ef1.

- OP27: kandydat `sources/pl/operator_theory_candidate/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex`; klasa Schura–Aglera, rozkłady dodatnich jąder, kontrakcyjna realizacja transferowa, skończone twierdzenie interpolacyjne przez separację domkniętego stożka, globalny rozkład przez zwartość produktową, równoważność testów skończenie wymiarowych i porównanie klas. 10 etykiet, 16 odsyłaczy, środowiska zbilansowane. Kandydat nieaktywny, bez CI/PDF. AF31: 6 odsyłaczy przekierowanych w c521e33, zaostrzony preflight, historyczne wzmianki AM2 zachowane.

- OP27 aktywny: `chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex`; prostokątna macierzowa interpolacja Aglera z dowodem separacyjnym i realizacją transferową, przykłady dwuwęzłowy i diagonalny. W dowodzie konieczności nie zakładano izometryczności transpozycji bloków; użyto sprzężonego układu operatorów. 13 etykiet, 21 odsyłaczy i bilans środowisk sprawdzono statycznie. OP26: pełne CI PASS. AF31: preflight Atlasu PASS, regresja AF33 poprawiona w 5160329, ponowne CI wymagane.

- AF31–33 wydzielone z aktywnego AF (AF31 d133f47, AF32 386a02f, AF33 w bieżącym commicie). AF zawiera 21 jednostek, OP nadal 27. AF31–33 mają status active_pending_validation; łącznie AF29–33 zachowują 89 kwalifikowanych aliasów i archiwalne źródła. Wymagane potwierdzenie CI, globalnych odsyłaczy, PDF i niezależnego audytu. Następnie OP28 i odbiór pierwotnego planu; nowe widma wspólne odłożone do AZ/SCV.

- OP28: drugi czysty audyt (2/2), blob 25df3d72a4a63ac40f73cc67d9b1470657fb3671, aktywacja w `chapters/pl/operator_theory/28-nierownosci-na-kuli-i-polidysku-dla-macierzy.tex`, 28 rozdziałów zgodnie z masterem i katalogiem. Kandydat 46311621197 PASS, 4/4 regresji, PDF 177 stron; aktywne CI, PDF i odbiór całego skryptu otwarte. Raport `audits/operator_theory/OP28-audyt-stabilizacyjny-03-2026-11-29.md`. Dalsze rozszerzenia widm wspólnych odłożone do AZ/SCV.

- OP01: cross-check archiwalny zakończony (11 środowisk, 13 historycznych etykiet, wszystkie wyniki zachowane); dodano przykład komutanta przesunięcia oraz rodziny z jego sprzężeniem według aktualnego standardu szczegółowości. 0/2 czystych stabilizacji nowej rewizji, CI/PDF otwarte. Raport `audits/operator_theory/OP01-odbior-archiwum-i-przykladow-2026-11-29.md`.
