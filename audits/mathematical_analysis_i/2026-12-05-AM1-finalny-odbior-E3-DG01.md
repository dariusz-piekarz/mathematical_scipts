# AM1 — końcowy odbiór E3 i DG-01 aktualnego wydania

05.12.2026. Podstawa techniczna 65bc79c5b5f884de306f90c45801f17f7250163a; stan gałęzi przy zapisie 822cd9c34d7edb5d574dd2f1d23c22790c70a241. Wszystkie 37 aktywnych źródeł AM1 identyczne z wersją CI; wszystkie aktualne bloby zgodne z inwentarzem. 29 rozdziałów zachowuje udokumentowane E3/DG-01 na identycznych blobach. Osiem zmienionych rozdziałów przyjęto po połączeniu dotychczasowych audytów z udokumentowanym odbiorem dodanych bloków oraz celowanym uzgodnieniem integracji. Nie wykonywano ponownie pełnych audytów. Przeglądy sceptyczne były osobnymi odczytami tego samego audytora.

## Materiał i dowody pokrycia

| Rozdział | Blob | E3 | DG-01 | Jawne bloki przykładów |
|---|---|---|---|---:|
| AM1-09 | `448446410d5cd31bcf3dd46ed52cbad84ad88065` | E2 → E3 | in_progress → verified | 13 |
| AM1-18 | `d7729f36ef223841b960698843b81bd1262d8693` | E2 → E3 | in_progress → verified | 10 |
| AM1-19 | `86d78d009448c7fd734a7bd1c85c22112aa5c95a` | E0 → E3 | in_progress → verified | 1 |
| AM1-22 | `e9a72dcd38f3bbfc8cbead917d136d2fdcf82277` | E2 → E3 | in_progress → verified | 9 |
| AM1-30 | `06837c07030ae431fb3a766e401654432057fb9e` | E2 → E3 | in_progress → verified | 10 |
| AM1-31 | `e354404a7e6fd88b47c7c44144361393a00419d8` | E2 → E3 | in_progress → verified | 12 |
| AM1-33 | `34cf004e79f95367e2dede975ae88e464025457a` | E2 → E3 | in_progress → verified | 5 |
| AM1-35 | `ac83f1c013bfc810e5fd4df94eadf6b19236d7f4` | E2 → E3 | in_progress → verified | 2 |

Liczba jawnych bloków przykładów nie zastępuje pokrycia rachunków śródtekstowych. Podstawy:
- AM1-09: wcześniejsze pełne E3 i 2+1, 8 przykładów; pięć dodatkowych przykładów w odebranej sekcji kryteriów. Raporty 2026-12-05-AM1-09-kryteria-stabilizacja-01.md, -02.md, -odbior-sceptyczny.md, -integracja.md; późniejsza zapowiedź Bertranda bez zmiany dowodów.
- AM1-18: 2026-12-05-AM1-szeregi-funkcyjne-potwierdzenie-E3-DG01.md (8 przykładów i treści śródtekstowe, 2+1), oraz 2026-12-05-AM1-szeregi-aproksymacja-stabilizacja.md (2 przykłady Bernsteina i 4 dowody). Włączenie identycznych bloków potwierdzone w -integracja-etap-1.md.
- AM1-19: wcześniejszy pełny odczyt funkcji elementarnych, 2026-12-04-AM1-18-koncowa-stabilizacja.md, 2026-12-04-AM1-18-pierwiastki-potwierdzenie.md (nowy przykład i zachowanie uprzednich zastosowań śródtekstowych); 2026-12-05-AM1-szeregi-funkcyjne-potwierdzenie-E3-DG01.md (powiązania exp/sin/cos); 2026-12-05-AM1-19-bertrand-integracja.md (2+1); 2026-12-05-AM1-19-rysunki-funkcji-elementarnych.md (1647 współrzędnych) oraz 2026-12-05-AM1-odbior-PDF-rysunki.md (wyłącznie odwracalna korekta składu). 11 rysunków sprawdzonych w aktualnym PDF.
- AM1-22/30/33: poprzednie pełne audyty i techniczne odbiory; 2026-12-05-AM1-szeregi-aproksymacja-stabilizacja.md, -integracja-etap-1.md, -naprawa-CI-i-odwolania.md. Liczby jawnych przykładów 9/10/5; przeniesiony ruchomy pik ma jeden kanoniczny blok w AM1-30. Terminologiczna zmiana w AM1-30 nie zmienia matematyki.
- AM1-31: wcześniejsze 9 przykładów i 6 dowodów; 2026-12-05-AM1-31-euler-maclaurin-audyt-integracja.md, 3 dodatkowe przykłady, 2 dowody oraz uzasadnienia śródtekstowe.
- AM1-35: wcześniejszy pełny audyt obejmujący rachunki śródtekstowe; 2026-12-05-AM1-35-laplace-stirling-audyt-integracja.md, 2 nowe jawne przykłady, 2 dowody; 2026-12-05-AM1-integralnosc-nowych-fragmentow.md, osobne sprawdzenie ośmiu zmienionych zastosowań twierdzeń o szeregach, bez koniecznych poprawek.

Celowany raport integralności 2026-12-05-AM1-integralnosc-nowych-fragmentow.md potwierdza rozmieszczenie i jawne zależności zmienionych bloków. Korekta składu AM1-19 jest odwracalna znak w znak do poprzedniego źródła, nie zmienia znaczenia.

## Dowody techniczne
- CI AM1 47515894189, job 145661237556: regresje, kompilacja, artefakty PASS. Bramka notacyjna 47515894206 i terminologia 47515894176 PASS.
- Artefakt aktualnego PDF 15930792326, 317 stron. W poprzednim kroku pobrano rzeczywisty PDF i wykonano celowaną kontrolę nowych bloków; po wykryciu trzech rozdzielonych podpisów dokonano korekty. W aktualnym PDF obejrzano 11 par rysunek/podpis AM1-19 i 16 zmienionych stron; pozostałe 301 stron miało identyczny obraz w zastosowanej rozdzielczości względem artefaktu 15929904009. Wykorzystano poprzednią kontrolę zmienionego zakresu oraz udokumentowane historyczne odbiory niezmienionej treści, nie deklaruje się nowego pełnego odczytu wszystkich 317 stron.
- CI aplikacji 47515894207: job reader-ui 145662688940 PASS; oba testy test_am1_interactive_figure PASS w logu 145662688698. Pełny workflow FAIL (3 regresje AT/porównania skryptów, m.in. tensorowanie), nie jest zaliczony jako globalny PASS. RTPC/FSG 47515894192 FAIL na Check final seven PDFs, odrębna blokada. Nie zmieniano tych skryptów. Odbiór dotyczy AM1, nie całej biblioteki.

## Wynik
E3 i DG-01: 37/37, formalnie na aktualnych źródłach w rejestrach. Statusy 29 niezmienionych rozdziałów zachowane; 8 wpisów uaktualnionych, wcześniejsze dowody zachowane w historii i polach rejestrów. Nie zmieniano TeX ani aplikacji. Globalny audyt spójności AM1, obejmujący pełny graf zależności i pozostałe powiązania z innymi skryptami, jest odrębnym etapem i pozostaje otwarty.
