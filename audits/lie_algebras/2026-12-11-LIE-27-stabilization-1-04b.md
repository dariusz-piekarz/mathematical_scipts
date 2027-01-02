# LIE-27 — pierwsza stabilizacja, grupa 4/5, partia 2 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob przed a549454b982db09848b9dedefacb8c1b525fc6c8, po korekcie językowej 007f4ce55fd2fdacacd941524f5a157592da5b10 (commit 3ff190b560875b3c05e1e36ad9b5f15f66bdb314). Odrębny odczyt 3409–3814 (406 wierszy, 3 dowody, 11 jednostek według repair-04b). Aktualne standardy i rejestry odczytano w zakresie zadania.

| Wiersze / jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 3411–3425, teza o filtracji | PASS | PASS | Indeksy, ścisłe zawierania, przypadek zerowy, krotność i przestrzeń wagowa. |
| 3426–3558, flaga E_k | PASS | PASS | Maksymalna waga, jednowymiarowy podmoduł, iloraz wagowy, indukcja po wymiarze, podnoszenie flagi i zliczanie. |
| 3426–3558, indukcja | PASS | PASS | Wolność prawego modułu z PBW, dokładność sum prostych, naturalne mapy indukowane, identyfikacja ilorazów jako modułów Verma. |
| 3426–3558, K_k w O | PASS | PASS po korekcie językowej | Skończone generowanie, baza wagowa, skończone wymiary, skończoność przecięć stożków wag, lokalna skończoność działania n+. |
| 3560–3602, kontekst i składowe | PASS | PASS | Rozróżnienie filtracji od rozkładu prostego, centralność, rosnąca suma jąder, zachowanie przez morfizmy. |
| 3603–3625, teza lematu | PASS | PASS | Wspólny anihilator, dowolny wymiar, pusty D, wartości poza D. |
| 3626–3713, projekcje | PASS | PASS | Bézout, kongruencje, podzielność przez iloczyn, ortogonalne idempotenty, obrazy równe jądrom. |
| 3626–3713, składowe i dokładność | PASS | PASS | Odwracalność C-a na pozostałych składowych, naturalność projekcji, podnoszenie elementu jądra, końce ciągu. |
| 3715–3736, teza o kompleksie | PASS | PASS | Typy ograniczeń różniczek i augmentacji, filtracja i krotności. |
| 3737–3814, wspólny anihilator | PASS | PASS | Kolejne operatory obniżają filtrację, komutują, przypadek pusty, działanie na V, zastosowanie lematu i przynależność do O. |
| 3737–3814, filtracja po projekcji | PASS | PASS | Anihilacja podilorazów, dokładność krótkiego ciągu składowych, identyfikacja przecięć, usuwanie powtórzeń i krotność. |

Jedyna korekta językowa: usunięto powtórzenie słowa „wagę” w wierszu 3542. Porównanie całego źródła przed i po wykazało zmianę dokładnie jednego wiersza, bez zmiany dowodu, etykiet, odsyłaczy i liczby wierszy. Ponowny odczyt sąsiedniego argumentu potwierdza niezmienność znaczenia. Korekta nie zeruje stabilizacji według AGENTS §5.1. Brak nowych defektów matematycznych.

9/9 różnych celów ref/eqref, 7 wewnętrznych i 2 bezpośrednie zewnętrzne (induced-pbw i verma-induced). Odczytano oba sformułowania i potwierdzono 2/2 bloby właścicieli względem repair-04b, w tym LIE-12 jako zależność pośrednia. Zależności:

- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 3 dowody partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja 3/5 grup zamknięte, grupa 4: 5/23 dowodów, całość 31/50 dowodów, odczyt do wiersza 3814. Pełne rundy 0/2. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 4 partia 3: działanie Weyla na rodzinach znaków, wagi i krotności, ilorazy filtracji (3 dowody).
