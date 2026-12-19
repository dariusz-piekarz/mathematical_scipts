# AT-34 — uzgodnienie kontekstu i pierwsze odczytanie stabilizacyjne sekcji 3–4

Właściciel AT-34, gałąź at-34-draft-staging, wyłącznie sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex. Wejście 2288240d7eef25c6a0e98b37ca0c91d4e302a271, blob 972d823fcd9c7badd72940ee08f51aa47efbe8d7; po poprawkach 3b95974cdb7154de2af3c7aed2ab76e0d9ccc2c1. Aktualna migawka ITER6 1f8cb843c5cbb0d02997852ea3e64ae1e0e821a8. Drzewo kompletne; brak równoległego AT-34 w sprawdzanej ścieżce. Właściciele AA-06, AA-15, KAT-23, KAT-24, AT-13 i AT-33 mają identyczne bloby jak w poprzednich odczytach. Zasady DK-01 i pilotaż bez zmian. Nie wykonywano ponownego pełnego audytu właścicieli.

## Uzgodnienie sekcji 1–2
Jawne wspólne ustalenie G,R,M i całkowitych indeksów w U01 obejmuje wszystkie następujące jednostki, o ile nie ma zmiany kontekstu. Sprawdzono użycia w U02–U12: U02/U03/U04 — grupa, moduł, mapy i argumenty funktorów określone; U05 — ustalone M, lewy/prawy moduł Z, krótkie ciągi i zrównoważoność Tor; U06 — jawne rozgraniczenie modeli; U07/U08 — stopnie i dziedziny, kontrakcja i degeneracje; U09/U10 — krotki i kołańcuchy; U11 — M i prawa rezolucja; U12 — orbity oraz odroczony dowód singularny w sekcji 7. Nie wykryto zmiany sensu argumentów wskutek doprecyzowania zakresu. Na obecnym blobie R3 i S3 dla własnej treści U01–U12: PASS w ramach pierwszej stabilizacji, z zastrzeżeniem otwartej zależności porównania singularnego U12 od odbioru sekcji 7. U01–U12 niezmienione znakowo w bieżącym zapisie. Wcześniejsze czyste odczyty uzgodniono w zakresie kontekstu; nie powtarzano ich pełnych dowodów. Nie stanowi to formalnego zamknięcia DK-01 całego rozdziału ani drugiej stabilizacji.

## Pierwszy odczyt sekcji 3–4 (wejściowy blob, zakresy linii)
ID | Linie | Jednostka | R3 | S3 | Uzasadnienie
---|---|---|---|---|---
U13 | 422–485 | Abelianizacja i H¹ | PASS | defekt | Rachunki d1,d2 i δ poprawne; iloraz i izomorfizm doprecyzowano.
U14 | 487–513 | Rozszerzenia | PASS | defekt | Zadane działanie, normalność i równoważność poprawne; typ trójki i E jawny.
U15 | 515–635 | Klasyfikacja H² | PASS | defekt | Przekrój, cocykl, zmiana przekroju, mnożenie, odwrotność i równoważność sprawdzone; uzupełniono typ s.
U16 | 637–647 | Rozgraniczenie Ext¹ | PASS | PASS | Odróżnia rozszerzenia grup od modułowych, bez nieuprawnionego utożsamienia.
U17 | 649–722 | Iloczyn kubkowy | PASS | defekt | Rachunek znaków, przesunięcie prefiksu, p,q=0, normalizacja i kobrzegi poprawne; brak jawnego zakresu argumentów.
U18 | 724–750 | Pierścień kohomologii | PASS | defekt | Łączność i jedynka poprawne; jawnie zastosowano twierdzenie do modułu addytywnego A.
U19 | 751–799 | Rezolucja nieskończonej grupy cyklicznej | PASS | defekt | Jądro augmentacji, injektywność i kierunki kompleksów poprawne; izomorfizmy i typ operatora.
U20 | 801–871 | Rezolucja skończonej grupy cyklicznej | PASS | defekt | DN=ND=0, ker D=im N, ker N=DR, m=1, parzystość poprawne; oznaczenie izomorfizmów.
U21 | 873–892 | Rachunek dla Z | PASS | defekt | Wyniki poprawne; lokalny zakres m,D,N nie był jawnie przeniesiony. Odrębny odbiór 1+1 nadal otwarty.
U22 | 894–989 | Uśrednianie | PASS | defekt | R-liniowość λ, obie homotopie i naturalny izomorfizm poprawne; typy operatorów i kwantyfikatory.
U23 | 991–1003 | Hipotezy uśredniania | defekt | defekt | Brak wyraźnej skończoności G i ram modułowych w uwadze; uzupełniono.

Odczytano 11 jednostek, 7 dowodów i wszystkie uwagi; 1 jednostka bez zmian (U16), 10 jednostek zmienionych. Nie zaliczamy zmienionym jednostkom czystej stabilizacji. Oceny w tabeli dotyczą wejścia, nie automatycznego PASS po naprawie. Rachunek U21 należy do ścieżki 1+1. R3 i S3 nie są dodatkowymi rundami. Granice sekcji włączono do sąsiednich jednostek jako kontekst bez odrębnych tez. 

## Poprawki (17 podmian)
1. U13: kanoniczny izomorfizm zamiast literalnej równości.
2. U13: określono strukturę ilorazu w sformułowaniu.
3. U14: zdefiniowano obiekt jako trójkę i określono typ E przed użyciem.
4. U15: jawne ustalenie G,M i pełne typowanie rozszczepienia.
5. U17: jednoznaczne wskazanie kompleksów użytych w iloczynie.
6. U17: związanie argumentów i zakresu j przed użyciem.
7. U18: jawna struktura modułu i hipotezy zastosowania iloczynu.
8. U18: zakres stopni, krotki i prefiksów.
9. U19: izomorfizmy zamiast równości grup z różnych modeli rezolucji.
10. U19: typ operatora i znaczenie obrazu.
11. U20: izomorfizmy niezależnych modeli rezolucji.
12. U21: jawne odziedziczenie lokalnych danych G,t,m,D,N; rozróżnienie izomorfizmów.
13. U21: poprawny typ identyfikacji grup.
14. U22: określono mapę w tezie.
15. U22: typowanie jednorodnych kołańcuchów i kwantyfikatory.
16. U22: dziedziny, przeciwdziedziny i zakres stopni homotopii.
17. U23: przywrócono wszystkie lokalne hipotezy uśredniania i określono ciało.

## Kontrola
Zachowano 51 etykiet w tej samej kolejności, 22 bloków proof, poprawne zagnieżdżenie; sekcje 1–2 i 5–7 identyczne znakowo. Bez wykonawczego CLI, formalnego manifestu P2, CI/PDF, integracji i statusów rejestrów. Następnie ukierunkowany odczyt U13–U15, U17–U23 z kontrolą zależności i osobną oceną R3/S3; potem sekcje 5–6. Pełne pokrycie DK-01 i odbiór przykładów pozostają otwarte.
