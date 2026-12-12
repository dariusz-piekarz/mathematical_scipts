# AT-34 — uzgodnienie merytoryczne E3, DG-01 i DK-01

Właściciel AT-34, gałąź at-34-draft-staging, wyłącznie sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex. Wejście 74c5a3a751deda6552ccfa2e57f305b7a32ee27c, blob 9f5b5667a68b150ba98c53d9e39d87a49b6e2c98; po doprecyzowaniu odsyłaczy i notacji 1d1f9137c90ff56b7367cac10fa179a5dbe9f5da. ITER6 d1fd1e5d73a435a36b2ecceb5f10a0c699421a70 (pełne drzewo, brak równoległego AT-34). Odczytano aktualne DK-01, AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md, DG-01 oraz AUDYT_PRZYKLADOW.md (poprzedni etap), wykorzystano raporty pierwszej stabilizacji, odczytów ukierunkowanych, drugiej stabilizacji, czterech odbiorów sceptycznych i dwóch odrębnych odbiorów przykładów. Nie powtarzano matematycznych audytów niezmienionych jednostek. Pokrycie raportów jest jednostkowe, a nie wyprowadzone z liczby środowisk.

## Mapa pokrycia na nowym blobie

U01–U39 zachowują identyfikatory; U40–U48 to identyfikatory robocze dziewięciu jednostek sekcji 7 wcześniej oznaczanych etykietami/wstępem. Zakresy obejmują cały plik, z nagłówkami i odstępami przypisanymi do sąsiednich jednostek. U21 tylko 1+1, U29 część teoretyczna 2+1 i kontrprzypadek 1+1. Łącznie 48 różnych jednostek tekstowych (47 zakresów teorii i dwa zakresy przykładowe, jeden wspólny identyfikator U29); 43 etykietowane jednostki merytoryczne i pięć kontekstów/wstępów, 22 dowody wewnątrz jednostek, 7 sekcji. Kolumna ostatnia wskazuje odpowiednie raporty fazowe. R3/S3 osobno.

| ID | Linie aktualne | Etykieta/kontekst | Ścieżka | R3 | S3 | Partia |
|---|---|---|---|---|---|---|
| U01 | 1–37 | @start | 2+1 | PASS | PASS | 01-02 |
| U02 | 38–57 | def:at-group-inv-coinv | 2+1 | PASS | PASS | 01-02 |
| U03 | 58–108 | prop:at-group-inv-ident | 2+1 | PASS | PASS | 01-02 |
| U04 | 109–130 | def:at-group-hom-cohom | 2+1 | PASS | PASS | 01-02 |
| U05 | 131–178 | prop:at-group-les | 2+1 | PASS | PASS | 01-02 |
| U06 | 179–186 | @section2 | 2+1 | PASS | PASS | 01-02 |
| U07 | 187–247 | thm:at-group-homogeneous-bar | 2+1 | PASS | PASS | 01-02 |
| U08 | 248–273 | prop:at-group-normalized-bar | 2+1 | PASS | PASS | 01-02 |
| U09 | 274–287 | def:at-group-inhomogeneous | 2+1 | PASS | PASS | 01-02 |
| U10 | 288–350 | prop:at-group-inhom-differential | 2+1 | PASS | PASS | 01-02 |
| U11 | 351–392 | rem:at-group-right | 2+1 | PASS | PASS | 01-02 |
| U12 | 393–428 | rem:at-group-bg | 2+1 | PASS | PASS | 01-02 |
| U13 | 429–496 | prop:at-group-h1 | 2+1 | PASS | PASS | 03-04 |
| U14 | 497–528 | def:at-group-extension | 2+1 | PASS | PASS | 03-04 |
| U15 | 529–652 | thm:at-group-h2-extension | 2+1 | PASS | PASS | 03-04 |
| U16 | 653–664 | rem:at-group-extension-distinction | 2+1 | PASS | PASS | 03-04 |
| U17 | 665–742 | thm:at-group-cup | 2+1 | PASS | PASS | 03-04 |
| U18 | 743–775 | cor:at-group-cup-ring | 2+1 | PASS | PASS | 03-04 |
| U19 | 776–826 | thm:at-group-infinite-cyclic | 2+1 | PASS | PASS | 03-04 |
| U20 | 827–898 | thm:at-group-finite-cyclic | 2+1 | PASS | PASS | 03-04 |
| U21 | 899–924 | rem:at-group-cyclic-trivial | 1+1 | PASS | PASS | 03-04 |
| U22 | 925–1027 | thm:at-group-averaging | 2+1 | PASS | PASS | 03-04 |
| U23 | 1028–1046 | rem:at-group-averaging-condition | 2+1 | PASS | PASS | 03-04 |
| U24 | 1047–1057 | @section5 | 2+1 | PASS | PASS | 05-06 |
| U25 | 1058–1114 | def:at-group-restriction | 2+1 | PASS | PASS | 05-06 |
| U26 | 1115–1147 | def:at-group-induced | 2+1 | PASS | PASS | 05-06 |
| U27 | 1148–1201 | thm:at-group-ind-adjunctions | 2+1 | PASS | PASS | 05-06 |
| U28 | 1202–1249 | thm:at-group-shapiro | 2+1 | PASS | PASS | 05-06 |
| U29 | 1250–1279 | rem:at-group-shapiro-sides | 2+1 teoria; 1+1 kontrprzykład | PASS | PASS | 05-06 |
| U30 | 1280–1374 | thm:at-group-transfer | 2+1 | PASS | PASS | 05-06 |
| U31 | 1375–1390 | cor:at-group-annihilation | 2+1 | PASS | PASS | 05-06 |
| U32 | 1391–1405 | @section6 | 2+1 | PASS | PASS | 05-06 |
| U33 | 1406–1477 | prop:at-group-quotient-action | 2+1 | PASS | PASS | 05-06 |
| U34 | 1478–1522 | prop:at-group-inv-factor | 2+1 | PASS | PASS | 05-06 |
| U35 | 1523–1558 | thm:at-group-lhs | 2+1 | PASS | PASS | 05-06 |
| U36 | 1559–1712 | rem:at-group-lhs-hyp | 2+1 | PASS | PASS | 05-06 |
| U37 | 1713–1764 | def:at-group-lhs-edge | 2+1 | PASS | PASS | 05-06 |
| U38 | 1765–1857 | thm:at-group-lhs-five | 2+1 | PASS | PASS | 05-06 |
| U39 | 1858–1901 | rem:at-group-lhs-serre | 2+1 | PASS | PASS | 05-06 |
| U40 | 1902–1909 | @section7 | 2+1 | PASS | PASS | 07 |
| U41 | 1910–2001 | def:at-group-local-system | 2+1 | PASS | PASS | 07 |
| U42 | 2002–2029 | rem:at-group-local-monodromy | 2+1 | PASS | PASS | 07 |
| U43 | 2030–2085 | def:at-group-local-chains | 2+1 | PASS | PASS | 07 |
| U44 | 2086–2203 | thm:at-group-local-complex | 2+1 | PASS | PASS | 07 |
| U45 | 2204–2257 | thm:at-group-bg-comparison | 2+1 | PASS | PASS | 07 |
| U46 | 2258–2283 | rem:at-group-acyclic-cover | 2+1 | PASS | PASS | 07 |
| U47 | 2284–2449 | prop:at-group-bg-cup | 2+1 | PASS | PASS | 07 |
| U48 | 2450–2467 | rem:at-group-discrete | 2+1 | PASS | PASS | 07 |

Dowody dla partii 01-02: stabilization-01-sections-01-02 i stabilization-01-targeted-02, stabilization-02-sections-01-02, skeptical-sections-01-02. Dla 03-04 odpowiednie stabilization-01-sections-03-04, stabilization-01-targeted-03-04, stabilization-02-sections-03-04, skeptical-sections-03-04. Dla 05-06 odpowiednie stabilization-01-sections-05-06, stabilization-01-targeted-05-06, stabilization-02-sections-05-06, skeptical-sections-05-06. Dla 07: stabilization-01-section-07, stabilization-01-targeted-07, stabilization-02-section-07, skeptical-section-07. Wszystkie mają prefiks 2026-12-08-AT-34- i rozszerzenie .md w bieżącym katalogu. Dla U21 oraz kontrprzypadku U29: examples-01 i examples-skeptical; zachowano udokumentowane dowody rachunkowe. U23 wykorzystuje U21, bez odrębnego obliczenia. Brak osobnych środowisk przyklad/kontrprzyklad: nie utożsamia się tego z zerową liczbą przykładów. Pozostałe konstrukcje i uzasadnienia w uwagach objęto 2+1. Raporty dotyczące U12 i U39 uzgadniają zależności z sekcją 7, bez cyklu dowodowego.

## Kolejność pojęć i odsyłacze

U01–U12: pierścień grupowy z AA-15, augmentacja, trywialne działania, niezmienniki/koinwarianty, Tor/Ext, rezolucja jednorodna i normalizacja, współrzędne niejednorodne, koróżniczka i prawa akcja wprowadzane przed zastosowaniami. U13–U23: kocykl/kobrzeg zdefiniowane w U13 przed klasyfikacją H², rozszerzenie i równoważność przed U15, parowanie i iloczyn przed pierścieniem, D,N przed wzorami, operator uśredniający z jawnym odwrotnym endomorfizmem. U24–U39: strony warstw i restrykcja przed Ind/Coind, sprzężenia przed Shapiro, transfer przed anihilacją, normalność i K przed działaniem ilorazu, działania przed LHS, mapy brzegowe przed ciągami pięciowyrazowymi; zbieżność oznacza filtrację, nie rozszczepienie. U40–U48: kontekst modelu BG, iloraz diagonalny i transport przed łańcuchami, izomorfizmy kompleksów przed porównaniem, parowanie z U17 przed iloczynem geometrycznym. Konwencje lewej i prawej akcji spójne. Wynik LHS i identyfikacja map brzegowych jawnie zewnętrzne, Weibel 6.8.2–3; zachowano wcześniejszy odczyt źródła, nie twierdzi się pełnej konstrukcji ciągu Grothendiecka ani identyczności z Serre'em.

Siedem lokalnych uzupełnień dokumentacyjno-notacyjnych w U04, U05, U23, U32, U36:
- U04 jawny odsyłacz do definicji funktorów pochodnych; U05 do definicji rzutowości/injektywności i rezolucji przed pierwszym zastosowaniem. KAT-23/24 odczytane, dokładnie te same obiekty i wyniki, które stosowano w dowodzie.
- U23 odsyłacz do Maschkego w TR-01, doprecyzowanie skończonego wymiaru wyłącznie w komentarzu o związku z twierdzeniem (nie dodatkowa hipoteza uśredniania). TR-01 031002259955bbe840587aacf0f72c8e103183a7, aa:tw:maschke odczytane, kod TR potwierdzony w application/backend/latex_parser.py. Tematyczny odsyłacz, nie przesłanka dowodu.
- U32 jawny odsyłacz do rozdziału AT-12 o stronach, różniczkach i filtracji, bez przenoszenia jego ograniczeń dotyczących fibracji Serre'a na LHS.
- U36 jawne grupy w stopniu n obu totalizacji i definicja acykliczności względem funktora; odczytano cat:lem:total-acyclic i cat:def:acyclic-resolution. To dokładnie totalizacje, które już użyto z tą samą różniczką i skończonymi przekątnymi. Acykliczność oznacza znikanie dodatnich odpowiednich funktorów pochodnych; nie zmieniono hipotez zachowania rzutowości/injektywności ani żadnej strzałki i znaku. U36 po tych dopowiedzeniach odczytano lokalnie w kontekście istniejącego dowodu.

Zachowano wszystkie 51 etykiet i sekwencje środowisk (22 proof), nie usunięto żadnego celu odsyłacza. Odwrócenie dokładnie siedmiu zamian odtwarza poprzedni blob znakowo; żadna teza, hipoteza, różniczka, rachunek ani wniosek matematyczny nie zmieniony. Doprecyzowanie notacji to jawny zapis tego samego kompleksu i znaczenia terminu, nie nowa konstrukcja. U04/U05/U23/U32/U36: lokalna kontrola adekwatności cytowanych wyników i zgodności znaczenia PASS; według AGENTS §5.1 zachowano 2+1 i 1+1, nie przypisano nowych pełnych odczytów. Nowy blob odczytano po zapisie i porównano znakowo. Nowe cele: KAT-24::cat:def:derived-functors, KAT-23::cat:def:projective-injective, KAT-23::cat:def:resolutions, TR-01::aa:tw:maschke, ch:ciagi-spektralne-v5, KAT-24::cat:def:acyclic-resolution. Łącznie 53 różnych celów odsyłaczy: 24 wewnętrznych, 10 zewnętrznych w AT, 19 kwalifikowanych. Wszystkie cele istnieją w źródłach, brak wewnętrznych odsyłaczy wyprzedzających definicje; rozwiązywanie odsyłaczy przez produkcyjny resolver i PDF pozostaje techniczne.

## Zależności i status

Zależności na ITER6: AA-15 466b858b938d36245160d3d6e019f0d8878e2d1d; KAT-23 de7fcd06f5b70959f6e1a20e8a56da4feb2bf598; KAT-24 9cde627131db132316eaf3b358343638bbdfbed8; AT-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1; AT-04 c121a2d27a0a95276f4cfdc0dbe512fd38261c2f; AT-05 42ddcff91f02a599ad1d6c18f847254cea8a827f; AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416; AT-07 a186c4026ff3b0f15a9a78bd763bab9709914a7c; AT-12 de5f8ed4ad6ecc3835f94fc97daeb4fb86141844; AT-13 aab968a4e677ea29594378a4d57261ac50772fcf; AT-33 176066f05ce2c81fdda17f469a4058f73219eefb; TR-01 jak wyżej. AA-06 zmieniony z 9986168862d3f576f5f6526eecba215c25a72f91 na b2784d36fb7000858512f786575f71d33d0f3d5a: porównano definicję aa:def:split-exact (nowe jawne typy grup i homomorfizmów oraz opis normalnego jądra; warunki dokładności i rozszczepienia bez zmian), sformułowanie aa:tw:split-semidirect pozostaje zgodne. U14/U15 spełniają obie wersje definicji, zachowują tę samą konstrukcję i wynik. Nie ma zmiany wymagającej ponownego dowodu. Pozostałe wcześniejsze zależności bez zmian.

Pokrycie DK-01 merytoryczne PASS: R3/S3 48/48, brak niepokrytej jednostki w przyjętym podziale; 22/22 dowodów, wszystkie 43 etykietowane jednostki merytoryczne i pięć kontekstów. E3 merytoryczne 2/2 (w tym kontrprzykład w uwadze), DG-01 merytoryczne 7/7 sekcji, wykorzystano odrębne ścieżki 2+1 i 1+1. Nie nadano formalnych statusów w rejestrach kanonicznych, ponieważ rozdział pozostaje kandydatem, nie przeprowadzono odbioru technicznego i integracji. Brak uruchomienia lokalnych walidatorów/CLI, formalnego manifestu P2, CI i kontroli PDF; nie utożsamia się kontroli statycznej z bramkami technicznymi. Następnie przygotowanie integracyjne i odbiór techniczny AT-34 na aktualnym wejściu, bez powtarzania odebranych audytów; formalne E3/DG-01 po spełnieniu wymagań technicznych.
