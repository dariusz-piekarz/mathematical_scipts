# AA-09–12 — centralny odczyt R3/S3 (08.12.2026)

Ref: 9bfd853d179158a5b21a49e9ed46e3df0d7333a8. Odczyt wszystkich sformułowań, przykładów, uwag, rysunków w źródle i tekstu ciągłego poza blokami proof, z celowanymi odczytami dowodów. Raport diagnostyczny, nie formalny DK-01. P = brak zidentyfikowanego defektu w tym odczycie, D = defekt, O = otwarte. Zachowano historyczne odbiory.

Źródła pod chapters/pl/abstract_algebra:
- AA-09 09-pierscienie-idealy-i-homomorfizmy.tex, ee2571b14268c5b02146afc91da7cea83eb03fa7, wiersze 1–782.
- AA-10 10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex, 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc, 1–570.
- AA-11 11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex, 2f2acd42686a863c26294c0dcdf44ccad76a0954, 1–834.
- AA-12 12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex, 3b434de8c555b8ed7c86141e4f25947a94a77f74, 1–921.

## Uzupełnienie pokrycia AA-05–06

Bloby identyczne z poprzednim raportem (AA-05 229981111a6344d58bc19cd2a8cea161fef66ee7, AA-06 9986168862d3f576f5f6526eecba215c25a72f91). Ponownie odczytano bez obcięcia AA-05 518–698 oraz AA-06 1–305 poza proof, pokrywając granicę poprzedniego uciętego wspólnego wydruku. Nie stwierdzono potrzeby nowego zgłoszenia poza poprzednim wykazem; przy AA-05 519–526 dopisać do AA05-04 ustalenie G jako dowolnej grupy także w definicji komutatora podgrup. Nie jest to dodatkowa usterka w liczniku. Pierwszy odczyt sformułowań AA-05/06 pokryty; nie oznacza odrębnego odbioru konstrukcji w dowodach.

## AA-09 — defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA09-01 | 16–37 | P | D | Przykład używa Z/8Z jako pierścienia, R[ε]/(ε²) oraz ideału głównego przed ich definicjami; działania i klasy a+bε nie są ustalone. Podać lokalne ramy (a,b∈R, działania na klasach) i jawny odsyłacz do konstrukcji, albo przesunąć przykład po właściwych definicjach. Nie powtarzać dowodów konstrukcji. |
| AA09-02 | 216–234 | P | D | Przed własnością uniwersalną jawnie ustalić, że homomorfizmy pierścieni zachowują 1; definicja jest dopiero w 395–405. Bez tej konwencji jedyność nie jest ogólnie prawdziwa (np. zero i identyczność Z→Z). Ustalić także m,n,a,b∈N_0 oraz addytywne wielokrotności w R. Nie kwestionować prawdziwości twierdzenia przy przyjętej konwencji. |
| AA09-03 | 290–299, 317–324 | P | D | Dopisać v∈R w definicji jednostki, a,b∈R w definicji dzielnika zera/dziedziny, a∈R i n∈Z_{>0} dla nilpotentności. W definicji dziedziny jawny kwantyfikator wszystkich a,b∈R. |
| AA09-04 | 342–367 | P | D | Przed użyciem E_ij określić macierze elementarne (jedynka w pozycji (i,j), pozostałe wpisy zero), i,j∈{1,2}; w R×R ustalić obie operacje współrzędne. Wykorzystać wcześniejszy kanoniczny opis macierzy, jeżeli istnieje. |
| AA09-05 | 395–405, 482–492 | P | D | Kwantyfikatory a,b∈R w definicji homomorfizmu; w (S) ustalić skończony zakres sumy, np. k≥0 całkowite, i=1,…,k, suma pusta zero. |
| AA09-06 | 673–690, 712–726 | P | D | W przykładzie K[x], K[x,y] nie zadeklarowano K jako ciała. W CRT ustalić s∈Z, s≥2, oraz operacje dodawania i mnożenia współrzędne w iloczynie pierścieni; AA-06 określa jedynie iloczyn grup. |

## AA-10 — defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA10-01 | 60–69 | P | D | „Wybieramy dodatni największy wspólny dzielnik” tylko dla pary niejednocześnie zerowej. Dla gcd(0,0)=0 (wynika z definicji). W K[x] unormowanie wyłącznie dla niezerowego gcd jest już jawne. |
| AA10-02 | 121–141 | D | D | W opisie dzielenia f przez g brak ustalenia f,g∈K[x], g≠0 przed użyciem deg g i jego współczynnika wiodącego b. Reguła algorytmu wymaga tych założeń; odróżnić przypadek f=0 i resztę zerową od porównań stopni. Sama teza o euklidesowości jest poprawna, a ogólna definicja funkcji euklidesowej w 94–104 ma właściwy warunek b≠0. |
| AA10-03 | 354–383 | P | D | W wywodzie pierwszości ustalić a,b,c∈R, p∈R nierozkładalny i kwantyfikację a,b, dla których p dzieli ab. W opisie gcd rodziny ustalić k∈Z_{>0} oraz a_1,…,a_k∈R\\{0}. |
| AA10-04 | 474–502, 505–543 | P | D | W pierwszym przykładzie f jest hipotetycznym generatorem ideału, potem f,g są używane jako dowolne wielomiany w argumencie pomocniczym. Zmienić oznaczenia pomocnicze, ustalić ich typy i niezerowość przed użyciem stopnia; w równości 1=xf_1+yf_2 wskazać f_1,f_2∈K[x,y]. W drugim przykładzie ustalić √(-5)=i√5∈C oraz N:R→N_0 i z,w∈R. |

## AA-11 — defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA11-01 | 12–25 | P | D | W definicji iloczynu fg nie określono g i jego współczynników b_j; ustalić f=(a_j), g=(b_j), i,j,k∈N_0. Jawnie wprowadzić symbol x jako ciąg (0,1_R,0,…) i konwencję skończonego zapisu także dla f=0. |
| AA11-02 | 169–174, 246–257 | P | D | Podzielność w R[x] przy ogólnym pierścieniu R nie jest objęta definicją AA-10, ograniczoną do dziedzin; podać istnienie q∈R[x] z f=(x−a)q. Dowód 175–186 jawnie obsługuje pierścień zerowy. W przykładzie 255–256 nie wprowadzono a,b,g z iloczynu (b−a)g(b); np. a=[1]_8, b=[3]_8, g=x+[1]_8. |
| AA11-03 | 207–244 | D | D | W dowodzie interpolacji zdanie „P_F ma stopień co najwyżej p−1” nie uwzględnia F=0, kiedy P_F=0, a stopień zdefiniowano tylko dla wielomianów niezerowych. Dopisać „P_F=0 lub deg P_F≤p−1”, również przy porównaniu dwóch wielomianów. Sformułowanie twierdzenia już poprawnie uwzględnia zero. |
| AA11-04 | 404–470, 556–565 | P | D | W wynikach porównujących R[x] z K[x], K=Frac(R), jawnie ustalić identyfikację R z obrazem a↦a/1 oraz zanurzenie współczynnikowe R[x]→K[x]. W przeciwnym razie równości f=gh i f=λg zestawiają elementy różnych formalnych konstrukcji. Definicja 285–296 daje zanurzenie R→K, ale nie oznacza jawnego rozszerzenia go na wielomiany. |
| AA11-05 | 485–492, 763–773, 603–613 | P | D | Przy wielomianach wielu zmiennych wskazać α∈N_0^n oraz skończony zbiór indeksów sumy. W twierdzeniu Gaussa wielomiany wielu zmiennych pojawiają się przed definicją indukcyjną; przesunąć definicję lub dać jawny odsyłacz. W przykładzie x^n−p podać n∈Z_{>0}; pojęcie wielomianu minimalnego wymaga wskazania definicji (TG) lub jawnej lokalnej zapowiedzi. |

## AA-12 — defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA12-01 | 19–22, 92–102, 208–217 | P | D | Konwencja „pierścień zerowy tylko tam, gdzie jawnie dozwolone” nie wskazuje, czy dotyczy jedynie pierścienia macierzystego R, czy także ilorazów. Uzgodnić z AA-09 (dopuszcza pierścień zerowy); twierdzenia dla I=R wymagają dopuszczenia zerowego R/I. Nie wyłączać I=R niepotrzebnie. |
| AA12-02 | 238–248 | D | D | Interpretacja geometryczna wymaga jawnego K jako ciała, n∈Z_{>0}, m∈Z_{>0}, I jako ideału K[x_1,…,x_n]. Bez m>0 nie można używać pojęcia nilpotentności w tym wnioskowaniu; bez typu K argument o braku niezerowych nilpotentnych nie działa. Zdefiniować V_K(I) i określić ramy przywołanej odpowiedniości. |
| AA12-03 | 279–298 | P | D | Przed naiwną relacją ustalić R przemienny z jedynką, S multiplikatywny, (a,s),(a',s')∈R×S i podać pełne iff. W przykładzie wcześniejszy kontekst jest wystarczający po tej korekcie. |
| AA12-04 | 469–477 | P | D | Zapis zbioru klas z a∈I nie powinien sugerować, że każdy reprezentant klasy ma licznik w I. Podać S^{-1}I={z∈S^{-1}R: istnieją a∈I,s∈S, z=a/s}. Jest to doprecyzowanie definicji, nie zmiana matematyczna; lemat 495–504 wyjaśnia przynależność niezależnie od przedstawiciela. |
| AA12-05 | 679–688, 708–761 | P | D | W kryterium jednostek ustalić a∈R,s∈R\\P. W twierdzeniu o ciele reszt podać naturalny izomorfizm (a/s)+PR_P↦(a+P)/(s+P); diagram po dowodzie powinien ustalić π:R→R/P, j:R/P→Frac(R/P), Φ:R_P→Frac(R/P) i ich reguły, niezależnie od lokalnego zakresu dowodu. Dowód 720–741 zawiera prawidłowy wzór Φ. |
| AA12-06 | 893–908 | P | D | Pierścień wielomianów przeliczalnie wielu zmiennych nie został zdefiniowany przez wcześniejszą konstrukcję skończenie wielu zmiennych. Określić K[x_1,x_2,…] jako skończone sumy jednomianów używających skończenie wielu zmiennych (lub rosnącą sumę K[x_1,…,x_n] przy naturalnych zanurzeniach), f_i w tym pierścieniu; ustalić podstawienie jako homomorfizm do pierścienia pozostałych zmiennych. |

## Pokrycie i bilans

Wszystkie jednostki formalne i tekst poza proof odczytano w powyższych zakresach (wydruki AA-09,10,11,12 oddzielne, bez obcięcia). Dodatkowe celowane proof: AA-09 235–257; AA-10 252–260; AA-11 175–186, 221–244; AA-12 720–741. Wiersze wskazane w tabelach: ocena per kryterium zgodnie z tabelą, pozostałe jednostki: O dla formalnego odbioru (nie twierdzimy, że udokumentowano osobny PASS każdej jednostki). Pełny audyt konstrukcji wewnątrz dowodów pozostaje otwarty. Nie przeprowadzano audytu kanonicznych właścicieli wszystkich zależności zewnętrznych. Przy punktach przedwczesnego użycia definicji właściciel powinien ustalić wcześniejszy kanoniczny odsyłacz lub lokalnie określić potrzebne dane.

21 nowych zgłoszeń: 6 AA-09, 4 AA-10, 5 AA-11, 6 AA-12; 3 R3+S3 (AA10-02, AA11-03, AA12-02), 18 tylko S3. Razem z 49 wcześniejszymi = 70 zgłoszeń, niekoniecznie niezależnych przyczyn. Pokrycie pierwszego diagnostycznego odczytu sformułowań: 12/26 aktywnych rozdziałów. Bez zmian TeX, przydziałów, rejestrów i formalnych statusów. CI/PDF nie uruchomiono. Następnie AA-13–16 zgodnie z aktualnym katalogiem.
