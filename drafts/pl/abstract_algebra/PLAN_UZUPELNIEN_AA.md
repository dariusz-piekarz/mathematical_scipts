# Uzupełnienia AA — plan roboczy od 2026-12-06

Zakres zatwierdzony przez użytkownika: trzy odrębne bloki opracowane poza skryptem. AP i ANP odłożone. Nie modyfikować kanonicznych AA-05, AA-07, AA-16–18 podczas opracowania. Nie aktualizować ich historycznych statusów na podstawie szkiców.

| Blok | Zakres | Stan |
| --- | --- | --- |
| AA-05 | Prostota A_n (n>=5), Zassenhaus, udoskonalenia Schreiera | zintegrowany; E3 i DG-01 formalnie przywrócone; CI/PDF PASS |
| AA-07 | Iloczyny wolne, postać normalna, własność uniwersalna | zintegrowany; E3 i DG-01 formalnie przywrócone; CI/PDF PASS |
| AA-16–18 | Moduły proste, półproste, skończona długość, szeregi kompozycyjne | pierwszy odczyt naprawczy szkicu AA-16 wykonany; stabilizacja 0/2 |

Aktywny przydział tej sesji: AA-05 i AA-07 odebrane; następny blok AA-16 — osobny szkic modułów prostych i długości, bez zmian kanonicznych. Nie przejmować innych rozdziałów.

## Odczyt naprawczy AA-05

Plik: [aa05-prostota-an-zassenhaus-schreier.tex](aa05-prostota-an-zassenhaus-schreier.tex), blob 7a43a58e587acbc5d7e3cda1815eb5d13c58dd6d, commit d3aab013e17cd90b24762b3654fbf6e6b2cff370.
Zakres: 5 dowodów, 2 przykłady, 1 definicja, 8 etykiet. Sprawdzono minimalny nośnik permutacji i rozkłady cykliczne dla 3–6 punktów, normalność i jądra w lemacie motylkowym, indeksy w konstrukcji Schreiera i przypadki trywialne. Wprowadzono doprecyzowanie udoskonalenia szeregu długości zero; zamiast ponownego dowodu normalności V4 w A4 użyto istniejących etykiet AA-04 i AA-05. Rozpisano sumę podgrup w przykładzie udoskonalenia. Odczyt zawiera poprawki, więc nie jest czystą stabilizacją.

Sprawdzone źródła odniesienia: AA-04 570163973a744a4221fd8122b90efccaaaa0ec6c, AA-05 97a212c6946ca6a093e57759e246d7eef985925c. W AA-05 istnieje dowód prostoty A5 oraz generowania A_n przez 3-cykle; nowy dowód używa drugiego wyniku, nie powiela pierwszego. Kontrola statyczna: 8 unikalnych etykiet wewnątrz szkicu, 7 wystąpień odsyłaczy rozwiązywalnych w szkicu lub AA-04/05, poprawne zagnieżdżenie środowisk. Kontrola duplikatów w całej bibliotece i pełna walidacja techniczna pozostają otwarte. Brak kompilacji, brak PDF, brak formalnego E3/DG-01.

## Bramka scalenia

Odczyty naprawcze do braku poprawek, następnie 2 pełne czyste odczyty na aktualnych blobach, następnie sceptyczny odbiór merytoryczny E3/DG-01. Dopiero wtedy integracja zaakceptowanego zakresu, techniczne CI/PDF i rejestry formalne. Przed integracją potwierdzić właścicieli, brak duplikatów i konflikty równoległych zmian. Globalny audyt całego AA po zakończeniu wszystkich uzgodnionych uzupełnień. D_{2n} jako notacja grupy rzędu 2n pozostaje osobną naprawą integracyjną; nie zmieniać jej w kanonicznych rozdziałach w tym etapie.

## Stabilizacja AA-05 — pierwszy pełny odczyt (2026-12-06)

Źródło szkicu bez zmian: 7a43a58e587acbc5d7e3cda1815eb5d13c58dd6d. AA-04 i AA-05 nadal mają bloby wymienione powyżej; AA-02 (normalność, ilorazy, odpowiedniość, Lagrange): 2423971275a161e72b43a34fa15c80d47a1af6e7.

Pokrycie jednostek:
- aa:lem:alternating-three-cycle-conjugacy: przedłużenie bijekcji nośników, poprawka znaku rozłączną transpozycją, istnienie dwóch dodatkowych punktów także dla n=5.
- aa:tw:alternating-simple: istnienie minimum, normalność komutatora, ograniczenie nośnika, wybór cyklu dla m>6, komplet typów m=5,6 (w tym 3+3), przypadek m=4 z punktem stałym, zakończenie przez sprzężoność oraz generowanie przez 3-cykle. Wcześniejszy argument generowania w AA-05 sprawdzony: rozkład par transpozycji, w tym (ab)(cd)=(acb)(acd); nie zależy od nowej tezy.
- aa:lem:zassenhaus: normalność obu przecięć w C, produkt UV, przeciwobrazy podgrup w obu ilorazach, normalność mianowników, surjektywność i obie inkluzje jąder; brak założenia skończoności.
- aa:def:series-refinement i aa:tw:schreier-refinement: powtórzenia i szereg długości zero, wszystkie cztery wartości brzegowe indeksów, stosowanie lematu w każdym prostokącie, normalność sąsiednia i bijekcja par indeksów; przypadki r=1 i s=1 nie wymagają wstawiania wyrazów w jednym z kierunków.
- aa:wn:schreier-composition: pierwszy właściwy krok i prostota K/L wymuszają J=L, także dla grupy nieskończonej; dla pustego szeregu twierdzenie pozostaje prawdziwe.
- aa:prz:alternating-simple-threshold: odczytano dowód normalności i rzędu V4 w aa:prz:sylow-a4, jego zastosowanie w aa:prz:jordan-a4; A3 ma trzy elementy, więc Lagrange wyklucza właściwą nietrywialną podgrupę. Nie utożsamia się zakresu twierdzenia z nieprostotą wszystkich mniejszych grup.
- aa:prz:schreier-klein: U+V=G i przecięcie zerowe, obie listy pięciu wyrazów, czynniki trywialne na pozycjach (0,0) i (1,1), pary nietrywialnych czynników (0,1) i (1,0) rzeczywiście zamieniają się przez transpozycję indeksów.

Dodatkowa regresja obliczeniowa (jednorazowy skrypt JS, nie zastępuje dowodu): enumeracja wszystkich permutacji parzystych w A5–A8, z wyłączeniem identyczności; 23096 przypadków, w tym 22854 z nośnikiem >3, dla których skonstruowano komutator o ściśle mniejszym dodatnim nośniku; 0 niepowodzeń. Nie jest to trwały test repozytorium.

Nie stwierdzono koniecznej korekty matematycznej, redakcyjnej ani przykładów w odczytanym szkicu. Stabilizacja 1/2. Bez zmian TeX. Formalne E3/DG-01, pełna kontrola duplikatów między skryptami i odbiór techniczny pozostają otwarte. Następny etap: drugi pełny odczyt na zgodnych blobach.

## Stabilizacja AA-05 — drugi pełny odczyt (2026-12-06)

Odczytano ponownie cały szkic na blobie 7a43a58e587acbc5d7e3cda1815eb5d13c58dd6d oraz potwierdzono niezmienione zależności AA-02, AA-04 i AA-05.

- aa:lem:alternating-three-cycle-conjugacy: korekta znaku działa także przy n=5; transpozycja na dopełnieniu nośnika centralizuje cykl. Rachunek sprzężenia nie wymaga rozłączności nośników alfa i beta.
- aa:tw:alternating-simple: ponownie sprawdzono minimum nośnika, wybór punktów i parzystość cykli. Dla m>6 dwa punkty poza a,b istnieją; dla m=5,6 cykl długości co najmniej 4 daje nośnik komutatora najwyżej 4; przy 3+3 najwyżej 5; przy 2+2 komutator jest dokładnie wybranym trójcyklem. Wybór punktu stałego jest dopuszczalny także w A5. Wniosek przez generatory nie korzysta z prostoty.
- aa:lem:zassenhaus: ponowna kontrola ilorazów przez wspólny iloraz C/UV. Przeciwobrazy obrazów C,V (odpowiednio C,U) zawierają całe jądro q_A (q_B); normalność jest względna, bez założenia normalności w G. Sprawdzono surjektywność obu odwzorowań i równość jąder, w tym U=C, V=C, C={e}. Pierwsze twierdzenie o izomorfizmie z AA-02 stosuje się także do grup nieskończonych.
- aa:def:series-refinement, aa:tw:schreier-refinement: r=0, s=0, r=1, s=1, powtórzenia podgrup, złączenia końców kolejnych wierszy. Transpozycja indeksów jest bijekcją także przy r różnym od s. Usuwanie powtórzeń usuwa wyłącznie sparowane czynniki trywialne.
- aa:wn:schreier-composition: pierwszy właściwy krok udoskonalenia nie może kończyć się podgrupą pośrednią, ponieważ zawiera L i jest normalny w K; odpowiedniość i prostota K/L wymuszają równość z L. Brak cyklu zależności z wcześniejszym dowodem Jordana–Höldera.
- aa:prz:alternating-simple-threshold: V4 jest normalna na podstawie sprawdzonego przykładu AA-04; A3 ma rząd będący liczbą pierwszą (3). Teza nie twierdzi, że A3 jest nieprosta.
- aa:prz:schreier-klein: dla (0,0) ilorazy są trywialne, dla (0,1) G/U odpowiada V/0, dla (1,0) U/0 odpowiada G/V, dla (1,1) oba czynniki trywialne. Obliczenia i liczebności są zgodne z twierdzeniem.

Dodatkowa jednorazowa regresja niezależna od poprzedniego testu permutacji: wyliczono wszystkie podgrupy i pary (A,A') z A' normalną w A, a następnie wszystkie uporządkowane pary takich par w S3 (144), A4 (529) i D8 (900). Łącznie 1573 konfiguracje; 0 błędów normalności, równości jąder, surjektywności lub zgodności rzędów ilorazów. Regresja sprawdza rachunek skończonych modeli, nie zastępuje dowodu ani trwałego CI.

Korekta wyłącznie odsyłaczowa: commit 7649a9ab58fea5c17c1c1c3a637126e402a34d54, nowy blob 4426d6c1d0637b73e908ca18f15f986f5af6e32c. Dodano pięć jawnych wystąpień odsyłaczy do już używanych twierdzeń AA-02 (Lagrange, pierwszy izomorfizm, odpowiedniość). Sprawdzenie odwracalnego diffu potwierdziło identyczność pozostałej treści, twierdzeń, dowodów, przykładów i znaczenia. Wszystkie 12 wystąpień ref rozwiązywalne w szkicu lub zweryfikowanych źródłach AA-02/04/05. Korekta nie resetuje stabilizacji.

Werdykt: stabilizacja 2/2 w zakresie szkicu, bez koniecznych poprawek merytorycznych. Odbiór sceptyczny E3/DG-01 jeszcze otwarty. Nie przeprowadzano kompilacji, nie zmieniano kanonicznych rozdziałów ani formalnych rejestrów; globalna kontrola duplikatów pozostaje otwarta.

## Sceptyczny odbiór merytoryczny E3/DG-01 — AA-05 (2026-12-06)

Zakres wyłącznie nowego materiału, blob 4426d6c1d0637b73e908ca18f15f986f5af6e32c. Potwierdzono ponownie bloby AA-02, AA-04, AA-05 zgodne z odczytami 1/2 i 2/2. Zachowano oba wcześniejsze odczyty jako dowody pokrycia. Nie powtarzano ich regresji obliczeniowych.

### DG-01 — kontrola sceptyczna
- aa:lem:alternating-three-cycle-conjugacy i aa:tw:alternating-simple: sprawdzono, czy argument minimalnego nośnika wymaga dodatkowego punktu w każdym przypadku. Dla m>6 wystarczają dwa punkty poza a,b; w przypadku 4-cyklu lub dłuższego korzysta się z czterech punktów samego cyklu, dla 3+3 z sześciu punktów nośnika; dodatkowy punkt stały jest potrzebny wyłącznie przy m=4, a zapewnia go n>=5. Normalność komutatora wynika z normalności N w A_n, nie w S_n; użyte cykle są parzyste. Generowanie przez 3-cykle jest wcześniejszym wynikiem AA-05 niezależnym od prostoty. Brak luki.
- aa:lem:zassenhaus: szczególną uwagę poświęcono normalności względnej A' w A i B' w B, nie zakładając normalności w G. Dla C=A∩B, U=A'∩B, V=A∩B' obie mapy ilorazowe mają dziedzinę C, a ich jądra UV oraz VU są równe, gdyż U,V są normalne w C. Przeciwobrazy obrazów V i U są właściwymi mianownikami także przy ilorazach trywialnych. Nie stosuje się argumentu z liczebności. Wszystkie użycia pierwszego twierdzenia o izomorfizmie są uprawnione.
- aa:def:series-refinement, aa:tw:schreier-refinement: dopuszczenie powtórzeń pozwala traktować przypadek r=0 lub s=0 bez wyjątku w definicji. Dla r,s>=1 liczba czynników rs wynika z r bloków po s (odpowiednio s po r). Równość końców bloków nie tworzy dodatkowego czynnika przy ich złączaniu. Izomorfizmy są sparowane według transpozycji indeksów, nie przez utożsamienie samych podgrup. Nie potrzeba skończoności G.
- aa:wn:schreier-composition: gdy K/L jest prosta, pierwszy ścisły krok udoskonalenia nie może kończyć się podgrupą inną niż L, na mocy odpowiedniości. Dowód działa również dla grupy nieskończonej posiadającej skończony szereg kompozycyjny. Brak błędnego użycia wcześniejszego twierdzenia Jordana–Höldera dla grup skończonych.

### E3 — kontrola sceptyczna
- aa:prz:alternating-simple-threshold: normalność V4 i jej rząd wynikają z istniejącego szczegółowego dowodu AA-04; A3 ma rząd 3, zatem nie ma właściwej nietrywialnej podgrupy. Przykład poprawnie rozróżnia dolną granicę n>=5 i fakt prostoty A3.
- aa:prz:schreier-klein: dla U,V będących różnymi podgrupami rzędu 2 przecięcie jest zerowe i suma jest całym G. Cztery pary czynników to odpowiednio G/G z G/G, G/U z V/0, U/0 z G/V oraz 0/0 z 0/0. Wszystkie grupy w dwóch środkowych parach są cykliczne rzędu 2. Żadna para nie wymaga założenia U=V. Przykład realizuje bezpośrednio wzory z dowodu, nie tylko porównanie rzędów całych szeregów.

### Przygotowanie integracji
Proponowane miejsca (z zachowaniem kolejności logicznej): część Zassenhausa–Schreiera po sekcji Jordana–Höldera, przed komutatorami; część o A_n po akapicie o generowaniu A_n przez 3-cykle i nierozwiązalności, przed grupami nilpotentnymi. Wcześniejszy dowód A5 ma odrębną wartość dydaktyczną i pozostaje. W ramach celowanej kontroli AT-02, KAT-22, TG-05 i TG-16 nie znaleziono drugiego pełnego opracowania tych trzech wyników według wyszukiwanych terminów; nie jest to pełna kontrola całego repozytorium i archiwów. Plan globalny nadal zawiera historyczny opis AA (72 rozdziały), podczas gdy raport tematyczny odnosi się do aktywnych 26; nie zmieniano globalnego planu przy audycie szkicu.

Werdykt: stabilizacja 2+1 zakończona merytorycznie; E3 (2/2 przykładów) i DG-01 (5/5 dowodów, definicja i otoczenie redakcyjne) — PASS w zakresie szkicu. Brak koniecznych poprawek. Formalne statusy po integracji, CI i kontroli PDF, których jeszcze nie wykonano. Nie zmieniano TeX, aktywnego AA, manifestów ani formalnych rejestrów. Następna czynność: domknąć kontrolę właścicieli i etykiet przed scaleniem, następnie integracja AA-05 zgodnie z uzgodnioną procedurą.

## Integracja AA-05

Przeniesiono obie odebrane części do aktywnego rozdziału, blob c9633b67f7be95c2a9cdfb13a3acada0e19fc5db. Raport: `audits/abstract_algebra/2026-12-06-AA-05-supplement-integration.md`. Manifest i wpisy rejestrów zaktualizowane; formalne E3 i DG-01 oczekują na odbiór techniczny. Szkic utrzymany poza katalogiem do odbioru. AA-07 nadal nieotwarty.

## Odbiór techniczny i formalny AA-05

CI 47634548908 PASS (3726 testów), PDF artefakt 15981198298 (218 stron, fizyczne 43–53 sprawdzone wizualnie), bramka notacyjna 47634548897 PASS. Formalny E3/DG-01 na blobie c9633b67f7be95c2a9cdfb13a3acada0e19fc5db. Zależności AA-06–17 uzgodniono bez powtarzania audytów. Ogólna suita 47634548939 ma 3 niepowodzenia wyłącznie DT/AF-24; nie zmieniano tych źródeł. Następny blok AA-07.

## Lokalna naprawa notacji AA-05

Polecenie użytkownika: definicje pojęć i nieoczywistych symboli przed pierwszym użyciem. Nowy blob 28fd9340441c4a08fbd222caf85a2b4ae307bb35; raport `audits/abstract_algebra/2026-12-06-AA-05-multiset-notation.md`. Nie otwierać pełnego audytu niezmienionego materiału. Odbiór zmiany i CI/PDF oczekują.

## AA-07 — szkic iloczynów wolnych

Plik `aa07-iloczyny-wolne-grup.tex`. AA-07 blob 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3 bez zmian. KAT-06 (8dcb2d82d09e8f217d85ad7453b3533ff7076aa7) daje już konstrukcję ilorazową i własność uniwersalną, AT-04 (2e080724ae143e5f8b4e33b263ef2477f37d8011) stwierdza postać normalną. Nowy szkic dowodzi jednoznaczności redukcji metodą stosu, buduje grupę słów i własność uniwersalną dla rodziny indeksowanej zbiorem; nie powtarza konstrukcji prezentacyjnej KAT. Sprawdzono statycznie 6 etykiet, 3 odsyłacze i środowiska; pierwszy odczyt naprawczy jeszcze otwarty. Nie scalać ani nie zmieniać formalnych statusów AA-07 przed właściwym odbiorem. Przy integracji ustalić kwalifikowane odsyłacze KAT/AT/DG i sprawdzić ewentualne wcześniejsze pełne dowody w innych źródłach.

## AA-07 — pierwszy odczyt naprawczy (2026-12-06)

Szkic: poprzedni blob c2c553cb13e29a12e1b65f38113e7bc005b68b85, po naprawach c5f8993fc1ee112a19d76e49472ff0d80ebd5f8c. Źródła odniesienia AA-07, KAT-06 i AT-04 zgodne z przygotowaniem szkicu. Kontrola wszystkich 3 bloków proof, obu uzasadnień po definicji (zanurzenia i jednoznaczność), definicji, przykładu i przypadków brzegowych. Naprawy: jawny odsyłacz do definicji grupy wolnej i stosu, rozdzielenie indeksu ustalonego od bieżącego w dowodzie lewej odwrotności, jawne złożenia w jednoznaczności również dla pustej rodziny; dokładna kolejność mnożenia w czynniku, niezmiennik stosu, konwencja odczytu elementu neutralnego i dowolny stan początkowy; jawny rachunek łączności i elementu neutralnego, określenie dziedziny i elementu neutralnego grupy K oraz sprawdzenie przedłużenia na neutralnych elementach; przeniesienie jednoznacznej postaci normalnej z modelu W na dowolną realizację P. W przykładzie C2*C3 rozpisano wszystkie trzy kroki redukcji i wyjaśniono, że b^2 to pojedyncza litera z H. W przypadku co najmniej dwóch nietrywialnych czynników jawnie rozróżniono indeksy. Nie dodano nowych etykiet ani przykładów, nie zmieniono twierdzeń ani kanonicznego AA-07.

Weryfikacja niezależna w skończonych modelach S3 (czynnik nieprzemienny) i C3: 19608 słów długości do 5, przeszukanie wszystkich możliwych redukcji z pamięcią stanów; wynik jednoznaczny i zgodny ze stosem w każdym przypadku. 28 słów zredukowanych długości do 2; 21952 trójek dla łączności, wszystkie odwrotności poprawne, 0 błędów. Kontrola obliczeniowa wspomaga odczyt, nie zastępuje dowodu. Kontrola statyczna: 6 unikatowych etykiet, 5 wystąpień ref (w tym 2 wcześniejsze etykiety AA-07), zgodność środowisk. Odczyt zawiera poprawki, więc stabilizacja 0/2. Kolejny krok: pierwszy pełny czysty odczyt. CI/PDF szkicu nie wykonywano.

AA-05: po lokalnej poprawce notacji dedykowane regresje 3727/3727 PASS (47636949345), bramki notacyjne 47636949310 i terminologiczne 47636949321 PASS; instalacja pakietów TeX zatrzymała się na braku kandydatów pakietów apt (exit 100). Ponowiono nieudany workflow 47636949345; końcowy PDF i lokalny odbiór poprawki oczekują. Ogólny CI 47636949324 zawiera nadal 3 niepowodzenia DT/AF-24 poza zakresem.

## AA-07 — pierwsza stabilizacja (2026-12-06)

Pełny odczyt izolowanego szkicu `aa07-iloczyny-wolne-grup.tex`, blob c5f8993fc1ee112a19d76e49472ff0d80ebd5f8c. Bez zmian źródła. Bezpośrednio pobrane źródła porównawcze: AA-07 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3, KAT-06 8dcb2d82d09e8f217d85ad7453b3533ff7076aa7, AT-04 2e080724ae143e5f8b4e33b263ef2477f37d8011, zgodne z poprzednim odczytem. KAT-06 daje konstrukcję prezentacyjną dla dwóch czynników; AT-04 stwierdza postać normalną przy van Kampenie. Szkic nie używa tych wyników jako przesłanek dowodu, więc nie tworzy cyklu.

Pokrycie:
- aa:def:free-product i następujące dwa uzasadnienia: kwantyfikacja po rodzinie homomorfizmów, lewa odwrotność j_i przez homomorfizmy trywialne na pozostałych czynnikach, iniektywność; oba złożenia porównań zachowują zanurzenia, jednoznaczność działa także dla pustego I.
- aa:def:free-product-words i opis stosu: etykiety rozróżniają powtarzające się czynniki, litery neutralne są wykluczone, sklejenie jest operacją na ciągach przed zdefiniowaniem mnożenia grupowego. Trzy operacje stosu zachowują naprzemienność indeksów; mnożenie hg odbywa się w tej kolejności, bez przemienności.
- aa:lem:free-product-stack: odczytano wszystkie przypadki, w tym a lub b neutralne, stan pusty lub kończący się innym indeksem, ha różne od e_i i ha=e_i; dla ab=e_i w ostatnim przypadku h=b, a w poprzednim (ha)b=h. Po zdjęciu końcowej litery poprzedni indeks nie jest i. Rachunek korzysta wyłącznie z łączności czynnika.
- aa:tw:free-product-reduction: ścisłe skracanie słowa, indukcja osiągalności stanu z prefiksu, niezmienność po redukcji dowolnej pary przez lemat dla dowolnego stanu początkowego, identyczny sufiks, algorytm pozostawia każde słowo zredukowane bez zmian. Istnienie i jednoznaczność postaci końcowej są odrębnie uzasadnione.
- aa:tw:free-product-normal-form: obie równości redukcji w kontekście, łączność przez redukcję całego uvw, wewnętrzność, element neutralny i odwrotność obustronna, również dla n=0. Homomorfizmy j_i zachowują mnożenie także przy wyniku neutralnym. Iloczyn obrazów liter w dowolnej grupie K zachowuje wartość po każdym kroku redukcji; zatem f jest homomorfizmem, przedłuża każdą f_i także na elementach neutralnych i jest wymuszony przez rozkład na litery. Przeniesienie postaci normalnej do dowolnej realizacji przez bijektywne porównanie jest poprawne.
- aa:prz:free-product-cyclic: ab^2a i aba są słowami naprzemiennymi; redukcje aa, b^2b, aa dają kolejno wskazane słowa i pusty wynik. b^2 jest pojedynczą literą czynnika H. Nierówność ab i ba i różne długości (ab)^n wynikają z udowodnionej postaci normalnej.
- Końcowe przypadki: pusta rodzina, rodzina czynników trywialnych, dokładnie jeden nietrywialny czynnik i dwa różne indeksy nietrywialnych czynników. Argument nieskończoności nie wymaga wyboru nieskończonej rodziny elementów. Wszystkie używane niestandardowe symbole szkicu są objaśnione przed użyciem lub wskazano wcześniejszą definicję AA-07.

Kontrola statyczna wykonana na pobranych źródłach: 6 różnych etykiet szkicu, brak kolizji z kanonicznym AA-07; 5 wystąpień ref rozwiązywalnych w szkicu lub AA-07; prawidłowe zagnieżdżenie środowisk, 3 bloki proof, 1 blok przykładowy. AA-05 aktualny blob 28fd9340441c4a08fbd222caf85a2b4ae307bb35; brak odsyłaczy ref/eqref/cref z kanonicznego AA-07 do etykiet AA-05 i brak zależności szkicu od zmienionej definicji wielozbioru. Nie aktualizowano formalnych wpisów zależności kanonicznego AA-07: ich uzgodnienie pozostaje częścią odbioru zmian AA-05. Nie powtarzano wcześniejszych regresji obliczeniowych.

Werdykt: pierwszy pełny czysty odczyt szkicu, stabilizacja 1/2. Bez koniecznych korekt, nowych przykładów i zmian kanonicznego AA-07. Nie nadawano E3/DG-01; drugi pełny odczyt i sceptyczny odbiór otwarte. Pełne przeszukanie archiwum, kwalifikacja odsyłaczy między skryptami i techniczne CI/PDF pozostają do wykonania przed właściwym odbiorem integracyjnym. Nie uruchamiano kompilacji ani globalnych kontroli wymagających checkoutu w tej iteracji.

## AA-07 — druga stabilizacja (2026-12-06)

Drugi pełny odczyt szkicu na niezmienionym blobie c5f8993fc1ee112a19d76e49472ff0d80ebd5f8c. Bezpośrednio potwierdzono bloby odniesienia AA-07 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3, KAT-06 8dcb2d82d09e8f217d85ad7453b3533ff7076aa7 i AT-04 2e080724ae143e5f8b4e33b263ef2477f37d8011. Inwentaryzacja podaje starszy blob AT-04; dla tego odczytu wiążące jest bezpośrednio pobrane źródło, zgodne z pierwszą stabilizacją. Nie modyfikowano AT ani globalnej inwentaryzacji.

Pokrycie drugiego odczytu:
- aa:def:free-product: własność uniwersalna nie zakłada iniektywności; dowód lewej odwrotności korzysta tylko z homomorfizmów trywialnych i identyczności. Porównania u,v są wzajemnie odwrotne na mocy jednoznaczności, bez dodatkowego założenia generowania; nie ma błędnego użycia istnienia iloczynu wolnego przed jego konstrukcją.
- aa:def:free-product-words oraz opis stosu: alfabet jest zbiorem dla rodziny indeksowanej zbiorem, nawet gdy czynniki się powtarzają. Element neutralny nie jest literą, epsilon oznacza pusty ciąg. Naprzemienność zachowana po dopisaniu, zmianie ostatniej litery i jej usunięciu. Odsyłacze do definicji grupy wolnej i stosu w AA-07 istnieją.
- aa:lem:free-product-stack: w przypadku ha=e_i poprzedni indeks jest inny niż i albo prefiks pusty; dlatego b zostaje dopisane, a nie połączone z poprzednią literą. Dla ab=e_i i ha=e_i zachodzi h=b. Przy ha różnym od e_i i ab=e_i wynik nie może być pustym prefiksem, gdyż (ha)b=h jest nieneutralne. Uwzględniono także a=e_i lub b=e_i; nie założono przemienności.
- aa:tw:free-product-reduction: ścisłe skracanie nie jest samo w sobie dowodem jednoznaczności. Niezależny argument niezmienności stanu dla dowolnego prefiksu i identycznego sufiksu zapewnia, że wszystkie końcowe postacie zredukowane są równe; indukcja osiągalności zapewnia istnienie. Przypadek pustego słowa i prefiksu długości zero jest objęty dowodem.
- aa:tw:free-product-normal-form: redukcja w podciągu pozostaje dopuszczalna po doklejeniu otoczenia, co uzasadnia oba równania wykorzystywane do łączności. Odwrócenie kolejności i odwrócenie liter zachowuje naprzemienność; redukcje uv i vu usuwają pary od środka, także dla jednego elementu i pustego słowa. Homomorfizmy j_i rozróżniają litery nieneutralne od epsilon. Własność uniwersalna w K wynika z niezmienności wartości iloczynu obrazów przy redukcji również wtedy, gdy obrazy nieneutralnych liter są neutralne. Jednoznaczność f wynika z mnożenia liter, a nie z zakładanej wcześniej tezy. Dla dowolnego P postać normalna przenosi się przez izomorfizm zachowujący wszystkie zanurzenia.
- aa:prz:free-product-cyclic: a^2=e i b^3=e uzasadniają trzy kolejne skreślenia; b^2 pozostaje pojedynczą nieneutralną literą. Nierówność ab i ba wynika z różnicy indeksów, a nieskończoność z różnych długości postaci normalnych. Nie utożsamia się grupy wolnej z iloczynem wolnym tych grup.
- Odczyt końcowych przypadków I pustego, wszystkich czynników trywialnych, dokładnie jednego nietrywialnego i co najmniej dwóch. Ostatni argument obejmuje też dwa izomorficzne lub równe jako zbiory czynniki, ponieważ ich indeksy są różne. Powiązania KAT-06 i AT-04 pozostają tematyczne, nie są przesłankami dowodów szkicu. Brak koniecznej poprawki terminologicznej lub notacyjnej.

Dodatkowa jednorazowa regresja JS, odmienna od wcześniejszego testu S3*C3: trzy oznaczone czynniki C2, C2, C3, z identycznymi wartościami elementów w pierwszych dwóch. Wszystkie 5461 słów długości 0–6; porównano redukcję skrajnie lewą, skrajnie prawą i stosową. Dodatkowo wartościowano wszystkie słowa w S3 przez obrazy generatorów (12), (23), (123), sprawdzając niezmienność przy redukcji, oraz sprawdzono 225 uporządkowanych par 15 słów zredukowanych długości do 2 dla zachowania mnożenia. Zero błędów. Test pomocniczy, nie dowód ani trwały test CI.

Werdykt: stabilizacja szkicu 2/2 PASS na niezmienionym źródle; oba odczyty czyste. Nie dodano przykładów ani nie zmieniono TeX, rejestrów formalnych lub kanonicznego AA-07. Sceptyczny odbiór E3/DG-01 pozostaje otwarty. Nie wykonano pełnego przeszukania archiwów ani kompilacji, a techniczny odbiór AA-05 nie był przedmiotem tej iteracji. Kolejny krok: sceptyczny odbiór szkicu przed integracją.

## AA-07 — sceptyczny odbiór merytoryczny E3/DG-01 (2026-12-06)

Zakres wyłącznie izolowanego uzupełnienia iloczynów wolnych, blob c5f8993fc1ee112a19d76e49472ff0d80ebd5f8c. Potwierdzono ponownie źródła AA-07 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3, KAT-06 8dcb2d82d09e8f217d85ad7453b3533ff7076aa7 i AT-04 2e080724ae143e5f8b4e33b263ef2477f37d8011. Odczyty 1/2 i 2/2 dotyczą tego samego bloba. Formalne rejestry kanonicznego AA-07 pozostawiono bez zmian.

### DG-01 — kontrola sceptyczna
- aa:def:free-product: warunek uniwersalny kwantyfikuje po wszystkich grupach K i wszystkich rodzinach homomorfizmów. Iniektywność j_i nie jest przesłanką; istnieje lewa odwrotność dzięki zastosowaniu własności uniwersalnej do homomorfizmów identycznościowego i trywialnych. Jednoznaczność realizacji nie wymaga uprzedniego twierdzenia o generowaniu. Dla I pustego nie ma zanurzeń, lecz argument jednoznaczności nadal działa.
- aa:def:free-product-words: alfabet zawiera pary indeks-element, więc nawet równe czynniki mają rozróżnialne litery. Słowa są skończonymi ciągami, sklejenie jest określone przed mnożeniem grupowym. Wyłączenie elementów neutralnych i konwencja czytania ich jako braku operacji są zgodne.
- aa:lem:free-product-stack: próba znalezienia nieobjętego przypadku przez rozróżnienie stanu pustego, ostatniego indeksu różnego od i, ostatniego indeksu i z ha=e_i lub ha różnym od e_i, oraz ab=e_i lub ab różnym od e_i. Wszystkie kombinacje dopuszczalne przez hipotezy są pokryte. W szczególności po usunięciu h wcześniejsza litera nie należy do czynnika i, zatem b nie wymaga dalszej redukcji. W przypadku ab=e_i i ha=e_i zachodzi h=b. Nie występuje zamiana kolejności czynników w nieprzemiennej grupie.
- aa:tw:free-product-reduction: nie utożsamia się zakończenia redukcji z jej jednoznacznością. Indukcja po długości prefiksu zapewnia osiągalność stanu stosu, a poprzedni lemat dla dowolnego zredukowanego stanu zapewnia niezmienność wyniku przy dowolnej elementarnej redukcji w kontekście. Także gdy cała para znika, sufiks pozostaje identyczny. Argument dotyczy wszystkich możliwych dróg redukcji, nie tylko lewostronnej. Zakończenie nie zależy od liczby ani skończoności czynników.
- aa:tw:free-product-normal-form: sprawdzono kolejność logiczną: redukcja jest operacją na słowach przed skonstruowaniem grupy W; równości redukcji w kontekście wynikają z poprzedniego twierdzenia, a nie z łączności mnożenia w W. Łączność W otrzymuje się z obu równości. Odwrotność działa po obu stronach, w tym dla słowa pustego. Dobrze określoność f:W->K wynika z reprezentacji elementu W przez samo słowo; nie odwołuje się do postaci normalnej w jeszcze niezbudowanym dowolnym iloczynie P. Redukcja zachowuje wartość iloczynu obrazów również gdy homomorfizm f_i wysyła nieneutralne elementy na neutralny. Każde słowo zredukowane jest iloczynem jednoliterowych obrazów j_i, a więc wzór na f jest wymuszony. Dopiero po dowodzie własności uniwersalnej przenosi się postać normalną do P przez jedyny izomorfizm zgodny z zanurzeniami. Nie ma cyklu dowodowego.
- Końcowe przypadki: I pusty lub wszystkie grupy trywialne dają grupę trywialną; jeden nietrywialny czynnik daje izomorfizm przez jego zanurzenie; dwa różne indeksy z nietrywialnymi czynnikami dają nieskończenie wiele różnych słów naprzemiennych. Nie trzeba wybierać reprezentantów w nieskończonej rodzinie. Zapis symboli, definicje i terminologia są zgodne z zakresem szkicu, a oba wcześniejsze odsyłacze AA-07 istnieją.

### E3 — kontrola sceptyczna
- aa:prz:free-product-cyclic: czynniki mają jawnie określone elementy i mnożenie przez rzędy generatorów; b^2 to jedna litera, nie dwie. W iloczynie ab^2aaba jedyne wskazane kolejne redukcje aa, b^2b, aa dają odpowiednio ab^2ba, aa i epsilon. Wszystkie użycia elementu neutralnego wynikają z a^2=e i b^3=e. Nierówność ab i ba wynika z różnych ciągów indeksów w zredukowanych słowach, a nie z założenia o nieprzemienności dowolnych czynników. Dla różnych dodatnich n słowa (ab)^n mają różną długość 2n i są zredukowane, co dowodzi nieskończoności iloczynu skończonych czynników.
- Rachunki w tekście poza jawnym przykładem, w tym lewa odwrotność, porównania realizacji oraz przypadki graniczne, pokryto w DG-01. Nie stwierdzono koniecznej korekty ani nowej propozycji przykładu. Zachowano wcześniejsze regresje jako pomocnicze dowody kontroli; nie powtarzano ich.

### Przygotowanie integracji
Proponowane umiejscowienie: po omówieniu generatorów i prezentacji grup, przed grafem warstw i twierdzeniem Nielsena–Schreiera. W tym miejscu dostępne są wcześniejsze definicje grupy wolnej i stosu. W KAT-06 zachować konstrukcję prezentacyjną jako alternatywną realizację koproduktu; AT-04 stosuje postać normalną przy van Kampenie. Oba powiązania tematyczne nie są przesłankami szkicu. Przed zapisem kanonicznym trzeba jeszcze potwierdzić przydział zakresu, sprawdzić właścicieli i etykiety w pozostałych aktywnych i dostępnych archiwalnych źródłach, ustalić odsyłacze kwalifikowane i zabezpieczyć niezmienność wcześniejszej treści. Nie wykonywano tej pełnej kontroli w tej iteracji. Wcześniejsza niespójność bloba AT-04 w inwentaryzacji pozostaje odnotowana; bieżące źródło zgodne z oboma odczytami.

Werdykt: procedura 2+1 zakończona merytorycznie; E3 (1 jawny przykład wraz z rachunkami w tekście) i DG-01 (3 bloki proof, 2 definicje, argumenty poza blokami proof) PASS w zakresie szkicu. Bez koniecznych poprawek. Formalne statusy po integracji i CI/PDF; nie zmieniano źródeł TeX ani rejestrów kanonicznego AA-07. Następny etap: przygotowanie i wykonanie bezpiecznej integracji AA-07, następnie odbiór techniczny.

## AA-07 — integracja (2026-12-06)

Włączono odebrany materiał do AA-07 (blob 80e92d9218640b868fec364f02ed9ad75e878119) po prezentacjach, przed grafem warstw. Zachowano wszystkie dotychczasowe dowody i etykiety. Raport: `audits/abstract_algebra/2026-12-06-AA-07-supplement-integration.md`. Zidentyfikowano powtórzenie binarnego przypadku w DG-05; jego bezpieczne uzgodnienie z ogólnym twierdzeniem AA-07 i zależnością DG-07 pozostaje otwarte. KAT-06 i AT-04 zachowano. CI/PDF i formalne E3/DG-01 oczekują, a AA-05 nadal wymaga potwierdzenia po naprawie notacji. Następny krok: odbiór techniczny AA-07 i rewalidacja zależności.

## AA-07 — pierwsze CI po integracji

Naprawiono licznik w teście przekrojowym i dwa kontekstowe rozstrzygnięcia terminologiczne na aktualnym blobie, bez zmian TeX. Szczegóły w raporcie integracji. Nowy CI/PDF oczekuje. AA-05: ponowienie CI 47636949345 PASS wraz z kompilacją, kontrola wizualna jeszcze otwarta.

## AA-05 — lokalny odbiór zmiany notacji

Ponowiony CI 47636949345 PASS; artefakt 15982123789 (219 stron), strony fizyczne 44–45 obejrzane, definicja i zmieniony dowód sprawdzone. Blob źródła i wcześniejsze zależności zgodne. Szczegóły w raporcie AA-05-multiset-notation.md. Formalna aktualizacja rejestrów i zależności pozostaje otwarta. AA-07: bramka notacyjna 47645547764 PASS; CI algebry 47645547753 nadal w toku.


## AA-05 i AA-07 — końcowy odbiór (2026-12-06)

E3 i DG-01 formalnie przywrócone na aktualnych blobach. CI 47645547753: 3730/3730 PASS, notacja 47645547764 PASS, PDF 222 strony, artefakt 15986525237; obejrzano strony fizyczne 44–45 i 68–71. Uzgodniono po 23 powiązania zależności w obu rejestrach, zachowując historię i statusy niezmienionych rozdziałów. Raport: `audits/abstract_algebra/2026-12-06-AA-05-07-final-supplement-acceptance.md`. Globalne CI 47645547768: 3 wcześniejsze błędy DT/AF-24 poza zakresem. Następny etap: AA-16–18 — ustalenie właścicieli materiału i opracowanie osobnego szkicu; po 2+1 oraz E3/DG-01 integracja. Globalny audyt całego AA pozostaje po zakończeniu rozbudowy.

## AA-16–18 — przygotowanie szkicu (2026-12-06)

Właściciel proponowany: AA-16, po sekcji o sumie prostej i krótkich ciągach dokładnych, przed modułami rzutowymi. AA-17 pozostaje klasyfikacją modułów nad PID, AA-18 teorią iloczynu tensorowego. Nie zmieniano żadnego kanonicznego źródła.

Źródła odczytane: AA-05 (28fd9340; definicja wielozbioru), AA-13 (b3c5c6be; moduły skończenie generowane nad pierścieniem przemiennym), AA-14 (68b8a9a6; pierścienie artinowskie), AA-15 (466b858b), AA-16 (c5875d5f), AA-17 (b15987f2), AA-18 (f2c0ed70), TR-01 (d6dbcf78), TR-02 (5b9d126c), KAT-22 (a3e3cb00), KAT-23 (de7fcd06), KAT-49 (efe5ce6b), ALG-00 (69223257), ALG-04 (f41dfeca), ALG-17 (99497485), DG-05 (e1ef1364). Sprawdzono także dostępne monolity historyczne DG-05, ALG i KAT. ALG-17 zawiera lokalną wersję długości i addytywności, KAT-49 zawiera szczególny przypadek Jordana–Höldera dla skończenie wymiarowych modułów. TR-01/02 zachowują dowody Maschkego i Schura dla reprezentacji; ogólny lemat o homomorfizmach prostych w szkicu nie wykorzystuje tych późniejszych wyników. ALG-17 i KAT-49 zachować do uzgodnienia po integracji; nie wycofywać ich dowodów w tej sesji. Kontrola wszystkich pozostałych archiwów nieukończona.

Szkic: `drafts/pl/abstract_algebra/aa16-moduly-proste-polproste-i-dlugosc.tex`, blob `3f4a73abc2158baaf4d250746c619b4f2781c549`. Zakres: definicje prostoty, półprostoty, długości, szeregów kompozycyjnych, warunków łańcuchowych; proste jako ilorazy modułu regularnego, homomorfizmy prostych, równoważności półprostoty dla dowolnej rodziny, addytywność długości, istnienie i jednoznaczność czynników kompozycyjnych, kryterium ACC/DCC. Nie dodano nowych bloków przykładowych. W E3 sprawdzić argumenty w tekście, w tym przypadek zerowy i liczbę składników półprostych. W szczególności nie utożsamiać skończonej długości z półprostotą, ani prostego modułu z modułem wolnym.

Kontrola statyczna szkicu: 10 unikatowych etykiet, 10 wystąpień lokalnych odsyłaczy rozwiązywalnych w AA-05, AA-16 lub szkicu, poprawne zagnieżdżenie środowisk. Cztery odsyłacze tematyczne do TR-01/02, ALG-17 i KAT-49 mają istniejące cele. Brak pełnego checkoutu i kompilacji; nie nadano statusu matematycznego. Kolejny krok: pierwszy pełny odczyt naprawczy szkicu, szczególnie Zorn, nieskończone sumy, addytywność i Jordana–Höldera.


## AA-16 — pierwszy odczyt naprawczy (2026-12-06)

Szkic `aa16-moduly-proste-polproste-i-dlugosc.tex`: blob 3f4a73abc2158baaf4d250746c619b4f2781c549 → 6fd1d6bed8c1d7ad464ebaeb184ced9ba0c7c02b, commit 922ab6766d3ffe4184704e575c4ceac3a8c5d48c. Odczytano całość: 7 dowodów, 3 definicje, argumenty poza blokami proof. Bez nowych przykładów i twierdzeń. Bezpośrednio potwierdzono AA-05 (28fd9340441c4a08fbd222caf85a2b4ae307bb35), AA-13 (b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76), AA-14 (68b8a9a6a5e45767d19f72b2d3af2e955952ac21) i AA-16 (c5875d5f80df3dfc69a7842c8afc1b8c22c1a794); sprawdzono konstrukcję ilorazu, kryterium podmodułu, sumę prostą, pierwszy izomorfizm, rozszczepienie i notację wielozbiorów. Nie powtarzano pełnego odczytu kanonicznego rozdziału.

Pokrycie i konieczne naprawy:
- aa:def:simple-semisimple-module i aa:prop:simple-module-quotient: definicja lewego modułu regularnego przed pierwszym użyciem, suma algebraiczna dowolnej rodziny, liniowość odwzorowania sumującego, jawna odpowiedniość ideałów lewostronnych i podmodułów ilorazu oraz generator niezerowego modułu prostego. Bez założenia przemienności. aa:lem:simple-module-hom: jądro, obraz i liniowość odwrotności poprawne.
- aa:tw:semisimple-module-equivalences: uzupełniono hipotezy lematu Zorna, w tym pusty łańcuch i skończony wybór z łańcucha; rozpisano iniektywność sumy, zerowe przecięcie z N i ścisłość rozszerzenia rodziny maksymalnej. W drugiej implikacji sprawdzono dziedziczenie dopełnień, istnienie maksymalnego podmodułu cyklicznego, prostotę ilorazu, iniektywność i surjektywność ograniczenia rzutu. Rozpisano surjektywność dla ilorazu półprostego oraz obie strony równoważności z rozszczepianiem krótkich ciągów dokładnych.
- aa:def:module-length-composition, aa:tw:module-length-additivity i aa:tw:module-composition-existence: kontrola niepustości zbioru długości, zachowania ścisłości przeciwobrazów przez surjekcję, argumentu o jednoczesnych równościach obrazów i przecięć, złączenia łańcuchów maksymalnej długości oraz indukcji po czynnikach prostych. Przypadki A=0, C=0, M=0 objęte dowodami. Nie stwierdzono koniecznej korekty tych trzech jednostek.
- aa:tw:module-jordan-holder: zdefiniowano wielozbiór czynników i przypomniano znaczenie uplus przed użyciem; uzasadniono maksymalność przedostatnich podmodułów, długości n-1, liniowość obu ograniczeń rzutów i stosowanie pierwszego izomorfizmu. Sprawdzono gałęzie U=V i U≠V, n=0,1,2 oraz W=0, dołączanie prostych ilorazów i równość funkcji krotności. Dowód indukcyjny nie korzysta z twierdzenia Jordana–Höldera dla grup ani z późniejszych wyników.
- aa:def:module-chain-conditions i aa:tw:module-finite-length-acc-dcc: rozpisano argument kolejnych wyborów przy braku maksymalnego właściwego podmodułu, sprzeczność z ACC, zakończenie przez DCC, przypadek M=0 oraz prostotę ilorazów. Końcowy argument o liczbie składników półprostych: dołączono brakujący końcowy punkt M przy ograniczeniu dolnym i wykazano izomorfizm kolejnych ilorazów ze składnikami w przypadku skończonym, włącznie z pustą rodziną.

Kontrola statyczna przed zapisem: 10 etykiet w identycznej kolejności, 15 wystąpień lokalnych ref rozwiązywalnych w szkicu, AA-05 lub AA-16, poprawne zagnieżdżenie środowisk. Cztery odsyłacze tematyczne pozostawiono niezmienione; ich cele sprawdzono podczas przygotowania szkicu, nie ponawiano w tej iteracji. Pełne przeszukanie pozostałych archiwów, checkout, skanery globalne, kompilacja i PDF pozostają otwarte. Kanoniczny AA-16 i jego rejestry bez zmian. Odczyt zawiera poprawki, więc stabilizacja 0/2; następny etap: pierwszy pełny czysty odczyt szkicu na aktualnych źródłach, przed drugim i sceptycznym odbiorem E3/DG-01.