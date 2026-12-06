# Uzupełnienia AA — plan roboczy od 2026-12-06

Zakres zatwierdzony przez użytkownika: trzy odrębne bloki opracowane poza skryptem. AP i ANP odłożone. Nie modyfikować kanonicznych AA-05, AA-07, AA-16–18 podczas opracowania. Nie aktualizować ich historycznych statusów na podstawie szkiców.

| Blok | Zakres | Stan |
| --- | --- | --- |
| AA-05 | Prostota A_n (n>=5), Zassenhaus, udoskonalenia Schreiera | pierwszy czysty odczyt; 1/2 |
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
