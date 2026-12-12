# DA-01–04 — celowana naprawa R3/S3

Odczyt i naprawa miejsc z raportu 2026-12-08-DA-DK-01-statement-scan.md, na bazie 44a8325065dd67480d7dc83308131caf61981e76. Zakres 4 źródeł; nie jest to pełne DK-01. Wyłączny właściciel DA zgodnie z planem.

| Jednostka | R3 | S3 | Naprawa |
|---|---|---|---|
| DA-01 sekcja przestępnego dołączania i aa:lem:primitive-extension-constants | hipotezy doprecyzowane | defekt naprawiony | L/K, t∈L, D na K(t) |
| aa:lem:exponential-extension-constants | hipotezy doprecyzowane | defekt naprawiony | L/K, t∈L, h∈K, przedłużenie D |
| aa:def:elementary-differential-extension | warunki doprecyzowane | defekt naprawiony | wieża podciał różniczkowych, r, j, generator |
| aa:prz:derivative-algebraic-sqrt | kontekst doprecyzowany | defekt naprawiony | L/K, alpha, D |
| aa:prz:logarithmic-extension | kontekst doprecyzowany | defekt naprawiony | punkt niezerowy, ciało zarodków, derywacja |
| aa:prz:elementary-automorphisms | kontekst doprecyzowany | defekt naprawiony | osobny automorfizm M nad K |
| DA-02 da:st:differential-localization | bez zmiany tezy | defekt naprawiony | typy r,s,D i zanurzenie |
| da:ex:differential-ideal | bez zmiany rachunku | defekt naprawiony | R, q |
| DA-03 aa:def:liouville-polynomial-part | bez zmiany konstrukcji | defekt naprawiony | F⊂L, t∈L, dziedzina i przeciwdziedzina pp |
| aa:lem:liouville-polynomial-parts | hipotezy doprecyzowane | defekt naprawiony | przedłużenie D w obu przypadkach |
| aa:prz:liouville-norm-sqrt | bez zmiany rachunku | defekt naprawiony | derywacja i rozszerzenie |
| aa:prz:liouville-log-step | bez zmiany rachunku | defekt naprawiony | przestępność nad K, D na K(t) |
| DA-04 aa:tw:gaussian-nonelementary | istotny defekt naprawiony | defekt naprawiony | t przestępny, K0 z d/dx, Dt=-2xt, brak nowych stałych; t=0 wykluczone |
| aa:tw:hyperexponential-criterion i aa:uw:hyperexponential-obstructions | hipotezy doprecyzowane | defekt naprawiony | K0, rozszerzenie, derywacja i apostrof |
| aa:prz:gaussian-erf-value, aa:prz:sine-integral-dirichlet | bez zmiany rachunku | defekt naprawiony | dziedziny i przeciwdziedziny |
| aa:prz:li-ei-definitions | normalizacja wybrana jawnie | defekt naprawiony | Li i Ei, Ei(1)=0 (nie konwencja standardowa, tylko funkcja pierwotna używana w przykładzie) |
| aa:lem:elliptic-charts | konstrukcja doprecyzowana | defekt naprawiony | ciało funkcji, punkty afiniczne i sklejenie kart |
| aa:tw:elliptic-integral-nonelementary | hipotezy doprecyzowane | defekt naprawiony | x przestępny, y algebraiczny, D |

Stare bloby: DA-01: 88b323410312d10d60d9fd39bf99ce2b6f4002b7; DA-02: 70b4f9096006590df3196ad5151792cabf5f5bb6; DA-03: 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f; DA-04: bf0dd0d54eb63cb980365a2e8722c443555b3d1b. Liczba lokalnych zamian: 8, 3, 5, 10. Automatyczna kontrola identyczności list etykiet, odsyłaczy ref/eqref i środowisk begin/end dla 4/4 źródeł PASS. Nie wykonano checkoutu, kompilacji, CLI ani pełnej kontroli zewnętrznych odsyłaczy. Nie dodano nowych przykładów. R3/S3 wymagają odrębnych czystych odczytów; stabilizacja zmienionej teorii 0/2+1, przykładów 0/1+1. Pozostałe jednostki i tekst ciągły wymagają uzgodnienia pokrycia DK-01. Historyczne dowody pozostają na starych blobach; aktualne formalne E3/DG-01 otwarte. DA-13 odbiór techniczny odroczony; nie ponawiano CI. Manifest i rejestry wymagają aktualizacji na nowych blobach przed odbiorem.

Dodatkowa korekta dowodu Gaussa przed integracją: najpierw przypadek abstrakcyjny, następnie zastosowanie do zarodka wykładniczej. Zachowano wszystkie cele odsyłaczy (zmieniła się ich kolejność). Rewalidacja tego dowodu 2+1 otwarta.
