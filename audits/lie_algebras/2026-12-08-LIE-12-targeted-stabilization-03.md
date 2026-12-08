# LIE-12 — drugi czysty odczyt teorii (08.12.2026)

Odczyt na d1fd1e5d73a435a36b2ecceb5f10a0c699421a70; chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex, blob 9bc75d67cb910f72920df49aa20a638275be8075. Zależności: 02 fcf00aa41c4eb011088e651b45d6ccfa54215125; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 07 a8dbca79570b44f821b61bdb22aeb4be0500eb20; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994. 7/7 zgodne z 02. Bez zmian TeX.

| Jednostka (wiersze) | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 1–17 kontekst | PASS | PASS | Dowolny wymiar, algebraiczny rozkład gdy założony, generowanie przez przecięcie; komutator daje przesunięcie wag. |
| 19–22 teza uniwersalna | PASS | PASS | Dowolna waga, niezerowy generator, także zerowy cel; porządek na całym h* z 10. |
| 23–36 dowód | PASS | PASS | Konstrukcja 07, jednorodny ideał bez stopnia 0, rozróżnienie wielostopni, faktoryzacja przez ideał; indukcja E/H/F, surjekcja i jednoznaczność. |
| 38 nazwa i jednoznaczność | PASS | PASS | Oba złożenia zachowują generator. |
| 40–43 teza o R | PASS | PASS | Największy właściwy podmoduł, niezerowy prosty iloraz. |
| 44–51 dowód | PASS | PASS | Skończony nośnik, nieskończone ciało, projekcje interpolacyjne; suma właściwych podmodułów nie zawiera najwyższej składowej; przeciwobrazy. |
| 53–58 teza o Q | PASS | PASS | Dominująca waga, m_i nieujemne całkowite, jawne N i lokalna nilpotentność. |
| 59–91 dowód | PASS | PASS | Wektory singularne z komutatorów i wzoru sl2, także zero; obrazy niższych modułów nie zawierają wagi najwyższej. Iloraz sumy algebraicznej z reprezentantami o skończonym nośniku, jądro i obraz jawne. Wzrost wagi daje nilpotentność e_i; reguła Leibniza dla ad f_i daje nilpotentność na słowach, granica p >= b+m_i poprawna w rozwinięciu dwumianowym. |
| 93–98 teza symetrii | PASS | PASS | Q dowolnego wymiaru, algebraiczny rozkład wagowy, lokalna nilpotentność, jawne s_i. |
| 99–107 dowód | PASS | PASS | S rozpięta przez f^a e^b u jest skończona i zachowana przez e,f,h; indukcja komutatora, sl2 z 05, skalar na ker alfa, rozkład h i inwolucja. |
| 109–112 teza klasyfikacji | PASS | PASS | P_+ względem ustalonej bazy, klasy niezerowych modułów skończonego wymiaru. |
| 113–137 dowód | PASS | PASS | W działa wiernie na skończonych korzeniach; suma po W jest niezmiennicza i zerowa; całkowite ograniczenia współczynników niezależne od wagi, w tym lambda=0; skończona suma skończonych składowych. Konieczność i jednoznaczność z 10. |
| 139–142 teza prostoty | PASS | PASS | Jawne N, R i zakres indeksów. |
| 143–145 dowód | PASS | PASS | Q niezerowy skończony, rozkład Weyla 11; każdy rzut cyklicznego generatora niezerowy, rzuty niezależne w jednowymiarowej przestrzeni najwyższej; maksymalność N. |
| 158 zakończenie | PASS | PASS | Skończona suma prostych, dla zera pusta. |

6/6 dowodów, wszystkie tezy i jednostki ciągłe w drugim czystym odczycie. Przykład odrębnie w audits/lie_algebras/2026-12-08-LIE-12-example-skeptical-01.md. 22/22 celów ref jednoznacznych, 8 etykiet, stos środowisk zrównoważony. Bez lokalnego checkoutu, wykonawczego P2, CI/PDF i formalnych statusów. DK-01 otwarta do sceptycznego odczytu teorii. Nie ponawiano historycznych regresji.
