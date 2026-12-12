# LIE-12 — sceptyczny odbiór teorii i DK-01 (08.12.2026)

Odczyt na 06bb282be42b7e02d0fc41c0335dcdb3b1f4ab61, publikacja na 6b80e6f08ae56d2374ce3aa48f59e2ccbba83a76; chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex, blob 9bc75d67cb910f72920df49aa20a638275be8075. Zależności: 02 fcf00aa41c4eb011088e651b45d6ccfa54215125; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 07 a8dbca79570b44f821b61bdb22aeb4be0500eb20; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994. 7/7 zgodne z 02, 03 i odbiorem przykładu. Odrębny od dwóch czystych odczytów, bez zmian TeX.

| Jednostka (wiersze) | R3 | S3 | Kontrola sceptyczna |
|---|---|---|---|
| 1–17 kontekst | PASS | PASS | Definicja reprezentacji 02 obejmuje dowolną przestrzeń, nie założono rozkładu dla wszystkich modułów; przesunięcie wagi z komutatora. |
| 19–22 teza uniwersalna | PASS | PASS | Dowolna waga, niezerowy generator źródła, dopuszczalny cel zerowy, wszystkie indeksy ustalone. |
| 23–36 dowód | PASS | PASS | Konstrukcja 07 nie zakłada istnienia klasyfikacji; relacje obu znaków na T/J, jednorodny ideał bez stopnia 0, skończone składowe; indukcja na długości słowa i faktoryzacja nie wymagają PBW ani skończoności V. |
| 38 definicja i jednoznaczność | PASS | PASS | Para z wyróżnionym generatorem, oba złożenia identycznościowe. |
| 40–43 teza o R | PASS | PASS | Największy, nie tylko maksymalny podmoduł, iloraz niezerowy. |
| 44–51 dowód | PASS | PASS | Projekcja wielomianowa zależy wyłącznie od skończonego nośnika u; nieskończone K, niezerowe mianowniki; suma właściwych podmodułów nie odzyskuje najwyższej składowej; podmoduł ilorazu ma właściwy przeciwobraz. |
| 53–58 teza o Q | PASS | PASS | Dominująca waga i całkowite m_i, jawne N i typ Q; nilpotentność lokalna, nie jednolita. |
| 59–91 dowód | PASS | PASS | Lemat sl2-commutation w 05 nie wymaga skończonego wymiaru; m_i=0 oraz zerowy wektor dopuszczone; niższe moduły nie mogą zawierać lambda. Rozkład ilorazu o skończonym nośniku, jądro i obraz jawne. Wzrost wagi nie może przekroczyć lambda; ad f_i jest derywacją na algebrze operatorów, relacje Serre'a dają lokalną nilpotentność na słowach; przy p>=b+m_i każdy składnik znika, bo k>=b lub p-k>=m_i+1. |
| 93–98 teza symetrii | PASS | PASS | Q nie musi być skończony, jawne s_i, obie lokalne nilpotentności konieczne w konstrukcji S. |
| 99–107 dowód | PASS | PASS | S jest skończona dzięki kolejno nilpotentności e i f; niezmienniczość e z komutatora (a=0 osobno), f i h bezpośrednio; twierdzenie sl2 05 stosowane tylko do S. Zgodność na ker alfa_i i Kh_i identyfikuje całą wagę; inwolucja daje równość zbiorów, nie tylko zawieranie. |
| 109–112 teza klasyfikacji | PASS | PASS | P_+ i baza ustalone, klasy niezerowych modułów skończonego wymiaru. |
| 113–137 dowód | PASS | PASS | W skończona przez wierne działanie na korzeniach; suma po całej grupie, nie po różnych punktach orbity, zerowa gdyż brak niezerowego niezmiennika. Współczynniki b_j niezależne od mu dzięki bazie, ograniczenia dotyczą Z, nie porządku K; lambda=0 daje jedną wagę. Skończony wymiar Q przed zastosowaniem klasyfikacji 10; konieczność i jednoznaczność 10 nie korzystają z istnienia 12. |
| 139–142 teza prostoty | PASS | PASS | Jawne N, R, m_i. |
| 143–145 dowód | PASS | PASS | Weyl 11 stosowany dopiero do skończonego Q, każdy rzut generatora niezerowy przez cykliczność, jednowymiarowość Q_lambda wyklucza dwa składniki; maksymalność N daje N=R. |
| 147–156 przykład | PASS | PASS | Zachowany odrębny odbiór 1+1 w LIE-12-example-skeptical-01.md, nie powtarzano. |
| 158 zakończenie | PASS | PASS | Weyl i klasyfikacja dają skończone sumy, dla zera pusta. |

Merytorycznie 6/6 dowodów 2+1, 1/1 przykład 1+1, DK-01 R3/S3 pełne pokrycie. Formalne E3/DG-01 nadal otwarte. Manifest: odtworzono SHA-256 i długości UTF-8 17 rozdziałów (wektor abc zgodny), 16/17 poprzednich wpisów zgodnych, zmieniono wyłącznie wpis 12: 86685ebb26b3e734984ebb3ef5c9b7055b2c153e128c55c05a6950413e812b12, 28626 bajtów. Brak lokalnego generatora i checkoutu, wykonawczego P2, CI/PDF. Kanoniczny rejestr statusów bez awansu; uzgodnienie M/E i inwentaryzacji w odrębnym kroku.
