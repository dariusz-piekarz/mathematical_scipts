# DG4-15 — przygotowanie, część 2 (21.12.2026)

Baza: `7cfa1bcd43fa38c7284a2d22d89ac93c30af82d7`; baza integracyjna: `0c6125cc234a0b3457ae281c23dffeea4a8e8953`.
Wyłączny przydział: kontynuacja DG/TD, DG4-15.
Źródło: [DG4-15](DG4-15-geometria-symplektyczna-krzywe-i-minimalnosc.tex), poprzedni blob `be7e168c2034db3155e2d38259d0b704094d4fc1`, nowy `33bf361adf57454bdf30c5abae2daae7abab66d5`.
Kontynuacja [części 1](DG4-15-przygotowanie-01.md); jej treści nie zmieniono.

## Zakres

- Suma symplektyczna: precyzyjne dane form, orientacji, rodzaju, przeciwnych kwadratów, mapy bazowej i identyfikacji normalnej przez TD4-16. Uzgodnienie pól i brak zmiany klasy kanonicznej i zbioru powierzchni symplektycznych przy dodatnim skalowaniu.
- Liczba kanoniczna: tożsamość K² = 2χ + 3σ przez klasy Chern/Pontriagina, Euler i sygnaturę z GW-26; wyprowadzenie K_Z² = K₁² + K₂² + 8(g−1), także dla niezerowych przeciwnych samoprzecięć i g=0. Parowania K_i·[F_i] z adjunkcji.
- Rzeczywista klasa: ograniczenia na dopełnienia otoczeń poza modyfikacją form, ich uzgodnienie przez homotopię zgodnych struktur i naturalność c₁; parowania z cyklami w jednym składniku. Dokładność ciągu Mayera–Vietorisa wyjaśnia możliwą niejednoznaczność rozszerzenia klas z dopełnień; nie stwierdzamy, że dowolny element obrazu δ występuje jako zmiana klasy kanonicznej. Brak nieuprawnionego utożsamienia K_Z z formalną sumą klas różnych grup; torusy obrzeżne pozostają w TD4-16.
- Minimalność: trzy rozłączne przypadki twierdzenia Ushera, kolejność rozpatrywania (rozłączna sfera, sekcja wiązki sferycznej, pozostałe). Rozliczenie zachowania sfer rozłącznych i minimalności dwóch składników; nie stosujemy wyniku do sum po powierzchniach rodzaju zero.
- Relatywna minimalność rozwłóknienia Lefschetza i minimalność przestrzeni całkowitej, wyjątek rzutu produktowego. Wykorzystano istniejący model E(n): n=1 ma sekcję o kwadracie −1, n≥2 minimalne przez twierdzenie o sumie włóknistej i przeniesienie minimalności na zorientowany typ gładki. W modelu rzutowym podano K_ωn=(n−2)PD(a_n), z jawnym uzasadnieniem przez cofnięcie klasy Thoma, oraz K_ωn²=0. Nie jest to dowód minimalności z liczby K².

## Zweryfikowane źródła

M. Usher, *Minimality and symplectic sums*, IMRN 2006, art. 49857, [arXiv:math/0606543v3](https://arxiv.org/abs/math/0606543v3), twierdzenie 1.1, wniosek 1.2 oraz jego dowód w sekcji 4. Rozliczone wszystkie hipotezy; głębokie wyniki przyjęto jako zewnętrzne, nie zastąpiono ich dowodem z klasy kanonicznej. Właściciele konstrukcji i obliczeń TD4-16/17 pozostają bez zmian. GW-26 (thm:tg-rb-invariants) dostarcza rachunku liczb charakterystycznych. 13 dotychczasowych źródeł merytorycznych/rozpoznania zgodnych; dołączone bezpośrednio TD4-16, TD4-17 i GW-26. Nie nadawano statusów źródłom zależnym.

## Stan całego przygotowania

- 938 wierszy (+472), 17 jednostek (+7), 11 dowodów (+5), 6 sekcji, 18 unikatowych etykiet.
- 15/15 lokalnych i 29/29 kwalifikowanych wystąpień odsyłaczy źródłowo; 25 różnych celów; 8 bezpośrednich zależności przypiętych w manifeście. Nawiasy i środowiska zbilansowane. Zero nowych środowisk przykładów; wykorzystano istniejące modele z TD4-17.
- Równoległe zmiany HA-22 i AZ1-45 nie naruszają badanych wejść. W M/E wpisy związane z DG/TD i zależnościami pozostały zgodne. Nie zmieniano formalnych rejestrów.
- Bez aktywacji, audytu matematycznego, produkcyjnego resolvera i CI/PDF. Odsyłacze DG4/TD4 pozostają robocze.

Następnie: jeden audyt naprawczy całego DG4-15, później wspólny E3/DG-01, wspólny S3/R3, odbiór techniczny i skoordynowana aktywacja P0.
