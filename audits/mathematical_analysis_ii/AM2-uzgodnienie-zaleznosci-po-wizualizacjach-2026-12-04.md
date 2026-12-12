# AM2 — uzgodnienie zależności po poprawkach wizualizacji (04.12.2026)

Odczyt drzewa gałęzi biblioteka-matematyczna-iteracja-6, SHA drzewa 514626a4cd098c62a20c6b5463d703ef22fff57d; rejestr wejściowy 8123707da3be6e3ddcdbc4fb24d5557a1f9d9e58. Źródła własne AM2 zgodne z reviewed_blob: 40/40. W historycznych clean_audit_evidence znaleziono 63 wystąpień rozbieżności, 57 unikatowych relacji rozdział–zależność–stary blob. 39 relacji dotyczy zmienionych źródeł AM2 (w tym DT-22), 18 dotyczy AM1.

## Zależności AM2
Porównano pełne treści starych i nowych blobów po zastąpieniu bloków lstlisting jednym znacznikiem. 16/17 par identycznych poza listingami. Wyjątek AM2-15 (8162dd04b148c362719d495fa4734ec113d1abaf): zmiany poza listingiem ograniczają się do zastąpienia odwołań AF 14.11/14.22/14.24 odsyłaczami RTPC-17. Sprawdzono etykiety prop:chain-fails14, ex:derivative-noncontinuous14, def:gradient14 w RTPC-17. W zależnym AM2-07 występuje odwołanie do zachowanej etykiety ma2:ch:frechet. Nie powtarzano matematyki; zgodność odniesień merytorycznych potwierdzona. Kompilacja aktualnych wersji nadal wymagana.

| Plik zależności | Stary blob | Aktualny blob | Zakres |
|---|---|---|---|
| 30-calki-wielokrotne-i-zamiana-zmiennych.tex | 4e60dc6a42f34cdd53c31aff96609a19524c2439 | 41c3fdc8c4243461c7390879b9b590f94d4c3e2c | tylko listing |
| 15-pochodna-frecheta-i-rozniczka-zupelna.tex | 8162dd04b148c362719d495fa4734ec113d1abaf | b09ea5a0b87491b85561ab74c8001b603dc26def | listing i odsyłacze RTPC |
| 15-pochodna-frecheta-i-rozniczka-zupelna.tex | 3c120e15c80c918a43110d6079cd693308ae87ff | b09ea5a0b87491b85561ab74c8001b603dc26def | tylko listing |
| 21-twierdzenie-o-funkcji-odwrotnej.tex | 3e51cfbd4e69847b85fac72f41dd2168cf954015 | c0284098671f4146ceb672543c0ae6155bf75ff0 | tylko listing |
| 22-twierdzenie-o-funkcji-uwiklanej.tex | ade47f5eb33875c9e4809c6000c8951007234812 | 2a6a440241b279ac110f17c30475264045d6b352 | tylko listing |
| 23-twierdzenia-o-rzedzie.tex | 730c9ab4e3075d44f0f80aba2f023931f53bdfa6 | 9ea449ea097f424d49dc950112b9ca718e022732 | tylko listing |
| 20-ekstrema-swobodne-i-wypuklosc.tex | 1cb06e9d73e1ab9b84b54e03954380d5ae08c250 | fc5e8de55ae8e72efedf147d38cd1b0910c34988 | tylko listing |
| 25-podrozmaitosci-przestrzeni-euklidesowej.tex | 0874a534446cb9ea59a940c774ec4bdeb78fa5e4 | 91d0577b9fe34c5626593f3d378f7225aeb2d0c3 | tylko listing |
| 26-ekstrema-zwiazane.tex | 1cd153aad0f5821ea3a8bfd3e9ff50893472daad | b377530426ceb0cb125cc572a360f818c49e9faa | tylko listing |
| 31-calki-na-zbiorach-nieograniczonych-i-z-osobliwosciami.tex | 9ddeadbd7d41180afb6870fb2cc45726fae98f35 | 08b079144be9d2469bcf99b0ae25fe4c56e90398 | tylko listing |
| 29-calka-lebesguea-w-rn.tex | 7ae6e234a5474244f9f2dcf4d6830d974758027a | 35a935eaccc2ea3a39bd3d79272dbccfbaff94ea | tylko listing |
| 40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex | 3496c9d56c723db8d6ce20d283e4be8345322b6a | 589009f1b761c8139e03620ac0b8c0dd5dd98b28 | tylko listing |
| 34-miara-hausdorffa-i-calkowanie.tex | 997dae2c286749e0673ea354bfff79813b44741f | 8edd001e46e5d5a7fc93efdb467fa91f23db9817 | tylko listing |
| 35-krzywe-dlugosc-i-prostowalnosc.tex | d111578ad499a3a7bc54e67e00db86a521b7a163 | 56f3027aa2d00619358ecf71e93a5dc18cf4a9c1 | tylko listing |
| 37-calki-powierzchniowe-i-miara-hausdorffa.tex | 8ca83dcef74ac7f1574d8b4e04cb83a90fb5b8ad | e886a18cc614497a832e5e5fd648d9a740e65947 | tylko listing |
| 36-calki-krzywoliniowe.tex | 28a24e1e5f713a9bdbafa47738910b8b66398fb2 | a158e3c96d112eacd779aafb43f9e692d0809abf | tylko listing |
| 39-calki-skierowane-i-zorientowane.tex | 8ce5c4f9876058510b48dc0a1dd72443a11e047b | e2a11ead989e16691e7e56d36efa7d8bb2425c9f | tylko listing |

## Zależności AM1 — pozostają do odbioru
Porównano różnice pięciu par. Zachowano wszystkie dotychczasowe etykiety. AM1-07 rozszerza teorię potęg; AM1-09 rozbudowuje konstrukcję e i szereg silniowy; AM1-16 odsyła do nowej konstrukcji potęg zamiast lokalnej; AM1-18 zmienia konstrukcję i uzgadnia wykładniczą, logarytm i funkcje elementarne (m.in. konwencję 0^0); AM1-25 aktualizuje odwołanie do praw potęg i opis przypadku granicznego. Są to zmiany merytoryczne lub ich konsekwencje, więc nie zatwierdzamy ich zbiorczo bez sprawdzenia konkretnych użyć w AM2.

| Plik zależności | Stary blob | Aktualny blob |
|---|---|---|
| 07-podciagi-ciagi-cauchyego-i-zupelnosc.tex | 1c4cfcafd7ea4e8b5dd42debc0f7f6d2a1a8bf09 | f9e23f4fff1c6f56e3aab607902115f3438ddfa3 |
| 09-szeregi-liczbowe.tex | 07e35f796d660d38b6c9ef649e59db936cbc53cb | 0de7598057b0960d890adb992c9e89a0ff059858 |
| 18-funkcje-elementarne.tex | 678f9a6b8c8852ee2497eec69d1f8271056fe2f9 | 5e0cb0432fa4c2795595e2f9e4e700efa6ac7fab |
| 16-jednostajna-ciaglosc.tex | 71148250c7818c973c3aa7e3339f84df9fe31a61 | d85c6c0846d30ac4a4598b42c73fd6001907d643 |
| 25-wypuklosc-i-wkleslosc.tex | 5520fec511f6801011e06754d870c7452ae5be12 | 12456fb435b02abc4f3b8422dc9f6979477b6b95 |

Rozdziały AM2 objęte otwartą kontrolą zależności AM1: 01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 13, 20.

Historyczne dowody audytu pozostają bez zmian. Uzgodnienie zakresu zmian nie zastępuje nowego CI, PDF ani WebGL. Przebieg 47358911318 dla commitu 1205bbbc77c3daed48e512358d6217b187433456 w chwili kontroli pending. Formalne E3 pozostaje 13/40 w rejestrze (nie jest to bieżące potwierdzenie wszystkich zależności). Bez zmian TeX.
