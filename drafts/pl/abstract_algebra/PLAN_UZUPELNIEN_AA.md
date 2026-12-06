# Uzupełnienia AA — plan roboczy od 2026-12-06

Zakres zatwierdzony przez użytkownika: trzy odrębne bloki opracowane poza skryptem. AP i ANP odłożone. Nie modyfikować kanonicznych AA-05, AA-07, AA-16–18 podczas opracowania. Nie aktualizować ich historycznych statusów na podstawie szkiców.

| Blok | Zakres | Stan |
| --- | --- | --- |
| AA-05 | Prostota A_n (n>=5), Zassenhaus, udoskonalenia Schreiera | stabilizacja 2/2; oczekuje na sceptyczny odbiór E3/DG-01 |
| AA-07 | Iloczyny wolne, postać normalna, własność uniwersalna | oczekuje; AT-04 stwierdza postać normalną, KAT-06 przedstawia konstrukcję przez prezentację; sprawdzić pełne dowody i właściciela |
| AA-16–18 | Moduły proste, półproste, skończona długość, szeregi kompozycyjne | oczekuje; zachować Maschkego/Schura w TR i formalizm KAT; wybrać dokładne miejsce po odczycie zależności |

Aktywny przydział tej sesji: wyłącznie szkic AA-05. Następne bloki nieotwarte do stabilizacji poprzedniego. Plan nie zmienia wcześniejszych przydziałów do źródeł kanonicznych.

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
- aa:prz:alternating-simple-threshold: V4 jest normalna na podstawie sprawdzonego przykładu AA-04; A3 ma rząd pierwszy. Teza nie twierdzi, że A3 jest nieprosta.
- aa:prz:schreier-klein: dla (0,0) ilorazy są trywialne, dla (0,1) G/U odpowiada V/0, dla (1,0) U/0 odpowiada G/V, dla (1,1) oba czynniki trywialne. Obliczenia i liczebności są zgodne z twierdzeniem.

Dodatkowa jednorazowa regresja niezależna od poprzedniego testu permutacji: wyliczono wszystkie podgrupy i pary (A,A') z A' normalną w A, a następnie wszystkie uporządkowane pary takich par w S3 (144), A4 (529) i D8 (900). Łącznie 1573 konfiguracje; 0 błędów normalności, równości jąder, surjektywności lub zgodności rzędów ilorazów. Regresja sprawdza rachunek skończonych modeli, nie zastępuje dowodu ani trwałego CI.

Korekta wyłącznie odsyłaczowa: commit 7649a9ab58fea5c17c1c1c3a637126e402a34d54, nowy blob 4426d6c1d0637b73e908ca18f15f986f5af6e32c. Dodano pięć jawnych wystąpień odsyłaczy do już używanych twierdzeń AA-02 (Lagrange, pierwszy izomorfizm, odpowiedniość). Sprawdzenie odwracalnego diffu potwierdziło identyczność pozostałej treści, twierdzeń, dowodów, przykładów i znaczenia. Wszystkie 12 wystąpień ref rozwiązywalne w szkicu lub zweryfikowanych źródłach AA-02/04/05. Korekta nie resetuje stabilizacji.

Werdykt: stabilizacja 2/2 w zakresie szkicu, bez koniecznych poprawek merytorycznych. Odbiór sceptyczny E3/DG-01 jeszcze otwarty. Nie przeprowadzano kompilacji, nie zmieniano kanonicznych rozdziałów ani formalnych rejestrów; globalna kontrola duplikatów pozostaje otwarta.
