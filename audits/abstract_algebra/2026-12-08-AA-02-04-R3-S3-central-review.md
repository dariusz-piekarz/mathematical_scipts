# AA-02–04 — centralny odczyt sformułowań R3/S3 (08.12.2026)

Kontynuacja AA-01 (bf6559ac854ee0f6ef4c19b19202c8d0a46035cd). Przypięty ref: ten sam commit. Źródła:
- AA-02: chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex, blob 2423971275a161e72b43a34fa15c80d47a1af6e7, 909 wierszy treści.
- AA-03: chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex, blob d2b44890cfcb5c23363d6f587337de2d5622fe0a, 625 wierszy treści.
- AA-04: chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex, blob 570163973a744a4221fd8122b90efccaaaa0ec6c, 731 wierszy treści.

Odczyt wszystkich sformułowań poza blokami proof, wraz z przykładami, uwagami, rysunkami i tekstem ciągłym. Celowane odczyty dowodów: AA-02 245–278, 670–708; AA-03 246–286; AA-04 66–113, 186–218. Pozostałe konstrukcje wewnątrz bloków proof nie zostały osobno odebrane. Nie powtarzano audytu prawdziwości dowodów. Raport diagnostyczny centralny zgodnie z AGENTS.md §2, bez zmian TeX, rejestrów i formalnych statusów.

## AA-02 — potwierdzone defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA02-01 | 222–238 | D | D | W definicji jednostek „mnożenie klas modulo n” bez wcześniejszego określenia tej operacji (AA-01 wprowadza dodawanie). Podać [a]_n·[b]_n=[ab]_n dla a,b∈Z, a w poprzedzającym zdaniu Bézouta ustalić a,n∈Z, n≥2. Niezależność od reprezentantów i zamknięcie są wykazane 245–278. |
| AA02-02 | 369–376 | P | D | W uwadze o kongruencji Fermata ustalono m≥2 całkowite, nie ustalono typu a. Podać a∈Z, ewentualnie wybrać podstawę względnie pierwszą z m, gdy omawia się test w tej postaci. |
| AA02-03 | 440–450 | P | D | K^× nie zdefiniowano przed użyciem; mnożenie wskazano dopiero w ostatnim zdaniu. Wprowadzić K^×=(K\\{0},·) przed wzorem, n jako dodatnią liczbę całkowitą. |
| AA02-04 | 663–669 | P | D | „Naturalny izomorfizm” bez reguły w sformułowaniu. Podać h(H∩N)↦hN, h∈H; dowód już konstruuje odwzorowanie. Nie jest to brak istnienia izomorfizmu. |
| AA02-05 | 767–776 | P | D | W definicji komutatora x,y nie mają wspólnie ustalonego zakresu przed pierwszym użyciem; x wprowadzono w poprzednim zdaniu dotyczącym sprzężenia, y dopiero w nazwie. Podać x,y∈G. |
| AA02-06 | 195–207 | P | D | Zdanie o implikacji od elementu do podgrupy używa g bez wcześniejszego ustalenia g∈G i ord(g)=d; dopisać te warunki i ustalić d jako dodatnią liczbę całkowitą. |

## AA-03 — potwierdzone defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA03-01 | 91–111 | D | D | X={u,v} bez warunku u≠v, od którego zależą dwupunktowość, niewierność i podany stabilizator/jądro. Ustalić dwa różne elementy i zdefiniować lokalnie rho jako homomorfizm danego działania przed użyciem ker rho. |
| AA03-02 | 125–132 | P | D | Zapis G↷X użyty bez wcześniejszego wprowadzenia; dopisać konwencję po definicji lewego działania (13–23). |
| AA03-03 | 393–408 | P | D | Wzór na homomorfizm do Aut(G) powinien jawnie wskazać x∈G, g∈G oraz że działanie ilorazu jest na zbiorze elementów G. Nie wymaga nowego dowodu. |
| AA03-04 | 496–507 | P | D | W uzasadnieniu zachowania rzędu przez izomorfizm występują f,g,k,e bez ustalenia dziedziny/przeciwdziedziny f, typu g i k oraz rozróżnienia elementów neutralnych obu grup; przy addytywnym kontekście przykładu przejście na zapis multiplikatywny wymaga jawnego ustalenia. |

Konwencja do uzgodnienia: 51–59 definiuje przechodniość warunkiem dla wszystkich x,y∈X, który jest prawdziwy dla X=∅. Wniosek 239–245 jawnie wymaga niepustości, więc nie jest fałszywy. Ustalić, czy puste działanie nazywać przechodnim, i zachować konsekwencję; nie klasyfikować obecnej definicji jako błędu bez tej decyzji. Równanie klas 411–422: warto jawnie wskazać r=0 i konwencję sumy pustej dla grup abelowych; nie jest to brak hipotezy, gdy obowiązuje zwykła konwencja sumy pustej.

## AA-04 — potwierdzone defekty

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA04-01 | 177–185 | P | D | a≥0 i m≥1 bez jawnego określenia a,m∈Z, koniecznego dla potęg, podzielności, współczynnika dwumianowego i indukcji. W innych twierdzeniach Sylowa typy podano prawidłowo. |
| AA04-02 | 131–150 | P | D | X użyty w przykładzie po zakończeniu dowodu twierdzenia Cauchy'ego; jego lokalny zakres już wygasł. Przypomnieć X_p={(x_1,…,x_p)∈G^p: x_1+…+x_p=[0]_6}, a dla p=2,3 stosować odpowiednie X_p. |
| AA04-03 | 482–523 | P | D | Stabilizatory podziałów na pary wprowadzono bez jawnej reguły działania S_4 na zbiorze trzech podziałów. Podać sigma·{A,B}={sigma(A),sigma(B)} oraz sigma(A)={sigma(a):a∈A}; liczenie pozostaje bez zmian. |
| AA04-04 | 613–648 | D | D | Konstrukcja grupy afinicznych permutacji klas reszt korzysta z dodawania i mnożenia klas, ale operacja mnożenia wszystkich klas nie została jawnie wprowadzona przed pierwszym użyciem w AA-02 (zob. AA02-01). Ustalić X=Z/7Z z działaniami na klasach, f_{a,i}:X→X, x∈X oraz znaczenie redukcji indeksów modulo 3. Wzór i obliczenia są poprawne dla tych ram. Defekt zależny od wcześniejszej definicji; nie powtarzać dowodu. |
| AA04-05 | 650–655 | P | D | Pojęcie grupy prostej użyte w nagłówku i równoważnym sformułowaniu przed definicją; wcześniejsze AA-01–03 nie wprowadzają tego terminu. Przed wynikiem ustalić, że grupa prosta jest nietrywialna i ma tylko podgrupy normalne {e},G (albo dać jawny wcześniejszy kanoniczny odsyłacz, jeżeli istnieje). |

Dodatkowe ustalenie wymagające odsyłacza: dowód lematu dwumianowego 186–218 pracuje w pierścieniu wielomianów (Z/pZ)[T] przed rozdziałami o pierścieniach i wielomianach AA-09/11. Należy sprawdzić, czy istnieje wcześniejszy kanoniczny właściciel konstrukcji wielomianów nad ciałem skończonym, albo zastąpić ten fragment elementarnym rachunkiem współczynników z jawnie ustalonymi działaniami. Nie stwierdzono błędnej kongruencji; pełny audyt zależności pozostaje otwarty.

## Pokrycie odczytu sformułowań

P = brak zidentyfikowanego defektu w tym odczycie, nie formalny PASS; D = defekt; O = otwarte uzgodnienie. Zakresy według przypiętych blobów. Wszystkie poniższe jednostki formalne i przykłady zostały odczytane; odrębne jednostki proof pozostają poza pełnym pokryciem.

AA-02:
- P/P: 15–24, 26–37, 68–75, 96–107, 109–125, 127–142, 145–149, 164–168, 180–185, 209–216, 240–244, 280–284, 297–302, 313–321, 342–357, 359–367, 380–394, 396–401, 416–423, 456–461, 463–472, 483–495, 528–533, 543–559, 561–580, 582–586, 601–620, 623–629, 649–661, 690–695, 710–719, 751–764, 778–783, 811–815, 817–824, 843–854, 857–862, 887–897, 899–909.
- P/D: 195–207, 369–377, 440–450, 663–669, 767–776.
- D/D: 229–238.
- Tekst ciągły poza środowiskami odczytany; defekt w 222–226 przypisano AA02-01.

AA-03:
- P/P: 13–23, 25–36, 61–87, 134–140, 158–168, 185–195, 197–216, 218–237, 239–245, 255–267, 288–301, 303–320, 323–331, 333–342, 369–391, 435–441, 443–448, 466–470, 481–485, 510–516, 518–526, 553–603, 605–617, 619–625.
- P/D: 125–132, 393–408, 496–507.
- D/D: 89–122.
- O/O: 51–59 (konwencja pustego działania).
- P/P z uwagą: 411–422 (suma pusta). Tekst ciągły i rysunek w przykładzie odczytane.

AA-04:
- P/P: 17–26, 28–35, 38–45, 60–65, 115–129, 152–158, 221–228, 280–293, 295–321, 324–330, 343–352, 378–384, 387–399, 449–454, 465–480, 525–572, 574–578, 686–691, 722–731.
- P/D: 131–150, 177–185, 482–523, 650–655.
- D/D: 613–648.
- Tekst ciągły odczytany; uwaga zależnościowa do dowodu 186–218 wskazana osobno.

## Bilans i dalszy krok

15 potwierdzonych usterek (6 AA-02, 4 AA-03, 5 AA-04), w tym 3 dotyczące obu kryteriów; 12 tylko S3. Łącznie z pierwszym raportem: 22 zgłoszenia diagnostyczne (nie 22 niezależne przyczyny — AA04-04 zależy od AA02-01). Dwa dodatkowe zagadnienia AA-03 (konwencja i suma pusta) oraz jedno otwarte uzgodnienie zależności w AA-04 nie są doliczone do defektów. Odczyt sformułowań 4/26; nie jest to pełny odbiór DK-01. Właściciel AA powinien uzgodnić i poprawić wskazane jednostki, centralna kolejna partia AA-05–08. Nie uruchomiono CI ani PDF.
