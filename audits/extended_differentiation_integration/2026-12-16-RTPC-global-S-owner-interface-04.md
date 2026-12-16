# RTPC global S — etap 4: bieżąca migawka, rewalidacja RTPC-17 i pierwsze rozliczenie archiwów (16.12.2026)

Baza 196ab9b8bb945faa5a8b8649b0cd9b7016e4ccee. Odczyt AGENTS, planu globalnego, instrukcji pilotażu, punktu zakresowego 2026-12-13-RTPC-AM2-reuse-and-banach-scope.md (brak osobnego planu lokalnego RTPC w drzewie), czterech rejestrów i raportów S etap 1–3. Przydział: RTPC-global-S, właściciel skryptu, odczyt spójności i rejestrów bez edycji źródeł. 29/29 aktywnych ścieżek i kolejność zgodne z catalog/books.json, books/pl/extended_differentiation_integration.tex i aktualnym drzewem. 683 różne klucze etykiet w obrębie RTPC, zero kolizji między rozdziałami skryptu (statyczny odczyt deklaracji, nie nowy resolver). Odbiór resolvera 49858855209: 804 dokumenty, 29130/29130 jawnych odsyłaczy rozpoznanych, zero brakujących i niejednoznacznych na przypiętym kandydacie; różnica względem produkcji to rejestry, raporty i nieaktywne archiwum DG/TD. Nie przypisujemy pełnego grafu dowodowego indeksom. Zachowano 18/18 wcześniejszych uzgodnień właścicielskich AM2/RTPC z etapu 2, w tym zgłoszenie redakcyjne AM2-15; nie ponawiano porównań całych bloków. RTPC-18 z mnożnikami jest formalnie odebrany, zastępuje otwartą dyspozycję etapu 3.

## RTPC-17: rewalidacja wyłącznie delty

W 28/29 rozdziałach pola M/E/CI/PDF wskazują aktualne bloby; RTPC-17 wskazywał historyczny 72208e8feab3dc4efc91b63307376c4ea37b93b6, aktualny cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1. Porównanie całych plików: identyczna liczba wierszy, 9 różnic wyłącznie w terminologii słabej z gwiazdką. Wiersze: 633, 643, 649, 658, 666, 679, 715, 726, 794. Zachowane wszystkie definicje, formuły, hipotezy, dowody, przykłady, etykiety, odsyłacze i numeracja. Nie zmieniano ponownie źródła; zastosowano uzgodniony tryb delty redakcyjnej. Odczyt historyczny: audits/extended_differentiation_integration/2026-12-13-RTPC-17-stabilization-delta-07.md, 36/36 teorii/uwag, 11/11 przykładów i 4/4 kontekstów; nie odtwarzano stabilizacji. Porównano instancję lematu RTPC-19 ma2:lem:vector-increment: nowy blob jawnie uściśla typy u,v,M i funkcjonał rzeczywisty oraz kwalifikowany odsyłacz AM1-22; teza, dowód i zakres użycia w RTPC-17 bez zmiany. RTPC-22: thm:bochner-criterion15b zachowuje kryterium, oszacowanie, przemienność operatorową; nowe doprecyzowania przestrzeni i reprezentanta nie zmieniają interfejsu. Pięć pozostałych wcześniejszych zależności AM2-15/16, FA-10/12/13 pozostaje identycznych. Dodatkowo FA-06 z etapu 1 zgodny. Migawka:
- chapters/pl/extended_differentiation_integration/19-granice-calek-i-pochodnych.tex: 9c878afbe70cc4627ebc060a180fc1e88970bf43
- chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex: 0fd7a8e40ecd2149f495e405b1580a33b9b29aff
- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: 4979dd42f42c84bc97491a79baff40933fc080a5
- chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex: b274553bd95a29c9ef8ee594b1460a25a1951c81
- chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex: 1054d3936c5cb3977bf7075087c242ea97add9e7
- chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex: a929412e3ed8784163d6fd3101c468d518a836a3
- chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex: 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac
- chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex: 8616b2a5f08b3069255c4002af7d06c8ef7041bf

49799075252 job 153426182523 PASS, przypięty kandydat b67419a842732bb2920624505acd030b40f099c1 zawiera aktualny blob RTPC-17; FLS i production-tree potwierdzone. Resolver 49858855209 job 153637850980 PASS na bea79bdb4c22f4a7c16f506d7958066982b83a48, artefakt 17029880313; RTPC-17 w zakresie żądanym, bez blokad; jedyna delta terminologiczna źródła względem odbioru 13.12 rozliczona.

Artefakt 16999746595, PDF 404 strony, fizyczne 184–198 (15/15 oględziny poglądowe); zmienione s. 195–197 obejrzane szczegółowo. SHA256 6c19eea681874758cafae1bea578a30b0fc08d44174dbcd92475fc201a4ca918.
Na 195–197 potwierdzono poprawne brzmienie „słaba z gwiazdką” i brak zauważonych problemów składu. Uzgodniono cztery rejestry wyłącznie dla RTPC-17, zachowując historię i status S. Nie uruchomiono CI ani kompilacji.

## Archiwum: nieaktywne ekstrema związane

Odczytano drafts/pl/extended_differentiation_integration/18-ekstrema-zwiazane.tex (e423656a193997f20c66413475d93495b947a303). Po pominięciu komentarza nagłówkowego i końcowych białych znaków tekst sekcji 22322 znaki jest identyczny z aktywnym RTPC-18 §7 na 37b9ebbc44dd238251197da39f16e716646c870a; 9/9 etykiet obecnych. Rozliczone jako zachowana nieaktywna kopia, nie luka ani nowy materiał. Bez usuwania archiwum. Wersja aktywna zawiera twierdzenie Lusternika–Gravesa oraz mnożniki przy surjekcji bez rozszczepienia jądra, zatem nie planować ich ponownie.

## Archiwum: AM2, całki funkcji wektorowych

Odczyt docs/pl/am2_materials/26-calki-funkcji-wektorowych.tex (f0446ae4b0901025ebc91249bacfc8370f704ae2) i 26-audyt-wektorowy.md; 12 numerowanych jednostek i etykieta całego rozdziału. Żadna z 13 etykiet nie jest fizycznie w RTPC ani w aktualnych tablicach aliasów; brak nierozwiązanych jawnych odsyłaczy na indeksie nie oznacza pokrycia treści. Porównano aktywne RTPC-19–22, 24–25, 27–28, AM2-10/19/24/25/32. Wstępna mapa (rozróżnia pełne odpowiedniki, odpowiedniki częściowe i brak rozpoznanego właściciela, nie formalne przyjęcie nowych tez):

| Archiwalna etykieta ma2: | Aktualne pokrycie / dyspozycja |
|---|---|
| thm:vector-integral-coordinates | RTPC-21 thm:riemann-functorial15a dla funkcji ciągłych; pełne kryterium dla dowolnych całkowalnych współrzędnych nieodnalezione w odczytanym zakresie. Do celowanego uzgodnienia. |
| cor:vector-integral-lebesgue-finite | Skalarne kryterium ME-08, ale równoważność wektorowa skończeniewymiarowa wprost nieodnaleziona; do rozliczenia z poprzednim wierszem. |
| ex:vector-integral-coordinates | Przykład elementarny (cos,sin,t), brak potrzeby niezależnej rozbudowy; ewentualnie zachować przy pełnym kryterium. |
| prop:vector-integral-norm | RTPC-21 prop:riemann-seminorm15a zakłada ciągłość. Ogólna wersja z całkowalnością f oraz normy wymaga rozliczenia. |
| ex:vector-integral-norm-failure | Archiwalny przykład e_k w q_k i 0 poza Q pokazuje całkowalną funkcję z niecałkowalną normą, mimo ośrodkowości. Brak identycznego przykładu w 29 RTPC. Nie mylić z nieośrodkowym e_t z RTPC-22. |
| thm:vector-riemann-sufficient | Ogólny warunek ograniczoność i ciągłość p.w. ma szerszy zakres od RTPC-21 thm:riemann-existence15a (ciągła); do rozliczenia. |
| thm:vector-riemann-bochner | RTPC-22 prop:riemann-bochner15b dowodzi dla ciągłych f; archiwum obejmuje Riemanna i silną mierzalność, szczególnie przestrzenie ośrodkowe. Rzeczywista luka w jawnej tezie RTPC, dowód archiwalny przez skalaryzację, ME-08, RTPC-22 i FA-06. Nie wklejać nieaktualnych odsyłaczy. |
| ex:vector-bochner-not-riemann | Pełny odpowiednik w dowodzie RTPC-22 prop:riemann-bochner15b (funkcja charakterystyczna Q razy niezerowy wektor). Zachować aktualny. |
| ex:vector-riemann-not-bochner | Pełny odpowiednik RTPC-22, przykład e_t w nieośrodkowym Hilbercie (w. 593–641). Zachować aktualny. |
| prop:vector-riemann-weak | RTPC-24/25 definiują całki Dunforda i Pettisa, RTPC-21 ma reprezentację słabą Riemanna; pełna implikacja Riemann→Dunford, zgodność i refleksywność wprost nieodnaleziona; do uzgodnienia. |
| ex:vector-integral-function-space | Analogiczny cel dydaktyczny RTPC-22 ex:bochner-continuous-functions15b (|t−x| zamiast min); bez dublowania rachunków. |
| ex:vector-operator-strong-not-norm | RTPC-21 ex:strong-not-norm-cont15a potwierdza silną całkę i brak ciągłości normowej, ale nie dowodzi braku całki Riemanna w normie operatorowej. Archiwalny przykład diagonalny e^{ikt} daje konkretną sprzeczność Cauchy'ego; odrębna kandydująca luka. |

Końcowy tekst o pierwotnych Bochnera i RNP ma właściciela RTPC-28 (§1–2, różniczkowanie całki Bochnera i reprezentacja AC); nie kopiować. Kwerenda 7 raportów migracji IT z 25.11 potwierdza pochodzenie KH/McShane/Denjoy, LS, Lebesgue'a, Radona, Haara i Daniella (odpowiednie obszary RTPC/ME); do kolejnego etapu pozostaje kwerenda faktycznych historycznych źródeł IT/AM1/AF/ME, same raporty nie stanowią dowodu pokrycia. Nie dodano ani nie usunięto żadnej jednostki. Globalne S nadal otwarte: rozliczenie kandydatów archiwalnych z właścicielami, pełny graf niejawny (w tym 4 wcześniej potwierdzone interfejsy FA-06), porównanie cykli na poziomie wyników, końcowa decyzja o koniecznych uzupełnieniach. Bez ponawiania E3/DG-01 i kompilowania niezmienionych skryptów.
