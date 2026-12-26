# Plan rozbudowy: Analiza harmoniczna (HA)

Stan bazowy 29.11.2026 po podziale: 15 aktywnych, 10 nowych, 25 docelowo. Obecnie 25 aktywnych, 0 do aktywacji; HA07 i HA08: pełna kompilacja, integracja DT/HA i kontrola PDF PASS; globalna regresja aplikacji w toku; HA17 i HA19: kompilacja książek i CI aplikacji po aktywacji HA19 zaliczone (46287732605, 46287732475). [Pierwotny plan wspólny](../../catalog/distribution_theory_structure_plan.json); [manifest migracji](../../catalog/distribution_harmonic_split_plan.json).

## Zasady

Zachować etykiety, aliasy, dowody i istniejące źródła. Nie dublować DT, HA, AF, ME ani PDE. Dla aktywnych rozdziałów najpierw sprawdzić pokrycie. Nowe rozdziały aktywować dopiero po opracowaniu materiału. Każdy etap: szczegółowe dowody, notacja, terminologia, odsyłacze, rysunki, kompilacja, kontrola PDF i niezależny audyt kontrolny. Status istniejącego źródła nie oznacza pełnego audytu. Poniższe doprecyzowania zakresu to proponowane kryteria ukończenia wcześniej przyjętych tematów.

## Rozdziały

### Szeregi Fouriera

#### HA-01 — Układy ortogonalne i współczynniki Fouriera

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-24. [Źródło](../../chapters/pl/harmonic_analysis/01-uklady-ortogonalne-i-wspolczynniki-fouriera.tex).

Klasyczna teoria szeregów Fouriera funkcji okresowych na R: okres 2π i dowolny okres 2L, postać rzeczywista i zespolona, wyprowadzenie wzorów na współczynniki, ortogonalność, przedłużenia okresowe, rozwinięcia sinusowe i cosinusowe funkcji zadanych na przedziale; przykłady obliczeniowe i rysunki.

#### HA-02 — Jądro Dirichleta i zbieżność punktowa

**AKTYWNY — dwa przebiegi stabilizacji kandydata i kontrola PDF PASS; regresja po aktywacji oczekuje.** Dawny planowany DT-25. [Źródło](../../chapters/pl/harmonic_analysis/02-jadro-dirichleta-i-zbieznosc-punktowa.tex). [Audyt](../../audits/harmonic_analysis/ha02_audyt_kontrolny_2026-11-29.md). CI: [pierwszy PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46308609995), [drugi PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46309378330).

Jądro Dirichleta, wzór na sumy częściowe, klasyczne warunki Dirichleta i Diniego, wartości w punktach skoku, przykłady i rysunki.

#### HA-03 — Jądra Fejéra i Poissona, metody sumowalności i Parseval

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-26. [Źródło](../../chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex).

Jądra Fejéra i Poissona, metody Cesàro i Abela, aproksymacja jedności na okręgu, zupełność układu trygonometrycznego i tożsamość Parsevala.

#### HA-04 — Zbieżność jednostajna, zjawisko Gibbsa i rozbieżność

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-27. [Źródło](../../chapters/pl/harmonic_analysis/04-zbieznosc-jednostajna-i-punktowa.tex).

Zbieżność jednostajna i bezwzględna, warunki wynikające z regularności funkcji, zjawisko Gibbsa z ilustracjami, kontrprzykłady rozbieżności.

#### HA-05 — Sumowalność i zbieżność średnich w Lp

**AKTYWNY — dwa przebiegi stabilizacji i kontrola PDF PASS; regresja po aktywacji oczekuje.** Dawny DT-28. [Źródło](../../chapters/pl/harmonic_analysis/05-sumowalnosc-i-zbieznosc-srednich.tex). [Audyt](../../audits/harmonic_analysis/ha05_audyt_kontrolny_2026-11-29.md). CI: [pierwszy PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46317045310), [drugi PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46317434472).

Zbieżność średnich Fejéra i Poissona w Lp, rozróżnienie średnich i zwykłych sum częściowych; M. Riesz przez odsyłacz do HA15, sformułowanie i konsekwencje Carlesona–Hunta bez pełnego dowodu (dawny DT58).

#### HA-06 — Wielowymiarowe szeregi Fouriera i dystrybucje okresowe

**AKTYWNY — dwa przebiegi stabilizacji PASS.** Dawny DT-29. [Źródło](../../chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex).

Szeregi Fouriera na torusie wielowymiarowym i dystrybucje okresowe, po uprzednim rozwinięciu klasycznej teorii jednowymiarowej.

### Dyskretna analiza Fouriera

#### HA-07 — Dyskretna transformacja Fouriera

**AKTYWNY — dwa przebiegi stabilizacji, pełna kompilacja HA, integracja DT/HA i kontrola PDF po aktywacji PASS.** Dawny DT-30. [CI kandydata](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46323546219), [ponowna stabilizacja](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368857249), [CI książki](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829330), [integracja](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829297). [Źródło](../../chapters/pl/harmonic_analysis/07-dyskretna-transformacja-fouriera.tex).

DFT, odwrotność, ortogonalność, Parseval, splot dyskretny i cykliczny oraz twierdzenie o splocie; przykłady.

#### HA-08 — Algorytmy szybkiej transformacji Fouriera

**AKTYWNY — dwa przebiegi stabilizacji, pełna kompilacja HA, integracja DT/HA i kontrola PDF po aktywacji PASS.** Dawny DT-31. [CI kandydata](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46323546219), [ponowna stabilizacja](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368857249), [CI książki](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829330), [integracja](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829297). [Źródło](../../chapters/pl/harmonic_analysis/08-algorytmy-szybkiej-transformacji-fouriera.tex).

FFT Cooleya–Tukeya, złożoność, odwrotna FFT, kod; zwięźle próbkowanie, Shannon, aliasing i okna.

### Całki osobliwe i klasyczna analiza harmoniczna

#### HA-09 — Operator maksymalny Hardy'ego–Littlewooda

**AKTYWNY — pierwszy audyt matematyczny z poprawkami zakończony; stabilizacja CI i kontrola PDF oczekują.** Dawny DT-41. [Raport](../../audits/harmonic_analysis/ha09_audyt_01_2026-11-30.md). [Źródło](../../chapters/pl/harmonic_analysis/09-operator-maksymalny.tex).

Kontrola twierdzeń pokryciowych, słabego typu (1,1), silnego typu (p,p), różniczkowania całek i aproksymacji.

#### HA-10 — Interpolacja rzeczywista i twierdzenie Marcinkiewicza

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-42. [Źródło](../../chapters/pl/harmonic_analysis/10-interpolacja-rzeczywista.tex).

Po wydzieleniu materiału do HA19: podstawowa interpolacja, funkcje rozkładu, diagonalne twierdzenie Marcinkiewicza i lemat CZ. Dwa czyste przebiegi wspólnego kandydata, audyt kontrolny i regresje po aktywacji PASS.

#### HA-11 — Wartości główne, jądra całek osobliwych i mnożniki L2

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-43. [Źródło](../../chapters/pl/harmonic_analysis/11-wartosci-glowne-i-mnozniki-l2.tex).

Kontrola wartości głównych, jąder i mnożników L2; nie powielać HA12–16.

#### HA-12 — Transformacja Hilberta

**ISTNIEJE — rozwinięty, kontrola do potwierdzenia.** Dawny DT-44. [Źródło](../../chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex).

Kontrola istniejącej teorii Hilberta, Poissona, H2 i wersji okresowej; M. Riesz i przypadki końcowe w HA15/21.

#### HA-13 — Transformaty Riesza

**ISTNIEJE — rozwinięty, kontrola do potwierdzenia.** Dawny DT-45. [Źródło](../../chapters/pl/harmonic_analysis/13-transformaty-riesza.tex).

Kontrola transformat Riesza w L2, projekcji Helmholtza i Stokesa; teoria Lp i końcowa w HA15/21.

#### HA-14 — Rozkład i teoria Calderóna–Zygmunda

**ISTNIEJE — audyt rozpoczętej rozbudowy zakończony.** Dawny DT-46. [Źródło](../../chapters/pl/harmonic_analysis/14-rozklad-i-teoria-calderona-zygmunda.tex).

Istniejąca rozbudowa i audyt rozkładu CZ, warunku Hörmandera, typów słabych i mocnych oraz przedłużenia L1 zakończone przed podziałem.

#### HA-15 — Maksymalne obcięcia i zbieżność wartości głównych

**ISTNIEJE — audyt rozpoczętej rozbudowy zakończony.** Dawny DT-47. [Źródło](../../chapters/pl/harmonic_analysis/15-maksymalne-obciecia-i-zbieznosc.tex).

Maksymalne obcięcia, Cotlar, zbieżność wartości głównych, M. Riesz i rachunek Lp Riesza; kontrola po migracji.

#### HA-16 — Mnożniki Fouriera i twierdzenie Michlina–Hörmandera

**ISTNIEJE — audyt rozpoczętej rozbudowy zakończony.** Dawny DT-48. [Źródło](../../chapters/pl/harmonic_analysis/16-mnozniki-fouriera-michlin-hormander.tex).

Michlin–Hörmander, kryterium dyadyczne, zastosowania eliptyczne, ciepło i resolwenta; kontrola po migracji.

#### HA-17 — Potencjały Riesza i twierdzenie Hardy'ego–Littlewooda–Sobolewa

**AKTYWNY — dwa przebiegi stabilizacji i audyt kontrolny zakończone; CI książek PASS; regresje aplikacji wymagają ponowienia po korekcie prefiksu PDE-10.** Dawny DT-49. [Źródło](../../chapters/pl/harmonic_analysis/17-potencjaly-riesza-i-hls.tex). [Audyt kontrolny](../../audits/harmonic_analysis/ha17_audyt_kontrolny_2026-11-29.md). CI kandydata: [pierwszy PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46281957642), [drugi PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46282475502). PDF kandydata 166 stron; kontrola wizualna HA17 zaliczona. CI książek po aktywacji 46283035583 PASS. CI aplikacji 46283035696 wykrył błędny prefiks RRC-10; poprawka `d2251ee` na PDE-10, ponowne CI książek 46283745142 PASS, CI aplikacji 46283745231 niepotwierdzone odrębnie; późniejsze CI 46287732475 PASS.

Jądro Riesza, transformata, skalowanie, HLS z dowodem (np. oszacowanie Hedberga), słaby typ dla p=1, warunki wykładników i zastosowania do Sobolewa; bez ostrych stałych.

#### HA-18 — Potencjały Bessela, przestrzenie Sobolewa i zasada nieoznaczoności

**ISTNIEJE — rozwinięty, kontrola do potwierdzenia.** Dawny DT-50. [Źródło](../../chapters/pl/harmonic_analysis/18-potencjaly-bessela-sobolew-i-nieoznaczonosc.tex).

Istniejące potencjały Bessela, Sobolew, zanurzenia, dualność i nieoznaczoność; kontrola braków i PDF, bez powielania PDE.

#### HA-19 — Przestrzenie Lorentza i przestrzenie interpolacyjne

**AKTYWNY — dwa czyste przebiegi, audyt kontrolny i regresje po aktywacji PASS.** Dawny DT-51. [Źródło](../../chapters/pl/harmonic_analysis/19-przestrzenie-lorentza-i-interpolacyjne.tex). [Raport audytu kontrolnego](../../audits/harmonic_analysis/ha10_ha19_audyt_kontrolny_2026-11-29.md). [Mapa relokacji](../../catalog/ha19_relocation_draft.json). Zachowano 28 etykiet przeniesionych, 6 pozostałych w HA10 oraz nową etykietę sekcji. [CI 1 PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46286346220), [CI 2 PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46286746828). Kontrola wizualna 18 stron według raportu stabilizacji; drugi przebieg: 661 rozdziałów, 1063 poprawne odsyłacze czytelnicze, 8 testów migracji.

Funkcja rozkładu, przestawienie malejące, L^{p,q}, relacje z Lp i słabym Lp, zanurzenia, nierówności i interpolacja metodą K.

### Zaawansowana analiza harmoniczna

#### HA-20 — Przestrzenie Hardy'ego

**ISTNIEJE — audyt rozpoczętej rozbudowy zakończony.** Dawny DT-52. [Źródło](../../chapters/pl/harmonic_analysis/20-przestrzenie-hardyego.tex).

Atomy, funkcje maksymalne Poissona, Riesz, Whitney, równoważne charakterystyki H1; audyt merytoryczny zakończony.

#### HA-21 — Przestrzeń BMO i sprzężenie z H1

**ISTNIEJE — audyt rozpoczętej rozbudowy zakończony.** Dawny DT-53. [Źródło](../../chapters/pl/harmonic_analysis/21-bmo-i-dualnosc.tex).

BMO modulo stałe, John–Nirenberg, sprzężenie z H1, przypadki końcowe Hilberta/Riesza; audyt merytoryczny zakończony.

#### HA-22 — Wagi Muckenhoupta i ważone przestrzenie Lp

**AKTYWNY — dwa czyste przebiegi, audyt kontrolny i regresje po aktywacji PASS.** Dawny DT-54. [Źródło](../../chapters/pl/harmonic_analysis/22-wagi-muckenhoupta.tex), 1684 wiersze, 23 etykiety. Opracowano klasy A1/Ap, wagi potęgowe, ważone oszacowania maksymalne, odwrotną nierówność Höldera, potęgową kontrolę podzbiorów A∞, otwartość skali Ap, funkcję maksymalną ostrą, dobre lambda, ważoną nierówność Feffermana–Steina oraz ważone oszacowania CZ i transformat Hilberta/Riesza. Dowód CZ zawiera niezależną kontrolę obciętych całek i wspólną aproksymację w L2 i Lp(w). Zakres planowanego podstawowego materiału opracowany; [Audyt 01](../../audits/harmonic_analysis/ha22_audyt_01_wagi_maksymalne_2026-11-29.md) definicji, klas wag, wag potęgowych i maksymalnych zakończony z poprawkami (pierwsze 684 wiersze). [Audyt 02](../../audits/harmonic_analysis/ha22_audyt_02_Ainfty_2026-11-29.md) odwrotnej nierówności Höldera, A-infty i otwartości Ap zakończony z poprawkami. [Audyt 03](../../audits/harmonic_analysis/ha22_audyt_03_CZ_2026-11-29.md) dobrego lambda, Feffermana–Steina i CZ zakończony z poprawkami. Pierwszy audyt matematyczny całego HA22 zakończony. [Stabilizacja](../../audits/harmonic_analysis/ha22_stabilizacja_01_2026-11-29.md): [CI 1 PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46291415255), [CI 2 PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46291779761), [audyt kontrolny](../../audits/harmonic_analysis/ha22_audyt_kontrolny_2026-11-29.md). Kompilacja książek 46292342924 PASS. CI aplikacji 46292342920 anulowane, późniejszy przebieg 46292380815 PASS na identycznym aktywnym blobie HA22.

Wagi A_p, A_1 i potrzebny zakres A_infty, przykłady, ważona nierówność maksymalna i podstawowe ważone oszacowania CZ; bez ostrych zależności od charakterystyk.

#### HA-23 — Teoria Littlewooda–Paleya

**AKTYWNY — dwa czyste przebiegi i audyt kontrolny; regresje po aktywacji oczekują.** Dawny DT-55. [Źródło](../../chapters/pl/harmonic_analysis/23-teoria-littlewooda-paleya.tex), 1882 wiersze, 21 etykiet. Rozkłady jednorodny i niejednorodny, jądra, rekonstrukcja w Lp, różnica na końcu p=1, funkcje kwadratowe, pełne oszacowania L2 i nierówności Chinczyna dla niezależnych znaków. Wykorzystano istniejącą konstrukcję rozkładu jedności w HA16, bez powielania. Dodano jednostajne oszacowania mnożników z losowymi znakami przez twierdzenie Michlina, obustronne nierówności Littlewooda–Paleya dla obu rozkładów i 1<p<∞, bloki pomocnicze, oszacowanie ogona oraz bezwarunkową rekonstrukcję z ograniczonymi współczynnikami. Dodano mnożniki o ograniczonych współczynnikach skali, przykład wyboru pasm, niejednorodną rekonstrukcję na S', skalę Bessela H^{s,p} dla wszystkich rzeczywistych s i 1<p<∞, jej pełną charakteryzację przez ważone funkcje kwadratowe, opis H^s i W^{m,2} oraz przejście do HA24. Zakres planowanego podstawowego materiału opracowany. [Audyt 01](../../audits/harmonic_analysis/ha23_audyt_01_rozklady_randomizacja_2026-11-29.md) rozkładów, rekonstrukcji, L2 i nierówności Chinczyna zakończony z poprawkami. [Audyt 02](../../audits/harmonic_analysis/ha23_audyt_02_nierownosci_2026-11-29.md) głównych nierówności dla 1<p<∞ i rekonstrukcji bezwarunkowej zakończony z poprawkami. [Audyt 03](../../audits/harmonic_analysis/ha23_audyt_03_bessel_2026-11-29.md) mnożników, dystrybucji temperowanych i przestrzeni Bessela zakończony z poprawkami. Pierwszy audyt całego rozdziału zakończony. [CI kandydata 46297567468](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46297567468): preflight 21 etykiet, odsyłacze lokalne i 33 importy DT, tymczasowa aktywacja oraz globalny indeks/graf — PASS; kompilacja i diagnostyka PASS. [Stabilizacja](../../audits/harmonic_analysis/ha23_stabilizacja_01_2026-11-29.md) i kontrola wizualna PASS. [Drugi CI 46298245139](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46298245139) PASS, identyczny blob. [Audyt kontrolny](../../audits/harmonic_analysis/ha23_audyt_kontrolny_2026-11-29.md). Aplikacyjne regresje po aktywacji HA23: 46299683793, oba zadania PASS, potwierdzono identyczny blob HA23 na rewizji 51e37808732817303aa24062235ca6f21862d9e3. Dwa przebiegi HA24 zawierają aktywny HA23 i potwierdzają kompilację oraz graf; odrębny przebieg pełnego kanonicznego skryptu pozostaje do potwierdzenia.

Rozkład dyadyczny, funkcje kwadratowe, nierówności Littlewooda–Paleya dla 1<p<∞, rekonstrukcja i zastosowania do mnożników i Sobolewa.

#### HA-24 — Przestrzenie Besowa i Triebel–Lizorkina

**AKTYWNY — dwa czyste przebiegi na identycznym blobie, dwa odczyty i kontrola PDF; regresje po aktywacji oczekują.** Dawny DT-56. [Źródło](../../chapters/pl/harmonic_analysis/24-przestrzenie-besowa-i-triebel-lizorkina.tex), 2666 wierszy, 31 etykiet. Ustalono zakres normowany: B dla 1≤p,q≤∞, F dla 1<p<∞ i 1<q≤∞. Normy mieszane, definicje, przekątna B=F, szybki zanik bloków testu, ciągłe włożenie w S', zupełność i relacja F^{s}_{p,2}=H^{s,p}. Udowodniono oszacowanie maksymalne z dowolną nieujemną lokalnie całkowalną gęstością oraz wektorową nierówność Feffermana–Steina w całym przyjętym zakresie F (1<p<∞, 1<q≤∞), rozdzielając q<p, q=p, p<q<∞ i q=∞. Dodano definicję dopuszczalnego rozkładu, kontrolę nakładania nośników (w tym indeksu zero), jednostajne oszacowania jąder i zgodność realizacji na L∞, pełne dowody niezależności obu norm oraz przykład przesunięcia skali. Dodano porównania norm mieszanych, zmianę wykładników sumowania i gładkości, nierówność Bernsteina oraz zanurzenia Sobolewa w skalach B i F (w F również na krytycznej prostej bez relacji q0,q1 przy p0<p1), z wnioskami dla skali Bessela. Dodano charakterystykę Höldera–Zygmunda przez różnice dowolnego całkowitego rzędu m>s>0, konstrukcję gładkich reprezentantów bloków, identyfikację z C_b^{k,α} dla niecałkowitego s=k+α i zanurzenia Höldera–Zygmunda. Rozpisano odwrotne oszacowania w przykładzie przesunięcia skali oraz dodano obliczenia norm mieszanych dla rozłącznych i pokrywających się nośników, modulowanego pakietu częstotliwości, kontrprzykład lacunarny dla każdego całkowitego k≥1. Zakres planowanego materiału opracowany. [Audyt 01](../../audits/harmonic_analysis/ha24_audyt_01_definicje_maksymalna_2026-11-29.md): pierwsze cztery podsekcje, 7 dowodów, 2 definicje i obliczenia w tekście, poprawki zakończone; [Audyt 02](../../audits/harmonic_analysis/ha24_audyt_02_rozklady_zanurzenia_2026-11-29.md): niezależność rozkładu, normy mieszane, Bernstein, zanurzenia Sobolewa, 10 dowodów i przykład przesunięcia skali, poprawki zakończone. [Audyt 03](../../audits/harmonic_analysis/ha24_audyt_03_holder_zygmund_2026-11-29.md): Hölder–Zygmund, 4 dowody, 2 definicje, uwaga i trzy końcowe przykłady; poprawki zakończone. Pierwszy audyt całego rozdziału (21 dowodów, 5 definicji, 4 przykłady) zakończony. [Pierwszy przebieg stabilizacji CI 46303789560](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46303789560) PASS 14/14 na blobie 94bc3796505b81bf5a0539d8f46f70731759fc3f. [Odrębny odczyt przykładów](../../audits/harmonic_analysis/ha24_audyt_przykladow_kontrolny_2026-11-29.md): 4/4 i tekst ciągły; dwa doprecyzowania wprowadzone, [raport](../../audits/harmonic_analysis/ha24_audyt_przykladow_poprawki_2026-11-29.md). Aktualny blob cf7baee8bc5a0f317e4a38bbfd83c920a82ceb62; [ponowna stabilizacja 46304837433](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46304837433) PASS 14/14. [Audyt kontrolny 02 i PDF](../../audits/harmonic_analysis/ha24_audyt_kontrolny_02_2026-11-29.md): drugi odczyt 21/21 dowodów, 5/5 definicji, 4/4 przykładów; PDF 228 stron, obejrzano 177–202, bez widocznych usterek. Drugi czysty przebieg na aktualnym blobie PASS 14/14; aktywacja bez zmiany treści i aktualizacja rejestrów szczegółowości oraz E3. Pozostały regresje po aktywacji. [Drugi przebieg](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46305443188).

Niejednorodne przestrzenie Besowa i Triebel–Lizorkina, niezależność rozkładu w ustalonym zakresie, relacje z Sobolewem i Hölderem, podstawowe zanurzenia; bez pełnej teorii granicznej.

#### HA-25 — Analiza harmoniczna na grupach lokalnie zwartych i dualność Pontriagina

**ISTNIEJE — rozwinięty, kontrola do potwierdzenia.** Dawny DT-57. [Źródło](../../chapters/pl/harmonic_analysis/25-splot-na-grupach.tex).

Kontrola istniejącej analizy na grupach lokalnie zwartych: Haar (GRTOP-07), splot, reprezentacja regularna, Fourier na grupach abelowych, Bochner, Plancherel, Pontriagin; bez osobnego kursu reprezentacji.

## Kolejność

1. HA17 — aktywowany; późniejsze CI książek i aplikacji PASS.
2. HA19 — aktywowany; CI książek i aplikacji PASS.
3. HA22 — aktywowany, regresje po aktywacji PASS.
4. HA23 — aktywowany, regresje po aktywacji do potwierdzenia; HA24 — rozpoczęty.
5. HA01–08 — wszystkie aktywne; HA07 i HA08 po stabilizacji i kontroli PDF PASS; wcześniejsze rozdziały sprawdzać według zapisanych audytów.
6. Kontrola istniejących HA09–16, HA18, HA20–21 i HA25; nie powtarzać wykonanej rozbudowy.

## Uzgodnione ograniczenia

Dawny DT32 w HA07; DT33–34 w HA08; DT58 w HA05 (Carleson–Hunt bez pełnego dowodu, M. Riesz w HA15). Transformacja Z (dawny DT40) odłożona. Bez samodzielnego kursu przetwarzania sygnałów i teorii reprezentacji. Miara Haara jest w Grupach topologicznych (GRTOP-07).


## Kampania E3 i DK-01 (17.12.2026)

Właściciel HA-E3-S3: HA-01–25, bez rozbudowy zakresu, wg skróconej procedury AGENTS.md. Baza `7a24f87565ec16d456097298363d7e4d5ce0350b`. [Raport rozpoznania i HA-01](../../audits/harmonic_analysis/HA-01-DK01-i-przeglad-E3-2026-12-17.md): historyczne E3 i DG-01 25/25; E3 23/25 zgodnych blobów na bazie, HA-11 i HA-18 uzgodnione matematycznie (formalny odbiór techniczny odrębnie). HA-01 — DK-01 merytorycznie PASS (R3 i S3), blob `f727e1290b566f163c396cf4de6e06e9d01a5518`, historyczne odbiory zachowane, odbiór aktualnych wejść i aktualizacja zależności oczekują. Następny zakres merytoryczny: HA-02 (S3/R3); nie ponawiać HA-01 bez delty ani pełnych audytów E3 zgodnych źródeł. Przed zmianą kolejnego rozdziału sprawdzić aktualny plan i blob. CI/PDF grupować zgodnie z centralną procedurą.

HA-02 — DK-01 merytorycznie PASS (10 jednostek, tekst ciągły i rysunek), blob `d0f3cb2e53911529135109194540d3de30f644d0`, baza `47fc9c5c8ace6a2bd163e84316d296695bea2f95`; [raport](../../audits/harmonic_analysis/HA-02-DK01-2026-12-17.md). Lokalna rewalidacja E3/DG-01 po korektach i zmianie HA-01: PASS; formalny odbiór techniczny oczekuje. HA-01–02: 2/25 odebranych DK-01 merytorycznie. Następny zakres HA-03, bez ponawiania HA-01–02 i E3 zgodnych źródeł.

HA-03 — DK-01 merytorycznie PASS (11 jednostek, tekst ciągły i rysunek), blob `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`, baza `c77b1c429b1b64b81fd6d5a71cc6c7b658e8ff1e`; [raport](../../audits/harmonic_analysis/HA-03-DK01-2026-12-17.md). Lokalna rewalidacja E3/DG-01 po korektach i zmianach HA-01/02: PASS; aktualny odbiór techniczny oczekuje. HA-01–03: 3/25 odbiorów DK-01 merytorycznie. Następny zakres HA-04, bez ponawiania HA-01–03 i E3 zgodnych źródeł.

HA-04 (18.12.2026) — DK-01 merytorycznie PASS (5 jednostek formalnych, tekst ciągły i rysunek), blob `6af46725ec760ded7351cdf13ba1fdcaca042f7e`, baza `942d5f671005860826ff3ad1677e472f37a96d1a`; [raport](../../audits/harmonic_analysis/HA-04-DK01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 po korektach i zmianach HA-01–03: PASS; aktualny odbiór techniczny oczekuje. HA-01–04: 4/25 odbiorów DK-01 merytorycznie. Następny zakres HA-05, bez ponawiania HA-01–04 i E3 zgodnych źródeł.

HA-05 (18.12.2026) — DK-01 merytorycznie PASS (6 jednostek formalnych i tekst ciągły), blob `457e6e53f258b3d0de3046c5bcf6774124b1d996`, baza `0934a77511d10873ea5806f52f6111f2c5ec3842`; [raport](../../audits/harmonic_analysis/HA-05-DK01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 po korektach i zmianach HA-01/03: PASS; aktualny odbiór techniczny oczekuje. HA-01–05: 5/25 odbiorów DK-01 merytorycznie. Następny zakres HA-06, partiami, bez ponawiania HA-01–05 i E3 zgodnych źródeł.

HA-06 (18.12.2026), partia 1 — 10/34 jednostek DK-01 merytorycznie PASS (pierwsze cztery podsekcje do końca „Jednoznaczność i zastosowania tożsamości Parsevala”), blob `9f7f974e31ff77332bb2fd2a08cfb3cf3b43705b`, baza `8140791eca2757454b2d78671b56f6bc025d6c1e`; [raport](../../audits/harmonic_analysis/HA-06-DK01-partia-01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty PASS. Pozostałe 24 jednostki (od „Półgrupa Poissona”) otwarte DK-01; źródło poza partią niezmienione. HA-01–05: 5/25 całych rozdziałów, HA-06 częściowo. Następna partia: półgrupa Poissona, generator, regularność i przykłady, następnie gładkie funkcje na torusie. Odbiór techniczny zbiorczy oczekuje.

HA-06 (18.12.2026), partia 2 — 9 dalszych jednostek DK-01 PASS (półgrupa Poissona, generator, regularność i przestrzeń funkcji gładkich), łącznie 19/34; blob `80e42418472e3d1defa1ec5717f760657819ac6c`, baza `62112bc11d97bfc5de6d2f61b0eb25536116d812`; [raport](../../audits/harmonic_analysis/HA-06-DK01-partia-02-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty PASS. Partia 1 i dalszy tekst niezmienione. Pozostałe 15 jednostek otwarte DK-01. Następna partia: dystrybucje na torusie, współczynniki, topologia sprzężonych, różniczkowanie i periodyzacja. CI/PDF pozostaje do wspólnego odbioru.

HA-06 (18.12.2026), partia 3 — 7 dalszych jednostek DK-01 PASS (dystrybucje na torusie, topologie, szereg Fouriera i periodyzacja), łącznie 26/34; blob `57fb871bcc906cdcad5345fcb858e96c25195c33`, baza `48826024402e82ea8328a54747c97dad02bc808c`; [raport](../../audits/harmonic_analysis/HA-06-DK01-partia-03-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty PASS. Partie 1–2 i dalszy tekst niezmienione. Pozostałe 8 jednostek otwarte DK-01. Następna partia: wzór sumacyjny Poissona, grzebień Diraca, szereg theta, splot i regularyzacja. CI/PDF do wspólnego odbioru.

HA-06 (18.12.2026), partia 4 i domknięcie — 8 dalszych jednostek DK-01 PASS (Poisson, grzebień, theta, splot i regularyzacja); całe HA-06 34/34 R3 i S3 PASS, 7/7 przykładów historycznego E3 z lokalną rewalidacją delty. Blob `ef6e61bf4675a8ebfe18e37388ed8f814aa0f25d`, baza `96032679961818dc45c546b921b922de1e83f2c6`; [raport](../../audits/harmonic_analysis/HA-06-DK01-partia-04-2026-12-18.md). Partie 1–3 niezmienione. HA-01–06: 6/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i uzgodnienie zależności do odbioru zbiorczego. Następny zakres HA-07, bez ponawiania HA-01–06 i E3 zgodnych źródeł.

HA-07 (18.12.2026) — DK-01 merytorycznie PASS (11/11 jednostek formalnych, tekst ciągły), blob `91ac4749a5e25748036edce514e1a80da600723c`, baza `d78c11dea2e71630d16db5f5c866fef41724a570`; [raport](../../audits/harmonic_analysis/HA-07-DK01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty PASS, zachowano 3/3 przykładów historycznych. Aktualne CI/PDF do wspólnego odbioru. HA-01–07: 7/25 rozdziałów DK-01 merytorycznie domkniętych. Następny zakres HA-08, bez ponawiania HA-01–07.

HA-08 (18.12.2026) — DK-01 merytorycznie PASS (11/11 jednostek formalnych, tekst ciągły i kod), blob `c15b98bce21563b46553f8caef497ae70c9bdb72`, baza `65e75db2a18bca37407524638abf8a751f19b924`; [raport](../../audits/harmonic_analysis/HA-08-DK01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty i zastosowań HA-03/07 PASS; 4/4 przykłady historyczne, wykonanie kodu Python i graniczne kontrole PASS. CI/PDF i resolver do wspólnego odbioru. HA-01–08: 8/25 rozdziałów DK-01 merytorycznie domkniętych. Następny zakres HA-09, bez ponawiania HA-01–08.

HA-09 (18.12.2026), partia 1 — 10/21 jednostek DK-01 PASS (operatory dla kul, słaby i silny typ, ciągłość, ostrość i przykład przedziału), blob `66f21137fe9f26b0337bee060679127211e683da`, baza `b2fd4e15f854f397ba8881df4b56aacf818771d2`; [raport](../../audits/harmonic_analysis/HA-09-DK01-partia-01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty PASS. Pozostałe 11 jednostek od „Dominacja splotów przez funkcję maksymalną” otwarte DK-01, źródło poza partią niezmienione. HA-01–08: 8/25 rozdziałów DK-01 merytorycznie domkniętych. Następna partia: dominacja splotów, regularyzacja, siatki dyadyczne i różniczkowanie; CI/PDF do wspólnego odbioru.

HA-09 (18.12.2026), partia 2 i domknięcie — 11 dalszych jednostek DK-01 PASS (sploty, regularyzacja, siatki dyadyczne, różniczkowanie i średnie); całe HA-09 21/21 R3 i S3 PASS, 2/2 przykładów historycznych E3 i kontrprzykład w tekście z lokalną rewalidacją delty. Blob `3a512c37ff793c7773f9a18733521964ec11a80c`, baza `6f084af491235220e46bd8b7eced77ab6d48eab2`; [raport](../../audits/harmonic_analysis/HA-09-DK01-partia-02-2026-12-18.md). Partia 1 niezmieniona. HA-01–09: 9/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i uzgodnienie zależności do odbioru zbiorczego. Następny zakres HA-10, bez ponawiania HA-01–09 i E3 zgodnych źródeł.

HA-10 (18.12.2026) — DK-01 merytorycznie PASS (6/6 jednostek formalnych i tekst ciągły), blob `adfc78b82128a96fab9e86c164c109b4324c2987`, baza `b12650f30ba762ec001938a410635be1ddcbe895`; [raport](../../audits/harmonic_analysis/HA-10-DK01-2026-12-18.md). Lokalna rewalidacja E3/DG-01 delty i zastosowania HA-09 PASS, 1/1 przykład historyczny. Aktualne CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. HA-01–10: 10/25 rozdziałów DK-01 merytorycznie domkniętych. Następny zakres HA-11, bez ponawiania HA-01–10. Przydział właścicielski HA — HA-10 ukończone merytorycznie, odroczono odbiór techniczny; kolejka HA-11–25.

HA-11 (18.12.2026), partia 1 — 7/14 jednostek DK-01 PASS (mnożniki, rachunek, główna wartość, Hessian Newtona, oszacowanie L2 i całka oscylacyjna), blob `34bb88b561758e6a02cd525d26798b4fb79dff67`, baza `5b297d6e130e08cb0c298e4854655fec068e5e8e`; [raport](../../audits/harmonic_analysis/HA-11-DK01-partia-01-2026-12-18.md). Lokalna rewalidacja DG-01 delty PASS. E3 historyczne zachowane, dwa przykłady pozostają w drugiej niezmienionej partii; wpływ kontekstu rozliczyć w partii 2. Następna partia: jednorodne jądra, parzystość, brak zerowej średniej, translacje i projekcje. HA-01–10: 10/25 całych rozdziałów DK-01 merytorycznie domkniętych. CI/PDF do wspólnego odbioru.

HA-11 (18.12.2026), partia 2 i domknięcie — 7 dalszych jednostek DK-01 PASS (jądra jednorodne, parzystość, brak zerowej średniej, komutant translacji, projekcje i pasma); całe HA-11 14/14 R3 i S3 PASS, 2/2 przykładów historycznych E3 z lokalną rewalidacją delty. Blob `0bb65bfe5fe722a4588ebf8624c9c26df8bd7f5a`, baza `9548858addfbf07cefcdc43c62e06a954b3d9af4`; [raport](../../audits/harmonic_analysis/HA-11-DK01-partia-02-2026-12-18.md). Partia 1 niezmieniona. HA-01–11: 11/25 merytorycznie domkniętych DK-01. CI/PDF i uzgodnienie zależności do odbioru zbiorczego. Następny zakres HA-12, bez ponawiania wcześniejszych rozdziałów i E3 zgodnych źródeł.

HA-12 (18.12.2026), partia 1 — 8/21 jednostek DK-01 PASS (transformacja Hilberta na prostej, dystrybucja wartości głównej, projekcje, jądra Poissona i regularyzacja), blob `b1a61e615065f33d369a978a189048bd1f34c62b`, baza `a3b323249087a1017a110cbd35915f47d75119d4`; [raport](../../audits/harmonic_analysis/HA-12-DK01-partia-01-2026-12-18.md). Lokalna rewalidacja DG-01 delty i 2/2 historycznych przykładów E3 PASS. Pozostałe 13 jednostek od przedłużenia holomorficznego niezmienione; HA-01–11: 11/25 całych rozdziałów DK-01 merytorycznie domkniętych. Następna partia: Cauchy, przestrzeń Hardy’ego na półpłaszczyźnie, ewolucja widma i Paley–Wiener (5 jednostek); potem część okresowa. CI/PDF do odbioru zbiorczego.

HA-12 (18.12.2026), partia 2 — 5 dalszych jednostek DK-01 PASS (holomorficzna całka Cauchy'ego, Hardy H² na półpłaszczyźnie, ewolucja widma, Paley–Wiener i izometria brzegowa), łącznie 13/21 R3 i S3; blob `4f093ed860990f12bcd445d6eae4f0f7d4c52f7c`, baza `1a69dce9195a444a435c5fbbd19b6baaf6fc3ca4`; [raport](../../audits/harmonic_analysis/HA-12-DK01-partia-02-2026-12-18.md). Lokalna rewalidacja DG-01 delty PASS. Oba przykłady E3 i partia 1 niezmienione; osiem zależności zgodnych. Następna partia: 8 pozostałych jednostek, okresowa transformacja Hilberta, jądro kotangensowe i Hardy na kole. CI/PDF i uzgodnienie zależności do odbioru zbiorczego.

HA-12 (18.12.2026), partia 3 i domknięcie — 8 dalszych jednostek DK-01 PASS (transformacja okresowa, kotangens, sprzężone Poisson, Hardy na kole, projekcje i uwaga); całe HA-12 21/21 R3 i S3 PASS, 2/2 przykładów historycznych E3 z lokalną rewalidacją, DG-01 delty PASS. Blob `ff9c0e93d56aaa70b3604f38ebf1938aca05177b`, baza `03165350d42721843c25ddf0059267aef5f2137b`; [raport](../../audits/harmonic_analysis/HA-12-DK01-partia-03-2026-12-18.md). Partie 1–2 identyczne, osiem dotychczasowych zależności niezmienionych; rozliczono konwencje HA-01 i tematyczne powiązania HA-14/15/20/21. HA-01–12: 12/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i uzgodnienie zależności do odbioru zbiorczego. Następny zakres HA-13 (transformaty Riesza), bez ponawiania HA-01–12 i E3 zgodnych źródeł.

HA-13 (18.12.2026), partia 1 — 10/22 jednostek DK-01 PASS (mnożniki, jądro, transformata dystrybucyjna, rachunek drugich pochodnych i pierwiastek laplasjanu, transformacja wektorowa, kowariancja, kierunki i rzeczywistość), blob `36108f113dcbba6363c920898a03dbc121202300`, baza `135136d787d9ada682b8939869dbc53d333f3ac2`; [raport](../../audits/harmonic_analysis/HA-13-DK01-partia-01-2026-12-18.md). Lokalna rewalidacja E3 formalnego przykładu i DG-01 delty PASS, uzgodniono zmienione zależności HA-11/12. Dalsze 12 jednostek od rozkładu Helmholtza–Hodge'a niezmienione. HA-01–12: 12/25 całych rozdziałów DK-01 merytorycznie domkniętych. Następna partia: Helmholtz–Hodge, domknięcie gradientów, Leray i Sobolew; potem potencjał dystrybucyjny i Stokes. CI/PDF do wspólnego odbioru.

HA-13 (19.12.2026), partia 2 — 8 dalszych jednostek DK-01 PASS (Helmholtz–Hodge, domknięcie gradientów, kontrprzykład niskoczęstotliwościowy, Leray i Sobolew), łącznie 18/22 R3 i S3; blob `a903753b6a4cb4f533d494bae081c1f429f96fa5`, baza `f3cf57c9a6629bae91eb65a892d8029956b89fe2`; [raport](../../audits/harmonic_analysis/HA-13-DK01-partia-02-2026-12-19.md). Lokalna rewalidacja DG-01/E3 delty PASS, formalny przykład z partii 1 niezmieniony. Rozliczono 6 zgodnych zależności i DT-01/03, PDE-09. Pozostałe 4 jednostki: potencjał dystrybucyjny, Stokes, energia i uwaga końcowa. CI/PDF do wspólnego odbioru.

HA-13 (19.12.2026), partia 3 i domknięcie — 4 dalsze jednostki DK-01 PASS (potencjał dystrybucyjny, Stokes z parametrem, energia i uzasadnienie przeszkody niskoczęstotliwościowej przy λ=0); łącznie 22/22 R3 i S3 PASS. Blob `6b3c61a039fdd81240e01c719cafa24116d52636`, baza `c14734e15a62ba1566b7e2935171ba69675b46a7`; [raport](../../audits/harmonic_analysis/HA-13-DK01-partia-03-2026-12-19.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 historyczny formalny przykład zachowany; partie 1–2 identyczne, dziewięć dotychczasowych zależności zgodnych, DT-07 rozliczone. HA-01–13: 13/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-14 — rozkład i teoria Calderóna–Zygmunda, bez ponawiania HA-01–13.

HA-14 (19.12.2026), partia 1 — 6/13 jednostek DK-01 PASS (rozkład dyadyczny, słaby typ (1,1), interpolacja, jednoznaczne przedłużenie L¹ i uwaga o głównych wartościach). Blob `9e8745f0a7f90d4b786081d183b3c460ddbf9ae7`, baza `132c444ea3f2f9099055e6c43c199ce735885470`; [raport](../../audits/harmonic_analysis/HA-14-DK01-partia-01-2026-12-19.md). DG-01 lokalna delta PASS; historyczne E3 zachowane, trzy przykłady w niezmienionej drugiej partii wymagają rozliczenia zmienionych zależności. HA-09/10 zgodność zastosowań po zmianach potwierdzona; DT-07/03, PDE-16, GMT-02 zgodne. Pozostałe 7 jednostek od potencjału Newtona. HA-01–13: 13/25 całych rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-14 (20.12.2026), partia 2 i domknięcie — 7 dalszych jednostek DK-01 PASS (potencjał Newtona, przypadki końcowe, warunki Hörmandera, interpolacja niekonwolucyjna, jądra jednorodne); łącznie 13/13 R3 i S3 PASS, lokalna rewalidacja E3 3/3 i DG-01 delty PASS. Blob `c4787f9c397af0cd9f2f20dafcdfaa407f9c7511`, baza `81d50b753ee329eb266a53aa68d9fed42582ede2`; [raport](../../audits/harmonic_analysis/HA-14-DK01-partia-02-2026-12-20.md). Partia 1 identyczna, sześć jej zależności zgodnych, aktualne HA-11/12/13 rozliczone. HA-01–14: 14/25 merytorycznie domkniętych rozdziałów. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-15 — maksymalne obcięcia i zbieżność wartości głównych, bez ponawiania HA-01–14.

HA-15 (20.12.2026), partia 1 — 7/15 jednostek DK-01 PASS (maksymalne obcięcie, przykład Hilberta, Kolmogorov, Cotlar, słabe Lʳ, oszacowania maksymalne i zbieżność wartości głównych). Blob `977f74a5b0d44f105f8dd0dab4ae6781f3e49fb4`, baza `a516680ec9cdb075b7eddd7aaca7f4d6ce65b2ed`; [raport](../../audits/harmonic_analysis/HA-15-DK01-partia-01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 przykład historyczny. Rozliczono zmienione HA-09/10/12/14 i zgodne DT-07. Pozostałe 8 jednostek od twierdzeń M. Riesza; HA-01–14: 14/25 całych rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-15 (20.12.2026), partia 2 i domknięcie — 8 dalszych jednostek DK-01 PASS (M. Riesz na prostej i okręgu, rzuty Riesza, transformaty wielowymiarowe, rachunek operatorowy, Helmholtz, oszacowanie eliptyczne); łącznie 15/15 R3 i S3 PASS. Blob `e743c3b99990260f63346b976306ac006d47ba3e`, baza `568b2044bdb633f969cccd7f482404444112e355`; [raport](../../audits/harmonic_analysis/HA-15-DK01-partia-02-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 historyczny przykład; partia 1 i pięć jej zależności niezmienione, rozliczono HA-03/13, PDE-09/03. HA-01–15: 15/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-16, bez ponawiania HA-01–15.

HA-16 (20.12.2026), partia 1 — 7/19 jednostek R3/S3 PASS (rachunek mnożników, rozkład i jądra dyadyczne, warunek całkowy Hörmandera, kryterium dyadyczne, Michlin); blob `be36015ec9d4461eb4ead193657ebce4702f8a1b`, baza `4321b480bc0d0e8f5fd82bd4d60062839da8277b`; [raport](../../audits/harmonic_analysis/HA-16-DK01-partia-01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS. Historyczny przykład Gaussa i jego zależności DT-09/12 niezmienione; rozliczono zmienione HA-10/11/14, zgodne DT-12/09 i DT-07. Pozostałe 12 jednostek od normy Sobolewa, bez zmian źródła poza partią. HA-01–15: 15/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-16 (20.12.2026), partia 2 i domknięcie — 12 dalszych jednostek DK-01 PASS (Sobolew, Hörmander, symbole jednorodne, eliptyczność, skalowanie, ciepło, Gauss i rezolwenta); 19/19 R3 i S3 PASS. Blob `31d4a936558edbb234a4fe5baa65860776dd95ad`, baza `b271ff8f0bb17da582dd65a5a9971bf055e5c723`; [raport](../../audits/harmonic_analysis/HA-16-DK01-partia-02-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 przykład historyczny, partia 1 i sześć jej zależności zgodne, rozliczono DT-10 i PDE-09. HA-01–16: 16/25 rozdziałów merytorycznie domkniętych DK-01. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-17, bez ponawiania HA-01–16.

HA-17 (20.12.2026) — DK-01 merytorycznie PASS (11/11 jednostek formalnych i tekst ciągły: jądro, Fourier, Hedberg, HLS, oba przypadki graniczne i Sobolew); blob `138b9943beb0a985a8588dd521d829d4efc806db`, baza `a6a7d756654034b7d8ad503a1fd318736db628b1`; [raport](../../audits/harmonic_analysis/HA-17-DK01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 2/2 przykładów historycznych. Rozliczono zmienione HA-09/13 i cztery zgodne zależności. HA-01–17: 17/25 rozdziałów DK-01 merytorycznie domkniętych. Aktualne CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-18, bez ponawiania HA-01–17.

HA-18 (20.12.2026), partia 1 — 12/23 jednostek R3/S3 PASS (Hˢ, Jˢ, delta, jądro Bessela, Yukawa, asymptotyki i całkowalność Lᵖ); blob `a554fc18adc294e370d777dcc59edfb57c2f1d5f`, baza `31731256f742c8abf9898a32b62148986721ddb6`; [raport](../../audits/harmonic_analysis/HA-18-DK01-partia-01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 przykład historyczny z trzema zgodnymi zależnościami. Rozliczono zmienione HA-01 i siedem zgodnych zależności partii. Pozostałe 11 jednostek od sprzężenia przestrzeni, dalsze źródło niezmienione. HA-01–17: 17/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-18 (20.12.2026), partia 2 i domknięcie — 11 dalszych jednostek DK-01 PASS (dualność Sobolewa, zanurzenia, ewaluacja, Gagliardo i Heisenberg na naturalnej dziedzinie); 23/23 R3 i S3 PASS. Blob `dcafa8e332c40318c60bfdd3c256f1d92c549043`, baza `9ecf0acb50be15f2f779ff741a57155b1b9f16e8`; [raport](../../audits/harmonic_analysis/HA-18-DK01-partia-02-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 historyczny przykład; partia 1 i osiem jej zależności zgodne, DT-01/07 rozliczone. HA-01–18: 18/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-19 — przestrzenie Lorentza i przestrzenie interpolacyjne, bez ponawiania HA-01–18.

HA-19 (20.12.2026), partia 1 — 13/27 jednostek R3/S3 PASS (przestawienia, quasi-normy i zanurzenia Lorentza, Hardy–Littlewood, Hölder, norma równoważna, Fatou i zupełność); blob `82c15caf9c5d63576fb448d9e65825a32a82ca67`, baza `ce60c86c2dc980b5758fe50c5446977585141d70`; [raport](../../audits/harmonic_analysis/HA-19-DK01-partia-01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 historyczny przykład. HA-10 zmienione, zgodność zastosowań pierwszej partii potwierdzona; DT-13 zgodne. Pozostałe 14 jednostek od par interpolacyjnych niezmienione. Następna partia: K/J do równoważności metod (8 jednostek). HA-01–18: 18/25 całych rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-19 (20.12.2026), partia 2 — 8 dalszych jednostek DK-01 PASS (para interpolacyjna, K Peetre'a, przestrzeń metody K, interpolacja operatorów, metoda J, dyskretyzacja i równoważność K/J); 21/27 R3 i S3 PASS. Blob `ba914a875bc0d07edab19dbf2df404d3db6145ed`, baza `839e17fbe5a6b2f82dbae90d09032ac4a0b668f6`; [raport](../../audits/harmonic_analysis/HA-19-DK01-partia-02-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 historyczny przykład i partia 1 niezmienione, zależności HA-10 i DT-13 zgodne. Pozostałe 6 jednostek od interpolacji przestrzeni Lebesgue'a. CI/PDF i resolver do odbioru zbiorczego.

HA-19 (20.12.2026), partia 3 i domknięcie — 6 dalszych jednostek DK-01 PASS (Holmstedt, identyfikacja Lorentza, para L¹/L∞ i Marcinkiewicz); 27/27 R3 i S3 PASS. Blob `f053958a5358b7a6cb548c6b2d3b34a9da0493ed`, baza `436d08f058beaf573b03a2351a9fe3d1e5333b1c`; [raport](../../audits/harmonic_analysis/HA-19-DK01-partia-03-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 przykład historyczny; partie 1–2 i obie zależności zgodne, rozliczono HA-10 i DT-13. HA-01–19: 19/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-20 — przestrzenie Hardy'ego, bez ponawiania HA-01–19.

HA-20 (20.12.2026), partia 1 — 11/23 jednostek R3/S3 PASS (atomy, przykład Hilberta, zupełność, oszacowania CZ, równoważność atomów, maksymalne funkcje Poissona); blob `ddf93669d4c240f342a4b3024e9b3a4095f84dfe`, baza `3ed07b6cd789108b83791b9765982a459840a971`; [raport](../../audits/harmonic_analysis/HA-20-DK01-partia-01-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, 1/1 historyczny przykład i zastosowanie zmienionego HA-12 rozliczone. Rozliczono zastosowania zmienionych HA-09/12/13/14/15 pierwszej partii. Pozostałe 12 jednostek od symbolu jądra Poissona niezmienione. Następna partia: symbol, układy sprzężone, charakterystyka Riesza L² i L¹ (5 jednostek). HA-01–19: 19/25 całych rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-20 (20.12.2026), partia 2 — 5 dalszych jednostek DK-01 PASS (symbol Poissona, układ sprzężony, charakterystyka Riesza w L² i L¹, aproksymacja grafowa); 16/23 R3 i S3 PASS. Blob `d58e14b085cc277c34948c0b7d22b223a7d88930`, baza `854656ec0561b7d332e78bc057c697efa9d850fb`; [raport](../../audits/harmonic_analysis/HA-20-DK01-partia-02-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 historyczny przykład; partia 1 i pięć zależności zgodne, dodatkowo rozliczono DT-09/11/12. Pozostałe 7 jednostek od uogólnionej funkcji maksymalnej. CI/PDF i resolver do odbioru zbiorczego.

HA-20 (20.12.2026), partia 3 i domknięcie — 7 dalszych jednostek DK-01 PASS (uogólniona funkcja maksymalna, Whitney, rozkład atomowy, kontrola Poissona, równoważność charakterystyk); 23/23 R3 i S3 PASS. Blob `24d1f6ac1e2288b1a3fcb3c7505369ed71cbc816`, baza `bb2dc2be5909384acbe031f2177997cbc932f9b1`; [raport](../../audits/harmonic_analysis/HA-20-DK01-partia-03-2026-12-20.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano 1/1 historyczny przykład; partie 1–2 i osiem zależności zgodne. HA-01–20: 20/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-21 — Przestrzeń BMO i sprzężenie z H1, bez ponawiania HA-01–20.

HA-21 (21.12.2026), partia 1 — 7/15 jednostek R3/S3 PASS (BMO, iloraz i zupełność, przykład logarytmiczny, John–Nirenberg, oscylacje L^p i przedłużenie CZ L∞→BMO). Blob `7c0dc0e4defbb1f6c3ddd094c8f59d383f576e64`, baza `f990c874f53dd66cfab30e4acf4a005a67f0033f`; [raport](../../audits/harmonic_analysis/HA-21-DK01-partia-01-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS; 1/4 przykładów rozliczony, pozostałe historyczne dowody zachowane. Zastosowania zmienionych HA-09/14/20 w partii 1 zgodne. Pozostałe 8 jednostek od sprzężenia atomowej przestrzeni Hardy'ego bez zmian. Następna partia: dualność BMO/H1, trzy pozostałe przykłady i przypadki końcowe Hilberta/Riesza. HA-01–20: 20/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-21 (21.12.2026), partia 2 i domknięcie — 8 dalszych jednostek DK-01 PASS (dualność atomowa, norma dokładna, trzy przykłady, przypadki końcowe Hilberta/Riesza); 15/15 R3 i S3 PASS. Blob `672a4fa3198e0dc025978f5b5cf942660f8edd7e`, baza `bb7c96ef7b377874657ac8848c78ca90a86ebaf5`; [raport](../../audits/harmonic_analysis/HA-21-DK01-partia-02-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano historyczne 4/4 przykładów i rozliczono ich kontekst na aktualnych źródłach. Partia 1 i trzy jej zależności bez zmian; dodatkowo rozliczono HA-12/13/15 i dalsze zastosowania HA-14/20. HA-01–21: 21/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-22 — Wagi Muckenhoupta i ważone przestrzenie Lp, bez ponawiania HA-01–21.

HA-22 (21.12.2026), partia 1 — 8/23 jednostek R3/S3 PASS (wagi, klasy A_p/A_1, własności, kule/sześciany, podwajanie, wagi potęgowe, miara podwajająca i ważony typ słaby). Blob `ab97262cbbefd46ff65fb43ebc1864d4f4309446`, baza `d479a4798e519f34a09fba07127866752c26458c`; [raport](../../audits/harmonic_analysis/HA-22-DK01-partia-01-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS; 1/1 historyczny przykład rozliczony. Zastosowania zmienionych HA-09/10 w partii 1 zgodne. Pozostałe 15 jednostek od ważonej nierówności maksymalnej silnego typu bez zmian. Następna partia: silny typ, A1, małe podzbiory i odwrotna nierówność Höldera. HA-01–21: 21/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-22 (21.12.2026), partia 2 — 7 dalszych jednostek R3/S3 PASS (silny typ, A1, małe podzbiory, odwrotna nierówność Höldera, potęgowa kontrola, otwartość Ap, interpolacja). Łącznie 15/23. Blob `91803f3a047a1a59099a5bcf4c6e37f12358ea66`, baza `0741bd967da0178e987f889b065aff254712fc13`; [raport](../../audits/harmonic_analysis/HA-22-DK01-partia-02-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano historyczne 1/1 i odbiór partii 1. HA-09/10 bez zmian, sprawdzone hipotezy zastosowań. Pozostałe 8 jednostek niezmienione od funkcji maksymalnej ostrej. HA-01–21: 21/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-22 (21.12.2026), partia 3 — 4 dalsze jednostki R3/S3 PASS (funkcja maksymalna ostra, dobre lambda, ważona nierówność Feffermana–Steina, warunek całkowalności). Łącznie 19/23. Blob `fe14fd3c4d7d78ed4d80e41269c37a5b1a051e94`, baza `cb5e5f0e33b121fa47585ab17cb72bf6b0506461`; [raport](../../audits/harmonic_analysis/HA-22-DK01-partia-03-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS, zachowano historyczne 1/1 i odbiór partii 1–2. HA-09/10 bez zmian, jawnie sprawdzono hipotezy L⁰ dla tożsamości warstwowej. Pozostałe 4 jednostki niezmienione od kontroli funkcji ostrej operatora osobliwego. HA-01–21: 21/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-22 (21.12.2026), partia 4 i domknięcie — 4 dalsze jednostki R3/S3 PASS (kontrola funkcji ostrej, ważone CZ, transformaty Hilberta i Riesza, zakres). Łącznie 23/23. Blob `e24e00680aff4de6a5412b58b3d9a02afbeb3479`, baza `27289dbcee0d1fd4fd0a0847cbb414b255a11e47`; [raport](../../audits/harmonic_analysis/HA-22-DK01-partia-04-2026-12-21.md). Lokalna rewalidacja DG-01/E3 całej delty PASS, zachowano historyczne 1/1 przykładów oraz odbiory partii 1–3. Bezpośrednie zależności HA-09/10/12/13/14 rozliczone na aktualnych źródłach. HA-01–22: 22/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i globalny S do odbioru zbiorczego. Następnie HA-23, bez ponawiania HA-01–22.

HA-23 (21.12.2026), partia 1 — 8/22 jednostek R3/S3 PASS (bloki, jądra, nakładanie, granice, rekonstrukcja, p=1, funkcje kwadratowe, przypadek L²). Blob `ae0f1b175d471226cc1e4a747908abefb0d6ce17`, baza `01c86e6f01ef09cacadee5f45b6909f7f58f9c41`; [raport](../../audits/harmonic_analysis/HA-23-DK01-partia-01-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS. Historyczny przykład 1/1 zachowany bez zmian, kontekst mnożnikowy HA-16 do rozliczenia przy jego partii. DT-09/11/12 i aktualne HA-11/16 sprawdzone w zakresie partii 1. Pozostałe 14 jednostek od randomizacji bez zmian. HA-01–22: 22/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-23 (21.12.2026), partia 2 — 5 dalszych jednostek R3/S3 PASS (Chinczyn, mnożniki znakowane, górne oszacowanie, bloki pomocnicze, twierdzenie Littlewooda–Paleya). Łącznie 13/22. Blob `e57330cd1b5e960c3ee31c9cda04146536284c92`, baza `3f807857e3b1cf26e440d290dbc02a59acaceea5`; [raport](../../audits/harmonic_analysis/HA-23-DK01-partia-02-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS. Historyczne 1/1 zachowane, kontekst do rozliczenia wraz z przykładem. HA-10 i HA-16 sprawdzone w nowych zastosowaniach, bloby zależności partii 1 bez zmian. Pozostałe 9 jednostek od rekonstrukcji bezwarunkowej niezmienione. HA-01–22: 22/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-23 (21.12.2026), partia 3 — 3 dalsze jednostki R3/S3 PASS (ogon i rekonstrukcja bezwarunkowa, mnożniki skalowe, wybór pasm). Łącznie 16/22. Blob `00f953586579b25cbe233ed66a28cc35e2be6e05`, baza `828fd8b312cd568984a9eedad319bcddb265cf1b`; [raport](../../audits/harmonic_analysis/HA-23-DK01-partia-03-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS. Przykład historyczny 1/1 zrewalidowany, HA-16 i jego zastosowania zgodne; zależności wcześniejszych partii bez zmian. Pozostałe 6 jednostek od przestrzeni Bessela i rekonstrukcji dystrybucji niezmienione. HA-01–22: 22/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-23 (21.12.2026), partia 4 — 3 dalsze jednostki R3/S3 PASS (rekonstrukcja dystrybucji temperowanej, przestrzenie Bessela, jednostajne oszacowania symboli). Łącznie 19/22. Blob `0717f003477dfc581e391225495c691df07d713e`, baza `3faf4d786cf125f6e5e55936657e3d5bf47142c9`; [raport](../../audits/harmonic_analysis/HA-23-DK01-partia-04-2026-12-21.md). Lokalna rewalidacja DG-01/E3 delty PASS. Historyczny przykład 1/1 z partii 3 bez zmian; DT-10 i HA-18 rozliczone na aktualnych źródłach. Pozostałe 3 jednostki od charakterystyki przestrzeni Bessela przez bloki niezmienione. HA-01–22: 22/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-23 (21.12.2026), partia 5 i domknięcie — 3 dalsze jednostki R3/S3 PASS (charakterystyka Bessela, skala Hilberta, kolejność norm mieszanych). Łącznie 22/22. Blob `8b5d5e8a86b1d8bafaec3a62f35ce49258bfc080`, baza `2b27aff13801c5737b9b28a6705e92f7af2ce15d`; [raport](../../audits/harmonic_analysis/HA-23-DK01-partia-05-2026-12-21.md). Lokalna rewalidacja E3 i DG-01 całej delty PASS, zachowano historyczne 1/1 i odbiory partii 1–4. Osiem zależności bez zmian, sprawdzono zapowiedź HA-24. HA-01–23: 23/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, resolver i globalne uzgodnienie do odbioru zbiorczego. Następnie HA-24 — przestrzenie Besowa i Triebel–Lizorkina, bez ponawiania HA-01–23.

HA-24 (26.12.2026), partia 1 — 7/31 jednostek R3/S3 PASS (normy mieszane, przestrzenie Besowa i Triebel–Lizorkina, przekątna wykładników, oszacowanie dystrybucji, zupełność, związek z przestrzeniami Bessela). Blob `c33a72f622024524dd78048e76bc25f5ce39c226`, baza `aa75ffa94c0a2f2145829360fdf4bf7cc8aa6353`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-01-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Cztery przykłady historyczne bez zmian, pozostają do rozliczenia w odpowiednich partiach. Zastosowania aktualnego HA-23 oraz DT-09/10/12 rozliczone; zmieniony HA-09 do kolejnej partii. Pozostałe 24 jednostki od wektorowej nierówności maksymalnej niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 2 — 2 dalsze jednostki R3/S3 PASS (ważone oszacowanie maksymalne i wektorowa nierówność Feffermana–Steina). Łącznie 9/31. Blob `02e9a04fb3a514b5540aa361428da5aa05fdf421`, baza `9c924af5931ebb0c8b509e70863c80c892a47019`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-02-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Aktualne HA-09 rozliczone w zastosowaniach podsekcji; zależności partii 1 niezmienione. Cztery przykłady historyczne bez zmian, pozostają do rozliczenia. Pozostałe 22 jednostki od dopuszczalnych rozkładów jedności niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 3 — 6 dalszych jednostek R3/S3 PASS (dopuszczalne rozkłady, skończone nakładanie pasm, jądra, niezależność norm Besowa i Triebel–Lizorkina, przesunięcie skali). Łącznie 15/31. Blob `9bfa67dc5345975b12c8508b6f89154d2117a6f5`, baza `fbb6548d1055f94c3c749df3d9b5a3e0a0de2a44`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-03-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. 1/4 przykładów zrewalidowany (przesunięcie skali); pięć zależności bez zmian, sprawdzono ich zastosowania w partii 3. Pozostałe 16 jednostek od podstawowych zanurzeń niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 4 — 3 dalsze jednostki R3/S3 PASS (kolejność norm mieszanych, wykładnik sumowania i gładkości, nierówność Bernsteina). Łącznie 18/31. Blob `6a9ddcd10b560bad72528a5a6eef5df536d9eec2`, baza `7c802987fce03eef9be131c2708dd1935c688612`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-04-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Przykłady bez zmian (1/4 zrewalidowany); pięć zależności bez zmian, jawnie rozliczone dodatkowo DT-01 i DT-04. Pozostałe 13 jednostek od zanurzeń Sobolewa niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego. Właściciel HA-E3-S3 kontynuuje HA-24, następnie HA-25; odczyt ręczny na przypiętych blobach, bez nadawania statusu pilotażowi.

HA-24 (26.12.2026), partia 5 — 3 dalsze jednostki R3/S3 PASS (zanurzenia Sobolewa w skalach Besowa, Triebel–Lizorkina, Bessela). Łącznie 21/31. Blob `9f1405180ad65eb52bfa20a2e88b13cc3681e545`, baza `71e2d2b1df042a50bf8bc05df2dcd9d329c350f4`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-05-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Przykłady bez zmian (1/4 zrewalidowany); siedem zależności bez zmian, sprawdzono HA-23 oraz zastosowania wyników uprzednio rozliczonych w HA-24. Pozostałe 10 jednostek od podsekcji Höldera–Zygmunda niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 6 — 3 dalsze jednostki R3/S3 PASS (różnice skończone, gładki reprezentant bloku, charakterystyka przestrzeni Höldera–Zygmunda). Łącznie 24/31. Blob `cbf0c54be7e13a237eec07afb600d6d051f381db`, baza `4a003611d2276568489ec2f88cf0dc323e542836`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-06-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Przykłady bez zmian (1/4 zrewalidowany); siedem zależności bez zmian, sprawdzono ich zastosowania w tej partii. Pozostałe 7 jednostek od klasycznej przestrzeni Höldera niezmienione. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 7 — 4 dalsze jednostki R3/S3 PASS (klasyczne przestrzenie Höldera, identyfikacja dla gładkości niecałkowitej, zanurzenia, wykładniki całkowite). Łącznie 28/31. Blob `fa4ac6f689c193efa17f8122670d06a99a3167e4`, baza `283a18a36e3a9217262eaf0cdb50488d14505fdf`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-07-2026-12-26.md). Lokalna rewalidacja DG-01/E3 delty PASS. Przykłady bez zmian (1/4 zrewalidowany); siedem zależności bez zmian. Pozostałe 3 przykłady oczekują odbioru. HA-01–23: 23/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-24 (26.12.2026), partia 8 i domknięcie — 3 dalsze jednostki R3/S3 PASS (kolejność norm w skończonym ciągu funkcji, modulowany pakiet częstotliwościowy, przykład lakunarny Zygmunda). Łącznie 31/31, przykłady 4/4. Blob `a5a13b4f91cfb1cc433654a42da0df042e6e647a`, baza `f473c37a3d784ee03dc682467597bbed3bf49fa6`; [raport](../../audits/harmonic_analysis/HA-24-DK01-partia-08-2026-12-26.md). Lokalna rewalidacja E3 i DG-01 całej delty PASS; zachowano historyczne odbiory. Siedem zależności bez zmian. HA-01–24: 24/25 rozdziałów DK-01 merytorycznie domkniętych. CI/PDF, centralny resolver i uzgodnienie zależności do odbioru zbiorczego. Następnie HA-25 — splot na grupach, bez ponawiania HA-01–24.

HA-25 (26.12.2026), partia 1 — 7/47 jednostek R3/S3 PASS (wstęp, splot funkcji Cc, własności i zmiana postaci splotu, S3, algebra L1, Young L1×Lp, uwaga). Blob `0c86e536518c6ecf464bcf3fdd91b1299cc5334c`, baza `7abd9b7028f02bb08f52e35d3799b129d25be38d`; [raport](../../audits/harmonic_analysis/HA-25-DK01-partia-01-2026-12-26.md). Lokalna rewalidacja E3/DG-01 delty PASS. 1/2 przykładów zrewalidowany. Migracja ME-23 → GRTOP-07 sprawdzona w źródle; GRTOP-07, ME-20, ME-14 rozliczone w zastosowaniach partii 1. Pozostałe 40 jednostek od inwolucji niezmienione. HA-01–24: 24/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-25 (26.12.2026), partia 2 — 4 dalsze jednostki R3/S3 PASS (inwolucja i algebra Banacha z inwolucją, ważona nierówność Younga, ciągłość translacji). Łącznie 11/47. Blob `3280e1d62cea7301d66b7fa25c0dbf819edd3fdf`, baza `e8d708d129cbdcf73e82fa2ae8f79bc8562a25fc`; [raport](../../audits/harmonic_analysis/HA-25-DK01-partia-02-2026-12-26.md). Lokalna rewalidacja E3/DG-01 delty PASS. Dziewięć wejść bez zmian; GRTOP-07, ME-20 i ME-14 rozliczone w zastosowaniach partii 2. Przykłady bez zmian (1/2 zrewalidowany). Pozostałe 36 jednostek od obustronnej aproksymacji jedności niezmienione. HA-01–24: 24/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.

HA-25 (26.12.2026), partia 3 — 5 dalszych jednostek R3/S3 PASS (obustronna aproksymacja jedności i uwaga, reprezentacje regularne, wierna reprezentacja algebry splotowej, uwaga o zredukowanej C*-algebrze). Łącznie 16/47. Blob `7dfee0c4590e511c2e3a6b5f2955c9436af6d1c3`, baza `c2e426c9dbc7ec65ad36526b1599bb22cca92be5`; [raport](../../audits/harmonic_analysis/HA-25-DK01-partia-03-2026-12-26.md). Lokalna rewalidacja E3/DG-01 delty PASS. Dziewięć wejść bez zmian; GRTOP-07, ME-20 i ME-14 rozliczone w zastosowaniach partii 3. Przykłady bez zmian (1/2 zrewalidowany). Pozostałe 31 jednostek od grupy charakterów niezmienione. HA-01–24: 24/25 DK-01 merytorycznie domkniętych. CI/PDF i resolver do odbioru zbiorczego.
