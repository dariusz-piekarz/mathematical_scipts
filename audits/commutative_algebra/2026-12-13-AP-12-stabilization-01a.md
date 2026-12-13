# AP-12 — pierwsza stabilizacja, partia 01a (13.12.2026)

Odczyt blobu 0b6525d869c8f34941300fc3818a33e9ffdb6e6a, po lokalnych naprawach d32e48e529ffb7b83c3980b3450654034f134ccb. Nie jest czystym odczytem całego rozdziału. Dwa dowody DA-19 porównane znakowo, identyczne; bez ponawiania ich matematyki. Zgodność bieżącej ITER6 z przypiętymi zależnościami 6/6: AP-02 8e3db6109456cea2e30f50360be24672cff09d8e, AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9, AP-05 51bad8d07f7e4f166b579dc60ff226485972984e, AP-11 ea461bc46df2ee3918db1955a1c3111c77b18405, AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07, DA-19 c3e85218031137391ea4d146570e58e951f454d8. 12/12 różnych zewnętrznych etykiet przed poprawką istnieje na źródłach, dodany cel AP-02 aa:def:localization istnieje; nie jest to produkcyjny resolver.

| Jednostka | R3 | S3 | Odczyt i decyzja |
|---|---|---|---|
| Wprowadzenie eliminacji | PASS | naprawa | jawny typ X,Z,k, uzasadnienie kontrakcji jako ideału |
| ap:st:groebner-contraction | PASS historyczny | PASS kontekstu | zachowane hipotezy, przypadek pustych zmiennych zdefiniowany, dowód identyczny |
| Definicja nasycenia | PASS | PASS | h=0, h^0=1, wspólna potęga dla różnicy, mnożenie przez skalar |
| ap:lem:saturation-elimination | PASS historyczny | naprawa kontekstu | brak definicji P[h^-1] przed użyciem; dodano odsyłacz i typ lokalizacji, dowód identyczny |
| Algorytm nasycenia | PASS | PASS | t pierwsza, B∩P, obliczalność, skończone generatory |
| Kontekst modułów | PASS | naprawa | usunięto przedwczesne redundantne A^0 |
| ap:def:syzygy-module | PASS | PASS | liniowość, jądro, moduł zerowy |
| ap:st:syzygy-finite | PASS | PASS | K noetherowskie, AP-03 dla skończenie generowanego A^m; nie wymaga skończonego M |
| Kontekst ważonych jednomianów | PASS | naprawa | LM/LC przed L_ij i ważonym jednomianem |
| ap:thm:groebner-syzygies | PASS | PASS | kontrola ilorazów, LM iloczynu, sumy współczynników w J, znak w, ścisły spadek, s=0/1 |
| ap:thm:syzygy-transfer | PASS | PASS | istnienie U,V, oba typy złożeń, rozkład a, puste listy |
| Algorytm śledzenia generatorów | naprawa | naprawa | zamiast niepełnego opisu pojedynczych redukcji jawna równość S=sum d_k p_k+r, wektor dla całej reszty, pozycje listy |

R3: 11/12; S3: 7/12 na wejściowym blobie, 7/12 jednostek czystych w obu kryteriach; 5 jednostek z poprawkami do celowanego ponownego odczytu. Trzy nowe numerowane dowody bez zmian i czyste w odczycie (skończoność, generatory syzygii bazy, przeniesienie); ich zastosowania w algorytmie mają oddzielną otwartą jednostkę. Odczyt nowych dowodów: w pierwszym dowodzie weryfikacja hipotez AP-03; w drugim dla każdego j≠i składnik -c_j T/L_ij v_ij daje c_j/LC(g_j) przy T/LM(g_j), składnik i daje c_i/LC(g_i), reszta ma wagę <T, co gwarantuje zakończenie przez dobry porządek; trzeci: phi_f U=phi_g i phi_g V=phi_f, więc phi_f(id-UV)=0 oraz a=U(Va)+(id-UV)a. Dowody DA pozostają odebrane na źródle; lokalna rewalidacja zmienionego kontekstu, uzgodnienie kanonicznego właściciela i aliasów nadal otwarte.

Statyka po zmianach: środowiska zbilansowane, 7/7 unikatowych etykiet, 4/4 lokalnych ref; żadnych zmian aktywnych źródeł, rejestrów i CI. Następnie odczyt 5 poprawionych jednostek i dotkniętych kontekstów przed uznaniem pierwszej stabilizacji całości; nie powtarzać czystych, niezmienionych dowodów w tej fazie.