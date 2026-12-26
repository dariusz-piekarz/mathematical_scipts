# AT-34 — pierwsze odczytanie stabilizacyjne sekcji 1–2 (nieczyste)

Migawka 3c4f759d866b6dd21c1585040406aee98fd574d8; sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex; blob przed 6d997404493b4ffef4f5419867a2d2954cfaf6bc, po dfd37b47a03c438b0ea677a1f411f2823d6456aa. Odczytano całą partię. Wynik: 6/12 jednostek bez zmian, 6/12 wymagających lokalnych poprawek. Nie zalicza się zmienionym jednostkom czystej stabilizacji. Rozdział pozostaje przed stabilizacją 2/2 i sceptycznym odbiorem. Szczególna luka: thm:komorkowa-singularna z AT-05 dotyczy skończonych kompleksów CW; BG może mieć nieskończenie wiele komórek. Nie wystarczy cytowanie tej wersji do porównania singularnego. Odesłano do dowodu w sekcji 7, pozostającego do stabilizacji. Nie zmieniano AT-05.

## Mapa odczytu (linie w blobie wejściowym; nie manifest P2)
ID | Linie | Jednostka | Wynik | Uzasadnienie
---|---|---|---|---
U01 | 1–33 | Wstęp, pierścień grupowy, augmentacja, konwencje działań | clean | AA-15 oraz AT-13: zgodność działań, homomorfizm augmentacji i moduły trywialne.
U02 | 35–53 | Niezmienniki i koinwarianty | clean | Podgrupy, iloraz, kowariancja, addytywność i dobrze określone morfizmy.
U03 | 55–104 | Identyfikacje i dokładność | clean | Ewaluacja w 1, równoważenie, odwrotności, naturalność oraz dokładność przez podnoszenie.
U04 | 106–124 | Definicja grupowej (ko)homologii | clean | Strony argumentów i kowariancja zgodne z KAT-24.
U05 | 126–166 | Stopień zero i długie ciągi | changed | Jawny cel dla stopnia zerowego; płaskość i zrównoważoność zgodne z KAT-24.
U06 | 168–174 | Rozgraniczenie modeli bar | clean | AT-33 dotyczy zgradacji nad ciałem i innego modułu; AT-34 model całkowitoliczbowy EG.
U07 | 176–234 | Jednorodna rezolucja | changed | Wolna baza, pary znaków, kontrakcja poprawne; doprecyzowano dziedzinę d_n.
U08 | 236–260 | Normalizacja | clean | Parowanie ścian i zachowanie degeneracji przez kontrakcję; wolność ilorazu.
U09 | 262–273 | Współrzędne niejednorodne | changed | Dopisano dziedzinę i zakres n; wzór odwrotny wynika z teleskopowania.
U10 | 275–332 | Koróżniczka i normalizacja | changed | Znaki, skrajne ściany i porównanie rezolucji sprawdzone; uzupełniono typ i zakres koróżniczki.
U11 | 334–360 | Prawa rezolucja | changed | Aksjomaty i wolność poprawne; dodano pełny brzeg i stopień zerowy.
U12 | 362–388 | Porównanie z BG | changed | AT-05 ma hipotezę skończoności CW; usunięto nieuprawnione zastosowanie, porównanie singularne przeniesione do sekcji 7.

## Poprawki
1. Doprecyzowanie odsyłacza do stopnia zerowego (jednostka U05).
2. Usunięcie nieokreślonej dziedziny P_{-1} i konfliktu z augmentacją (U07).
3. Jawny zakres parametrów (U09).
4. Typ koróżniczki, zakres n i lewy moduł (U10).
5. Pełny wzór na brzeg, jego typ i argument ze zrównoważoności (U11).
6. Usunięcie nieuprawnionego zastosowania AT-05 (skończone CW); pozostawienie poprawnej identyfikacji symplicjalnej, porównanie singularne do sekcji 7 (U12).

## Zależności
Odczytano treść KAT-23 cat:thm:resolution-comparison, cat:cor:resolution-homotopy-equivalence (blob de7fcd06f5b70959f6e1a20e8a56da4feb2bf598), KAT-24 cat:def:ext-tor, cat:prop:ext-tor-basic, cat:thm:tor-balanced, cat:prop:projective-flat, cat:thm:derived-well-defined (9cde627131db132316eaf3b358343638bbdfbed8), AT-05 thm:komorkowa-singularna i thm:formula-komorkowa (42ddcff91f02a599ad1d6c18f847254cea8a827f), AT-13 thm:bar-BG-v6, część konstrukcyjna (aab968a4e677ea29594378a4d57261ac50772fcf); sprawdzono wystąpienia komórkowe AT-08 (a0b3aa521a2b6eba7f6ddd57062f4decd47dc606). AA-15 i AT-33 odczytane w audycie naprawczym. Nie powtarzano ich pełnych audytów. Przegląd dotyczy hipotez potrzebnych w AT-34, nie nadaje statusów właścicielom. Zależność U12 od późniejszego porównania jest jawna; brak samodzielnego odbioru porównania do czasu stabilizacji sekcji 7. Zmiany U05/U07/U09/U10/U11/U12 są lokalne; przy ponownym odczycie uzgodnić zależności U08, U10, U11, U12, zachowane argumenty sekcji 3–7 (które nie mają jeszcze odbioru). Bez CLI, mapy hashów i formalnej bramki P2. Mapa liniowa opisuje ręcznie sprawdzone jednostki, nie zastępuje wymaganego manifestu semantycznego.

Kontrola statyczna: 51 etykiet w tej samej kolejności, 22 bloków proof, poprawne zagnieżdżenie; sekcje 3–7 identyczne znakowo. Bez CI/PDF, integracji i statusów. Następnie odczyt stabilizacyjny zmienionych jednostek sekcji 1–2 oraz zależności i kontynuacja pierwszej stabilizacji sekcji 3–4. Nie powtarzać niezmienionych jednostek bez wpływu zmian.
