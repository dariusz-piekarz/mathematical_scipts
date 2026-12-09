# AZ1-07 — domknięcie pierwszej czystej stabilizacji

Źródło drafts/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, blob 2e5856320e88a8cb35b341820b96151b3ffa91d6, wejście 86a3d11d466b0e575b5153a71b2a63a252e3416c. Odczyt przyrostowy po raporcie 2026-12-09-AZ1-07-stabilization-01-repair.md. Wcześniejszy niezależny odczyt 50 grup dał R3 50/50 i S3 42/50 bez zmian; naprawiono 8 grup. W obecnym odczycie nie zmieniono TeX.

| Grupa | R3 | S3 | Wynik niezależnego odczytu po naprawie |
|---|---|---|---|
| 4 | PASS | PASS | Ciągłe formy stopnia 1 na zwartej zorientowanej podrozmaitości 1-wymiarowej mają zwarty nośnik i są całkowalne zgodnie z AM2-38. Współrzędne ograniczone do stycznych, zgodność z lokalnymi parametrami i AZ1-05. Jednokrotność i regularność eliminują wielokrotne zliczanie; skończone punkty sklejenia miary H¹ zero. |
| 15 | PASS | PASS | Drogi traktowane jako C-wartościowe funkcje na ustalonych przedziałach; dla U1⊆U2 zbiór generatorów jest rzeczywiście podzbiorem. Przedłużenie zerem współczynników jest injektywne, ograniczenie odwrotne na łańcuchach o śladzie w U1. Nie zmienia zredukowanego zapisu, śladu ani całek; operator brzegu zachowany przez analogiczne przedłużenie współczynników punktowych. |
| 32 | PASS | PASS | C_{a,b}=C([a,b],C), maksimum istnieje, metryka skończona i aksjomaty wynikają punktowo; skrót d_C (kaligraficzne C) jawnie wprowadzony, odróżniony od metryki płaszczyzny. |
| 35 | PASS | PASS | d_C(γ,α)<d/3 gwarantuje min odległości >2d/3; d_C(γ,η)<2d/3 daje poprawne użycie lematu dla bliskich dróg. Jednoznaczność i zgodność z indeksem całkowym. |
| 36 | PASS | PASS | r<(d-e)/4 daje r<d/3 i r<(d-e)/3; e+2r<d-r<min odległości γ od w. Notacja zgodna z grupą 32. |
| 37 | PASS | PASS | Zbieżność jednostajna w tej samej przestrzeni funkcji daje próg N z d_C(α_n,α)<d dla n≥N; indeksy istnieją i są równe. |
| 38 | PASS | PASS | P=[a,b]×[0,1], d_P jest metryką maksimum wyznaczającą topologię produktową. Zwartość i unikanie w dają dodatnie minimum d. Jednostajna ciągłość H względem d_P gwarantuje błąd ≤d/2, zatem stabilność indeksu i lokalną stałość na całym przedziale. |
| 44 | PASS | PASS | Zmiana sformułowania nie wpływa na konstrukcję: dwie drogi dają różnicę całek w 2πinZ, dzielenie przez n i okresowość exp zachowują wartość; g nie znika. |

## Kontrola styków (11 grup, bez nowych defektów)
- 5, 8: zespolony Green i wycięte koło. Definicja całki brzegowej zgodna z AM2-38/40; addytywność po rozłącznych składowych, odwrócenie orientacji wewnętrznego okręgu i zgodność jego całki z dodatnią parametryzacją.
- 16–20: brzeg i cykl, całka po łańcuchu, zastąpienia dróg, rozkład grafowy, indeks. Przedłużenie zerem nie zmienia współczynników istniejących generatorów; każda zamknięta droga z rozkładu ma ślad w pierwotnym śladzie; całka i indeks zachowane przy zmianie otwartego zbioru otaczającego ślad.
- 22–24: lemat separacyjny. Kwadraty i ich cykle można rozpatrywać w C lub U, a po anulowaniu krawędzi cykl w U bez K; jest to dokładnie przypadek ograniczenia współczynników. Punkt spoza pierwotnych krawędzi dopuszcza sumowanie indeksów, punkt na usuniętej krawędzi rozlicza lokalna stałość.
- 49: zastosowanie lematu w V=C bez B i przejście do U=V bez A. Ślad cyklu mieści się w U, rozkład i indeks nie zależą od otaczającego zbioru otwartego. Sprzeczność pozostaje poprawna.

Porównanie bloków starego i nowego źródła wskazuje zmiany w kontekście brzegowym przed pierwszą jednostką, definicji cyklu, kontekście sekcji 5 następującym po wniosku globalnym, jednostkach definicji i stabilności indeksu ciągłego, homotopii i kryterium pierwiastka. Zachowano dowód pierwszego odczytu dla niezależnych niezmienionych jednostek. Ponowny odczyt 8 zmienionych grup oraz 11 styków daje 19/19 R3 i S3 PASS; łączne pokrycie pierwszej stabilizacji wynosi 50/50 grup dla obu standardów. Nie uruchomiono kolejnej stabilizacji.

Statyka: 27 różnych etykiet, 21 dowodów, 56 kwalifikowanych wystąpień i 29 lokalnych odsyłaczy (85 łącznie). Brak brakujących celów i kolizji z 12 plikami zależności, wszystkie bloby zależności zgodne z ostatnim odczytem; środowiska zbilansowane. Brak starego zapisu d_infty i d_par. Ponownie odczytano dokładne tezy AM2-38 (całka z formy i lokalne parametry), AM2-40 (Green), AZ1-05 (droga, reparametryzacja i składanie), AZ1-03 (wykładnicza). 

Pierwsza czysta stabilizacja 1/2 zamknięta przyrostowo na blobie 2e5856320e88a8cb35b341820b96151b3ffa91d6. Druga niezależna stabilizacja i sceptyczny odbiór pozostają otwarte. Pełny resolver i archiwa, kompilacja, CI/PDF, formalne E3/DG-01 i integracja ITER6 nie były wykonywane.
