# PLAN GLOBALNY BIBLIOTEKI MATEMATYCZNEJ

**Wersja 1.5 — 28.11.2026.** Nadrzędny dokument roboczy. Migawka katalogu: [8e104a7](https://github.com/dariusz-piekarz/mathematical_scipts/commit/8e104a732fb4293b1f23f06774f01f8d6e17d96c). Gałąź robocza: biblioteka-matematyczna-iteracja-6. **22 aktywne skrypty, 607 rozdziałów.** Pełny indeks ścieżek, blobów i kandydatów na raporty: [catalog/global_library_inventory.json](../../catalog/global_library_inventory.json).

To plan żywy, nie certyfikat ukończenia całej biblioteki. Inwentaryzacja obejmuje katalog i nazwy wszystkich aktywnych rozdziałów oraz wybrane raporty i plany. Nie przeczytano ponownie wszystkich dowodów ani wszystkich raportów; propozycje uzupełnień są zadaniami sprawdzenia pokrycia, a nie stwierdzeniem braku. Statusy historyczne dotyczą wersji wskazanych w raportach. Brak raportu w standardowym katalogu nie oznacza braku przeprowadzonego audytu.

## Ponowny audyt szczegółowości — decyzja 29.11.2026

Obowiązuje wszystkie skrypty, wszystkie dowody i przykłady, także historycznie zamknięte. Wzorzec DG-01. [Procedura i stan](AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md) · [rejestr zakresu](../../catalog/global_detail_audit.json). Nie utożsamiać wcześniejszych wyników CI z zaliczeniem ponownej kontroli.

## Rozdzielenie audytów merytorycznych i CI — decyzja 29.11.2026

Dla wszystkich skryptów pozostaje **2+1 merytorycznie**: dwa kolejne pełne czyste audyty niezmienionego zakresu i jego istotnych zależności matematycznych, następnie niezależnie przeprowadzony sceptyczny audyt kontrolny. Każda konieczna poprawka merytoryczna, semantyczna lub istotna redakcyjnie zeruje licznik czystych audytów dotkniętego zakresu; opcjonalne propozycje go nie zerują. Poprawka czysto techniczna (np. składnia TeX, formatowanie, etykieta z tym samym celem) nie zeruje licznika wyłącznie po udokumentowanym porównaniu zmian i potwierdzeniu niezmienności treści matematycznej, dowodu, przykładu i celu odsyłacza. W razie wątpliwości ponowić audyt dotkniętego zakresu; odnotować oba bloby i kontrolę równoważności. Wymogi szczegółowości DG-01 i odrębny rejestr przykładów pozostają w mocy.

**Zatwierdzona kolejność:** audyt i poprawki → dwa czyste audyty → sceptyczny audyt kontrolny → pełne CI → poprawki techniczne i ponowienia aż do PASS → kontrola finalnego PDF → zamknięcie. Podczas edycji wykonywać lekkie kontrole statyczne składni, środowisk, makr i odsyłaczy. Wcześniejsza kompilacja celowana lub CI jest uzasadniona przy dużych migracjach, zmianach preambuły, złożonych rysunkach i ryzykownych zależnościach. Technicznie wystarczy **jeden udany właściwy CI kompilacji finalnej wersji TeX** oraz kontrola diagnostyki i wizualna PDF. Można wykorzystać wcześniej uzyskany PASS na identycznych wejściach i zależnościach; ponowić po zmianie wpływającej na wynik lub po błędzie, nie mechanicznie trzy razy. Nie wyłączać obowiązujących automatycznych bramek walidacji. Nie ograniczać wymaganych wewnętrznych przebiegów LaTeX (np. dla odsyłaczy). Zapisuj oddzielnie dowody odbioru technicznego i merytorycznego, zgodnie z [AGENTS.md](../../AGENTS.md). Reguła rozwoju kodu aplikacji pozostaje odrębna.

## 1. Reguła obowiązująca przed każdą zmianą

1. Odczytać ten plan, katalog, indeks rozdziałów i właściwy plan lokalny.
2. Wyszukać temat po tytule, synonimach, etykietach i pełnych tezach w aktywnych źródłach, materiałach kandydackich i archiwalnych; sprawdzić dowód i założenia, nie tylko tytuł.
3. Wybrać właściciela kanonicznego. Jeżeli wynik istnieje, użyć odsyłacza lub przejąć zweryfikowany materiał z etykietą; dopisać jedynie brakujący zakres. Dydaktyczny dowód szczególnego przypadku jest dopuszczalny z wyraźnym uzasadnieniem.
4. Sprawdzić raport audytu, blob źródła, zależności oraz aktualność CI/PDF. Nie otwierać bez powodu zamkniętych rozdziałów. Zmiana treści uruchamia ponowną kontrolę dotkniętego zakresu.
5. Przy migracji: źródło → cel → mapa etykiet/ID → kontrola semantyczna → aktualizacja odsyłaczy, katalogu, generatora, testów i figur → dwa czyste audyty stabilizacyjne → niezależny kontrolny → pełne CI (poprawki i ponowienia do PASS) i finalny PDF → dopiero wycofanie źródła. Nie usuwać jedynej wersji wyniku; bez pustych rozdziałów i duplikacji etykiet. Zachować archiwum i historię.
6. Zaktualizować globalny plan/rejestr: co zmieniono, źródło, cel, status, commit, raport, CI, następny krok. Nie nadpisywać równoległych commitów; nie uruchamiać dodatkowych workflow bez potrzeby.

## 2. Kolejka prac i priorytety

| Priorytet | Zadanie | Bramka |
|---|---|---|
| P0 | AM II: audyt restrukturyzacji, ukończenie i zamknięcie | kolejność książki/Atlasu, Stokes, komplet audytów, PDF |
| P0 | AM I: klasyczna całka jednowymiarowa i przeniesienie rozszerzeń | zachowane BV/AC i wszystkie zależności |
| P0 | RTPC: utworzenie i integracja rozszerzonej teorii pochodnej i całki | zachowane etykiety AM I/II, AF, ME; brak duplikacji |
| P1 | AF → FSG: rejestracja i migracja geometrii przestrzeni Banacha | istniejący kandydat, cross-check AM II, audyt i CI |
| P1 | DT/Fourier, RRC, MOD, NL, MM, LTM, CAT i RP1–4 | domknięcie rozpoczętych tematów i audytów, nie ponawiać zaliczonych bez powodu |
| P1 | Kontrola integracji całej biblioteki: etykiety, graf pojęć, CI, PDF, aplikacja | raporty na zgodnych blobach, nie sam licznik testów |
| P1 | AF: rozbudowa teorii operatorów; ALG: rozbudowa geometrii algebraicznej | audyt pokrycia, niezależne moduły |
| P2 | AZ I–II, geometria klasyczna, RZUD, teoria liczb i arytmetyka | po ustaleniu zależności i pokrycia |
| P2 | Liczby p-adyczne i analiza niearchimedesowa, analiza niestandardowa | AA, TL, ME, AF, MOD i LTM |
| P2 | Rozdzielenie DG na geometrię i topologię różniczkową; następnie osobne specjalizacje wymiaru 4 | mapa etykiet, audyt pokrycia DG/AT/GT/RRC |
| P2 | Algebra przemienna i nieprzemienna; geometria różniczkowa orbifoldów (szczególnie ważna dla użytkownika) | po inwentaryzacji AA/ALG/CAT/DG/GT; ustalić kolejność zależności |
| P2 | GLR, GM, podstawy GSK i gładkiej teorii osobliwości | po właściwych podstawach AA/LA/TO/ME/DG/TD; audyt materiału do migracji |
| P3 | TG3, zaawansowana GSK i OS, GAZ I–II, GNP, DG4/TD4 | po odpowiednich podstawach, z osobnymi modułami bez cykli zależności |

P0 w wątku AM ma ścisłą kolejność AM II → AM I → RTPC. FSG i inne rozpoczęte wątki mogą być prowadzone osobno pod warunkiem bezpiecznej koordynacji i braku utraty zależności. Nie włączać automatyzacji tym planem.

## 3. Właściciele tematyki i plany wszystkich aktywnych skryptów

### AA — Algebra abstrakcyjna (72)

- **Rdzeń:** Grupy, pierścienie, ciała, moduły, Galois, algebra przemienna, reprezentacje i algebry Liego.
- **Plan / granice:** 01–42 podstawy; 43–50 algebra różniczkowa i Galois; 51–72 niezmienniki, korzenie i reprezentacje. Zachować obecne wyniki; wydzielenie teorii Liego i reprezentacji do GLR zatwierdzone; AA56–72 podlega audytowi migracyjnemu, nie usuwać przed odbiorem. Kontrola integracji GA/BT i odsyłaczy. Uzupełnić algebry Hopfa oraz reprezentacje grup skończonych, o ile brak po audycie.
- **Audyt:** Raport globalny AA01–42 istnieje; 43–72 i migracja GA/BT: ustalić bramki per rozdział. [Dokument](../../audits/abstract_algebra/00-globalny-audyt-koncowy-AA01-AA42-2026-11-23.md).
- [Aktywny katalog rozdziałów](../../books/pl/abstract_algebra.tex).

### ALG — Geometria algebraiczna (11)

- **Rdzeń:** Schematy/odmiany algebraiczne, geometria lokalna i globalna, przecięcia, geometria biwymierna.
- **Plan / granice:** 00–10 zachować; rozbudować od schematów: morfizmy, włókna, płaskość, gładkość, étale, koherentne snopy, kohomologia, dywizory, Riemann–Roch, moduły, moduli, podstawy arytmetyczne. AP docelowy właściciel zaawansowanej algebry przemiennej, AA podstaw, CAT formalizmu snopów. GAGA łącznik z przyszłą GAZ.
- **Audyt:** Raport 22.11: ALG00–10 zamknięte na ówczesnej wersji; ponownie sprawdzić bloby przed zmianą. [Dokument](../../audits/algebraic_geometry/STATUS.md).
- [Aktywny katalog rozdziałów](../../books/pl/algebraic_geometry.tex).

### AT — Topologia algebraiczna (31)

- **Rdzeń:** Homotopia, homologia i kohomologia przestrzeni, fibracje, ciągi spektralne, klasy charakterystyczne, dualności.
- **Plan / granice:** 01–03 i 30: skrócić powtórzenia TO/AA/CAT/DG do mostów. Rozdziały 23–28 o snopach i Hodge'u ocenić: formalizm CAT, geometria zespolona/ALG, w AT zastosowania topologiczne. Uzupełnić lub potwierdzić Künnetha, Eilenberga–Zilbera, lokalne współczynniki, dualności Aleksandra i Poincarégo–Lefschetza, spektra.
- **Audyt:** Raport historyczny AT/DG/AG istnieje; brak pełnego rejestru indywidualnego w standardowym katalogu audytów. [Dokument](../../application/docs/AUDYT_GLOBALNY_AT_DG_AG_ETAP_01_2026-11-20.md).
- [Aktywny katalog rozdziałów](../../books/pl/algebraic_topology.tex).

### CAT — Teoria kategorii (48)

- **Rdzeń:** Konstrukcje uniwersalne, sprzężenia, monady, algebra homologiczna, kategorie pochodne, snopy i toposy, kategorie wyższe.
- **Plan / granice:** 00–18 podstawy, 19–32 struktury, 33–47 wyższe; przesunąć słownik na koniec lub do dodatku. Właściciel Ext/Tor, kategorii pochodnych i formalizmu sześciu operacji; AT/ALG/DG podają konkretne realizacje. Domknąć CAT40–47 i kontrolę całego tomu; ewentualnie wydzielić wyższe kategorie jako tom II.
- **Audyt:** CAT39 kontrolnie zamknięty w odczytanym raporcie; nie ekstrapolować na CAT40–47. [Dokument](../../audits/category_theory/chapter-39/control.md).
- [Aktywny katalog rozdziałów](../../books/pl/category_theory.tex).

### DG — Geometria i topologia różniczkowa (20)

- **Rdzeń:** Rozmaitości, pola, formy, geometria riemannowska, koneksje, geodezyjne, krzywizna, transwersalność, Morse, kobordyzmy.
- **Plan / granice:** DG03–09: formalizm AL/AA/CAT/AT, zachować pomosty i zastosowania. DG10: abstrakcyjne rozmaitości i de Rham, AM II dowód euklidesowy Stokesa. DG15–20: rozdzielić materiał geometryczny i topologiczny, uzgodnić z AT i GT. Zatwierdzony kierunek: odrębna geometria różniczkowa i topologia różniczkowa, następnie specjalizacje w wymiarze 4; proponowany podział na DG, TD, DG4 i TD4 opisano w sekcji 5. Uzupełnić wiązki, koneksje główne, grupy Liego, symplektykę, teorię Hodge'a i geometrię zespoloną po sprawdzeniu pokrycia. Nie wycofywać obecnej książki przed pełną migracją.
- **Audyt:** Raporty historyczne; pełna macierz audytów aktualnych 20 rozdziałów do odtworzenia. [Dokument](../../application/docs/AUDYT_CIAGLOSCI_DG_I_ODSYLACZY_2026-11-20.md).
- [Aktywny katalog rozdziałów](../../books/pl/differential_geometry_and_topology.tex).

### DT — Teoria dystrybucji (21 aktywnych, 26 docelowo)

- **Rdzeń:** Funkcje testowe, dystrybucje, transformacja Fouriera, przestrzenie lokalnie wypukłe i iloczyny tensorowe, rozwiązania fundamentalne.
- **Plan / granice:** DT22–23: dystrybucje na rozmaitościach i podstawy analizy mikrolokalnej; DT24–26: transformacja Laplace'a. Analiza harmoniczna stanowi odrębny skrypt HA. Z RRC/PDE przejmować tylko brakującą teorię ogólną, bez powielania zastosowań; uzgodnić AF i ME.
- **Audyt:** Podział aktywny; pełne CI książek AF/DT/HA PASS (46279890204), 38/38 plików regresji; PDF 150 stron. Nie oznacza to pełnego audytu matematycznego wszystkich rozdziałów. [Manifest podziału](../../catalog/distribution_harmonic_split_plan.json), [kontrola PDF](../../audits/distribution_harmonic_split_pdf_control_2026-11-29.md).
- [Aktywny skrypt](../../books/pl/distribution_theory.tex).

### HA — Analiza harmoniczna (20 aktywnych, 25 docelowo)

- **Rdzeń:** Szeregi Fouriera, operatory maksymalne, interpolacja rzeczywista, całki osobliwe, transformaty Hilberta i Riesza, mnożniki Fouriera, potencjały i przestrzenie funkcyjne, analiza harmoniczna na grupach.
- **Plan / granice:** Uzupełnić HA02, HA05–08 (szeregi, DFT/FFT). HA24 aktywowany po dwóch czystych kompilacjach identycznego źródła, dwóch odczytach matematycznych i kontroli PDF; regresje po aktywacji oczekują. Nie powielać teorii dystrybucji i podstaw transformacji Fouriera z DT.
- **Audyt:** Fizycznie przeniesiono 15 rozdziałów bez zmiany ich treści; zachowano historyczne etykiety i aliasy. Kompilacja HA PASS, PDF 160 stron. Audyty dawnego DT46–48 i DT52–53 dotyczą obecnie HA14–16 i HA20–21. Kontrola PDF wyrywkowa; nie oznacza to audytu wszystkich rozdziałów. HA17 dodano po dwóch kompilacjach kandydata PASS, kontroli wizualnej i audycie kontrolnym; regresje po aktywacji jeszcze niepotwierdzone. [Raport](../../audits/harmonic_analysis/ha17_audyt_kontrolny_2026-11-29.md).
- [Aktywny skrypt](../../books/pl/harmonic_analysis.tex).

### AF — Analiza funkcjonalna (26)

- **Rdzeń:** Przestrzenie liniowo-topologiczne, lokalnie wypukłe, Banacha i Hilberta, geometria norm, dualność, operatory i widmo.
- **Plan / granice:** AF14–15 → FSG; AF15A–15B → RTPC (całki) i ME (miary wektorowe/RNP); AF16: funkcjonały wypukłe zachować, rachunek wariacyjny uzgodnić z FSG/RRC. 26–33 uzupełnić operatory domknięte, domykalne, normalne, samosprzężone, pierwiastek dodatni, rozkład polarny, rachunki funkcyjne, półgrupy po audycie pokrycia. Nie usuwać źródeł przed pełną migracją.
- **Audyt:** AF15B kontrolnie zakończony według raportu; CI modułu i pełnego AF PASS dla wskazanej rewizji, bez nowej kontroli wizualnej. Cały AF niecertyfikowany tutaj. [Dokument](../../audits/functional_analysis/15B-audyt-kontrolny-reorganizacja-2026-11-28.md).
- [Aktywny katalog rozdziałów](../../books/pl/functional_analysis.tex).

**Decyzja 29.11.2026 — teoria operatorów (OP):** użytkownik zatwierdził osobny, ograniczony zakres: podstawy, teoria spektralna, dylatacje i operatory wielu zmiennych. Skrót OP rozróżnia nowy skrypt od istniejącej topologii ogólnej (TO). AF29–33 pozostają aktywne do bezpiecznej migracji; nie rozszerzać zakresu o samodzielną teorię algebr operatorowych ani półgrup. [Plan OP i mapa migracji](plan_teorii_operatorow.md). OP01–OP27 aktywne jako wersje robocze w `chapters/pl/operator_theory/`, zarejestrowano entrypoint `books/pl/operator_theory.tex` i katalog. OP01: dwie czyste stabilizacje, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP02: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP03: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP04: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP05: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP06: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP07: dwie czyste stabilizacje i kontrola matematyczna, wcześniejsze CI/PDF potwierdzone dla jego bloba, odbiór globalny otwarty. OP08: dwie czyste stabilizacje na niezmienionym blobie, wcześniejsze CI/PDF potwierdzone, kontrola matematyczna otwarta. OP09 i OP10: CI książki PASS, późniejszy CI Atlasu 46271060649 PASS przy zgodnych źródłach, artefakty PDF dostępne, kontrola wizualna otwarta. OP11: CI książki, terminologia i Atlas PASS dla aktywacji, kontrola wizualna PDF otwarta. OP12: CI książki, terminologia i Atlas PASS dla aktywacji, kontrola wizualna PDF otwarta. OP13: CI książki i terminologia PASS, PDF 72 strony pobrany, częściowa kontrola miniatur; regresja OP13 PASS, globalny CI Atlasu 46279759166 FAIL z powodu HA. OP14: CI książki i terminologia PASS, późniejszy Atlas 46281476982 PASS przy zgodnych blobach źródła i testu, kontrola wizualna PDF otwarta. OP15: po korekcie nagłówka CI książki 46283175213 i terminologia PASS, CI Atlasu 46283175236 ostatnio pending, kontrola wizualna otwarta. OP16: CI książki 46283635698 FAIL z powodu przepełnienia w tożsamości teleskopowej; poprawiono skład, ponowna kompilacja niepotwierdzona. OP17: aktywny roboczo, CI książki i terminologia PASS, CI Atlasu anulowany, PDF otwarty. OP18: aktywny roboczo; CI książki i terminologia PASS, CI Atlasu i PDF otwarte. OP19: aktywny roboczo; CI książki i terminologia PASS, CI Atlasu anulowany, PDF otwarty. OP20: aktywny roboczo; CI książki i terminologia PASS, CI Atlasu anulowany, PDF otwarty. OP21: aktywny roboczo; CI książki i terminologia PASS, CI Atlasu FAIL (nieaktualne oczekiwania regresji OP04 po migracji AF29; poprawiono także OP06), PDF otwarty. OP22: CI książki i terminologia PASS, CI Atlasu anulowany, PDF otwarty. OP23: CI książki i terminologia PASS, CI Atlasu anulowany, PDF otwarty. OP24: CI książki, terminologii, AF i Atlasu PASS, PDF i pełny dowód ogólnego rachunku Taylora otwarte. OP25: CI książki, terminologii, AF i Atlasu PASS, PDF otwarty. OP26: CI książki, terminologii, AF i Atlasu PASS, PDF otwarty. OP27: aktywny roboczo; CI/PDF i kontrola matematyczna otwarte. Migawka historycznej inwentaryzacji w nagłówku nie obejmuje tego przyrostu.

### TO — Topologia ogólna (26)

- **Rdzeń:** Aksjomaty, konstrukcje, zwartość, spójność, metryzacja, jednostajność, uzwarcenia, przestrzenie odwzorowań, opisowa teoria zbiorów.
- **Plan / granice:** 01–26 zachować. Nie otwierać zamkniętych dowodów bez konkretnej potrzeby; uzgodnić z AM I/II, AF i ME, ewentualne rozszerzenia opisowej teorii zbiorów po przeglądzie. Grupy topologiczne: TO podstawy, ME Haar, DG grupy Liego.
- **Audyt:** Raport 23.11: CI i regresja 188 stron PASS dla historycznego wydania; sprawdzić tożsamość bieżących blobów. [Dokument](../../audits/general_topology/00-globalny-audyt-65-zamkniecie-ci-i-regresja-artefaktu-188-stron.md).
- [Aktywny katalog rozdziałów](../../books/pl/general_topology.tex).

### GT — Teoria grafów i węzłów (42)

- **Rdzeń:** Grafy kombinatoryczne, algorytmy, grafy topologiczne oraz węzły i 3-/4-rozmaitości.
- **Plan / granice:** Zaproponować dwa tomy: grafy (00–17, 37–43 w obecnych ID) i węzły/niska topologia (18–34), z mostami Taita/Tutte/plumbing. Seiberg–Witten i rozbudowana teoria 4-rozmaitości: docelowo TD4 (niezmienniki, zastosowania topologiczne), DG4 (geometria i równania cechowania), RRC/AF (ogólne podstawy analityczne); GT zachowuje węzły, sploty i potrzebne pomosty. Przed przeniesieniem sprawdzić GT22–34 i zachować pełny materiał. Uzupełnić po audycie grafów algorytmy/kolorowanie, matroidy i teorię węzłów (Alexander, Jones, sploty, niezmienniki). Zachować wszystkie stabilne dowody.
- **Audyt:** Istnieją liczne audyty globalne i rozdziałowe; status na aktualnych blobach ustalić przed rozdziałem tomów. [Dokument](../../audits/graph_and_knot_theory/global-structural-batch-control-2026-11-25.md).
- [Aktywny katalog rozdziałów](../../books/pl/graph_and_knot_theory.tex).

### LA — Algebra liniowa (32)

- **Rdzeń:** Przestrzenie wektorowe, formy, tensory, macierze, rozkłady, Grassmanniany, Clifford, spinory.
- **Plan / granice:** 01–21 rdzeń; 22–28 równania macierzowe i sterowanie jako osobna część, docelowo stosowana algebra/sterowanie przy rozroście; 29–32 geometria algebraiczno-liniowa, DG zastosowania. Nie przepisywać stabilnego materiału. Sprawdzić SVD, QR/LU, jednoczesną diagonalizację i twierdzenie Schura przed ewentualnymi uzupełnieniami.
- **Audyt:** Raport 23.11: 32 rozdziały, 382/382 dowodów, 320 stron i CI PASS; globalnie zamknięte na kontrolowanej wersji. [Dokument](../../audits/linear_algebra/global_audit/status.md).
- [Aktywny katalog rozdziałów](../../books/pl/linear_algebra.tex).

### LTM — Logika i teoria mnogości (23)

- **Rdzeń:** Klasyczny rachunek zdań i kwantyfikatorów, relacje, funkcje, ZF/ZFC, wybór, liczby kardynalne i porządkowe, wymuszanie.
- **Plan / granice:** Zachować zaawansowaną teorię mnogości tutaj; teorię modeli i metamatematykę już wydzielono. Logika infinitarna na styku z MOD/NL: w LTM tylko potrzebne zastosowania do liczb kardynalnych. Uzupełnić brakujące elementarne wyniki i sprawdzić archiwalne etykiety, integralność zamiast ponownego pełnego audytu bez przyczyny.
- **Audyt:** Migracja strukturalna aktywna; audyty LTM historyczne i nowe; sprawdzić deduplikację semantyczną i etykiety. [Dokument](../../catalog/logic_model_migration.json).
- [Aktywny katalog rozdziałów](../../books/pl/logic_and_set_theory.tex).

### MM — Metamatematyka i teoria obliczalności (7)

- **Rdzeń:** Obliczalność, arytmetyka formalna, kodowanie, Gödel, Tarski, Löb.
- **Plan / granice:** Rozbudować maszyny Turinga, funkcje rekurencyjne, hierarchię arytmetyczną, stopnie Turinga, nierozstrzygalność, siłę dowodową i ewentualnie teorię dowodu. MOD pełność, MM niezupełność; NL logiki alternatywne. Odzyskać mapę audytów po migracji.
- **Audyt:** 7 aktywnych rozdziałów; stan audytów na nowych ścieżkach nieustalony. [Dokument](../../docs/pl/plan_metamatematyki_i_teorii_obliczalnosci.md).
- [Aktywny katalog rozdziałów](../../books/pl/metamathematics.tex).

### NL — Logika niestandardowa (9 aktywnych; 12 planowanych)

- **Rdzeń:** Logiki rozmyte, wielowartościowe, intuicjonistyczne, modalne i semantyka Kripkego.
- **Plan / granice (zatwierdzone 2026-11-28):** NCL-07 parakonsystentne i relewantne; NCL-08 substrukturalne i algebry residuowane; NCL-09 liniowa i semantyka kategorialna; NCL-10 temporalne; NCL-11 dynamiczna; NCL-12 kwantowa (zatwierdzona 2026-11-29). Bez osobnych rozdziałów o deontycznych, epistemicznych, niemonotonicznych i probabilistycznych. Wyższe rzędy i logiki infinitarne uzgodnić z MOD, LTM, MM oraz teorią typów. CAT pozostaje właścicielem ogólnej teorii kategorii.
- **Audyt:** NCL-06 odebrany na blobie `96f18e679642ace3773c47406886734e856fab3f`, CI 46191946666 PASS; NCL-07 odebrany na blobie `ec66b0454a4a98263e0397fa72a0d431d765d3cf`, CI 46197713449 PASS; NCL-08 odebrany na blobie `221f7b416af9d5d261ce51e5fbd7db0a4875dadc`, CI 46236383747 PASS, audyt kontrolny zamknięty; NCL-09 rozpoczęty, nieaudytowany. Inne statusy zgodnie z lokalnymi raportami. [Plan i dowody audytu](../../docs/pl/plan_logiki_niestandardowej.md).
- [Aktywny katalog rozdziałów](../../books/pl/nonclassical_logic.tex).

### ME — Miara i całka (32)

- **Rdzeń:** Abstrakcyjne miary i całka Lebesgue’a, Lp, miary Radona, różniczkowanie, Hausdorff, pole i koobszar, geometryczna teoria miary.
- **Plan / granice:** Zachować abstrakcyjne miary i RNP; ME30 całki Bochnera/Birkhoffa → RTPC, zostawić potrzebne twierdzenia o miarach wektorowych lub most. ME31 dżety: sprawdzić, czy miarowe zastosowania uzasadniają lokalizację; pełna geometria dżetów DG/FSG. ME32 Daniell–Stone: konstrukcja miary tutaj, porównania całek RTPC. Nie powielać AM I/II.
- **Audyt:** Raport globalny 31/31; późniejsze ME30/32 mają nowe raporty, nie przenosić statusu automatycznie na 32 rozdziały. [Dokument](../../audits/measure_theory/00-audyt-clv-zamkniecie-globalne-2026-11-24.md).
- [Aktywny katalog rozdziałów](../../books/pl/measure_theory.tex).

### MOD — Teoria modeli (13)

- **Rdzeń:** Języki, struktury, logika pierwszego rzędu, pełność, zwartość, Löwenheim–Skolem, ultrailoczyny, typy.
- **Plan / granice:** Dokończyć eliminację kwantyfikatorów, pomijanie typów, modelową zupełność, kategoryczność, modele pierwsze, stabilność, o-minimalność i zastosowania do ciał; inwentaryzacja starego archiwum przed importem. LTM teoria zbiorów, MM niezupełność.
- **Audyt:** MOD12 kontrolnie zakończony według raportu; MOD13 i dalsze do audytu; brak wizualnej kontroli PDF MOD12. [Dokument](../../audits/model_theory/MOD-12-audyt-kontrolny-2026-11-28.md).
- [Aktywny katalog rozdziałów](../../books/pl/model_theory.tex).

### RRC — Równania różniczkowe cząstkowe (33)

- **Rdzeń:** PDE klasyczne, Sobolew, metody wariacyjne, regularność, równania ewolucyjne i nieliniowe, zastosowania numeryczne.
- **Plan / granice:** 06–08 ogólny Fourier/dystrybucje → DT lub odsyłacz; 12 ogólna teoria operatorów → AF, RRC zastosowania. Zachować Sobolewa, Lax–Milgram w kontekście PDE, eliptyczne, paraboliczne, hiperboliczne, Navier–Stokes i mikrolokalną. Różniczkować regularność i analizę harmoniczną od twierdzeń PDE. Rozważyć tomy I (liniowe), II (nieliniowe), III (numeryka) dopiero po pokryciu.
- **Audyt:** Liczne audyty; wskazany raport kontrolny istnieje, bieżące zaawansowanie niezweryfikowane dla wszystkich 33. [Dokument](../../audits/partial_differential_equations/chapter-11/control_184-186_2026-11-25.md).
- [Aktywny katalog rozdziałów](../../books/pl/partial_differential_equations.tex).

### RP1 — Prawdopodobieństwo I (16)

- **Rdzeń:** Prawdopodobieństwo, rozkłady, zbieżność, prawa wielkich liczb, CTG, warunkowa wartość oczekiwana, dyskretny Markow i martyngały.
- **Plan / granice:** Dokończyć audyty rozdziałowe, kontrola RP1 10–15; uzupełnić po sprawdzeniu funkcje charakterystyczne, twierdzenia graniczne, koncentrację, sprzężenia. ME abstrakcyjna miara, RP1 zastosowania probabilistyczne.
- **Audyt:** Brak raportów w standardowym audits/probability_volume_i w migawce; nie oznacza braku pracy.
- [Aktywny katalog rozdziałów](../../books/pl/probability_volume_i.tex).

### RP2 — Prawdopodobieństwo II – procesy (15)

- **Rdzeń:** Konstrukcje procesów, trajektorie, Poisson, Markow, Gauss, Wiener, odnowa, rozgałęzienia, martyngały ciągłe i skoki.
- **Plan / granice:** Potwierdzić pokrycie procesów stacjonarnych, ergodyczności, silnej własności Markowa, regularności i kompensatorów. Granica RP2/RP3: własności procesów vs całki stochastyczne. Kontynuować indywidualne audyty.
- **Audyt:** Brak standardowego rejestru w migawce; status do odtworzenia.
- [Aktywny katalog rozdziałów](../../books/pl/probability_volume_ii.tex).

### RP3 — Prawdopodobieństwo III – analiza stochastyczna (17)

- **Rdzeń:** Całki Wienera, Itô i Stratonovicha, SDE, Girsanow, Lévy, półmartyngały, całki po trajektoriach.
- **Plan / granice:** Uzupełnić po audycie lokalizację i ogólny rachunek półmartyngałowy, rozkłady, SDE ze skokami, SPDE jako most do RRC; całki Feynmana odróżnić od probabilistycznej miary Wienera. Zastosowania finansowe opcjonalnie później.
- **Audyt:** Brak standardowego rejestru w migawce; status do odtworzenia.
- [Aktywny katalog rozdziałów](../../books/pl/probability_volume_iii.tex).

### RP4 — Prawdopodobieństwo IV – statystyka (33)

- **Rdzeń:** Estymacja, testowanie, regresja, Bayes, MCMC, bootstrap, modele zależne, ANOVA/ANCOVA i wielowymiarowe.
- **Plan / granice:** Audyt 00–32; systematyczne porównania testów, założeń, mocy, diagnostyki Shapiro–Wilka, efektów i interpretacji; przykłady z rzeczywistymi/syntetycznymi danymi. Wnioskowanie przyczynowe i modele mieszane rozwijać w tym tomie.
- **Audyt:** Brak standardowego rejestru w migawce; status do odtworzenia.
- [Aktywny katalog rozdziałów](../../books/pl/probability_volume_iv.tex).

### AM1 — Analiza matematyczna I (43)

- **Rdzeń:** Systemy liczbowe w ujęciu analitycznym, analiza jednowymiarowa, klasyczne całki.
- **Plan / granice:** Po AM II: 01–35 zachować, dodać jednowymiarową miarę i całkę Lebesgue’a, twierdzenia graniczne, porównanie Riemann/Darboux/Lebesgue, FTC dla AC. 36–43 → RTPC z zachowaniem BV/AC potrzebnego tutaj; sprawdzić odsyłacze AM2-29. Funkcje specjalne rzeczywiste, kwadratury i całki niewłaściwe pozostają.
- **Audyt:** Raport 27.11: integracja 36–43 i etykiety IT sprawdzone, CI PASS dla wskazanego SHA; pełna wizualna kontrola i semantyka niepotwierdzone w tym raporcie. [Dokument](../../audits/mathematical_analysis_i/final_control_11_integral_redistribution.md).
- [Aktywny katalog rozdziałów](../../books/pl/mathematical_analysis_i.tex).

### AM2 — Analiza matematyczna II (34)

- **Rdzeń:** Szeregi funkcyjne, rachunek wielowymiarowy, elementarny Fréchet, podrozmaitości euklidesowe, całkowanie i Stokes.
- **Plan / granice:** Priorytet: audyt restrukturyzacji sześciu części, zgodność kolejności Atlas/CI/PDF; dokończyć AM2-33, formy i strumień AM2-34, Stokes AM2-35, analityczność rzeczywistą, aproksymację, kwadratury. Pełne całki wektorowe AM2-10/25 → RTPC później; pozostawić tylko potrzebny lemat o przyroście i odsyłacze. Bez Fourier, Mawhina/Pfeffera i rachunku ułamkowego.
- **Audyt:** Restrukturyzacja zapisana; CI/PDF i audyt integracji do potwierdzenia. Rozdział 33 wymaga końcowej bramki. [Dokument](../../docs/pl/plan_analizy_matematycznej_ii.md).
- [Aktywny katalog rozdziałów](../../books/pl/mathematical_analysis_ii.tex).

## 4. Rejestr migracji i zależności (nie wykonywać na podstawie samego planu)

| ID | Źródło | Cel | Zakres i warunek |
|---|---|---|---|
| M01 | AM II 36,25,30,32,33 | AM II | zmiana kolejności już zapisana; audyt numeracji i odsyłaczy, nie zmieniać stabilnych ID bez mapy |
| M02 | AM I 36–43, archiwalne IT | RTPC | KH, McShane, Denjoy, Perron, Stieltjes, całki cechowane; BV/AC klasyczne zostają w AM I, przenieść odsyłacze AM2-29 |
| M03 | AF 15A–15B, AM II 10/25, ME30 | RTPC | teoria całek wektorowych i uogólnionych; elementarny lemat przyrostu w AM II, RNP/miary wektorowe w ME; inwentaryzacja materiałów AM2 w docs/pl/am2_materials |
| M04 | AF14–15, część AF16 | FSG | istniejący [kandydat](../../catalog/function_space_geometry_migration.json); zachować etykiety i zależności AM II, nie rejestrować bez kompilacji |
| M05 | AF/AM II/RRC | DT/HA | [manifest podziału](../../catalog/distribution_harmonic_split_plan.json), [migracja](../../catalog/distribution_theory_migration.json); Fourier i Laplace w DT, całki osobliwe w HA, RRC zachowuje zastosowania |
| M06 | LTM i dawna MOD | MOD/MM/NL/LTM | [mapa](../../catalog/logic_model_migration.json); archiwum, deduplikacja, etykiety historyczne; teoria mnogości zaawansowana pozostaje LTM |
| M07 | DG03–09, AT01–03/30 | LA/AA/CAT/TO/AT | wskazać kanoniczny dowód, nie usuwać pomostów zastosowań; najpierw audyt semantyczny |
| M08 | AT23–28, ALG04/09/10, CAT29–30/39+ | CAT/ALG/GAZ/AT | formalizm snopowy w CAT; geometria algebraiczna w ALG, zespolona w GAZ, topologiczne zastosowania w AT |
| M09 | GT18–34 vs DG17–20 i AT | GT tom II / DG / AT | propozycja rozdzielenia grafów i węzłów; Seiberg–Witten i plumbing: zachować zastosowania, podstawy analityczne RRC/DG |
| M10 | GA/BT wycofane skrypty | AA | sprawdzić wszystkie etykiety, semantykę i regresje; nie tworzyć ponownie bez uzasadnienia |
| M11 | LA22–28, AA51–72 | LA/AA/GLR | sterowanie nadal propozycja; teoria Liego i reprezentacji zatwierdzona, rozwinięta w M22 |
| M12 | DG, ME31, AM II | DG/FSG/ME | dżety i geometria: właściciel geometryczny, ME zachowuje zastosowania miarowe |
| M13 | DG01–20, AT09/11/17–21/30 | DG/TD | zatwierdzone rozdzielenie; DG01–04/10–16 jako kandydaci geometryczni, DG15–20 jako kandydaci topologiczni; rozdzielić na poziomie sekcji, unikać podwójnych etykiet |
| M14 | GT22–34, DG/AT, RRC | DG4/TD4 | odrębne opracowania geometrii i topologii czterowymiarowej; zachować GT jako źródło teorii węzłów i splotów |
| M15 | LA/AA/DG/ALG/AM I | GK/AZ I–II | geometrie modelowe i rzutowe, grupy przekształceń, gotowe zespolone funkcje elementarne; dowody algebraiczne pozostają u właścicieli |
| M16 | AF/LA/RRC/AA/FSG | RZUD | ODE, przepływy, układy dynamiczne, stabilność, sterowanie tylko w zakresie potrzebnym dla ODE; istniejące dowody i zastosowania zachować |
| M17 | MOD/LTM/AM I/AA/ME | AN/PA | ultrailoczyny i transfer, liczby hiperrzeczywiste, liczby p-adyczne i wartościowania; odróżniać analizę niestandardową od niearchimedesowskiej |
| M18 | AA09–18, 37–40; ALG00/04 | AP | algebra przemienna: porównać pełne tezy i dowody, wydzielić materiał zaawansowany; AA zachowuje kurs podstawowy, ALG zastosowania geometryczne |
| M19 | AA15–18/41–42/53–72, CAT22–25/44 | ANP | algebra nieprzemienna: moduły, pierścienie, reprezentacje, Morita; nie przenosić automatycznie całej teorii Liego ani kategorii pochodnych |
| M20 | AF31–33, CAT44, DG/AT, ANP | GNP | geometria nieprzemienna: AF właściciel ogólnej teorii operatorów, CAT formalizmu kategorialnego, GNP właściwych konstrukcji geometrycznych |
| M21 | GT24, DG, CAT38, ALG (plan stosów), AT | ORB | geometria orbifoldów; zachować zastosowania Seiferta w GT/TG3, formalizm stosów w CAT i algebraiczne stosy w ALG; audyt pełnych tez przed migracją |
| M22 | AA56–72, AA41–42/51–55, DG/TO/ME/DT | GLR | teoria Liego i reprezentacji; audyt i selektywna migracja, podstawy AA i miara Haara ME pozostają |
| M23 | DG, AT18/20, LA, RZUD, RRC/FSG | GSK | symplektyka i kontakt, zachować ogólne narzędzia w skryptach źródłowych |
| M24 | TO10–13, AM II 29/33, DG11–14, ME24–29 | GM | geometria metryczna i metryczno-miarowa, nie przenosić podstawowej teorii miary i topologii |
| M25 | GT18/20/21/24 i części GT22–34, AT, DG/TD | TG3 | trójrozmaitości, Seifert, JSJ, Dehn i geometrie; teoria węzłów GT, wymiar 4 DG4/TD4 |
| M26 | DG15–16/18, ME31, AM II20, ALG03/05/06, AA51–55, AT24–27, GT23–24 | OS | osobliwości gładkie, analityczne i algebraiczne; rozliczyć dowody z AP/ALG/GAZ i AT |

## 5. Nowe skrypty i ich program

**Zatwierdzony kierunek: RTPC — Rozszerzona teoria pochodnej i całki.**
- I. Uogólnione pochodne: Dini, pochodna aproksymatywna, różniczkowalność prawie wszędzie, związki z BV/AC i Rademacherem (ME).
- II. Całki skalarne: podziały cechowane, Cousin, Kurzweila–Henstocka, McShane'a, Denjoya (wąska i szeroka), Perrona, Riemanna–Stieltjesa, Kurzweila–Stieltjesa; charakterystyki funkcji pierwotnych, Hake, zbieżność i porównania.
- III. Wielowymiarowe: całki cechowane, Mawhina, Pfeffera, odpowiednie wersje twierdzeń całkowych i granice zakresu.
- IV. Wektorowe: Riemanna w przestrzeniach Banacha, całkowanie w przestrzeniach lokalnie wypukłych, Bochnera, Pettisa, Dunforda, Gelfanda i Birkhoffa; mierzalność, relacje klas, Fubini, różniczkowanie, kontrprzykłady. ME pozostaje właścicielem miar wektorowych i własności Radona–Nikodyma.
- V. Rachunek ułamkowy: Riemanna–Liouville'a, Caputo, Grünwalda–Letnikova, Riesz, warunki równoważności, kompozycje i przykłady; DT/PDE odsyłacze do operatorów i zastosowań.
- Dodać tabelę klas całkowalności, inkluzje wraz z hipotezami, kontrprzykłady i indeks metod. Nie tworzyć duplikatu wycofanej Teorii całki.

**FSG — Geometria różniczkowa przestrzeni Banacha:** istniejący kandydat, jeszcze niezarejestrowany w sprawdzonym katalogu. Gâteaux/Fréchet, Bastiani, wyższe pochodne, lokalne twierdzenia, podrozmaitości Banacha, wiązki, koneksje, metryki słabe/silne, przestrzenie odwzorowań, rozkłady jedności przy odpowiednich hipotezach, rachunek wariacyjny. AF zachowuje funkcjonalne podstawy; AM II elementarny pomost.

### 5.1. Zatwierdzone nowe kierunki (28.11.2026)

Kierunki zatwierdzone przez użytkownika; poniższe szczegółowe programy i robocze identyfikatory są propozycją organizacji, nie poleceniem natychmiastowego tworzenia rozdziałów. GAZ wstępnie dwutomowa. Pierwszeństwo zachowuje kolejność AM II → AM I → RTPC.

#### AZ I — Analiza zespolona jednej zmiennej
1. Liczby zespolone, geometria płaszczyzny i sfery Riemanna (AM I, GK); funkcje elementarne i gałęzie, wykorzystać [materiały zespolone](complex_analysis_materials/README.md).
2. Holomorficzność, równania Cauchy'ego–Riemanna, całki po krzywych, twierdzenie i wzór Cauchy'ego, twierdzenie Morery, rozwinięcia Taylora i Laurenta, osobliwości.
3. Residua, zasada argumentu, Rouché, całki rzeczywiste, funkcje meromorficzne, iloczyny Weierstrassa, Mittag–Leffler.
4. Odwzorowania konforemne, automorfizmy dysku, Schwarz–Pick, rodziny normalne, Montel, twierdzenie Riemanna o odwzorowaniu, twierdzenia Picarda.
5. Funkcje harmoniczne i subharmoniczne, problem Dirichleta, jądro Poissona, teoria potencjału i przestrzenie Hardy'ego/Bergmana w dysku; podstawy powierzchni Riemanna.
6. Zależności: AM I/II, TO, ME; algebraiczna konstrukcja liczb pozostaje AM I/AA; pełny formalizm snopowy GAZ/CAT.

#### AZ II — Analiza zespolona wielu zmiennych
1. Holomorficzność w C^n, szeregi wielowymiarowe, Hartogs, twierdzenia o osobnej holomorficzności, dziedziny zbieżności.
2. Obszary holomorficzności, otoczki holomorficzne, funkcje plurisubharmoniczne, pseudowypukłość, forma Leviego, problem Leviego.
3. Formy typu (p,q), operator d-bar, całkowe reprezentacje i rozwiązywanie d-bar, oszacowania L² i regularność przy odpowiednich hipotezach.
4. Obszary klasyczne, odwzorowania właściwe, biholomorfizmy, automorfizmy, geometria brzegu.
5. Jądra Bergmana i Szegő, metryki i odległości Carathéodory'ego, Kobayashiego i Bergmana, twierdzenie Lemperta, geodezyjne zespolone.
6. Interpolacja Nevanlinny–Picka, zagadnienia ekstremalne, funkcje wewnętrzne, związki z teorią operatorów (AF).
7. Zależności: AZ I, AM II, ME, AF, DG; algebra lokalna i snopy analityczne rozwijane w GAZ, nie powielać ich pełnej teorii.

#### GK — Geometria klasyczna: euklidesowa, afiniczna, hiperboliczna, sferyczna, eliptyczna i rzutowa

Decyzja użytkownika z 28.11.2026: jeden tom o klasycznych geometriach, prowadzony od elementarnych pojęć, twierdzeń i konstrukcji. Najpierw pełna planimetria i stereometria euklidesowa, rozszerzenie afiniczne i opis współrzędnościowy; następnie analogiczne kursy geometrii hiperbolicznej, sferycznej i eliptycznej. Geometria rzutowa jest ostatnią zasadniczą częścią tomu, również opracowaną w stylu szkolnym i syntetycznym. Program Kleina służy jako wspólna perspektywa porównawcza, nie zastępuje klasycznych twierdzeń. Niejasne określenie „kaonowska” z dyspozycji roboczo odczytano jako geometrię w ujęciu Kleinowskim; opis kartezjański/współrzędnościowy pozostaje w planie niezależnie od tej interpretacji.

**Wspólny schemat każdej geometrii metrycznej:** punkty, proste/geodezyjne, odcinki i kąty; incydencja i równoległość; przystawanie i podobieństwo; trójkąty oraz ich szczególne proste i punkty; czworokąty i wielokąty; okręgi, koła, styczne; długości i pola; trygonometria; konstrukcje i przekształcenia; opis współrzędnościowy i modele; stereometria odpowiednich przestrzeni stałej krzywizny; zadania z pełnymi rozwiązaniami; tabela porównawcza z poprzednimi geometriami. Nie zakładać, że wszystkie obiekty i twierdzenia euklidesowe mają analogi. Jawnie rozróżniać twierdzenia prawdziwe bez zmian, zmodyfikowane, fałszywe i pojęcia bez naturalnego odpowiednika. W geometriach o niezerowej ustalonej krzywiźnie podobieństwo trójkątów nie działa tak jak w euklidesowej; uwzględnić degeneracje, ograniczenia długości i wyboru geodezyjnych.

**Część I — klasyczna geometria euklidesowa (główny trzon):**
1. Podstawy aksjomatyczne: punkty, proste, płaszczyzny, odcinki, półproste, kąty, incydencja, porządek, przystawanie, proste równoległe i prostopadłe, postulat Euklidesa.
2. Trójkąty: klasyfikacja, suma kątów, nierówność trójkąta, cechy przystawania i podobieństwa, twierdzenia Talesa i Pitagorasa (z twierdzeniami odwrotnymi), twierdzenia o wysokości i przyprostokątnych, dwusieczne, środkowe i symetralne.
3. Szczególne punkty i proste trójkąta: środek ciężkości, ortocentrum, środki okręgów wpisanego i opisanego, okręgi dopisane, prosta Eulera, okrąg dziewięciu punktów; twierdzenia Cevy, Menelaosa, Stewarta, Simsona, Morleya i Napoleona.
4. Czworokąty i wielokąty: równoległoboki, trapezy, romby, prostokąty, deltoidy, wielokąty foremne, wypukłość, przekątne, kąty i triangulacje.
5. Okręgi i koła: kąty środkowe i wpisane, cięciwy, sieczne, styczne, potęga punktu, oś i środek potęgowy, czworokąty wpisane i opisane, twierdzenia Ptolemeusza, Pitota (z poprawnym zakresem), Miquela, styczność okręgów.
6. Pola figur: pojęcie pola, addytywność i niezmienniczość, rozkłady na figury, pola trójkątów i wielokątów, wzory Herona i Brahmagupty (z hipotezami), pola koła, wycinków i odcinków kołowych, skala podobieństwa, obwody, nierówność izoperymetryczna w odpowiednim zakresie. Rozróżnić pole i obwód; ogólne całkowe uzasadnienia odsyłać do AM II/ME.
7. Trygonometria geometryczna: twierdzenia sinusów i cosinusów, wzory na pola, rozwiązywanie trójkątów, kąty i długości w konstrukcjach. AM I pozostaje właścicielem analitycznej teorii funkcji trygonometrycznych.
8. Przekształcenia: symetrie osiowe i środkowe, obroty, przesunięcia, jednokładności, podobieństwa, inwersja, składanie przekształceń i ich niezmienniki. Klasyczne konstrukcje cyrklem i linijką, kryteria wykonalności z odsyłaczem do AA30.
9. Geometria analityczna płaszczyzny: układy współrzędnych, równania prostych i okręgów, odległości, iloczyn skalarny, metody wektorowe, przekroje stożkowe (elipsa, parabola, hiperbola), ich własności ogniskowe i styczne. LA zapewnia aparat algebraiczny.
10. Stereometria: wzajemne położenie prostych i płaszczyzn, rzuty, kąty i odległości, kąty dwuścienne, wielościany, graniastosłupy, ostrosłupy, czworościany, bryły platońskie, walce, stożki, kule, przekroje, pola powierzchni i objętości, podobieństwo brył, zasada Cavalieriego. Powiązać ze wzorami całkowymi AM II oraz wzorem Eulera z GT/AT.
11. Zadania konstrukcyjne i dowodowe, geometria olimpijska: dodatkowe twierdzenia, dowody syntetyczne, analityczne i wektorowe, nierówności geometryczne, przykłady z pełnym rozwiązaniem oraz osobne zadania z podpowiedziami. Nie ograniczać skryptu do tablic wzorów.


**Część II — geometria afiniczna i ujęcie współrzędnościowe:**
12. Geometria afiniczna: punkty, wektory przesunięć, proste i płaszczyzny, równoległość, podział odcinków, współrzędne barycentryczne, środki ciężkości, twierdzenia Talesa, Cevy i Menelaosa w odpowiednim ujęciu; przekształcenia afiniczne, stosunki pól i objętości. Rozróżnić niezmienniki afiniczne od metrycznych (długość, kąt, prostopadłość nie są ogólnie zachowywane).
13. Ujęcie kartezjańskie i wektorowe: powiązać z wcześniejszymi rozdziałami euklidesowymi, stosować współrzędne do dowodów, konstrukcji i obliczeń; porównać dowód syntetyczny i analityczny tego samego twierdzenia, nie powielać pełnych sekcji. Wprowadzić intuicję programu Kleina przez grupy przekształceń i ich niezmienniki; formalizm rzutowy rozwinąć na końcu.

**Część III — geometria hiperboliczna:**
14. Aksjomatyka, postulat hiperboliczny, modele Poincarégo (dysk i półpłaszczyzna), Kleina i hiperboloidy; odpowiedniki punktów, prostych, odcinków, kątów, izometrii i równoległości; podstawowe konstrukcje.
15. Trójkąty: przystawanie, nierówności, defekt kątowy, ograniczenia podobieństwa, hiperboliczne twierdzenia Pitagorasa, sinusów i cosinusów, dwusieczne, środkowe i wysokości, istnienie i położenie szczególnych punktów. Badać zakres analogów twierdzeń klasycznych, np. Cevy i Menelaosa w odpowiedniej postaci.
16. Wielokąty, czworokąty Saccheriego i Lamberta, okręgi, horocykle, ekwidystanty, styczne; długości i pola, wzory pól trójkątów i wielokątów, pola koła; konstrukcje i zadania.
17. Geometria hiperboliczna przestrzenna: geodezyjne, płaszczyzny, kąty dwuścienne, wielościany i bryły, pola i objętości w wybranych przypadkach. Porównanie modeli i niezmienników z euklidesową; model Kleina wprowadzić operacyjnie bez wcześniejszego pełnego kursu geometrii rzutowej.

**Część IV — geometria sferyczna:**
18. Sfera o promieniu R, wielkie koła, łuki, geodezyjne i ich niejednoznaczność dla punktów antypodycznych; kąty, izometrie, brak prostych równoległych.
19. Trójkąty sferyczne: warunki wyboru łuków, przystawanie, nadmiar kątowy, trygonometria, twierdzenia sinusów i cosinusów oraz sferyczne twierdzenie Pitagorasa; dwusieczne, wysokości, środkowe i szczególne punkty przy poprawnych hipotezach; odpowiedniki klasycznych twierdzeń.
20. Wielokąty sferyczne, dwukąty, koła i okręgi sferyczne, obwody i pola (twierdzenie Girarda), konstrukcje i zadania; stereometria w przestrzeni sferycznej S^3 i przykłady. Nie utożsamiać powierzchni sfery w R^3 z trójwymiarową przestrzenią sferyczną.

**Część V — geometria eliptyczna:**
21. Model sfery z identyfikacją punktów antypodycznych; punkty, proste, metryka, kąty, incydencja, izometrie; odróżnić geometrię eliptyczną od sferycznej.
22. Trójkąty, przystawanie, zakres pojęcia podobieństwa, trygonometria, wielokąty, koła, długości, pola i konstrukcje. Ustalić konwencje dotyczące wyboru odcinków i obszarów, szczególnie gdy istnieje więcej niż jedna geodezyjna minimalna.
23. Geometria eliptyczna przestrzenna, porównanie czterech geometrii metrycznych: równoległość, sumy kątów, pole, przystawanie, podobieństwo, krzywizna. Uogólnienia klasycznych twierdzeń przy poprawnych hipotezach.

**Część VI — geometria rzutowa (ostatnia część tomu):**
24. Elementarne wprowadzenie syntetyczne: punkty, proste, punkty i prosta w nieskończoności, incydencja, zasada dualności, perspektywa i rzuty. Liczne rysunki oraz konstrukcje z użyciem prostej krawędzi; nie wymagać na początku znajomości schematów ani geometrii algebraicznej.
25. Konfiguracje rzutowe, twierdzenia Desargues'a i Pappusa z właściwymi założeniami, zupełny czworokąt, współliniowość i współpękowość, konstrukcje harmoniczne, dwustosunek, twierdzenia Pascala i Brianchona w odpowiednim zakresie.
26. Współrzędne jednorodne, przekształcenia rzutowe, proste i płaszczyzny, stożkowe, biegunowość, kolineacje, geometria rzutowa nad ciałem i przykłady skończone. Nie przypisywać geometrii rzutowej kanonicznych długości, kątów, pól lub podobieństwa metrycznego: zamiast tego rozwijać odpowiednie niezmienniki rzutowe.
27. Synteza w duchu programu erlangeńskiego Kleina: hierarchia grup przekształceń, związek geometrii afinicznej i metrycznej z rzutową, konstrukcje Cayleya–Kleina przy właściwych założeniach, porównanie wcześniejszych modeli; zadania syntetyczne i współrzędnościowe. To zamknięcie tomu, nie początek kolejnego bloku abstrakcyjnego.

**Pozostałe wcześniej planowane geometrie:** Möbiusa, konforemna i inwersyjna mogą występować przy przekształceniach i modelach odpowiednich części; Minkowskiego, Lorentza, Galileusza, liniowa symplektyczna, Finslera oraz geometrie Thurstona nie są teraz odrębnymi częściami tego tomu. Zachować jako tematy do późniejszej decyzji lub odsyłacze GK → DG/GSK/TG3; nie umieszczać rozdziałów po końcowej geometrii rzutowej.

**Granice i audyt pokrycia:** LA zachowuje algebrę liniową, formy i grupy macierzowe; AA teorię działań i grup oraz algebraiczne kryteria konstrukcji; AM I/II analityczne dowody dotyczące całek i funkcji; DG lokalną i globalną geometrię różniczkową; ALG schematy; GT/AT ogólne twierdzenia topologiczne. GK jest właścicielem klasycznych dowodów geometrycznych, konstrukcji, pól i objętości figur, modeli i niezmienników. Sprawdzić istniejące rozdziały przed migracją. Rysunki, rozwiązania i zadania od poziomu szkolnego do olimpijskiego i akademickiego w każdej części. Plan nie jest deklaracją pokrycia ani wykonania audytu.


#### GAZ I — Geometria analityczna zespolona: teoria lokalna (proponowany tom I)
1. Pierścienie zbieżnych szeregów, zarodki funkcji i zbiorów, twierdzenia Weierstrassa o przygotowaniu i dzieleniu, noetherowskość, analityczne twierdzenie o zerach.
2. Przestrzenie analityczne zredukowane i niezredukowane, morfizmy, wymiar, składowe, regularność i osobliwości.
3. Snopy analityczne, moduły koherentne, twierdzenia Oki o koherencji, lokalna teoria przecięć, krotności, normalizacja.
4. Rozdmuchania, rozwiązywanie osobliwości, przykłady krzywych i powierzchni, porównanie lokalnych pierścieni z ALG.
5. Zależności: AZ II, AA algebra przemienna, CAT snopy, ALG lokalne metody.

#### GAZ II — Geometria analityczna zespolona: teoria globalna (proponowany tom II)
1. Przestrzenie Steina, holomorficzna wypukłość i oddzielanie, twierdzenia Cartana A/B, kohomologia snopów koherentnych.
2. Wiązki holomorficzne, dywizory, grupy Picarda, twierdzenia Cousina, kohomologia Dolbeaulta, dualność Serre'a.
3. Właściwe odwzorowania analityczne, twierdzenia Remmerta, obrazy proste, rodziny i deformacje; przestrzenie moduli w uzasadnionym zakresie.
4. Rozmaitości zwarte zespolone i rozmaitości Kählera, Hodge, twierdzenia o zanurzeniu, Chow, GAGA i precyzyjne porównanie z geometrią algebraiczną.
5. Zależności: GAZ I, AZ II, DG (metryki i formy), CAT (formalizm kohomologiczny), ALG. Nie utożsamiać AZ II z GAZ I/II.

#### RZUD — Równania różniczkowe zwyczajne i układy dynamiczne (jeden skrypt)
1. Równania pierwszego rzędu, metody elementarne, istnienie i jednoznaczność Peana i Picarda–Lindelöfa, ciągła zależność od danych, przedłużanie rozwiązań, eksplozja.
2. Układy liniowe, macierz fundamentalna, zmienność stałych, równania wyższych rzędów, Floquet, równania specjalne, problemy brzegowe i Sturm–Liouville.
3. Przepływy, portrety fazowe, punkty równowagi, linearyzacja, Hartman–Grobman, stabilność Lapunowa i LaSalle'a, rozmaitości stabilne/niestabilne i centralne.
4. Układy płaskie, Poincaré–Bendixson, cykle graniczne, mapy Poincarégo, bifurkacje (siodło–węzeł, Hopf i inne), układy dyskretne i chaos, podkowy i sprzężenia.
5. Układy Hamiltona, całkowalność, podstawy ergodyczności; numeryczne metody Eulera/Rungego–Kutty, stabilność, błędy i przykłady.
6. LA: ogólna teoria macierzy, AA43–50: różniczkowa teoria Galois i algorytm Kovacica, AF: półgrupy operatorów, DG/FSG: ogólne przepływy na rozmaitościach, RRC: charakterystyki i równania cząstkowe. RZUD jest właścicielem podstaw ODE i dynamiki skończenie wymiarowej.

### 5.2. Rozdzielenie geometrii i topologii różniczkowej

Zatwierdzony kierunek: osobne skrypty geometrii i topologii różniczkowej, z pogłębionymi specjalizacjami dla wymiaru 4. Proponujemy cztery jednostki docelowe; ich nazwy i liczba tomów technicznych mogą zostać doprecyzowane po audycie. Wynik ogólnowymiarowy pozostaje w tomie podstawowym nawet wtedy, gdy obowiązuje także w wymiarze 4. Nie powtarzać go w całości.

**DG — Geometria różniczkowa (ogólnowymiarowa):** rozmaitości, wiązki, pola i przepływy, formy, Stokes, metryki riemannowskie i pseudo-riemannowskie, koneksje, geodezyjne, krzywizna, twierdzenia porównawcze, holonomia, grupy i algebry Liego w ujęciu geometrycznym, wiązki główne, charakterystyczne formy Chern–Weila, geometria symplektyczna i kontaktowa, geometria zespolona i Kählera, operatory Hodge'a i Diraca jako pomost do specjalizacji.

**TD — Topologia różniczkowa (ogólna, ze specjalizacją poza wymiarem 4):** Sard, transwersalność, zanurzenia i immersje, otoczenia tubularne, stopień, indeks, Morse i uchwyty, kobordyzmy, konstrukcja Pontriagina–Thoma, h- i s-kobordyzmy, chirurgia w wysokich wymiarach, klasyfikacja i gładkie struktury, sfery egzotyczne, twierdzenia o wymiarach 1–3 oraz wysokich wymiarach z właściwymi ograniczeniami. AT zachowuje teorię homotopii i homologii; GT zachowuje teorię węzłów i splotów. Wyjątki wymiaru 4 omawiane osobno, nie stosować twierdzeń wysokowymiarowych bez sprawdzenia hipotez.

**DG4 — Geometria różniczkowa czterowymiarowa:** rozkład 2-form na samodualne i antysamodualne, krzywizna Weyla i operator krzywizny, rozmaitości Einsteina, geometria Kählera i hiper-Kählera, spin i spin^c, operator Diraca, teoria twistorów w wymiarze 4, koneksje Yang–Millsa, instantony, równania Seiberga–Wittena, analityczna teoria przestrzeni moduli (eliptyczność, teoria cechowania, zwartość, transwersalność). AF/RRC właściciele ogólnych narzędzi operatorowych i PDE, DG ogólnej geometrii.

**TD4 — Topologia różniczkowa czterowymiarowa:** formy przecięcia, układy uchwytów i diagramy Kirby'ego, plumbing, rozróżnienie kategorii TOP/PL/DIFF, twierdzenia Freedmana i Donaldsona z pełnym zakresem hipotez, niezmienniki Donaldsona i Seiberga–Wittena, rozmaitości symplektyczne i algebraiczne jako źródła przykładów, wymierne kontrakcje, chirurgia wzdłuż węzłów, konstrukcje egzotycznych 4-rozmaitości i egzotycznych R^4, ograniczenia klasyfikacji, otwarte problemy. Dowody centralne opracowywać warstwowo, rozróżniając dowody własne, wyniki przytoczone ze sprawdzonych źródeł i zagadnienia otwarte; nie deklarować kompletnego dowodu głębokiego twierdzenia bez rzeczywistego opracowania.

**Migracja:** DG01–04/10–16 → DG z wydzieleniem sekcji topologicznych; DG15–20 → TD w odpowiednich częściach; AT17–21 i GT18–34 przejrzeć na poziomie twierdzeń, dowodów, rysunków i etykiet. GT22–34 jest istotnym istniejącym źródłem dla TD4/DG4. Uzgodnić pełny zakres z ALG i RRC; żadnych usunięć przed odbiorem docelowych tomów. Zachować obecne identyfikatory i raporty do czasu bezpiecznej migracji.

### 5.3. Liczby i inne rodzaje analizy

**TL — Teoria liczb i arytmetyka:** zachować wcześniejszy plan: kongruencje, kwadratowe prawo wzajemności, funkcje arytmetyczne, aproksymacja diofantyczna, algebraiczna teoria liczb (ideały, jednostki, klasy), analityczna teoria liczb (zeta, funkcje L), po sprawdzeniu pokrycia AA.

**PA — Liczby p-adyczne i analiza niearchimedesowska:** plan wspólnego skryptu z dwiema wyraźnymi częściami, z możliwością wydzielenia tomów po ustaleniu objętości. (I) Liczby p-adyczne, wartościowania, konstrukcja Q_p i Z_p, lemat Hensela, rozszerzenia, ciała lokalne, rozgałęzienie i teoria Galois ciał lokalnych. (II) Ogólne ciała niearchimedesowskie, szeregi i funkcje analityczne, całki i miary z wartościami rzeczywistymi lub niearchimedesowskimi (rozróżnić), transformacja Fouriera na grupach lokalnych, przestrzenie Banacha niearchimedesowskie, operatory i podstawy analizy sztywnej/Berkovicha jako rozszerzenie. Zależności AA, TL, ME, AF, DT.

**AN — Analiza niestandardowa (osobny skrypt, nie utożsamiać z PA):** ultrafiltry i ultrailoczyny z MOD, konstrukcja liczb hiperrzeczywistych, zasada transferu, obiekty wewnętrzne/zewnętrzne, część standardowa, nasycenie i jego założenia, nieskończenie małe i nieskończenie duże, granice i ciągłość, różniczkowanie, całkowanie przez sumy hiperskończone, miara Loeba, zastosowania do prawdopodobieństwa, analizy funkcjonalnej i topologii. Rozróżniać uporządkowane ciało liczb hiperrzeczywistych od ciał z wartościowaniem ultrametrycznym. MOD pozostaje właścicielem ogólnego twierdzenia Łosia i podstaw teorii modeli.

### 5.4. Rozbudowa istniejących skryptów

**AF — teoria operatorów, osobna duża część istniejącego skryptu (zatwierdzone):**
- Operatory ograniczone w przestrzeniach Banacha i Hilberta, sprzężone, zwarte, Fredholma, ideały, ślad i klasy Schattena; aproksymacja i wartości osobliwe.
- Operatory nieograniczone: dziedziny, domknięcie i domykalność, sprzężenie, rdzenie, operatory symetryczne, samosprzężone, rozszerzenia i indeksy defektu, operatory normalne; odróżniać symetrię od samosprzężoności.
- Widmo, rezolwenta i typy widma, rachunek funkcyjny wielomianowy, holomorficzny, ciągły i borelowski, twierdzenia spektralne, miary spektralne, rozkład polarny, pierwiastek dodatni.
- Algebry Banacha, C*-algebry, reprezentacja Gelfanda, konstrukcja GNS, algebry von Neumanna (po ustaleniu zakresu), teoria perturbacji, półgrupy C_0, Hille–Yosida, Stone, Lumer–Phillips; połączenia z RRC, mechaniką kwantową, RZUD i AZ II.
- Przed dopisaniem porównać AF26–33, LA14–28, RRC12/18, ME i DT; istniejących dowodów nie powielać. Rozdzielenie na osobny tom operatorowy rozważyć dopiero przy rozroście, obecnie rozwijać AF.

**ALG — geometria algebraiczna (zatwierdzone pogłębienie):**
- Zachować i audytować most od geometrii afinicznej/rzutowej oraz krzywych i powierzchni (ALG00–10) do schematów: Spec, Proj, snopy strukturalne, morfizmy, włókna, produkty, lokalne własności.
- Algebra przemienna (AA/AP): lokalizacja, moduły, noetherowskość, całkowitość, wymiar, płaskość i uzupełnienia; w ALG zastosowania geometryczne, bez powtórnego pełnego kursu.
- Morfizmy właściwe, skończone, gładkie, nierozgałęzione i étale; dywizory Cartiera i Weila, wiązki, kohomologia koherentna, dualność Serre'a, Riemann–Roch/Hirzebruch–Riemann–Roch w odpowiednim zakresie.
- Geometria przecięć i grupy Chowa, klasy charakterystyczne, osobliwości i rozwiązywanie, geometria biwymierna i program modeli minimalnych, geometria rodzin, deformacje i moduli, podstawy stosów (CAT).
- Geometria arytmetyczna: schematy nad Z, krzywe eliptyczne i odmiany abelowe, redukcja, punkty wymierne, wprowadzenie do kohomologii étale; zaawansowane twierdzenia po TL/PA.
- Porównanie z GAZ (analityfikacja, GAGA), AT (kohomologia, Hodge), DG4/TD4 (powierzchnie zespolone i czterorozmaitości). Uzupełnienia dopiero po inwentaryzacji planu lokalnego i pełnych tez ALG00–10.

**Pozostałe wcześniejsze propozycje (niezatwierdzone automatycznie):** analiza numeryczna i optymalizacja/sterowanie, teoria informacji i uczenie statystyczne po RP4, zbiór zadań do RP I–IV z podpowiedziami. Nie tworzyć pustych wpisów katalogu.


### 5.5. Dodatkowe zatwierdzone kierunki: algebra i geometria (28.11.2026)

Użytkownik wskazał algebrę przemienną, algebrę nieprzemienną, geometrię nieprzemienną i geometrię różniczkową orbifoldów; ostatnia jest dla niego szczególnie ważna. Poniżej proponowana organizacja w czterech samodzielnych skryptach (ewentualnie blokach większych tomów, jeśli później tak ustalimy). Kierunki zatwierdzone, szczegółowe programy robocze, realizacja po audycie pokrycia. Nie zmieniać bieżącego priorytetu AM II → AM I → RTPC.

#### AP — Algebra przemienna

- Podstawy: pierścienie przemienne, ideały, moduły, lokalizacje, pierścienie lokalne, spektrum i topologia Zariskiego jako pomost do ALG.
- Pierścienie noetherowskie i artinowskie; rozkłady prymarne, ideały stowarzyszone, lemat Nakayamy, twierdzenie o bazie Hilberta.
- Moduły skończenie generowane, dokładność, iloczyn tensorowy, płaskość i wierna płaskość, moduły rzutowe i injektywne. CAT właściciel ogólnych konstrukcji homologicznych; AP ich realizacji dla pierścieni przemiennych.
- Rozszerzenia całkowite, normalizacja, twierdzenia going-up/going-down, dziedziny Dedekinda i pierścienie wartościowań, wymiar Krulla, twierdzenia o wysokości ideałów.
- Filtracje, algebry graduowane i algebry Reesa, uzupełnienia adyczne, twierdzenia Artina–Reesa i Krulla, funkcja i wielomian Hilberta–Samuela, krotności.
- Ciągi regularne, głębokość, pierścienie regularne, Cohen–Macaulaya i Gorensteina, zupełne przecięcia, formuła Auslandera–Buchsbauma, kohomologia lokalna i dualność lokalna.
- Różniczki Kählera, formalna gładkość, algebraiczne podstawy deformacji, kompleks kotangensowy w uzgodnieniu z CAT/ALG.
- Istniejące źródła: AA09–14,16–18,37–40; ALG00 i ALG04, w którym sprawdzono sekcje o lokalizacji, modułach, płaskości, normalizacji, wymiarze, ideałach prymarnych i różniczkach Kählera. AA zachowuje podstawowy kurs, ALG zastosowania geometryczne; nie wycofywać żadnego wyniku przed sprawdzeniem pełnych hipotez, etykiet i audytów.

#### ANP — Algebra nieprzemienna

- Pierścienie i algebry nieprzemienne, ideały jednostronne, pierścień przeciwny, bimoduły, wolne algebry, algebry grupowe.
- Moduły proste i półproste, radykał Jacobsona, twierdzenie Artina–Wedderburna, pierścienie pierwotne, twierdzenie o gęstości Jacobsona.
- Równoważność Mority, progeneratory, centralne algebry proste, algebry z dzieleniem, grupa Brauera i jej związek z teorią Galois.
- Lokalizacja Orego, teoria Goldiego, pierścienie ilorazowe, pierścienie noetherowskie, dziedziny nieprzemienne, algebry Weyla, rozszerzenia Orego.
- Tożsamości wielomianowe, PI-algebry, algebra homologiczna pierścieni (wymiary globalne i homologie), dualność i kategorie pochodne z CAT.
- Kołczany, algebry ścieżek i reprezentacje; algebry skończenie wymiarowe, typy reprezentacji, podstawy teorii Auslandera–Reiten.
- Algebry Hopfa, bialgebry, moduły i komoduły, grupy kwantowe jako dalsza część. Nie utożsamiać algebraicznych grup kwantowych z analityczną teorią lokalnie zwartych grup kwantowych.
- Źródła: AA15 (sprawdzono sekcje: ideały lewo/prawostronne, macierze, pierścienie przeciwne, grupowe i wolne), AA16–18/41–42/53–72, CAT22–25/44. Zachować teorię Liego w AA do odrębnej decyzji; CAT zachowuje abstrakcyjną teorię Mority i pochodnych lokalizacji.

#### GNP — Geometria nieprzemienna

- Motywacja i dualności: przestrzenie a algebry funkcji, przemienne C*-algebry i dualność Gelfanda (dowód ogólny AF), nieprzemienne przestrzenie.
- Algebry grupoidów, iloczyny skrzyżowane, działania grup, przestrzenie ilorazowe, foliowane rozmaitości i ich grupoidy; orbifoldy jako konkretne źródło przykładów.
- Nieprzemienny rachunek różniczkowy: różniczki uniwersalne, koneksje na modułach rzutowych, krzywizna, ślad i całkowanie, homologia Hochschilda, homologia i kohomologia cykliczna, parowania.
- K-teoria topologiczna i operatorowa, K-homologia, KK-teoria Kasparowa, ciągi dokładne i indeksy; abstrakcyjny formalizm CAT/AT, analityczne podstawy AF.
- Trójki spektralne, operator Diraca, gradacja, rzeczywistość, warunek ograniczonych komutatorów i odpowiednie hipotezy zwartości; wzór na odległość Connes'a, wymiar spektralny, ślad Dixmiera, nieprzemienny torus.
- Nieprzemienne twierdzenia indeksowe, geometria foliacji, kwantowanie deformacyjne i wybrane zastosowania w fizyce matematycznej. Rozróżniać formalne kwantowanie i ścisłe kwantowanie.
- Źródła: AF31–33 (AF31 już obejmuje algebry Banacha, widmo, Gelfanda, holomorficzny rachunek funkcyjny i przemienny model C*-algebr), CAT44 (Morita), AA/ANP, AT, DG/DG4, ORB. Nie powielać kursu algebr operatorowych: AF teoria analityczna, GNP geometria. Algebraiczna geometria nieprzemienna (kategorie modułów i qgr, przestrzenie Artina–Zhanga) jako możliwe późniejsze rozszerzenie w porozumieniu z ALG, nie utożsamiać z podejściem spektralnym.

#### ORB — Geometria różniczkowa orbifoldów (szczególny priorytet)

Proponowany samodzielny skrypt, nie tylko rozdział DG. Teorię budować od podstaw, do narzędzi analitycznych i głębokich zastosowań. Zwykła przestrzeń ilorazowa nie wyznacza całej struktury orbifoldu: istotna jest izotropia i dane lokalnych działań.

1. Motywacja: ilorazy rozmaitości przez działania grup skończonych, przykłady stożków, odbić, orbifoldów dobrych i złych, orbifoldy efektywne i nieefektywne. Rozróżniać orbifold z brzegiem od zjawiska lokalnych odbić oraz ustalić konwencje.
2. Atlasy orbifoldowe, mapy lokalne, zgodność, morfizmy i ich podniesienia, grupy izotropii, warstwy osobliwe, przestrzeń podległa; równoważne opisy przez właściwe étale grupoidy Liego i równoważność Mority. Działania lokalnie swobodne grup Liego przy właściwych hipotezach; orbifoldy a stosy różniczkowe.
3. Różniczkowanie, funkcje gładkie, pola, formy, rozkłady jedności, przestrzenie styczne i wiązki orbifoldowe, orientacja, całkowanie lokalne z właściwą normalizacją izotropii, twierdzenie Stokesa.
4. Metryki riemannowskie, koneksje, geodezyjne, krzywizna, zupełność, twierdzenia porównawcze w zakresie uzasadnionych hipotez; orbifoldy stałej krzywizny i związki z GK.
5. Nakrycia orbifoldowe, orbifoldowa grupa fundamentalna, uniwersalne nakrycie w odpowiednim sensie, charakterystyka Eulera Satakego; rozróżnić charakterystyki Eulera przestrzeni podległej, orbifoldu i sektora bezwładności.
6. Orbifoldy dwuwymiarowe: stożki, punkty lustrzane, kąty, klasyfikacja i uniformizacja, grupy trójkątne, przykłady sferyczne, euklidesowe i hiperboliczne. Powiązać z rozmaitościami Seiferta i geometriami modelowymi wymiaru 3.
7. Kohomologia de Rhama orbifoldów, klasy charakterystyczne, twierdzenie Gaussa–Bonneta, dualności przy odpowiednich założeniach, orbifold bezwładności i kohomologia Chen–Ruana; nie utożsamiać jej ze zwykłą kohomologią przestrzeni podległej.
8. Analiza na orbifoldach: przestrzenie Sobolewa, Laplace, operatory eliptyczne, jądro cieplne, teoria Hodge'a, operatory Diraca i struktury spin/spin^c, twierdzenia indeksowe Kawasaki. RRC i AF dają teorię operatorową i analityczną; w ORB dowody adaptacji i nowe składniki izotropowe.
9. Orbifoldy zespolone, Kählera i symplektyczne; redukcja symplektyczna, ważone przestrzenie rzutowe, osobliwości ilorazowe, rozwiązywanie osobliwości i korespondencja McKaya jako połączenie z AA/ALG/GAZ.
10. Orbifoldy wymiaru 4: geometria samodualna, teoria cechowania, przestrzenie moduli i związki z rozwiązywaniem osobliwości. Specjalistyczne zastosowania topologiczne i geometryczne w DG4/TD4 z odsyłaczami.
11. Orbifoldy w geometrii nieprzemiennej: algebry grupoidów, K-teoria orbifoldowa, trójki spektralne i indeksy; GNP zachowuje ogólne narzędzia nieprzemienne.
12. Liczne rysunki: lokalne ilorazy R² przez grupy cykliczne i dihedralne, stożki, orbifoldy sferyczne i hiperboliczne, ważone przestrzenie rzutowe jako porównanie, modele rozmaitości Seiferta. Wyjaśniać, które rysunki przedstawiają tylko przestrzeń podległą, a które dane izotropii.

Źródła do pierwszego audytu pokrycia: GT24 (sekcja o orbicharakterystyce Eulera i geometrii, etykieta sec:tg-seifert-orbifold), CAT38 (zstępowanie, torsory, stosy ilorazowe), DG01/10–16, AT (nakrycia, kohomologia, klasy charakterystyczne), GK (plan), AA (działania grup), ALG (plan stosów Deligne'a–Mumforda i osobliwości), AF/RRC (analiza eliptyczna). Nie utożsamiać gładkich orbifoldów z dowolnymi stosami Deligne'a–Mumforda; porównać odpowiednie kategorie i hipotezy. ORB powinien otrzymać szczegółowe audyty definicji, niezależności od atlasu, normalizacji całek oraz przypadków osobliwych.

### 5.6. Pięć kolejnych zatwierdzonych kierunków (28.11.2026)

Użytkownik zatwierdził geometrię symplektyczną i kontaktową, grupy Liego i teorię reprezentacji, geometrię metryczną, topologię geometryczną wymiaru 3 oraz teorię osobliwości. Docelowo pięć odrębnych skryptów (robocze identyfikatory GSK, GLR, GM, TG3, OS). Program i kolejność poniżej są ustaleniem organizacyjnym; nie stanowią deklaracji implementacji. Przed migracją sprawdzić pełne źródła i raporty, nie jedynie tytuły.

#### GLR — Grupy Liego i teoria reprezentacji

**Właściciel:** teoria grup Liego, algebr Liego w powiązaniu z grupami, ich reprezentacji skończenie wymiarowych i podstaw reprezentacji unitarnych. AA zachowuje podstawy grup, działań i reprezentacji grup skończonych; ANP ogólną teorię modułów i algebr, DG konstrukcje geometryczne, AF ogólną teorię operatorów.

1. Grupy topologiczne i gładkie grupy Liego, przykłady macierzowe, podgrupy domknięte, homomorfizmy, przestrzenie jednorodne, działania, stabilizatory.
2. Algebry Liego, odwzorowanie wykładnicze, wzór Bakera–Campbella–Hausdorffa, relacja grupy i algebry, twierdzenia Liego, grupy jednospójne.
3. Algebry rozwiązalne, nilpotentne, półproste i reduktywne, forma Killinga, rozkład Leviego, podalgebry Cartana, korzenie i grupy Weyla, klasyfikacja, prezentacje Serre'a.
4. Reprezentacje, algebry obwiednie, twierdzenie Poincarégo–Birkhoffa–Witta, reprezentacje sl2, najwyższe wagi, moduły Verma, operatory Casimira, charaktery, wzory Weyla i Kostanta.
5. Grupy zwarte, torusy maksymalne, całkowanie Haara, reprezentacje unitarne, twierdzenie Petera–Weyla, formuła całkowania Weyla, teoria charakterów.
6. Grupy rzeczywiste reduktywne, rozkłady Cartana i Iwasawy, reprezentacje indukowane, podstawy analizy harmonicznej na grupach; dalsza teoria (Harish-Chandra, Plancherel) etapowo po AF/DT.
7. Powiązania z grupami algebraicznymi (ALG), geometrią jednorodną (GK/DG), symplektyczną (GSK), orbifoldami (ORB) i teorią liczb. Korespondencja McKaya i niezmienniki jako połączenia, nie automatyczna migracja całych rozdziałów.

**Migracja M22:** AA56–72 jako główne istniejące źródło teorii Liego, AA41–42/51–55 jako materiał do porównania; TO24, DG02, ME23, HA25 (dawny DT57), LA29–32 jako źródła zależności i zastosowań. Nie wycofywać AA56–72 przed sprawdzeniem kompletności nowego celu. Miara Haara pozostaje w ME; ogólna analiza harmoniczna na grupach w HA, analiza reprezentacji w GLR.

**Zależności:** AA, LA, TO, AM II, DG (podstawy rozmaitości); w dalszych częściach ME, AF, DT. Podstawowa geometria rozmaitości nie może zależeć od zaawansowanego GLR.

#### GSK — Geometria symplektyczna i kontaktowa

**Właściciel:** geometria symplektyczna i kontaktowa, ich niezmienniki oraz metody geometryczno-analityczne. DG pozostawia wprowadzenie do form i wiązek, RZUD klasyczną dynamikę Hamiltona, ORB rozszerzenie na orbifoldy, DG4/TD4 zastosowania czterowymiarowe.

1. Liniowa algebra symplektyczna, rozmaitości symplektyczne, przykłady z wiązek kostycznych, podrozmaitości izotropowe, koizotropowe i lagranżowskie.
2. Twierdzenia Darboux, Mosera, o otoczeniu lagranżowskim; grupy symplektomorfizmów, izotopie i strumień, pola Hamiltona, nawias Poissona w zakresie symplektycznym.
3. Działania grup Liego, odwzorowania momentu, redukcja Marsdena–Weinsteina i redukcja osobliwa; geometria torusowa i twierdzenie Delzanta.
4. Struktury prawie zespolone zgodne z formą symplektyczną, krzywe pseudoholomorficzne, regularność i zwartość Gromova; twierdzenie o nieściskaniu, pojemności symplektyczne.
5. Geometria kontaktowa: rozkłady kontaktowe, pole Reeba, rozmaitości Legendrego, twierdzenie Darboux, symplektyzacja, wypełnienia, otwarte księgi i odpowiednie twierdzenia klasyfikacyjne.
6. Homologia Floera (Hamiltonowska i lagranżowska), hipotezy zwartości i transwersalności, niezmienniki Gromova–Wittena w odpowiednim zakresie; powiązania z teorią Morse'a, kategorią Fukayi i topologią wymiaru 4.
7. Przykłady: przestrzenie rzutowe, tory, orbifoldy symplektyczne, rozmaitości torusowe, powierzchnie symplektyczne w wymiarze 4. Ogólna geometria Poissona i kwantowanie pozostają propozycją rozszerzenia, nie zatwierdzonym osobnym skryptem.

**Migracja M23:** DG (formy, pola i przepływy), AT18/20 (Morse, trajektorie), LA (formy alternujące), RRC/FSG (narzędzia analityczne), planowane DG4/TD4/ORB; ustalić rzeczywiste pokrycie. RZUD pozostawia równania Hamiltona i dynamikę, GSK pełną teorię geometryczną. Nie przenosić ogólnych dowodów Stokesa, analizy eliptycznej ani homologii Morse'a.

**Zależności:** LA, AM II, DG podstawowe, AT, GLR podstawowe, RZUD podstawowe. Zaawansowane części: AF, RRC, FSG, CAT. ORB może korzystać z podstaw GSK, GSK z podstaw ORB przy redukcji osobliwej; zaplanować osobne moduły podstawowe bez cyklu.

#### GM — Geometria metryczna

**Właściciel:** geometria przestrzeni metrycznych, geodezyjnych i syntetycznych, z częścią metryczno-miarową. TO pozostaje właścicielem topologii metrycznej, ME ogólnej teorii miar i geometrycznej teorii miary, DG krzywizny gładkiej.

1. Przestrzenie długości, długość krzywych, metryka wewnętrzna, geodezyjne, zupełność, właściwość, metryczne twierdzenie Hopfa–Rinowa przy odpowiednich hipotezach.
2. Odwzorowania Lipschitza i bi-Lipschitza, przestrzenie ilorazowe, produkty, stożki metryczne, przykłady z orbifoldów.
3. Odległość Hausdorffa i Gromova–Hausdorffa, wersje ze wskazanym punktem, twierdzenia o zwartości, granice przestrzeni, przestrzenie styczne.
4. Przestrzenie CAT(k), trójkąty porównawcze, nierówności i twierdzenie Cartana–Hadamarda; przestrzenie Aleksandrowa z krzywizną ograniczoną od dołu; rozróżniać oba rodzaje ograniczeń krzywizny.
5. Geometria hiperboliczna w sensie Gromova, brzeg w nieskończoności, quasi-izometrie, związki z grupami i TG3.
6. Przestrzenie metryczno-miarowe, miara Hausdorffa, prostowalność, warunki podwajania i nierówności Poincarégo, funkcje Sobolewa na przestrzeniach metrycznych. ME zachowuje dowody ogólnych twierdzeń o miarach.
7. Transport optymalny: problem Monge'a–Kantorowicza, dualność, metryki Wassersteina, geodezyjne; syntetyczne warunki krzywizny Ricciego CD/RCD jako dalsza część z pełnymi hipotezami.
8. Zastosowania do granic rozmaitości, orbifoldów, przestrzeni osobliwych i geometrii grup.

**Migracja M24:** TO10–13 (metryzacja i zupełność), AM II 29/33 (długość i pole), DG11–14 (metryki, geodezyjne i krzywizna), ME24–29 (Hausdorff, prostowalność, pole i koobszar) jako punkty odniesienia; przejąć tylko materiał właściwy geometrii metrycznej. Miary, twierdzenia o pokryciach i ogólny wzór na pole pozostają ME.

**Zależności:** TO, AM I/II, ME, GK, DG podstawowe; transport wymaga ME/RP1/AF, RCD i analiza metryczno-miarowa także RRC/DT. ORB korzysta z GM przy porównaniach i granicach, nie przy samej definicji orbifoldu.

#### TG3 — Topologia geometryczna wymiaru 3

**Właściciel:** globalna topologia i geometria trójrozmaitości. GT zachowuje ogólną teorię grafów, węzłów i splotów; TD ogólną topologię różniczkową, TD4 chirurgię i niezmienniki czterowymiarowe, GK modele geometrii.

1. Trójrozmaitości, triangulacje, rozkłady Heegaarda, uchwyty, powierzchnie w trójrozmaitościach i ściskanie.
2. Rozkłady na składniki pierwsze, twierdzenia Knesera–Milnora, twierdzenie o sferze, lemat Dehna i twierdzenie o pętli (z precyzyjnymi hipotezami).
3. Zewnętrza węzłów i splotów, chirurgia Dehna, nachylenia, przestrzenie soczewkowe i przykłady.
4. Rozmaitości Seiferta, orbifoldowa baza, niezmienniki, grupy podstawowe i geometria; ORB właściciel ogólnej teorii orbifoldów.
5. Powierzchnie nieściśliwe, rozmaitości Hakena, rozkład JSJ, grupy trójrozmaitości.
6. Osiem geometrii Thurstona i kryteria ich występowania; struktury hiperboliczne, końce, cuspy, twierdzenie Mostowa–Prasada, hiperboliczne wypełnianie Dehna.
7. Przepływ Ricciego, chirurgia, hipoteza Poincarégo i twierdzenie o geometryzacji; opracowanie warstwowe, z jasnym rozróżnieniem pełnych dowodów, twierdzeń przytoczonych i technicznych zależności od DG/RRC.
8. Powiązania z topologią kontaktową, foliacjami, niezmiennikami Floera i granicami czterorozmaitości; nie przenosić teorii Seiberga–Wittena w wymiarze 4 do TG3.

**Migracja M25:** GT18/20/21/24 jako istotne źródła (węzły, chirurgia Dehna, JSJ, Seifert), wybrane trójwymiarowe części GT22–34, AT i DG/TD. GT23–34 rozliczać również z DG4/TD4, ale nie kopiować całych rozdziałów do kilku skryptów. Pełne twierdzenia o węzłach i splotach zachować w GT, a TG3 opracowuje ich zastosowania do rozmaitości. Decyzja o osobnym skrypcie teorii węzłów z M09 nadal wymaga potwierdzenia.

**Zależności:** TO, AT, TD, DG, GK, GT, podstawy ORB; GM dla geometrii hiperbolicznej i grup, RRC/DG dla przepływu Ricciego, GSK dla części kontaktowej.

#### OS — Teoria osobliwości

**Właściciel:** wspólna teoria osobliwości odwzorowań i przestrzeni, klasyfikacje oraz metody łączące analizę, algebrę i topologię. DG/TD zachowują ogólne twierdzenia różniczkowe, AP algebrę lokalną, ALG/GAZ teorię rozmaitości i przestrzeni algebraicznych/analitycznych.

1. Zarodki, dżety, rząd, równoważności prawostronna, lewostronna i kontaktowa; osobliwości funkcji i odwzorowań gładkich, twierdzenia Morse'a i o rozszczepieniu jako pomosty.
2. Transwersalność dżetów, stabilność, skończona determinacja, rozwinięcia i deformacje, rozwinięcia wersalne; klasyfikacje fałd i ostrzy, teoria katastrof w uzasadnionym zakresie.
3. Osobliwości analityczne i algebraiczne: lokalne pierścienie, stożek styczny, osobliwości izolowane i nieizolowane, algebra Jacobiego, liczby Milnora i Tjuriny.
4. Klasyfikacja ADE (w precyzyjnie ustalonej klasie osobliwości), osobliwości ilorazowe, rozdmuchania i rozwiązywanie, grafy rozwiązań, korespondencja McKaya.
5. Włókno i fibracja Milnora, splot osobliwości, monodromia, cykle zanikające, formuły Picarda–Lefschetza.
6. Stratyfikacje Whitneya, warunki Thoma, lematy izotopii, topologia przestrzeni osobliwych, homologia przecięć jako zastosowanie AT.
7. Powiązania z osobliwościami lagranżowskimi i legendrowskimi (GSK), orbifoldami, geometrią trój- i czterowymiarową, geometrią algebraiczną i analityczną.

**Migracja M26:** DG15–16/18, ME31, AM II 20, ALG03/05/06, AA51–55, AT24–27, GT23–24; w przyszłości GAZ I i AP. Przejąć dowody klasyfikacyjne i teorię osobliwości, nie powielać ogólnej teorii dżetów ani pełnej teorii rozwiązywania osobliwości z ALG/GAZ. Ustalić właściciela każdego wyniku; np. algebraiczna konstrukcja rozdmuchania w ALG, analiza i topologia konkretnej osobliwości w OS.

**Zależności:** AM II, DG/TD, AA/AP, AZ I–II, ALG/GAZ podstawowe, AT. GSK, ORB, TG3 i DG4/TD4 wykorzystują moduły specjalistyczne. Podstawowe części gładkie OS mogą powstać wcześniej niż część zespolona.

### 5.7. Propozycje nadal oczekujące na zatwierdzenie

- **K-teoria i teoria indeksu:** wiązki, K-teoria topologiczna, okresowość Botta, K-teoria algebraiczna i operatorowa z rozróżnieniem, operatory Fredholma, indeks Atiyaha–Singera, warianty rodzinne i orbifoldowe. Najpierw wspólna mapa AT/ALG/AF/DG/ORB/GNP; osobny skrypt dopiero jeśli ułatwi uniknięcie duplikacji.
- **Grupoidy Liego, algebroidy i geometria stosów różniczkowych:** grupoidy, algebroidy, integracja, równoważność Mority, foliacje, geometria Poissona, stosy różniczkowe. Początkowo DG/ORB/CAT, osobny tom tylko przy dużej objętości.
- **Geometria Poissona i kwantowanie:** nawiasy Poissona, struktury Poissona, algebroidy, kwantowanie geometryczne i deformacyjne, powiązania z symplektyką i GNP. Najpierw rozdziały DG/GNP, wydzielenie później.
- Pozostałe propozycje z sekcji 5.4 (numeryka, optymalizacja i sterowanie, teoria informacji, uczenie statystyczne oraz zbiór zadań) nie zmieniają statusu. Wydzielenie grup Liego i reprezentacji zastąpiono zatwierdzonym GLR; sterowanie nadal pozostaje propozycją.


## 6. Mapa kanonicznych właścicieli (skrót przed dodawaniem)

| Temat | Właściciel | Skrypty korzystające |
|---|---|---|
| Klasyczna całka skalarna | AM I (1D), AM II (nD), ME (abstrakcyjna) | RP, RRC, DG |
| Całki uogólnione, wektorowe i ułamkowe | RTPC | AF, AM I/II, ME, DT, RRC |
| Różniczkowanie elementarne / Banach | AM I/II / FSG | AF, DG, RRC |
| Funkcje testowe, dystrybucje i Fourier | DT | RRC, AF, RP, ME |
| Miara Hausdorffa i pole/koobszar ogólne | ME | AM II gładkie parametryzacje, DG |
| Formy, Stokes i orientacja | AM II (euklidesowe), DG (abstrakcyjne) | AT, RRC |
| Algebra homologiczna, kategorie pochodne | CAT | AT, ALG, DG, AA |
| Homologia/kohomologia przestrzeni | AT | DG, GT, ALG |
| Macierze, formy i tensory | LA | AA, DG, AF, RRC |
| Algebra podstawowa i Galois | AA | AP, ANP, ALG, TL, MOD |
| Algebra przemienna zaawansowana | AP | ALG, GAZ, TL, PA |
| Algebra nieprzemienna | ANP | GNP, AA, CAT, AF |
| Geometria nieprzemienna | GNP | AF, ORB, DG, DG4 |
| Geometria różniczkowa orbifoldów | ORB | DG, TD, DG4, TD4, GT, TG3, GAZ, ALG, GNP |
| Grupy Liego i teoria reprezentacji | GLR | AA, GK, DG, GSK, ORB, DT, ALG |
| Geometria symplektyczna i kontaktowa | GSK | DG, DG4, TD4, TG3, ORB, RZUD |
| Geometria metryczna i syntetyczna | GM | TO, ME, DG, ORB, TG3 |
| Topologia i geometria trójrozmaitości | TG3 | GT, TD, TD4, GK, ORB |
| Teoria osobliwości i ich klasyfikacja | OS | TD, DG, ALG, GAZ, AP, AT, ORB, GSK |
| Prawdopodobieństwo/procesy/całki stochastyczne/statystyka | RP1/RP2/RP3/RP4 | RRC, GT, RTPC |
| Operatory i widmo | AF | RRC, DT, FSG, DG4 |
| Planimetria, stereometria, klasyczne twierdzenia, geometrie modelowe, rzutowe i program Kleina | GK | AM I/II, LA, DG, ALG, AZ, PA |
| Analiza holomorficzna | AZ I (jedna zmienna), AZ II (wiele zmiennych) | GAZ, ALG, AF |
| Geometria przestrzeni analitycznych | GAZ I–II | AZ, ALG, AT |
| ODE i układy dynamiczne | RZUD | DG, FSG, RRC, RP3 |
| Geometria różniczkowa ogólna i czterowymiarowa | DG, DG4 | TD, TD4, RRC |
| Topologia różniczkowa ogólna i czterowymiarowa | TD, TD4 | AT, GT, DG |
| Analiza niestandardowa | AN | AM, ME, MOD |
| Analiza niearchimedesowska i p-adyczna | PA | TL, AA, GAZ, AF |
| Topologia ogólna i metryzacja | TO | AM, AF, DG, AT |
| Logika klasyczna i mnogości / modele / niezupełność / logiki alternatywne | LTM / MOD / MM / NL | CAT, AA, TL |

## 7. Audyt: dwie niezależne osie

**Merytoryka:** NIEUSTALONY → INWENTARYZACJA → ROBOCZY → STABILIZACJA → CZYSTY → KONTROLNY/ZAMKNIĘTY. Zmiana wpływająca na dowody → PONOWNY AUDYT dotkniętego zakresu.

**Technika:** NIEUSTALONA / OCZEKUJE / FAIL / ANULOWANY / PASS CI / PDF SPRAWDZONY. Niezależnie: formalizacja Lean = brak / szkic / kompilacja / zgodność ze sformułowaniem zweryfikowana; sama kompilacja nie jest dowodem zgodności.

Bramki:
- A0: inwentaryzacja i pełne hipotezy, źródło kanoniczne, brak kołowości.
- A1: każdy dowód, definicja, wzór, przykład i kontrprzykład; każdy nieuzasadniony wzór ma dowód lub dokładny odsyłacz.
- A2: język i notacja (chi_A, d lambda_n(x), d H^k(x), zbieżność zmajoryzowana, mapa, zanurzenie, uzwarcenie, suma zbiorów, pełne nazwy przestrzeni).
- A3: spójność rozdziałów i między skryptami; oryginalne etykiety, unikalność, poprawne cele; nie mylić numeru druku z ID.
- A4: skład, rysunki (pełne powierzchnie tam, gdzie potrzebne), Plotly w Atlasie, kod Python/Julia, regresje.
- A5: stabilizacja do zera usterek; niezależny audyt kontrolny na tym samym blobie.
- A6: CI dla źródła, rzeczywisty PDF (liczba stron, spis treści, render, odsyłacze, log), aplikacja. PASS starego źródła nie jest PASS nowego. Jeżeli CI anulowany, odnotować.
- A7: aktualizacja rejestru. Nie otwierać ponownie zamkniętych audytów bez konkretnej usterki lub zmiany; nie oznaczać całej książki jako stabilnej na podstawie jednego rozdziału.

**Minimalny rekord audytu do uzupełnienia po każdym przebiegu:**

```yaml
book_id: ...
chapter_id: ...
path: ...
source_blob: ...
scope: ...
semantic_status: nieustalony
audit_reports: []
open_issues: []
control_report: null
ci_run: null
ci_status: nieustalony
pdf_artifact: null
pdf_pages: null
visual_review: nieustalony
lean_status: nieustalony
next_action: ...
```

Indeks JSON zawiera wszystkie aktywne pliki z blobami w migawce i ścieżki raportów wykrytych po nazwach. Kandydat na raport nie jest dowodem jego zakresu. Status rozdziału ma być ustawiany dopiero po odczytaniu raportu, zgodności blobu i właściwych bramek. Dla starszych skryptów z inną konwencją raportowania odtworzyć mapę, nie zmyślać danych.

## 8. Najbliższe konkretne zadania

- [ ] AM II: audyt restrukturyzacji (katalog, kolejność Atlasu, tekstowe numery, odsyłacze, testy, PDF), domknąć AM2-33.
- [ ] AM II: formy/strumień, Stokes, pozostałe uzupełnienia, końcowy audyt.
- [ ] AM I: inwentaryzacja 36–43, wydzielenie BV/AC, klasyczna całka Lebesgue'a w R, przeniesienie rozszerzeń dopiero po działającym celu.
- [ ] RTPC: mapa źródło–cel–etykiety, rejestracja i audyty migracji AM I, AF, AM II, ME.
- [ ] FSG: sprawdzić aktualność kandydata i migrację AF14–15 bez zerwania AM II.
- [ ] Uzupełnić rejestr per rozdział dla wszystkich książek, poczynając od aktywnych wątków; wykorzystać już wykonane audyty.
- [ ] Przygotować mapy pokrycia i zależności AZ I–II, GK, RZUD, GAZ I–II, AN i PA; nie tworzyć pustych skryptów.
- [ ] Przygotować szczegółową mapę rozdzielenia DG/TD/DG4/TD4, z inwentaryzacją GT/AT/RRC i audytów źródłowych.
- [ ] AF: teoria operatorów i ALG: pogłębienie geometrii algebraicznej — audyty pokrycia i kolejność rozwoju.
- [ ] AP/ANP: audyt pokrycia AA/ALG/CAT, mapa kanonicznych etykiet i program samodzielnych skryptów.
- [ ] ORB (szczególny priorytet użytkownika): inwentaryzacja GT24, CAT38, DG, AT i źródeł dotyczących działań grup, geometria lokalna i globalna, grupoidy, przykłady, plan dowodów.
- [ ] GNP: audyt pokrycia AF31–33, CAT44, AT i ANP; ustalić zależności operatorowe, homologiczne i geometryczne.
- [ ] GLR/GSK/GM/TG3/OS: sporządzić szczegółowe mapy źródło–cel–etykiety, odtworzyć statusy audytów, rozdzielić moduły podstawowe od specjalistycznych; wykonać M22–M26 dopiero po stabilizacji celu.
- [ ] Cross-check właścicieli tematów przed każdym nowym rozdziałem. Zmieniać plan po decyzji użytkownika, nie traktować propozycji P2/P3 jako nakazu implementacji.

## 9. Dokumenty lokalne i techniczne

Niniejszy plan ma pierwszeństwo przy sprzecznościach zakresu, plany lokalne pozostają szczegółowymi listami roboczymi. [AM I](plan_analizy_matematycznej_i.md), [AM II](plan_analizy_matematycznej_ii.md), [AA](plan_algebry_abstrakcyjnej_aa43_plus.md), [LA](plan_algebry_liniowej.md), [ALG](plan_geometrii_algebraicznej.md), [TO](plan_topologii_ogolnej.md), [DT](plan_uzupelnien_teorii_dystrybucji_fourier.md), [LTM/MOD](plan_rozdzielenia_logiki_i_teorii_modeli.md), [NL](plan_logiki_niestandardowej.md), [MM](plan_metamatematyki_i_teorii_obliczalnosci.md), [graf odsyłaczy](plan_globalnego_grafu_odsylaczy.md), [Atlas](../../application/docs/ATLAS_DEVELOPMENT_ROADMAP.md), [Lean](../../application/docs/LEAN_FORMALIZATION_PLAN.md).


### AM I — rozpoczęcie uzupełnienia całki Lebesgue’a (29.11.2026)
Dodano zakres AM1-44: miara na prostej, mierzalność, konstrukcja całki, twierdzenia graniczne, porównanie Riemann/Lebesgue i absolutna ciągłość. Stabilne ID 44 umieszczono po AM1-29 w książce i katalogu. ME zachowuje ogólną konstrukcję miary; AM2-26 pozostaje wersją wielowymiarową. Pozostałe rozszerzenia (zamiana zmiennych, całki parametryczne, całkowanie przez części, L1, pełna kontrola BV/AC) oraz CI, wizualny PDF i niezależny audyt pozostają otwarte. Nie usunięto AM1-36–43.

AM1-44: uzupełniono regularność miary, zamianę zmiennych, całkowanie przez części i całki zależne od parametru. Decyzja użytkownika: bez powielania BV/AC i L1, jedynie pomost FTC oraz odsyłacze do istniejącej teorii. Audyt i CI pozostają otwarte.


### Globalny audyt notacji miary Lebesgue'a (29.11.2026)
- Konwencja: $\lambda_n$, $\lambda_n^*$, $\lambda_n^B$, $\mathcal L_n$ oraz $\mathrm d\lambda_n(x)$; zapis Riemanna, całek cechowanych, Stieltjesa, całek stochastycznych, miary Haara i form pozostaje zależny od znaczenia matematycznego.
- Wprowadzono poprawki m.in. w DG-11, AT-20, AF-16, PDE-17–19, DT-45, współdzielonym dowodzie dla operatora maksymalnego, ME-17 i ME-23, AM1-42–43 oraz RP3-01/02/04/06/09/15. W RP3-02 i RP3-04 doprecyzowano borelowską miarę czasu w produkcie na borelowskim sigma-ciele.
- Skaner: `tools/check_lebesgue_notation.py`; kontrola w CI Polish mathematical terminology. Ostatni potwierdzony wynik dla SHA b05c87cd9082937786f33110185ff71b98ce18e0: 728 plików, 0 jednoznacznych błędów, 85 kandydatów do kontroli, 6/6 testów. [Log CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46270887566).
- Kandydatów z tego przebiegu porównano z kontekstem źródłowym; obejmują między innymi całki Riemanna, KH, McShane'a, Stieltjesa, całki względem innych miar, formy, całki Itô oraz przestrzeń konkretnych funkcji całkowalnych. Ostrzeżenia nie są liczbą błędów i nie należy ich usuwać przez mechaniczną zamianę symboli. Skaner jest heurystyczny; nie jest dowodem spójności wszystkich wzorów.
- Otwarte: walidacja najnowszego SHA, kontrola PDF, niezależny audyt kontrolny i kontrola nowych rozdziałów/migracji, w tym przyszłego RTPC. Nie oznaczono rozdziałów jako w pełni zaudytowanych na podstawie samej notacji.

### 29.11.2026 — aktualizacja decyzji M03: pełna migracja TM-30 i TM-32

Nowsza decyzja użytkownika zastępuje wcześniejszy podział ME30/ME32: cała teoria miar wektorowych, RNP i Daniella–Stone’a ma właściciela RTPC. Docelowo TM liczy 30 rozdziałów, RTPC 34. TM-32 → RTPC-13 zapisano w commicie `837a9e0eb1024e169b1457083a2a63002b38ed30`; odbiór końcowy pozostaje otwarty. TM-30: podstawy miar wektorowych i półwariacja → RTPC-27, Bochner → RTPC-22, Birkhoff → RTPC-23 oraz porównania w RTPC-27, RNP i różniczkowanie → RTPC-28. Zachować wszystkie historyczne etykiety, pełne dowody i przykłady, w tym alternatywne konstrukcje, jeżeli nie są równoważnymi powtórzeniami.

Checkpoint RTPC-27: commit `640b1e74f9de0e9176657841d97a271677b2c0e6`, blob `fd7223489d259bcdbb5f58b8d779c278be74e8a3`: dodano lemat o bezwzględnej ciągłości wariacji, konstrukcję miary o stałym kierunku oraz dokładny wzór półwariacji na dowolnym podzbiorze N. Kontrola lokalnej unikalności etykiet i bilansu środowisk lemat/przykład/dowód zaliczona; audyty 2+1, CI, PDF i globalne odsyłacze otwarte. Historyczne etykiety nadal w aktywnym TM-30; źródła nie usuwać przed walidacją i przełączeniem aliasów. Następne: RTPC-22/23/27/28, w szczególności pełne pokrycie dowodu RNP, mapowanie historycznych etykiet i aktualizacja rejestrów audytów. Gałąź robocza: `rtpc-tm30-tm32-migracja`.

Checkpoint RTPC-22: commit `14d152e6c5ea2b08ce7a0ef09b04ce41e2e011b6`, blob `58e3e11aa522fabcaf615d68f84257e6ec085b56`. Ujednolicono definicję całki Bochnera dla dowolnej miary, w tym niezupełnej i nie-σ-skończonej, oraz rozpisano dowód liniowości i ograniczoności operatora całkowania po dowolnym zbiorze mierzalnym. Kandydaci mapowania: ME-30::sec:bochner-30 → RTPC-22::rtpc:sec:bochner-arbitrary-measure; def:bochner-30 → rtpc:def:bochner-arbitrary-measure; thm:bochner-basic-30 → rtpc:thm:bochner-arbitrary-measure; thm:variation-density-30 → rtpc:cor:bochner-arbitrary-variation; lem:bochner-differentiation-30 → RTPC-28 (do uzgodnienia). Etykiety źródłowe pozostają aktywne do końcowego przełączenia. Lokalna unikalność etykiet i bilans środowisk sprawdzone; audyty 2+1, CI, PDF i rejestr szczegółowości otwarte. Kolejny etap RTPC-23.

Checkpoint RTPC-23: commit `a884edb20ddd2499a1506202941b2d8844169b36`, blob `13b756e9755b940307339ad18bbab9e9db7d63b0`. Przeniesiono kryterium Cauchy’ego dla zbieżności bezwarunkowej, addytywność sum podszeregów oraz szczegóły obu przykładów całki Birkhoffa na dowolnych zbiorach mierzalnych. Pozostałe twierdzenia sekcji Birkhoffa TM-30 mają odpowiedniki: RTPC-23 (def:birkhoff15b, def:birkhoff-sum-set15b, lem:birkhoff-refinement15b, eq:birkhoff-uniform-tail15b, thm:birkhoff-convex15b, thm:birkhoff-basic15b, thm:bochner-implies-birkhoff15b, thm:birkhoff-limit15b, cor:birkhoff-dct15b, ex:birkhoff-not-bochner15b, rtpc:ex:birkhoff-not-strong); RTPC-27 (thm:birkhoff-vector-measure15b, thm:birkhoff-hierarchy15b, cor:birkhoff-strong-pettis15b, prop:birkhoff-seminorm15b, thm:birkhoff-multipliers15b, ex:pettis-not-birkhoff15b, ex:birkhoff-q-incomplete15b). Zachować źródło TM-30 do końcowego mapowania aliasów, audytów 2+1, CI i PDF. Kontrola lokalnych etykiet i bilansu środowisk zaliczona. Kolejny etap RTPC-28: RNP, w tym alternatywne dowody i lematy pomocnicze.

Checkpoint RTPC-28 (część 1): commity `37131164d9d3b5ec11fa8acd434850e19e15f692` i `98a2bebddc63085cdecc20452a35de0bee0e4d1b`, aktualny blob `1a2b9929fa113ffc7eff282faadbbbe3bc00b554`. Przeniesiono i rozpisano jednoznaczność gęstości Bochnera (`rtpc:lem:rnp-density-unique`), kryterium skończonych podziałów (`lem:rnp-partition-30` → `rtpc:lem:rnp-partition`), kontraktywność uśrednień i kontrprzykład L1 (`ex:L1-no-RNP-30` → `rtpc:ex:L1-no-RNP`). Lokalna kontrola etykiet i bilansu sprawdzanych środowisk zaliczona. Nadal otwarte: lemat o mierze bezatomowej, alternatywny dowód charakteryzacji RNP i dowód Hilbertowski przez słabą zwartość, most do geometrii BV, uzgodnienie pozostałych etykiet, rejestry audytów, audyty 2+1, CI i PDF. TM-30 pozostaje aktywny. Nie zaliczać tej części jako pełnego audytu rozdziału.

Checkpoint RTPC-28 (część 2): commity `7d660ba1c9b2dd2ac37e1da4d5f3ef00fc68b020` i `cfb338a5bb177ae31852b80b791ef2bef2c0ad1c`, blob `2476845645370097e29b9b64f51ad68951752733`. Przeniesiono lemat dzielenia miary bezatomowej, alternatywny dowód implikacji charakteryzacji RNP przez redukcję do części bezatomowej, alternatywny dowód RNP Hilberta przez słabą zwartość, lemat FTC dla krzywych Lipschitza, wniosek o reprezentacji oraz przykład polarnego rozkładu gradientu BV. Mapowania kandydackie: lem:nonatomic-divisibility-30 → rtpc:lem:nonatomic-divisibility; lem:FTC-Banach-30 → rtpc:lem:FTC-Lipschitz-Banach; eq:rnp-partition-jumps-30 → rtpc:eq:rnp-partition-jumps; eq:rnp-interval-average-30 → rtpc:eq:rnp-interval-average; idx:30:wniosek:15 → rtpc:cor:rnp-lipschitz-representation; thm:rnp-lipschitz-equiv-30 → thm:rnp-lipschitz15b; thm:hilbert-rnp-30 → thm:rnp-hilbert15b. Kontrola statyczna etykiet i środowisk zaliczona. Następny krok: pełna tabela pokrycia wszystkich etykiet TM-30 i TM-32, kontrola treści bez etykiet i odsyłaczy; bez dalszej rozbudowy zakresu. Następnie audyty 2+1, atomowe przełączenie źródeł i aliasów, aktualizacja rejestrów, CI/PDF i integracja z iteracją 6. Nie potwierdzono jeszcze kompilacji.

### RTPC — macierz migracji TM-30 i TM-32 (kandydat do przełączenia)

Stan źródeł: `d83453466e50bc5757d9c341a8be4695dd2da6f3`. Sprawdzono programowo 47/47 etykiet ME-30 oraz 28/28 etykiet historycznego ME-32 (źródło `f9dcf023ac980ec7cd8b92e16ff53622877a4604`). Każda etykieta docelowa występuje w konkretnym pliku docelowym. ME-32 ma już aktywne aliasy; poniższej tabeli ME-30 jeszcze nie aktywowano, ponieważ rozdział źródłowy nadal istnieje. Pokrycie etykiet nie oznacza zaliczenia audytów matematycznych, CI ani PDF. Dla ex:basic-vector-measures-30 drugi składnik przykładu zachowany w twierdzeniu rtpc:cor:bochner-arbitrary-variation; dla thm:birkhoff-pettis-30 skalarna równoważność dodatkowo w thm:birkhoff-scalar-lebesgue15b. Przykład nieskończonej wariacji dodatkowo w RTPC-27.

| Etykieta ME-30 | Dokument docelowy | Etykieta docelowa |
|---|---|---|
| `ch:vector-measures-30` | RTPC-27 | `rtpc:ch:vector-measures-comparison` |
| `sec:vector-intro-30` | RTPC-27 | `rtpc:sec:vector-intro` |
| `def:vector-measure-30` | RTPC-27 | `def:vector-measure15b` |
| `ex:basic-vector-measures-30` | RTPC-27 | `rtpc:ex:constant-direction-vector-measure` |
| `sec:vector-variation-30` | RTPC-27 | `rtpc:sec:vector-variation` |
| `def:vector-variation-30` | RTPC-27 | `def:vector-variation15b` |
| `thm:vector-variation-measure-30` | RTPC-27 | `prop:variation-measure15b` |
| `ex:semivariation-not-variation-30` | RTPC-27 | `rtpc:ex:ell2-exact-semivariation` |
| `lem:vector-variation-ac-30` | RTPC-27 | `rtpc:lem:vector-variation-ac` |
| `sec:bochner-30` | RTPC-22 | `rtpc:sec:bochner-arbitrary-measure` |
| `def:bochner-30` | RTPC-22 | `rtpc:def:bochner-arbitrary-measure` |
| `thm:bochner-basic-30` | RTPC-22 | `rtpc:thm:bochner-arbitrary-measure` |
| `thm:variation-density-30` | RTPC-22 | `rtpc:cor:bochner-arbitrary-variation` |
| `lem:bochner-differentiation-30` | RTPC-28 | `thm:bochner-lebesgue-differentiation15b` |
| `sec:birkhoff-30` | RTPC-23 | `sec:birkhoff15b` |
| `def:birkhoff-30` | RTPC-23 | `def:birkhoff15b` |
| `thm:birkhoff-basic-30` | RTPC-23 | `thm:birkhoff-basic15b` |
| `thm:birkhoff-measure-30` | RTPC-27 | `thm:birkhoff-vector-measure15b` |
| `thm:bochner-birkhoff-30` | RTPC-23 | `thm:bochner-implies-birkhoff15b` |
| `thm:birkhoff-pettis-30` | RTPC-27 | `thm:birkhoff-hierarchy15b` |
| `ex:birkhoff-infinite-variation-30` | RTPC-23 | `ex:birkhoff-not-bochner15b` |
| `ex:birkhoff-not-strong-30` | RTPC-23 | `rtpc:ex:birkhoff-not-strong` |
| `def:birkhoff-sum-set-30` | RTPC-23 | `def:birkhoff-sum-set15b` |
| `lem:birkhoff-refinement-30` | RTPC-23 | `lem:birkhoff-refinement15b` |
| `eq:birkhoff-uniform-tail-30` | RTPC-23 | `eq:birkhoff-uniform-tail15b` |
| `thm:birkhoff-convex-30` | RTPC-23 | `thm:birkhoff-convex15b` |
| `thm:birkhoff-limit-30` | RTPC-23 | `thm:birkhoff-limit15b` |
| `cor:birkhoff-dct-30` | RTPC-23 | `cor:birkhoff-dct15b` |
| `thm:birkhoff-strong-pettis-30` | RTPC-27 | `cor:birkhoff-strong-pettis15b` |
| `thm:birkhoff-seminorm-30` | RTPC-27 | `prop:birkhoff-seminorm15b` |
| `thm:birkhoff-multipliers-30` | RTPC-27 | `thm:birkhoff-multipliers15b` |
| `ex:pettis-not-birkhoff-30` | RTPC-27 | `ex:pettis-not-birkhoff15b` |
| `ex:birkhoff-q-incomplete-30` | RTPC-27 | `ex:birkhoff-q-incomplete15b` |
| `sec:rnp-30` | RTPC-28 | `rtpc:sec:rnp` |
| `def:RNP-30` | RTPC-28 | `def:rnp15b` |
| `eq:RNP-30` | RTPC-28 | `rtpc:eq:rnp-density` |
| `lem:rnp-partition-30` | RTPC-28 | `rtpc:lem:rnp-partition` |
| `lem:FTC-Banach-30` | RTPC-28 | `rtpc:lem:FTC-Lipschitz-Banach` |
| `lem:nonatomic-divisibility-30` | RTPC-28 | `rtpc:lem:nonatomic-divisibility` |
| `thm:rnp-lipschitz-equiv-30` | RTPC-28 | `thm:rnp-lipschitz15b` |
| `eq:rnp-partition-jumps-30` | RTPC-28 | `rtpc:eq:rnp-partition-jumps` |
| `eq:rnp-interval-average-30` | RTPC-28 | `rtpc:eq:rnp-interval-average` |
| `sec:rnp-examples-30` | RTPC-28 | `rtpc:sec:rnp-examples` |
| `thm:hilbert-rnp-30` | RTPC-28 | `thm:rnp-hilbert15b` |
| `ex:L1-no-RNP-30` | RTPC-28 | `rtpc:ex:L1-no-RNP` |
| `sec:vector-applications-30` | RTPC-28 | `rtpc:sec:vector-applications` |
| `idx:30:wniosek:15` | RTPC-28 | `rtpc:cor:rnp-lipschitz-representation` |

Następny krok: kontrola materiału bez etykiet i pierwszy audyt merytoryczny migracji; następnie finalna stabilizacja, przełączenie źródła i aliasów, walidacja globalna.

Audyt zamykający migrację, przebieg 1 (część TM-30, kontrola treści nieetykietowanych i wybranych dowodów): commity `4c6ddf786d3e0e8ab07e5cc993f7cc40f7f750b1` (RTPC-28: przeniesienie dowodu braku jednostronnej pochodnej w C([0,1]), uwaga Rademacher–RNP) oraz `480f37353bd4d23d3140ea89a9113c7f806a4d66` (RTPC-27: doprecyzowanie przestrzeni X i zastąpienie powtórzonego rachunku półwariacji odsyłaczem do pełnego dowodu). Spośród czterech nieetykietowanych środowisk merytorycznych TM-30 przykład skończenie wymiarowy ma odpowiednik w dowodzie RNP Hilberta i izomorfizmu ze skończenie wymiarową przestrzenią Hilberta; pozostałe trzy są zachowane w RTPC-28, w tym BV. Kontrola lokalnych etykiet zaliczona. Ten przebieg wykrył braki, więc nie jest czystym audytem i nie zalicza wymogu 2+1. Kolejne: audyt pozostałej treści TM-30 i TM-32, w szczególności dowodów i odsyłaczy; dopiero po stabilizacji audyty kontrolne. Nie uruchomiono CI ani PDF.

Audyt zamykający, przebieg I — TM-32/RTPC-13: przed poprawkami porównano programowo 52 środowiska źródłowe (definicje, twierdzenia, lematy, przykłady, uwagi, dowody i wnioski), 51 identycznych w RTPC-13; jeden dowód rozszerzenia ciągłego zastąpiono odesłaniem do pełnego ogólnego dowodu uzupełnienia w normie Daniella i zachowanym rachunkiem normy/dodatniości. Wszystkie 8 środowisk bez etykiet zachowane; 28/28 etykiet źródłowych pozostaje w RTPC-13. Commit `69d382362be2e9fb2eb8444da52b553238cff16b`, blob `7b48aeeb58ab5c2f2137cf32728d7ef105531d3e`: rozbudowano dwa przykłady (krata funkcji ciągłych i wielomiany, funkcjonał granicy na c), dodano ich etykiety, dwa samoodsyłacze atlasowe zastąpiono lokalnymi ref. Statyczna kontrola unikalności etykiet i bilansu sprawdzanych środowisk PASS. Nie jest to pełny czysty audyt merytoryczny: weryfikacja wszystkich hipotez i odsyłaczy oraz audyty stabilizacyjne 2+1 pozostają otwarte. CI/PDF nie uruchamiano. Kolejny krok: kontrola dowodów i hipotez w nowo przeniesionym materiale RTPC-22/23/27/28, bez rozszerzania zakresu.

Audyt zamykający, przebieg I — RTPC-22/23: commit `3fe752e5e12133b594cdf90c28107ab3cbaafc09` (norma L1 dla dowolnej miary, mierzalność zbioru zbieżności, szczegółowe kryterium Cauchy'ego całek przybliżeń i niezależność granicy, mierzalni reprezentanci w dowodzie zupełności, skończona addytywność miary generowanej przez całkę); commit `0238cdfeb1e836c5d534d94d0568bd083a4bc2af` (jawna hipoteza przestrzeni Banacha, brak założenia mierzalności w definicji Birkhoffa, uściślenie kwantyfikacji i wykorzystanie lematu o podszeregach). Kontrole unikalności etykiet i bilansu sprawdzanych środowisk PASS. Przebieg naprawczy, nie zalicza czystego audytu. Następny krok: RTPC-27/28, kontrola nowego materiału o miarach wektorowych i RNP, następnie przełączenie źródła i aliasów po wymaganych audytach. CI/PDF nie uruchamiano.

Audyt zamykający, przebieg I — RTPC-27/28 wykonane łącznie: commit `f0ce45a12492f2225a34bff936969bab1ef8934d` (jawne hipotezy miary i przestrzeni Banacha oraz ograniczenia normy funkcjonału w dowodzie półwariacji), commit `2bfa1f5c7e67e16872cc0775653679c012680991` (jednoznaczność RNP, mierzalni reprezentanci, skierowanie podziałów, przejście do granicy, definicja bezatomowości, szczegółowa zmiana miary). Kontrola lokalnych etykiet i bilansu sprawdzanych środowisk PASS. Zakończono zaplanowany pierwszy przebieg naprawczy w pięciu rozdziałach docelowych RTPC-13/22/23/27/28. Nie jest to zaliczenie pełnego czystego audytu: licznik 0/2+0/1. Kolejny krok: kontrola spójności całej migracji na aktualnym stanie (pierwszy czysty audyt, jeśli bez usterek), a następnie drugi i kontrolny, przełączenie źródła i aliasów, rejestry oraz CI/PDF. CI i PDF jeszcze nie uruchomiono.

Przebieg stabilizacyjny na stanie `43e0de9973f99557fab5f84a1df1c6b367eaa5a8`: kontrola spójności źródłowej pięciu rozdziałów docelowych (13/22/23/27/28), poprawne zagnieżdżenie środowisk, unikalność 283 etykiet w 11 rozdziałach, wszystkie aktywne sprawdzane lokalne odsyłacze mają cele (dodatkowy cel def:weak-curve-derivative14 w RTPC-17, sec:wariacyjny16 wyłącznie w komentarzu). Zweryfikowano 13 zewnętrznych kwalifikowanych odsyłaczy do TM i 11 importów etykiet TM. Ponownie odczytano macierz: 47/47 ME-30 ma istniejący cel, 28/28 ME-32 ma istniejący cel aktywnego aliasu; ME-30 aliasy nadal nieaktywne. Kontrola wybranych krytycznych dowodów: Daniell–Stone bez jedynki, gęstość Lp, zgodność RS/LS, kryterium wypukłe Birkhoffa, skalaryzacja i twierdzenie graniczne, część bezatomowa i słaba zwartość w RNP — brak nowo wykrytych usterek w sprawdzonych fragmentach. Bez zmian merytorycznych w tej iteracji. Kontrola strukturalna PASS w określonym zakresie, nie stanowi samodzielnie pełnego niezależnego audytu matematycznego. Próba jednorazowego odczytu wszystkich 34 rozdziałów przekroczyła limit wywołań; pozostałych rozdziałów nie zaliczamy do pełnego skanu. Nie uruchomiono CI ani PDF. Kolejny krok: pełny audyt różnic migracyjnych w blokach oraz przygotowanie atomowego przełączenia TM-30; licznik pełnych czystych audytów pozostaje 0/2+0/1, dopóki nie zweryfikowano całego zakresu.

Przygotowanie przełączenia TM-30: commit `99d665b8877f9bc388fd6de76d5de186abf35d20` przenosi asercje historycznych testów `tools/tests/test_measure_theory_ch30.py` na kanoniczne źródła RTPC-22/23/27/28, zachowuje testy modeli skończonych i dodaje test pełnej macierzy 47 etykiet. 20 metod testowych; kontrola statyczna występowania sprawdzanych literałów, 47 celów etykiet, unikalności 145 etykiet czterech źródeł i zakazanej notacji — PASS. Testów Python nie wykonano. Do atomowego przełączenia nadal potrzebne: usunięcie TM-30 z książki i katalogu, rozstrzygnięcie numeracji pliku/identyfikatora pozostałego rozdziału o dżetach z zachowaniem kompatybilności ME-31, regeneracja indeksu i aktualizacja testów integralności i liczności, usunięcie starych powiązań w RTPC i pozostałych aktywnych źródłach, aktywacja 47 aliasów, aktualizacja rejestrów i kompilacja. Porównanie gałęzi z iteracją 6 w momencie kontroli: diverged, 29 commitów ahead i 78 behind, 17 plików w diff względem wspólnego przodka `cda443401ef365f253a63947ebfb49ba45aaf246`. Nie scalać na ślepo; zweryfikować zmiany współbieżne. Liczniki pełnych audytów nadal bez zmian; CI/PDF nie uruchomiono.

Przygotowanie przełączenia, część odsyłaczowa: skan wszystkich 30 pozostających rozdziałów TM (1–29, 31) względem 47 etykiet TM-30 wykrył trzy bezpośrednie odsyłacze (TM-28: jeden, TM-29: dwa). Przekierowano je do kanonicznych wyników RTPC-27/28, także opis rozkładu polarnego. Commity `cd82c90a495e76317f7560a8f585e2e3f2a43c7b`, `015d251051a9799860f5ff9609e4a3ce23ff5c2d`. Usunięto osiem powiązań kwalifikowanych do ME-30 w RTPC-22/23/27/28 (commity `effe04de25e7162d371c5a212c7363888c119150`, `c38939e8c8e2eba424d1e6bf30cc9b56a5a50fdd`, `88d6963cfbaa29994dedd05cc25e5f737818cf45`, `7c6f51848fa464474c51feecb22548eec95c0a5b`), zastępując je właściwymi lokalnymi celami lub usuwając tautologiczne powiązania. Zgodnie z AGENTS.md nie wycofano jeszcze aktywnego TM-30 ani nie aktywowano aliasów. Następny krok: kandydat technicznego przełączenia, zachowanie stabilnej ścieżki i identyfikatora ME-31 (numer wyświetlany może wynosić 30; zweryfikować generator ID), indeks, katalog, testy i rejestry po zatwierdzeniu. Snapshot global_library_inventory.json pozostawiony bez zmiany, nie udaje aktualnego skanu. Pełne audyty i CI/PDF pozostają otwarte.

### Kandydat techniczny przełączenia TM-30

Gałąź `rtpc-tm30-cutover-validation`, stan bazowy `2ab2bc52f1969f50670e7c58b65ee0d65265f762`. Wyłącznie kandydat do walidacji, bez wycofania źródła na gałęzi migracyjnej ani iteracji 6. Usunięcie TM-30 z książki i katalogu, 28 wpisów indeksu, aktywacja 47 aliasów, aktualizacja testów liczności (30 rozdziałów + 2 suplementy) i rejestru przykładów TM (usunięcie nieaktywnych 30/32, bez zmiany statusów pozostałych). Stabilna ścieżka rozdziału dżetów 31 pozostaje; numer PDF wynika z kolejności i wynosi 30. Wymaga potwierdzenia identyfikatora aplikacji. Globalny rejestr szczegółowości oraz snapshot inwentarza wymagają osobnego uzgodnienia z aktualną iteracją 6; nie zmieniamy historycznego snapshotu. Bez zaliczenia audytów 2+1 lub CI/PDF.

Walidacja kandydata po przełączeniu: odczyt 30 rozdziałów TM wykazał 735 etykiet w dwóch blokach i 506 oczekiwanych wpisów indeksowych. Brakujący wpis wniosku `cor:BV-directional-translation-29` uzupełniono (`bd174ae401dd5ac432764ba6047ee31b82417d87`); liczność indeksu 506. Kod `module_id` wyznacza stabilne ME-31 z nazwy pliku, nie kolejności w PDF. Dodano regresję stabilnego ID, 47 aliasów ME-30, aliasu ME-32 i braku starego źródła (`ebca6d47739927dcd687ab68029fb40e7215d5dc`). Uruchomienie techniczne: osobny workflow regresji ograniczony do gałęzi kandydata; nie zastępuje docelowego CI/PDF i nie należy go przenosić do iteracji 6. Wynik wykonania niepotwierdzony. Audyty 2+1 nadal otwarte.
