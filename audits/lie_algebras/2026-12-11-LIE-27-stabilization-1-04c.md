# LIE-27 — pierwsza stabilizacja, grupa 4/5, partia 3 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob przed 007f4ce55fd2fdacacd941524f5a157592da5b10, po korekcie językowej 529363acdb346e009dc490e226074c33fd4d2047 (commit cc13131bd3f4f23bead4eb0283bbace60a26e9ef). Odrębny odczyt 3816–4136 (321 wierszy, 3 dowody, 10 jednostek według repair-04c). Aktualne standardy i rejestry pobrano i porównano w zakresie zadania.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 3816–3841, inwersje i rodziny znaków | PASS | PASS | Konwencja w^{-1}, zbiór pusty, typ r_S i sigma_S. |
| 3842–3858, teza o znakach | PASS | PASS | Jednoznaczność reguły rodzin znaków, nie wektora sumy. |
| 3859–3893, działanie Weyla | PASS | PASS | Bijeckcja par korzeni, znaki, warunek T pustego i S=I(w). |
| 3895–3912, teza o krotnościach | PASS | PASS | Zakres k, xi, skalar Casimira, jednoznaczność w. |
| 3913–4083, rozkład składowych | PASS | PASS | Baza zewnętrzna, k=0,N, unikatowa waga dla S, całkowitość xi. |
| 3913–4083, reprezentant dominujący i norma | PASS | PASS | Istnienie także dla wagi nieregularnej, niezmienniczość wag i normy, różnica w Q+. |
| 3913–4083, równość i jednoznaczność | PASS | PASS | Dodatniość parowania nu+y z prostymi korzeniami, zerowanie obu składników Q+, T pusty, regularność nu. |
| 3913–4083, istnienie i krotność | PASS | PASS po korekcie językowej | Waga w lambda ma wymiar jeden, S=I(w), brak innych par przez trywialny stabilizator. |
| 4085–4123, ilorazy i augmentacja | PASS | PASS | Krotności z projekcji Casimira, B_0, surjekcja, maksymalne jądro i R(lambda). |
| 4125–4136, dalszy zakres | PASS | PASS | Filtracja nie jest rozkładem prostym; rozszczepienie i znaki nadal wymagają dowodu. |

Jedyna korekta językowa: usunięto powtórzony spójnik „a” w wierszu 4058, pozostawiając wiersz pusty dla zachowania numeracji. Porównanie całego źródła przed i po wykazało zmianę jednego wiersza; nie zmieniono dowodu, etykiet, odsyłaczy i liczby wierszy. Ponowny odczyt sąsiedniego fragmentu potwierdza niezmienność znaczenia. Korekta nie zeruje stabilizacji według AGENTS §5.1. Brak nowych defektów matematycznych.

11/11 różnych celów ref/eqref, 6 lokalnych i 5 zewnętrznych. Odczytano sformułowania zewnętrzne i potwierdzono 3/3 bloby właścicieli względem repair-04c:

- chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex: 6acaf291bdbf941ce699c1afdfc920d43e271e8f
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 3 dowody partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja 3/5 grup zamknięte, grupa 4: 8/23 dowodów według dotychczasowego podziału, całość 34/50 dowodów, odczyt do wiersza 4136. Pełne rundy 0/2. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 4 partia 4: powiązanie wag całkowitych, własności filtracji Verma i ograniczone moduły projektywne (3 dowody).
