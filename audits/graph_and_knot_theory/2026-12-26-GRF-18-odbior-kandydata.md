# GRF-18 — grafy losowe, progi i przejścia fazowe

Bazowy GW-42 `79e8c2dfffc76917d3e38a5e5ffe8adf0d4b729b`, wydzielony fragment `a59eb2611378cc66c37fb2fd081538424b8630f0`; kandydat GRF-18 `15efe54cfca454e204e4768bbd2425777bc185dd`. Zachowano wszystkie 17 dowodów, 6 przykładów, 2 TikZ, 6 definicji, 9 twierdzeń, 7 stwierdzeń, 1 wniosek i istniejące etykiety, po normalizacji dwóch niesemantycznych zmian zdań w celu poprawy składu. Dwa wcześniejsze rozdziały metody pierwszego/drugiego momentu i probabilistycznego oszacowania Ramseya są w GRF-17; nie powtórzono ich. Stare aktywne GW-42 bez zmian.

## Audyty nowej teorii i zmian migracyjnych

Pierwszy odczyt M/DG-01: dostosowano zapowiedź i podsumowanie, odsyłacze do lematu o pierwszym i drugim momencie oraz twierdzenia o kodzie Prüfera są wcześniejsze. Uzupełniono wykładniczą koncentrację liczby krawędzi i wszystkich stopni przy użyciu istniejącej nierówności Hoeffdinga P1-11 (ch:advancedlimits, dokładne twierdzenie dla niezależnych składników z przedziałami [a_k,b_k]). Liczba krawędzi jest sumą N=binom(n,2), stopień sumą n−1 wskaźników Bernoulliego; wszystkie składniki w każdej z tych sum są niezależne, ich przedziały mają długość 1.

Drugi odczyt M/DG-01: dla każdego stopnia zastosowano nierówność osobno, następnie oszacowano prawdopodobieństwo sumy n zdarzeń; brak założenia niezależności stopni całego grafu. Podstawienie t_n daje 2n^(-α) dla α>0, poprawne niezależnie od ciągu p_n. R3: n≥2 zapewnia dodatnie mianowniki N i n−1; p∈[0,1] uwzględnia przypadki zdegenerowane; t>0, α>0 jawne. S3: wszystkie zmienne losowe, parametry i zakres maksimum jawne. E3: n=1000, p=1/2, t=80, 2000exp(−12800/999)=0,0054512499…<0,006; stąd stopnie 420–579 z prawdopodobieństwem >0,994. Brak nowych całek.

## Odbiór techniczny kandydata

Test `grf/test_grf18_concentration.py`: wszystkie środowiska zachowane po normalizacji dwóch zdań, 200 dokładnych oszacowań prawdopodobieństw (enumeracja wszystkich grafów na 2–5 wierzchołkach, pięć parametrów p i pięć progów, osobno liczba krawędzi i maksimum stopni), PASS. 390 jednoznacznych etykiet GRF-01–18, wszystkie lokalne odsyłacze i kwalifikowany cel P1-11 sprawdzone. Kontrole terminologiczne 0 naruszeń.

Izolowany PDF 159 stron, SHA-256 `c2f62cc35544b0435d0b8eba836c44ea47418af4bc6a3654b84dbb4e0cad6e2c`. Log bez przepełnień, niezdefiniowanych odsyłaczy i powtórzonych kotwic. Spis i strony 146–159 przejrzane, w tym dokładnie nowa koncentracja na stronie 147. Dostosowano szerokości pól numeracji w spisie treści (18.10 czytelne), dodano barierę rysunku przed podsumowaniem, dzięki czemu wykres przejścia fazowego nie rozdziela listy podsumowującej. Odbiór kandydata merytoryczny i izolowany techniczny PASS. Produkcyjny CI/PDF po integracji.
