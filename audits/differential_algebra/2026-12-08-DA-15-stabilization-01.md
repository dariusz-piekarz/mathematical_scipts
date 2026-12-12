# DA-15 — pierwsza stabilizacja teorii

2026-12-08. Punkt kontrolny 8646b07cf2dc2c6dbba23d3a603c75e698e312a3; źródło przed zmianą ff70f04b884db87d14edf7b781ced662589bed9f. Pięć bezpośrednich zależności zgodnych z poprzednim audytem. Odczyt ośmiu dowodów i kontrola twierdzenia cytowanego z wykorzystaniem poprzednich dowodów źródłowych.

| Jednostka | Kontrola | Wynik |
|---|---|---|
| da:st:differential-module-matrix | Zmiana bazy P i warunek DH=BH-HA mają poprawne znaki, rozmiary i przypadki zerowe. Odwrotna zmiana P^-1 jest zgodna z regułą iloczynu. | PASS |
| da:st:differential-modules-abelian | Hom jest C-liniowe, biprodukty, jądra i kojądra istnieją; odwrotność bijektywnego morfizmu komutuje z operatorami. Kryterium KAT-22 sprawdzone w rzeczywistym źródle. | PASS |
| da:st:differential-modules-tensor | Relacja równoważąca, operator dualny, funktorialność i komutator poprawne; zgodność jednostki wymaga osobnego zastosowania Leibniza, ewaluacja powinna mieć jawną regułę. Konwencja ewaluacji/koewaluacji zgodna z KAT-21. | POPRAWIONO — rewalidacja |
| da:lem:horizontal-independence | Minimalna skończona relacja po normalizacji; jej pochodna ma mniej wyrazów, a więc wszystkie współczynniki stałe. Ograniczenie wymiaru również dla M=0. | PASS |
| da:lem:trivial-subquotients | Minor wybiera projekcję; przeciwobrazy stałych wektorów są poziome przez niezmienniczość i iniektywność. Dopełnienie nad C_E pozostaje bazą nad E. W=0, W=E^n obsłużone. | PASS |
| da:thm:solution-functor | Wierność i dokładność z rang poprawne, ale zgodność różniczkową izomorfizmu przestrzeni dualnej po zmianie skalarów oraz naturalność i jednostkę funktora należało rozwinąć. | POPRAWIONO — rewalidacja |
| da:thm:pv-solution-equivariance | Poprawne zstępowanie współczynników przez E^G=K; brakowało jawnej konstrukcji zredukowanego schematu grupowego oraz uzasadnienia, że równości na GxG wyznaczają równości regularne. Zamiast nowej zależności od ALG wprowadzono elementarny argument z niezależnością czynników tensora w tym samym zakresie. Uzupełniono półliniowość i równanie zstępowania. | POPRAWIONO — rewalidacja |
| da:thm:pv-tannakian-equivalence | Istotna małość i zamknięcie operacyjne; jawne użycie cytowanej istotnej surjektywności; przeniesienie automorfizmu przez 1 tensor i niezależne od wyboru dzięki pełnej wierności. Wykorzystano poprzednią kontrolę źródeł, bez ponownego cytowania jako własnego dowodu. | PASS (lokalny blok bez zmian; formalny odbiór po rewalidacji poprzedzających jednostek) |

Twierdzenie o rekonstrukcji pozostaje jawnie zewnętrzne, hipotezy zgodne z raportem naprawczym. Nie dodano nowych etykiet, tez ani przykładów. Zmiany (9): jawne kwantyfikatory; zgodność jednostki; definicja ewaluacji; zgodność zmiany skalarów; naturalność i koherencja funktora; konstrukcja zredukowanej grupy bez niejawnego odwołania do Nullstellensatzu; półliniowość i prawo działania; użycie jawnego argumentu; jawne równanie zstępowania. Porównanie bloków dowodowych: zmienione wyłącznie 3,6,7; pozostałe pięć identycznych. Kontrola statyczna 15 etykiet, 23 odsyłaczy, środowiska zbilansowane. Pierwsza stabilizacja 5/8 czystych odczytów, 3/8 do rewalidacji. Przy rewalidacji uwzględnić użycie poprawionych konstrukcji w ostatnim dowodzie, bez ponownego pełnego audytu jego niezmienionego bloku. Przykłady pozostają otwarte. Własność i import KAT przed integracją, brak nowego CI, brak formalnego E3/DG-01. DA-13/14 odroczone zgodnie z poleceniem użytkownika.

Następnie: rewalidacja trzech zmienionych jednostek oraz kontrola zachowanego ostatniego dowodu względem ich uzupełnień.
