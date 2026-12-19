# LIE-27 — pierwsza stabilizacja, grupa 4/5, partia 1 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob przed d1908e9063fc7c8652a1a3df3fc2eab8e9e37877, po korekcie językowej a549454b982db09848b9dedefacb8c1b525fc6c8 (commit a786f40df66f626364b1fe197d4790374ac223f5). Odrębny odczyt 2939–3407 (469 wierszy, 2 dowody, 9 jednostek według repair-04a). Aktualne standardy i rejestry odczytano w zakresie zadania.

| Wiersze / jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 2939–2957, dane i V | PASS | PASS | Dominująca całkowita waga, skończony wymiar prostego V, N>=1. |
| 2958–3003, E_k i K_k | PASS | PASS | Działanie na ilorazie, Jacobi, naprzemienność, działanie diagonalne i skrajne stopnie. |
| 3004–3034, teza o różniczkach | PASS | PASS | Typy, indeksy, kolejność i znaki, augmentacja. |
| 3035–3207, krok 1 | PASS | PASS | Prawe działanie na T, lewe na pełnej przestrzeni funkcjonałów, naprzemienność, parowanie i kwadrat zero, także dla nieskończonego wymiaru. |
| 3035–3207, krok 2 | PASS | PASS po korekcie językowej | Iloraz przez J+dJ, baza ilorazu, znak nawiasu [y,x_i], relacje zrównoważenia dla generatorów i słów, niezależność reprezentantów, stopnie 0 i >N. |
| 3035–3207, końcówka | PASS | PASS | Lewe mnożenie zachowuje I_k, augmentacja dobrze określona, surjektywna i zeruje obraz d_1. |
| 3209–3407, teza i krok 1 | PASS | PASS | Izomorfizm PBW przestrzeni wektorowych, przesunięcie filtracji o k, wyczerpywanie, składniki niższego stopnia, augmentacja w p=0. |
| 3209–3407, krok 2 | PASS | PASS | Operatory mnożenia, pochodnej, kontrakcji i mnożenia zewnętrznego, relacje antykomutacji, DH+HD=p id, p=0, p>0, stopnie brzegowe. |
| 3209–3407, krok 3 | PASS | PASS | Podnoszenie klas cykli, skończona iteracja przez obniżanie indeksu, injektywność w najwyższym stopniu i surjektywność augmentacji. |

Jedyna korekta językowa: w wierszu 3152 doprecyzowano, że to wyrazy z nawiasami [x_i,x_j] zawierają nadal czynnik y w iloczynie zewnętrznym, nie sam nawias. Porównanie całego źródła przed i po wykazało zmianę dokładnie jednego wiersza, bez zmiany dowodu, etykiet, odsyłaczy i liczby wierszy. Odczyt zmienionego zdania i otaczającego rachunku potwierdza niezmienność znaczenia. Korekta językowa nie zeruje stabilizacji według AGENTS §5.1. Brak nowych defektów matematycznych.

9/9 różnych celów ref/eqref, 1 wewnętrzny i 8 zewnętrznych. Odczytano sformułowania zewnętrzne oraz potwierdzono 3/3 bloby względem repair-04a. Zależności:

- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a
- drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 2 dowody partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja 3/5 grup zamknięte, grupa 4 partia 1 (2/23 dowodów według repair-04a), całość 28/50 dowodów, odczyt do wiersza 3407. Pełne rundy 0/2. Dokładność kompleksu względnego nie jest jeszcze dokładnością rezolucji BGG o sumach modułów Verma. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 4 partia 2, filtracje przez moduły Verma, rozkład uogólnionych składowych Casimira i dokładny kompleks tych składowych (3 dowody).
