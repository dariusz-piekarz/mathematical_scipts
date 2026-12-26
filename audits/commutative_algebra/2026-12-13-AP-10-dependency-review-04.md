# AP-10 — domknięcie napraw zależności i pierwsza stabilizacja nowej teorii (partia 04)

Wejście 628db35da37dca1a62100fb053a41877210abd0e, commit aaa5c0cc9a9bc392c40e6b31bc68dd0324016566, blob 95f1620f6d532db1420bda636c183a75c4c39fbf. 697 wierszy, 19 etykiet, 12 dowodów, 2 historyczne przykłady. Nie zmieniano aktywnych źródeł.

## Zależności i rzeczywiste defekty
- AA-09::aa:tw:crt-ring wymaga s>=2; r=0,1 rozliczono bez tego twierdzenia. Indukcja przecięcie–iloczyn zaczyna się od jednego ideału. AA-10 Bezout/UFD wskazane.
- AP-09::aa:tw:krull-quotient-primes wymaga ideału właściwego. M=0 obsłużono osobno; dla M niezerowego anihilator właściwy. Równość wymiarów przez bijekcję łańcuchów, zgodność z topologicznym wymiarem uzasadniona przez domknięcia punktów i charakterystykę nierozkładalnych zbiorów domkniętych. AP-01 opis pierwiastnika przez przecięcie pierwszych.
- AP-02 konstrukcja lokalizacji modułu i kryterium zerowania odczytane w w. 719–787 (definicja nieetykietowana; odsyłacz do rozdziału i nazwanej sekcji); odpowiedniość pierwszych i dokładność zgodne. Lokalizacja anihilatora modułu skończenie generowanego udowodniona przez wspólny mianownik; eliminuje niejawne założenie o iterowanej lokalizacji.
- AP-03 tw:noeth-mod daje ACC podmodułów oraz skończone generowanie podmodułu, czego wymaga filtracja i lemat o dzielnikach zera. aa:tw:noether-localizations wymaga 0 poza S; przypadek 0 w S odrębny. W przykładzie jawną podstawą jest Hilbert, iloraz i lokalizacja.
- 21/21 różnych kwalifikowanych celów obecnych dokładnie raz na gałęzi szkicu: AP-01 e3d64f8 (4), AP-02 8e3db61 (4), AP-03 fab27af (6), AP-09 a847a44 (2), AA-09 8942c64 (1), AA-10 e7a13ad (2), AA-16 a814f9d (2). Lokalna kontrola fizyczna, nie produkcyjny resolver.

## Pierwszy odczyt stabilizacyjny nowej teorii
Na końcowym blobie w. 153–253 ponownie odczytano kompletną sekcję, bez zmian po odczycie:
- w. 155–166, ap:def:irreducible-primary-decomposition: R3 PASS, S3 PASS. Właściwość ideałów, zakres kwantyfikatorów, dodatnia liczba składowych, brak wymogu minimalności i jednoznaczności.
- w. 168–207, ap:lem:irreducible-primary: R3 PASS, S3 PASS, stabilizacja 1 PASS. Q właściwy gwarantuje B niezerowy; przeciwobrazy i surjektywność; I_m są ideałami, ACC daje I_n=I_(n+1); dla z=ca=db^n mamy zb=0, d należy do I_n, więc z=0; nierozkładalność z (a) niezerowym wymusza b^n=0; przeniesienie do R poprawne także dla b=0.
- w. 209–252, ap:thm:lasker-noether: R3 PASS, S3 PASS, stabilizacja 1 PASS. Pierścień zerowy pusto; maksymalny kontrprzykład w rodzinie ideałów właściwych dzięki ACC; oba większe ideały właściwe, gdyż inaczej przecięcie byłoby drugim; skończone niepuste przecięcia zachowane, sprzeczność; zastosowanie poprzedniego lematu bez cyklu.
Nowa teoria: pierwszy odczyt 3/3 jednostek, 2/2 dowodów. Drugi i sceptyczny otwarte.

## Odziedziczony zakres
Wykonano naprawy i sprawdzenie hipotez zależności, lecz nie deklaruje się pełnego DK-01 na podstawie tych działań. Wymagany jeden udokumentowany czysty odczyt zmienionych fragmentów 15 odziedziczonych jednostek (AA-13 trzy, ALG-04 jedna, ALG-17 jedenaście), w szczególności końcowy zapis dowodu nośnika w. 555–642, wraz z tekstem ciągłym. Nie powtarzać historycznych rachunków. E3/DG-01/CI/PDF otwarte. AP-09 #34 nadal niescalony, mergeable=false przy odczycie. Następnie lokalna rewalidacja odziedziczonych poprawek i druga stabilizacja nowych dwóch dowodów, bez ponawiania pierwszej.
