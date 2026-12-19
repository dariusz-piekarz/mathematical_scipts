# LIE-12 — pierwszy czysty odczyt stabilizacyjny (08.12.2026)

Wejście a55e49620eddfaa8d2122aa625013a7ff808a520; źródło chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex, blob 9bc75d67cb910f72920df49aa20a638275be8075, bez zmian. Poprzedni raport 01 zawiera 30 zamian; 44 wcześniejsze korekty zachowane. Odczyt wszystkich 158 wierszy, sześciu tez i dowodów, przykładu i jednostek ciągłych. R3/S3 osobno:

| Jednostka | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| Kontekst, definicje i przesuwanie wag | PASS | PASS | Dowolny wymiar, algebraiczna suma prosta, generowanie przez przecięcie; komutator daje przesunięcie dla każdego t w h. |
| Teza uniwersalna | PASS | PASS | Dowolna waga, niezerowy generator, także cel zerowy; jawny typ modułu i homomorfizmu. |
| Dowód uniwersalny | PASS | PASS | Konstrukcja Serre'a 07 daje niezerowy generator i działania; jednorodność ideału i skończona baza słów danego wielostopnia; liniowa faktoryzacja, indukcja E/H/F, surjekcja i jednoznaczność. |
| Nazwa i jednoznaczność pary | PASS | PASS | Oba homomorfizmy zachowują generatory; złożenia są jedynymi endomorfizmami o tej własności. |
| Teza o największym podmodule | PASS | PASS | Właściwość, największość, niezerowy prosty iloraz. |
| Dowód o największym podmodule | PASS | PASS | Skończony nośnik, nieskończone ciało, projekcje wielomianowe; suma właściwych podmodułów nie zawiera najwyższej wagi; przeciwobrazy w ilorazie. |
| Teza o Q | PASS | PASS | Dominująca waga, całkowite m_i, określony N, rozkład wagowy i lokalna nilpotentność dla wszystkich generatorów. |
| Dowód o Q | PASS | PASS | Komutatory sl2/Serre'a, obraz modułu Verma niższej wagi; skończony wybór reprezentantów, iniekcja i surjekcja sumy ilorazów; nilpotentność e_i przez wagi, f_i przez derywację lokalnie nilpotentną i rozwinięcie dwumianowe; przypadki zerowe. |
| Teza symetrii | PASS | PASS | Algebraiczny rozkład i lokalna nilpotentność, jawne s_i. |
| Dowód symetrii | PASS | PASS | S skończona, zachowana przez e,f,h, widma symetryczne z 05, skalar na jądrze alfa, rozkład h oraz inwolucja. |
| Teza klasyfikacji | PASS | PASS | Ustalone K,g,h i baza; klasy izomorfizmu niezerowych modułów skończonego wymiaru. |
| Dowód klasyfikacji | PASS | PASS | W działa wiernie na skończonych korzeniach; suma orbity ma zerową składową w każdym kierunku h_i; granice całkowitych współczynników niezależne od wagi; skończona suma skończonych przestrzeni; konieczność i jednoznaczność z 10. |
| Teza prostoty | PASS | PASS | N, R i zakres indeksów jawne. |
| Dowód prostoty | PASS | PASS | Q skończony i niezerowy, Weyl z 11; rzuty generatora niezerowe i niezależne w jednowymiarowej przestrzeni; maksymalność N. |
| Przykład rzędu jeden | PASS | PASS | Zachowane historyczne rachunki; działania i przypadek k=0, stabilność ideału, reprezentanci ilorazu, projekcja wag, niezerowe współczynniki, m=0. |
| Zakończenie | PASS | PASS | Skończona suma, pusta dla zera. |

Wynik: pierwszy czysty odczyt 6/6 dowodów i wszystkich jednostek ciągłych, pierwszy czysty odbiór przykładu 1/1. Nie wykryto koniecznych korekt. DK-01 i odbiór sceptyczny pozostają otwarte do końca procedury. Rachunków historycznych AA-67 nie powtarzano; odczyt dotyczy również poprawności przejść po zmianach, nie nowych testów wykonawczych.

Zależności: 02 fcf00aa41c4eb011088e651b45d6ccfa54215125; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 07 a8dbca79570b44f821b61bdb22aeb4be0500eb20; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994. 22/22 różnych celów ref jednoznacznie odnalezionych; zachowano 8 etykiet. Rejestry M/E i inwentaryzacja uzgodnione z aktualnym blobem, bez formalnego awansu. Kanoniczny rejestr statusów pozostaje bez zmian. Brak lokalnego checkoutu, wykonawczego P2, CI/PDF; manifesty do ponownego sprawdzenia po stabilizacji. Następnie drugi czysty odczyt teorii, bez powtarzania pierwszego odbioru przykładu, następnie odrębny sceptyczny odbiór teorii i przykładu. Szkic 18 odroczony.
