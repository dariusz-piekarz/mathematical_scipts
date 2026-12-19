# AT-18 — audyt sceptyczny, poprawki (2026-12-06)

Faza: skeptical_repair; clean: false. Wejście 826cfbcdf401673052ab17ffd746f3a87dd2db57 (stabilizacja 2/2); wyjście dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328 (b12f9ce). Nie zaliczamy +1 ani nie przenosimy dwóch czystych odczytów na nowy blob. Stabilizacja aktualnego źródła 0/2.

## Ustalenia
- Ponownie odczytano dowód porównawczy AT-18, twierdzenie DG-18 o rozmaitościach stabilnych oraz argument sklejania i znaków w thm:brzeg-morse-17. W szczególności DG-18 rozpatruje ogólną metrykę (nie zakłada gładkiej linearyzacji), a czynnik znaku zależy tylko od wymiarów bloków. Nie zmieniano tego źródła.
- W AT-18 brakowało jawnego przejścia od ewaluacji klas Thoma do stwierdzenia, że rdzenie są bazą całkowitą we wszystkich stopniach. Sama niezależność i równość rang nie wykluczają podgrupy skończonego indeksu, np. 2Z w Z. Wprowadzono A_j i L_j, z L_j A_j=id; rozszczepienie C_j=im A_j ⊕ ker L_j oraz wolność i ranga C_j dają ker L_j=0. Argument obejmuje najwyższy stopień j=n (współrdzeń jest punktem), stopnie bez generatorów oraz rozmaitości nieorientowalne.
- Doprecyzowano konstrukcję dysków z lokalnych regularnych poziomów ograniczenia funkcji do rozmaitości stabilnej/niestabilnej. Kołnierz przepływowy i ścisły spadek zapewniają gładkość i brak samoprzecięć.
- Dla j=0 osobna konstrukcja funkcjonału przez lokalnie stałą funkcję o odpowiednim znaku, bez odwoływania się do twierdzenia Thoma dla wiązki rzędu zero; jawna konwencja orientacji punktów przez znak generatora H_0. Dla j=n rozpatrzono pustą sferę pasa.
- Nie zmieniano przykładów, listingu, schematów ani innych rozdziałów. Kontrola porównawcza bloków: 9/10 dowodów, 4/4 przykładów, 2/2 schematów, 1/1 listing bez zmian. Poprawiono jeden dowód i konwencję orientacyjną przed nim.

## Kontrola techniczna
Ponowny odczyt po zapisie: 1250 wierszy, 13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, prawidłowe zagnieżdżenie środowisk, brak zakazanych wzorców sekwencj/tensorowan. Na poprzednim źródle CI AT17–18 47637842622, AT18–DG18 47637842645 i bramka notacyjna 47637842626 PASS; globalny AT 47637842559 FAIL. Na b12f9ce wszystkie sprawdzone przebiegi były w toku: AT17–18 47640689230, AT18–DG18 47640689231, notacja 47640689150, globalny AT 47640689139. Nie wykonywano ponownie testu listingu ani wizualnego odbioru PDF.

Następnie dwa odczyty stabilizacyjne aktualnego źródła, ze szczególną kontrolą zmienionej jednostki i zachowanych zależności, potem ponowiony audyt sceptyczny. Formalne E3/DG-01 pozostają otwarte.
