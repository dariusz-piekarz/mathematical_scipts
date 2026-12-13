# AP-10 — pojedyncza rewalidacja odziedziczonego materiału i druga stabilizacja (partia 05)

AP-owner; wejście 95f1620f6d532db1420bda636c183a75c4c39fbf, końcowy blob 4134c783ec1fc8079957603291266be0c2ebb671, commit 003b3c57317cd64cffd517afe637bba35d6bef9e. 712 wierszy, 19 etykiet, 12 dowodów, 2 przykłady. Zgodność 7/7 blobów zależności z part. 04, 21 różnych atlasref bez zmiany. Struktura środowisk i lokalne ref bez defektów statycznych. Nie uruchamiano CI ani nie zmieniano aktywnych źródeł. Zakres nowych dowodów Laskera–Noether znakowo identyczny z pierwszym odbiorem.

## Pojedynczy odczyt odziedziczonych jednostek (R3/S3 oddzielnie)

Historia AA-13 b3c5c6b, po naprawach 8745f0b, aktualny d86a7a1; ALG-04 ae439f8, aktualny f651403; ALG-17 6def4b4, aktualny afa5955. Dowody identyczności bloków przed adaptacją i historyczne M/E: part. 02–03. Rewalidacja dotyczy kompletności i zachowania treści twierdzeń; nie jest nowym E3/DG-01 ani powtarzaniem obliczeń. Tabela obejmuje końcowy blob.

| Jednostka (etykieta) | Wiersze | R3 | S3 | Uzasadnienie odczytu |
|---|---:|---|---|---|
| aa:def:primary-ideal | 18–25 | PASS | PASS | Właściwy ideał, pierścień z 1, wszystkie a,b, dodatni wykładnik zależny od pary. |
| aa:lem:primary-radical-prime | 27–44 | PASS | PASS | Właściwość pierwiastnika i jawna implikacja a poza pierwiastnikiem => a^n poza Q; wykładnik nk. |
| aa:prz:primary-decomposition-explicit | 46–92 | PASS | PASS | Typ zmiennych i reprezentantów, obie inkluzje jądra, surjekcja przez wielomiany w x; niezerowy iloraz, pierwszy ideał jest pierwotny; rachunek historyczny zachowany. |
| tw:primary-kx | 94–154 | PASS | PASS | r=0,1 rozliczone odrębnie, CRT tylko r>=2, indukcja dla współmaksymalnych; ustalone i,a,b, właściwość generatora niejednostkowego i wykładnik e_i. |
| ga:lem:local-minimal-primes-finite | 258–300 | PASS | PASS | Zorn w rodzinie ograniczonej p (także pusty łańcuch), właściwe przecięcie, ACC kontrprzykładu, J=A pusto. |
| ga:lem:local-prime-avoidance | 302–330 | PASS | PASS | Pusta rodzina i x=0, redukcja do nieporównywalnych, jawne indeksy a_i,b_ij, modulo p_i pozostaje z_i. |
| ga:def:local-associated-prime | 348–364 | PASS | PASS | Pierwszość, v niezerowy, typ homomorfizmu i jego jądro, niezerowy obraz klasy 1. |
| ga:lem:local-max-annihilator | 366–386 | PASS | PASS | Niepusta rodzina przy M≠0, ACC daje maksymalny element, dowolny wybrany v, bv≠0. |
| ga:lem:local-ass-exact | 388–421 | PASS | PASS | L,N skończenie generowane, jawne utożsamienie przez iniekcję; dwa rozłączne przypadki Av∩L, typ a. |
| ga:thm:local-ass-finite | 423–459 | PASS | PASS | Ustalony M z kontekstu, indeksy 0..s i 1..s, izomorfizmy A-liniowe, przeciwobraz przez iloraz; s=0; ACC modułu. |
| ga:thm:local-zero-divisors-ass | 461–483 | PASS | PASS | Homomorfizm mnożenia, p stowarzyszony i v niezerowy, jądro skończenie generowane, przypadek M=0. |
| ga:thm:local-ass-localization | 485–535 | PASS | PASS | S multiplikatywny, 0 w S osobno; lokalizowane moduły skończenie generowane nad noetherowskim pierścieniem; q w Ass lokalizacji, kontrakcja pierwsza, wspólny mianownik z generatorów p. |
| ga:def:local-module-support | 537–559 | PASS | PASS | V, lokalizacja modułu, supremum długości łańcuchów, niepustość dla M≠0, wymiar M=0 celowo nieokreślony. |
| ga:lem:local-support-min-ass | 561–657 | PASS | PASS | M=0 osobno, skończona generacja i wspólny mianownik, homeomorfizm z właściwego ilorazu; V_C rozróżnia pierścień C, definicja nierozkładalnego zbioru domkniętego, domknięcie punktu, właściwość pierwiastnika i odwrócenie porządku; lokalizacja anihilatora przez wspólny mianownik, minimalność i Ass. |
| ga:ex:local-embedded-associated-prime | 659–711 | PASS | PASS | k, B, lokalizacja w maksymalnym ideale, noetherowskość, dokładność po lokalizacji ilorazu, baza jednomianów, niezerowość x po lokalizacji i dwa pierwsze. |

Tekst ciągły: w. 1–17 (kontekst, odsyłacze) R3/S3 PASS; w. 332–347 (kontekst A,M, anihilatory, przypadek M=0, własność ideału) R3/S3 PASS; nagłówki sekcji i łączniki bez odrębnych nowych twierdzeń. Nowe naprawy sprawdzono na odczytanym końcowym diffie, bez ponawiania rachunków historycznych. Pokrycie 15/15 odziedziczonych jednostek na obu osiach; E3/DG-01 techniczne otwarte.

## Druga stabilizacja nowej teorii
Sekcja Laskera–Noether znakowo identyczna z blobem 95f1620, drugi odczyt w. 156–256. 
- ap:def:irreducible-primary-decomposition (158–169): R3 PASS, S3 PASS; Q i I właściwe, kwantyfikacja rodzin i dodatnie r, brak nieuprawnionej jednoznaczności.
- ap:lem:irreducible-primary (171–210): R3 PASS, S3 PASS, stabilizacja 2 PASS. ACC dotyczy ideałów anihilatorów potęg w niezerowym ilorazie, nie potrzebuje stabilizacji całego ciągu od n dla zastosowania. Równość sąsiednich anihilatorów wystarcza do wyzerowania przecięcia (a) i (b^n); nierozkładalność z a≠0 wymusza b^n=0. Nie wymaga założenia, że b jest dzielnikiem zera niezależnie od ab=0. Pierwotność w R/Q równoważna wymaganej implikacji w R.
- ap:thm:lasker-noether (212–255): R3 PASS, S3 PASS, stabilizacja 2 PASS. Rodzina kontrprzykładów jest rodziną ideałów R, ACC daje element maksymalny w rodzinie, nie maksymalny ideał R. Oba większe ideały muszą być właściwe i nie należeć do rodziny; połączenie dwóch niepustych skończonych przecięć jest skończone. Pierwotność każdego nierozkładalnego przez poprzedni lemat. Pierścień zerowy pusto.
Nowa teoria 2/2 dowodów w obu stabilizacjach, 3/3 jednostki R3/S3. Odbiór sceptyczny pozostaje otwarty. Całość 18/18 formalnych jednostek lokalnie na obu osiach; formalne domknięcie DK-01 po sceptycznym odbiorze i potwierdzeniu zakresu migracji.

AP-09 #34 nadal niescalony, mergeable=false przy odczycie. Następnie wyłącznie sceptyczny odbiór nowej teorii, domknięcie lokalnego DK-01 i przygotowanie mapy migracji/odbiorców (w tym sekcyjna etykieta ALG-17). Bez powtarzania odebranych 15 jednostek, bez nowych przykładów i bez aktywacji przed centralnym odbiorem AP-09.
