# LIE-27 — pierwsza stabilizacja, grupa 3/5, partia 2 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob wejściowy 2d3cfb4bb7d9d88f948a792d1c4b0374d67d2ff5, po korekcie językowej d1908e9063fc7c8652a1a3df3fc2eab8e9e37877 (commit 3007c96f66dba29e25554a4373afd9e5e4077383). Odrębny odczyt 1887–2395 (509 wierszy, 3 dowody, 9 jednostek według repair-03b). Aktualne standardy i rejestry odczytano w zakresie zadania.

| Wiersze / jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 1887–1898, kontekst | PASS | PASS | Normalizacja generatorów, wpisy Cartana, brak użycia późniejszego silnego powiązania i BGG. |
| 1899–1995, antyinwolucja i rzut PBW | PASS | PASS | Znaki relacji Serre'a, antyhomomorfizm tensorowy i zachowanie ideału, jednoznaczność na generatorach, bezpośredniość rozkładu PBW, zamiana przestrzeni korzeniowych, H tau=H. |
| 1997–2004, ewaluacja | PASS | PASS | Homomorfizm z jedynką i jednoznaczność przez algebrę wielomianów. |
| 2005–2127, forma kontrawariantna | PASS | PASS po korekcie składni | Jądro odwzorowania U→M, rozpiętość ilorazu przez U^-, dobre określenie w obu argumentach, kontrawariantność, symetria, ortogonalność, jednoznaczność, radykał jako największy właściwy podmoduł. |
| 2129–2168, funkcja partycji i macierz | PASS | PASS | Skończoność rodzin wykładników, zakres P, przypadek poza Q+, baza PBW, wspólne indeksowanie, wielomianowość wpisów. |
| 2169–2187, twierdzenie o wyznaczniku | PASS | PASS | Niezależność stałej od wagi i skończoność iloczynu. |
| Krok 1 dowodu 2188–2395 | PASS | PASS | Dwustopniowa filtracja, terminacja porządkowania, oszacowanie stopnia, bijekcja rodzin wykładników, niezerowość na wadze xi+rho=i rho przez Casimir i ortogonalność. |
| Krok 2 dowodu 2188–2395 | PASS | PASS | Wybór regularnych wag całkowitych, właściwy obraz zanurzenia Bruhata, wymiar d w radykale, wielomianowa gęstość siatki na hiperpłaszczyźnie (również r=1), podzielność minorów. |
| Krok 3 dowodu 2188–2395 | PASS | PASS | Eliminacja nad ciałem funkcji wymiernych, d wierszy podzielnych przez t, przeniesienie podzielności do pierścienia wielomianów, niestowarzyszone czynniki pierwsze, porównanie stopni, eta=0. |

Jedyna korekta: w wierszu 2101 dodano brakujące słowo „Dla” przed warunkami przynależności wektorów do przestrzeni wagowych. Porównanie całego tekstu przed i po wykazało zmianę dokładnie jednego wiersza, bez zmiany matematycznej, etykiet, odsyłaczy i liczby wierszy. Odczyt zmienionego zdania i otaczającego argumentu potwierdza niezmienność dowodu; korekta językowa nie zeruje stabilizacji według AGENTS §5.1. Brak nowych defektów matematycznych.

19/19 celów ref/eqref, 7 wewnętrznych i 12 zewnętrznych. Odczytano sformułowania zewnętrzne i potwierdzono 8/8 blobów właścicieli względem repair-03b. Zależności:

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex: e568b6d885c1c6ec65603f7f79d3b70ffd549618
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 3 dowody partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja 2/5 grup zamknięte, grupa 3 partia 2/3, 21/50 dowodów, odczyt do wiersza 2395/5565. Pełne rundy 0/2. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 3 partia 3, deformacja Verma, filtracja i wzór Jantzena, silne powiązanie, konieczność Bruhata (5 dowodów).
