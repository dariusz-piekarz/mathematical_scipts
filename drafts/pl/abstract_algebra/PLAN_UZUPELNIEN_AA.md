# Uzupełnienia AA — plan roboczy od 2026-12-06

Zakres zatwierdzony przez użytkownika: trzy odrębne bloki opracowane poza skryptem. AP i ANP odłożone. Nie modyfikować kanonicznych AA-05, AA-07, AA-16–18 podczas opracowania. Nie aktualizować ich historycznych statusów na podstawie szkiców.

| Blok | Zakres | Stan |
| --- | --- | --- |
| AA-05 | Prostota A_n (n>=5), Zassenhaus, udoskonalenia Schreiera | szkic po pierwszym odczycie naprawczym; 0/2 |
| AA-07 | Iloczyny wolne, postać normalna, własność uniwersalna | oczekuje; AT-04 stwierdza postać normalną, KAT-06 przedstawia konstrukcję przez prezentację; sprawdzić pełne dowody i właściciela |
| AA-16–18 | Moduły proste, półproste, skończona długość, szeregi kompozycyjne | oczekuje; zachować Maschkego/Schura w TR i formalizm KAT; wybrać dokładne miejsce po odczycie zależności |

Aktywny przydział tej sesji: wyłącznie szkic AA-05. Następne bloki nieotwarte do stabilizacji poprzedniego. Plan nie zmienia wcześniejszych przydziałów do źródeł kanonicznych.

## Odczyt naprawczy AA-05

Plik: [aa05-prostota-an-zassenhaus-schreier.tex](aa05-prostota-an-zassenhaus-schreier.tex), blob 7a43a58e587acbc5d7e3cda1815eb5d13c58dd6d, commit d3aab013e17cd90b24762b3654fbf6e6b2cff370.
Zakres: 5 dowodów, 2 przykłady, 1 definicja, 8 etykiet. Sprawdzono minimalny nośnik permutacji i rozkłady cykliczne dla 3–6 punktów, normalność i jądra w lemacie motylkowym, indeksy w konstrukcji Schreiera i przypadki trywialne. Wprowadzono doprecyzowanie udoskonalenia szeregu długości zero; zamiast ponownego dowodu normalności V4 w A4 użyto istniejących etykiet AA-04 i AA-05. Rozpisano sumę podgrup w przykładzie udoskonalenia. Odczyt zawiera poprawki, więc nie jest czystą stabilizacją.

Sprawdzone źródła odniesienia: AA-04 570163973a744a4221fd8122b90efccaaaa0ec6c, AA-05 97a212c6946ca6a093e57759e246d7eef985925c. W AA-05 istnieje dowód prostoty A5 oraz generowania A_n przez 3-cykle; nowy dowód używa drugiego wyniku, nie powiela pierwszego. Kontrola statyczna: 8 unikalnych etykiet wewnątrz szkicu, 7 wystąpień odsyłaczy rozwiązywalnych w szkicu lub AA-04/05, poprawne zagnieżdżenie środowisk. Kontrola duplikatów w całej bibliotece i pełna walidacja techniczna pozostają otwarte. Brak kompilacji, brak PDF, brak formalnego E3/DG-01.

## Bramka scalenia

Odczyty naprawcze do braku poprawek, następnie 2 pełne czyste odczyty na aktualnych blobach, następnie sceptyczny odbiór merytoryczny E3/DG-01. Dopiero wtedy integracja zaakceptowanego zakresu, techniczne CI/PDF i rejestry formalne. Przed integracją potwierdzić właścicieli, brak duplikatów i konflikty równoległych zmian. Globalny audyt całego AA po zakończeniu wszystkich uzgodnionych uzupełnień. D_{2n} jako notacja grupy rzędu 2n pozostaje osobną naprawą integracyjną; nie zmieniać jej w kanonicznych rozdziałach w tym etapie.
