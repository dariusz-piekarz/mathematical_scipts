# ALG-14 — audyt miejsc scalenia DG-01 i E3, 04.12.2026

Odnaleziono wcześniejszy [raport](2026-11-29-ALG-14-draft.md), który dokumentuje pełne matematyczne 2+1 i odbiór wizualny 37-stronicowego PDF na blobie cca4791489de8caae438b8d96af68a17cbbb8b56 (CI 46313308289, artefakt 15331210020). Nie jest to dowód odbioru scalonego źródła.

Porównanie pełnych źródeł: między cca4791489de8caae438b8d96af68a17cbbb8b56 a 32792e80f542842b522165337f0809b76f1a4740 zmieniło się dokładnie siedem wierszy: formy „włączenie” → „zanurzenie” (131, 539, 540, 543, 544, 3093, 3183). Matematyczne znaczenie, etykiety, cele i dowody zachowane. Po scaleniu acdd725105747868cfab266ca6123b9f21ca5033 sekcje 1–7 identyczne z 32792e80f542842b522165337f0809b76f1a4740; w sekcjach 8–10 zachowane całe wcześniejsze sekcje, dodane końcowe przykłady; w 11 dodano lemat, twierdzenie i przykład oraz zaktualizowano uwagę o zakresie dowodu.

## Kontrola punktów styku

Ponownie odczytano pięć dodanych przykładów, lemat o parowaniach i dowód dualności wszystkich snopów lokalnie wolnych. Sprawdzono:
- krzywa sześcienna: wielomian jednorodny niezerowy daje iniekcję na każdym standardowym otwartym; iloraz części jednorodnych i wymiary, minimalny próg znikania 1;
- liczby dualne: uzupełniono definicję X, współrzędnej t, trywializacji, różniczki i bazy Laurenta; dwa generatory H¹, niepłaska specjalizacja mimo zachowania kohomologii, wyższe stopnie zerowe;
- podwojony początek: uzupełniono sprawdzenie quasi-zwartości przekątnej na czterech otwartych iloczynu i doprecyzowano, że to wyższy obraz prosty R¹ nie jest koherentny; rachunek i naturalna zmiana bazy poprawne;
- niepłaska zmiana bazy dla snopa lokalnie wolnego: dopisano założenie o ciele i współrzędną; sprawdzono obie macierze odwrotne, warunek sb=0, lokalizacje, włókno i p płaski oraz rzutowy; poprawiono „izomorfia”;
- parowanie: sprawdzono regułę Leibniza, redukcję wyrazów nadmiarowych ze znakami, zgodność łączników i naturalność. Termin „kobrzeg” zastąpiono „brzeg”. W twierdzeniu dopisano jawnie hipotezę ciała i całkowitość n. Indukcja jest prawidłowa: w stopniu q najpierw surjektywność dla wszystkich snopów, potem iniektywność z wykorzystaniem tej surjektywności dla jądra; nie użyto kołowego założenia;
- punkt w P²: dopisano hipotezę ciała, ujednolicono pisownię iniektywny i rezolucja. Sprawdzono dokładność kompleksu Koszula na trzech otwartych, obliczenie Ext przez dwa krótkie ciągi, znikanie wszystkich grup Ext dla O(-1) i O(-2), wynik Ext²=k bez użycia ogólnej dualności.

Poprawka: commit db51729d8edb5262531aef99c5175ffaf8b4296e, blob ab1ff035211aaa78c3aa1112b163e39969a8ebaa. 69 etykiet, 131 lokalnych odsyłaczy (bez braków). Audyt naprawczy, nie czysty: nowy zmieniony zakres wymaga 2+1. Historyczne dowody audytów zachowujemy jako udokumentowane pokrycie niezmienionego materiału, nie nadajemy automatycznie nowemu blobowi statusu 3/3. W szczególności sprawdzić zmienione bloby zależności względem historycznych dowodów, a nie zakładać ich identyczności.

CI scalenia 47364978152 SUCCESS i bramka 47364977928 SUCCESS dla poprzedniego blobu acdd725105747868cfab266ca6123b9f21ca5033. Nie stanowią końcowego CI nowego blobu. Integracja do aktywnego tomu, odbiór aktualnego PDF i rejestry pozostają otwarte. Nie powtarzać audytów przykładów oddzielnie od DG-01. Następnie ukierunkowany czysty odczyt zmienionego zakresu i uzgodnienie zależności.
