# AA-01–04 — konsolidacja dowodów DK-01 i przygotowanie techniczne (08.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Przypięty ref 00a7cac1c48343361ede367a87761799e4080365, wejście diagnostyczne 1f8cb843c5cbb0d02997852ea3e64ae1e0e821a8. Raport nie jest konkurencyjnym rejestrem ani formalnym PASS. Łącznie 21 jednostek teorii lokalnie 2+1 i 10 przykładów lokalnie 1+1 według raportów właściciela. Odczyt 58/58 środowisk dowodowych udokumentowany wcześniej; formalna jednostkowa mapa R3/S3 wszystkich konstrukcji i tekstu ciągłego nadal wymaga uzgodnienia. Nie wnioskować o pełnym DK-01 z liczby środowisk. Niniejsza mapa mechanicznie porównuje całe środowiska (a nie tylko zmienione linie) i koryguje przesunięcia wierszy w raportach. Nie oznacza nowego odczytu semantycznego ani automatycznego PASS. Odróżnić jednostkę semantyczną od środowiska LaTeX; dowód i twierdzenie mogą stanowić jedną jednostkę odbioru.

## Rozstrzygnięcie lokalnych konwencji

- AA-01 20–27: zachowujemy dotychczasową konwencję, która dopuszcza S=pusty zbiór dla półgrupy. Istnieje dokładnie jedna funkcja S×S→S i łączność zachodzi pusto; monoid/grupa nie mogą być puste z powodu aksjomatu istnienia neutralnego. AA-01 53–68 zgodne. Standard terminologiczny nie rozstrzyga tej konwencji; sprawdzono AA-01–08, CAT-01 i CAT-21, nie wykryto sprzeczności. Wyszukiwanie kodu nie zwróciło trafień i obejmuje domyślną gałąź, więc nie dowodzi kompletnego przeglądu biblioteki ani archiwów. Nie zmieniamy definicji globalnej i nie narzucamy niepustości innym właścicielom. Otwarta weryfikacja między skryptami do globalnej konsolidacji.
- AA-03 52–60: zachowujemy przechodniość jako kwantyfikację dla wszystkich x,y∈X, także dla X pustego. Wniosek o przestrzeni warstw 243–256 jawnie wymaga niepustości X, przecięcie pustej rodziny podgrup jest zdefiniowane w AA-01 478–490 jako G, a jądro działania na pustym zbiorze to G. Równanie klas AA-03 416–438 przy grupie abelowej ma pustą sumę, z wartością 0. Konwencje logicznie spójne; nie dokonano zmiany źródła. Nie twierdzimy, że globalnie wszystkie skrypty używają tych samych definicji.

## Dowody wcześniejszych odbiorów

- [Odczyt AA-01](2026-12-08-AA-01-R3-S3-central-review.md), [AA-02–04](2026-12-08-AA-02-04-R3-S3-central-review.md) — pierwotna mapa sformułowań i kontekstów.
- [Zastosowanie napraw](2026-12-08-AA-01-04-R3-S3-repair-application.md), [pierwsza stabilizacja](2026-12-08-AA-01-04-R3-S3-targeted-stabilization-01.md), [czysty odczyt](2026-12-08-AA-01-04-R3-S3-targeted-clean-review-01.md).
- [Mapa 27 jednostek](2026-12-08-AA-01-04-R3-S3-targeted-stabilization-02.md), [sceptyczny odczyt i pokrycie proof](2026-12-08-AA-01-04-R3-S3-skeptical-and-proof-coverage.md), [dodatkowy T1](2026-12-08-AA-01-04-DK-supplement-stabilization-01.md), [dodatkowy T2 i sceptyczny odbiór](2026-12-08-AA-01-04-DK-supplement-stabilization-02-and-skeptical.md).

## Mapa strukturalna

| Rozdział | Środowiska (z proof) | proof | Identyczne całe środowiska | Zmienione | Fragmenty poza środowiskami |
|---|---:|---:|---:|---:|---:|
| AA-01 | 42 | 12 | 34 | 8 | 7 |
| AA-02 | 67 | 23 | 58 | 9 | 8 |
| AA-03 | 41 | 11 | 37 | 4 | 6 |
| AA-04 | 36 | 12 | 28 | 8 | 9 |
| Razem | 186 | 58 | 157 | 29 | 30 |

Różnice dotyczą tekstu środowisk, nie automatycznie zmiany znaczenia. Historyczny mianownik 145 zgłoszeń zachowany; 22 naprawy pierwotne i 4 dodatkowe jednostki. Wymaga uzupełnienia jawnego przyporządkowania R3/S3 w całej mapie, szczególnie tekstu ciągłego i konstrukcji, na podstawie rzeczywistych odczytów, bez ponawiania historycznych audytów poprawności.

## AA-01

Źródło: `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex`, blob `21bcc5baacf3af094ee75e096a953b20a2dea58a`; wejście diagnostyczne `8e88435871d142f1c49fdb1c663c13fb8cba3c76`.

| Jednostka | Wiersze wejściowe | Wiersze aktualne | Stan tekstu | Dowód pokrycia / dalsze uzgodnienie |
|---|---|---|---|---|
| definicja: aa:def:operacje | 19–26 | 20–27 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:monoidy | 28–49 | 29–51 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: aa:def:grupa | 51–66 | 53–68 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:jedynka-odwrotnosc | 68–81 | 70–84 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| proof: proof do aa:lem:jedynka-odwrotnosc | 82–101 | 85–104 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| uwaga: Na co naprawdę pozwala łączność? | 103–109 | 106–112 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: Potęgi całkowite | 112–116 | 115–119 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:potegi | 118–124 | 121–127 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:potegi | 125–155 | 128–158 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:liczbowe | 157–178 | 160–181 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: Grupa permutacji | 180–187 | 183–191 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| przyklad: aa:prz:s3 | 189–220 | 193–224 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: Podgrupa | 222–227 | 226–231 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:kryterium-podgrupy | 229–240 | 233–244 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:kryterium-podgrupy | 241–263 | 245–267 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| definicja: aa:def:alternujaca | 265–275 | 269–279 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:znak | 277–284 | 281–288 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:znak | 285–330 | 289–334 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| przyklad: aa:prz:a4-opis | 332–365 | 336–369 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: Grupy macierzowe | 367–405 | 371–409 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:d4 | 407–466 | 411–475 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:przeciecia | 469–474 | 478–483 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:przeciecia | 475–481 | 484–490 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| definicja: aa:def:generatory | 483–490 | 492–499 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:slowa | 492–499 | 501–508 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:slowa | 500–512 | 509–521 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Suma podgrup abelowych i iloczyn podgrup nieabelowych | 514–549 | 523–558 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: aa:def:rzad-elementu | 552–559 | 561–570 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:rzad-cykliczny | 561–575 | 590–604 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:rzad-cykliczny | 576–590 | 605–619 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:grupy-cykliczne | 595–605 | 624–634 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| proof: proof do aa:tw:grupy-cykliczne | 606–627 | 635–652 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:podgrupy-z | 629–634 | 654–659 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:podgrupy-z | 635–646 | 660–671 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:podgrupy-cykliczne | 648–655 | 673–680 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:podgrupy-cykliczne | 656–680 | 681–705 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| lemat: aa:lem:bezout | 683–688 | 708–713 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:bezout | 689–702 | 714–727 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:rzad-potegi | 704–710 | 729–735 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:rzad-potegi | 711–725 | 736–750 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:z12 | 727–771 | 752–796 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Granica wnioskowania | 773–782 | 798–807 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |

Zakresy tekstu poza tymi środowiskami (w tym wprowadzenia, podpisy, sekcje, listingi i lokalne konstrukcje):

| Wiersze aktualne | Identyczny pełny fragment poza środowiskiem na wejściu |
|---|---|
| 1–19 | nie / zmiana granic |
| 113–114 | tak |
| 476–477 | tak |
| 559–560 | tak |
| 571–589 | nie / zmiana granic |
| 620–623 | tak |
| 808–816 | tak |

## AA-02

Źródło: `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex`, blob `add7183ff44a6b951818109fc2b00bd92425c367`; wejście diagnostyczne `2423971275a161e72b43a34fa15c80d47a1af6e7`.

| Jednostka | Wiersze wejściowe | Wiersze aktualne | Stan tekstu | Dowód pokrycia / dalsze uzgodnienie |
|---|---|---|---|---|
| definicja: aa:def:warstwy | 15–24 | 15–24 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:rowne-warstwy | 26–37 | 26–37 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:rowne-warstwy | 38–66 | 38–66 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:podzial-warstwy | 68–75 | 68–75 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:podzial-warstwy | 76–94 | 76–94 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Warstwy w $\mathbb Z$ | 96–107 | 96–107 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:warstwy-s3 | 109–125 | 109–125 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:lagrange | 145–149 | 145–149 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:lagrange | 150–162 | 150–162 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| wniosek: aa:wn:rzad-dzieli | 164–168 | 164–168 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:rzad-dzieli | 169–178 | 169–178 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| wniosek: aa:wn:p-cykliczna | 180–185 | 180–185 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:p-cykliczna | 186–193 | 186–193 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Co wynika z rzędu, a co nie wynika? | 195–207 | 195–209 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| wniosek: Grupa rzędu $2p$ dla $p$ pierwszego: obserwacja | 209–216 | 211–218 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do Grupa rzędu $2p$ dla $p$ pierwszego: obserwacja | 217–220 | 219–223 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: aa:def:jednostki | 229–238 | 249–258 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:jednostki-grupa | 240–244 | 260–264 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:jednostki-grupa | 245–278 | 265–298 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| twierdzenie: aa:tw:euler | 280–284 | 300–304 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:euler | 285–295 | 305–315 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:fermat | 297–302 | 317–322 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:fermat | 303–311 | 323–331 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:phi-wzor | 313–321 | 333–341 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:phi-wzor | 322–340 | 342–360 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:euler15 | 342–357 | 362–377 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: Odwrotność z tożsamości Bézouta | 359–367 | 379–387 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Kongruencja Fermata nie jest testem rozstrzygającym pierwszość | 369–377 | 389–397 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: aa:def:hom | 380–394 | 400–414 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:hom-podstawy | 396–401 | 416–421 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:hom-podstawy | 402–414 | 422–434 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:jadro-obraz | 416–423 | 436–443 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:jadro-obraz | 424–438 | 444–458 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Homomorfizm wyznacznika | 440–450 | 460–472 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: aa:def:normalna | 456–461 | 478–483 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:normalna-warstwy | 463–472 | 485–494 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:normalna-warstwy | 473–481 | 495–503 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:iloraz | 483–495 | 505–517 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:iloraz | 496–526 | 518–548 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| wniosek: aa:wn:normalna-jadro | 528–533 | 550–555 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:normalna-jadro | 534–541 | 556–563 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Dlaczego naturalny iloczyn warstw może nie istnieć | 543–559 | 565–581 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: Iloraz $S_3/A_3$ | 561–580 | 583–602 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| wniosek: aa:wn:indeks-dwa | 582–586 | 604–608 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:indeks-dwa | 587–599 | 609–621 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:a4-bez-szostki | 601–620 | 623–642 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:izo-pierwsze | 623–629 | 645–651 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:izo-pierwsze | 630–647 | 652–669 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Od dzielenia z resztą do izomorfizmu | 649–661 | 671–683 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:izo-drugie | 663–669 | 685–692 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| proof: proof do aa:tw:izo-drugie | 670–688 | 693–711 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:izo-trzecie | 690–695 | 713–718 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:izo-trzecie | 696–708 | 719–731 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:odpowiedniosc | 710–719 | 733–742 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:odpowiedniosc | 720–749 | 743–776 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| przyklad: Podgrupy $\mathbb Z/12\mathbb Z$ z odpowiedniości | 751–764 | 778–791 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: Sprzężenie, centrum, komutator | 767–776 | 794–803 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:komutatory | 778–783 | 805–810 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:komutatory | 784–809 | 811–836 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| definicja: aa:def:abelianizacja | 811–815 | 838–842 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:abelianizacja | 817–824 | 844–851 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:abelianizacja | 825–841 | 852–868 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:ab-s3 | 843–854 | 870–881 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:cayley | 857–862 | 884–889 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:cayley | 863–885 | 890–912 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Regularna reprezentacja $\mathbb Z/3\mathbb Z$ | 887–897 | 914–924 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Co dalej? | 899–909 | 926–936 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |

Zakresy tekstu poza tymi środowiskami (w tym wprowadzenia, podpisy, sekcje, listingi i lokalne konstrukcje):

| Wiersze aktualne | Identyczny pełny fragment poza środowiskiem na wejściu |
|---|---|
| 1–14 | tak |
| 126–144 | tak |
| 224–248 | nie / zmiana granic |
| 398–399 | tak |
| 473–477 | tak |
| 643–644 | tak |
| 792–793 | tak |
| 882–883 | tak |

## AA-03

Źródło: `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex`, blob `11b4178f0c6a9959a97d7f23799c1a45c0f58a95`; wejście diagnostyczne `d2b44890cfcb5c23363d6f587337de2d5622fe0a`.

| Jednostka | Wiersze wejściowe | Wiersze aktualne | Stan tekstu | Dowód pokrycia / dalsze uzgodnienie |
|---|---|---|---|---|
| definicja: aa:def:dzialanie | 13–23 | 13–24 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| lemat: aa:lem:akcja-hom | 25–36 | 26–37 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:akcja-hom | 37–49 | 38–50 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| definicja: Działanie wierne i przechodnie | 51–59 | 52–60 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:trzy-akcje | 61–87 | 62–88 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:akcja-c4-dwa-punkty | 89–122 | 90–126 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: aa:def:orbita-stabilizator | 125–132 | 129–136 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:orbity-podzial | 134–140 | 138–144 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:orbity-podzial | 141–156 | 145–160 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:orbita-stabilizator | 158–168 | 162–172 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:orbita-stabilizator | 169–183 | 173–187 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Naturalne działanie $S_4$ | 185–195 | 189–199 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:z-dziala-na-zn | 197–216 | 201–220 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:akcja-kosety | 218–237 | 222–241 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| wniosek: aa:wn:przechodnie-warstwy | 239–245 | 243–249 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:przechodnie-warstwy | 246–252 | 250–256 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:jadro-akcji | 255–267 | 259–271 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:jadro-akcji | 268–286 | 272–290 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Działanie na warstwach i rdzeń podgrupy | 288–301 | 292–305 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:s3-core | 303–320 | 307–324 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| definicja: aa:def:centralizator-normalizator | 323–331 | 327–335 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:centralizator-normalizator | 333–342 | 337–346 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:centralizator-normalizator | 343–367 | 347–371 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Klasy sprzężoności w $S_3$ | 369–391 | 373–395 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: Jądro działania przez sprzężenie | 393–408 | 397–413 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| twierdzenie: aa:tw:rownanie-klas | 411–422 | 416–427 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:rownanie-klas | 423–433 | 428–438 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| definicja: Grupa o rzędzie będącym potęgą liczby pierwszej | 435–441 | 440–446 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:centrum-pgrupy | 443–448 | 448–453 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:centrum-pgrupy | 449–464 | 454–469 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| lemat: aa:lem:cykliczny-centrum | 466–470 | 471–475 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:cykliczny-centrum | 471–479 | 476–484 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:p2-abelowa | 481–485 | 486–490 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:p2-abelowa | 486–494 | 491–499 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Dwie grupy abelowe rzędu cztery | 496–507 | 501–515 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| definicja: Zbiór punktów stałych elementu grupy | 510–516 | 518–524 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:burnside | 518–526 | 526–534 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:burnside | 527–551 | 535–559 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:burnside-kwadrat | 553–603 | 561–611 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Konkretni reprezentanci sześciu orbit | 605–617 | 613–625 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Kolejny krok: twierdzenia Sylowa | 619–625 | 627–633 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |

Zakresy tekstu poza tymi środowiskami (w tym wprowadzenia, podpisy, sekcje, listingi i lokalne konstrukcje):

| Wiersze aktualne | Identyczny pełny fragment poza środowiskiem na wejściu |
|---|---|
| 1–12 | tak |
| 127–128 | tak |
| 257–258 | tak |
| 325–326 | tak |
| 414–415 | tak |
| 516–517 | tak |

## AA-04

Źródło: `chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex`, blob `f299ba1e7a1028e7aabf6c6e98b8aab5a3bdbb1c`; wejście diagnostyczne `570163973a744a4221fd8122b90efccaaaa0ec6c`.

| Jednostka | Wiersze wejściowe | Wiersze aktualne | Stan tekstu | Dowód pokrycia / dalsze uzgodnienie |
|---|---|---|---|---|
| definicja: aa:def:sylow | 17–26 | 17–26 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| uwaga: Dlaczego rząd $p^a$ jest maksymalny? | 28–35 | 28–35 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:orbit-cp | 38–45 | 38–45 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:orbit-cp | 46–58 | 46–58 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:cauchy | 60–65 | 60–65 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:cauchy | 66–113 | 66–116 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| przyklad: Jak twierdzenie Cauchy'ego działa w $S_3$? | 115–129 | 118–132 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:cauchy-z6 | 131–150 | 134–161 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| wniosek: aa:wn:central-p | 152–158 | 163–169 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:central-p | 159–168 | 170–179 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| lemat: aa:lem:dwumian-p | 177–185 | 188–196 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| proof: proof do aa:lem:dwumian-p | 186–218 | 197–244 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| twierdzenie: aa:tw:sylow1 | 221–228 | 247–254 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:sylow1 | 229–278 | 255–304 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Istnienie podgrup Sylowa w $S_3$ | 280–293 | 306–319 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: aa:prz:sylow-stabilizator-s3 | 295–321 | 321–347 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| lemat: aa:lem:orbity-pgrupy | 324–330 | 350–356 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:lem:orbity-pgrupy | 331–341 | 357–367 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| twierdzenie: aa:tw:sylow2 | 343–352 | 369–378 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:sylow2 | 353–376 | 379–402 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| uwaga: Dlaczego używamy lewych warstw? | 378–384 | 404–410 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:sylow3 | 387–399 | 413–425 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:sylow3 | 400–447 | 426–473 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| wniosek: aa:wn:normalna-sylow | 449–454 | 475–480 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:wn:normalna-sylow | 455–462 | 481–488 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: aa:prz:sylow-s3 | 465–480 | 491–506 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| przyklad: Podgrupy Sylowa w $S_4$ i podziały na pary | 482–523 | 508–555 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| przyklad: aa:prz:sylow-a4 | 525–572 | 557–604 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| twierdzenie: aa:tw:pq-cykliczna | 574–578 | 606–610 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:pq-cykliczna | 579–611 | 611–643 | identyczny | odczyt 58 proof; lokalne R3/S3 do uzgodnienia z mapą |
| przyklad: Dlaczego warunek $p\nmid(q-1)$ jest istotny? | 613–648 | 645–687 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| twierdzenie: aa:tw:30-not-simple | 650–655 | 694–699 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:30-not-simple | 656–683 | 700–725 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| twierdzenie: aa:tw:index-minprime | 686–691 | 728–733 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |
| proof: proof do aa:tw:index-minprime | 692–720 | 734–769 | zmieniony | raporty napraw i stabilizacji; dopasować jednostkę |
| uwaga: Jak korzystać z twierdzeń bez nieuprawnionych odwrotności? | 722–731 | 771–780 | identyczny | pierwszy odczyt sformułowań; ocena historyczna |

Zakresy tekstu poza tymi środowiskami (w tym wprowadzenia, podpisy, sekcje, listingi i lokalne konstrukcje):

| Wiersze aktualne | Identyczny pełny fragment poza środowiskiem na wejściu |
|---|---|
| 1–16 | tak |
| 36–37 | tak |
| 180–187 | tak |
| 245–246 | tak |
| 348–349 | tak |
| 411–412 | tak |
| 489–490 | tak |
| 688–693 | nie / zmiana granic |
| 726–727 | tak |

## Manifest i odbiór techniczny

Na refie cf13e660856438b2b841d8b6c0a28fcb2ec3aec9 obliczono SHA-256 i długości bajtowe UTF-8 wszystkich 26 źródeł AA w pamięci, zgodnie z kontraktem tools/generate_measure_manifests.py (nie uruchamiano tego skryptu w checkout). Implementację hash sprawdzono na wektorze abc oraz zgodnych 22 wpisach AA-05–26. Katalog, kolejność i brak suplementów zgodne. Zmieniono tylko cztery wpisy AA-01–04 w catalog/abstract_algebra_manifest.json, commit 00a7cac1c48343361ede367a87761799e4080365, blob be758e73ac44e9020f763c419b8af1db92fa14cd, odczyt zwrotny zgodny.

Automatyczne przebiegi:
- 48170212888 — Canonical content index and reference checks: success na 526bf3289398d32693b030034201aee944b1f343.
- 48170212927 — Polish mathematical terminology: success na tym samym refie.
- 48170213281 — Algebra books manifest validation: failure, Stale manifest: abstract_algebra_manifest.json; po naprawie 48172133387 na 00a7cac... przechodzi przez AA (pierwszy sprawdzany manifest), zatrzymuje się na lie_algebras_manifest.json. Wniosek o AA wynika z kolejności pętli AA TG TR LIE DA i logu, nie z formalnego PASS całej bramki.
- 48172133419 — bramka notacyjna failure: REVIEW AT-33 wiersz 906 embedding-context, hash bd1ac6cf9fc740b0cd494957d54e29d145f455ae234805dbaab3f6a481a7d0cc.
- 48172133373 — Linear and control theory manifest validation: failure, Stale manifest: control_theory_manifest.json.

Sprawdzono rzeczywiste workflow aa-tg-validation.yml oraz abstract-algebra-chapter.yml. Pierwszy kontroluje pięć manifestów, regresje i kompiluje AA/TG/DA/TR/LIE do stabilizacji aux; drugi jest szeroką suitą regresyjną. Nie znaleziono izolowanej bramki kompilacji AA-01–04. Nie zlecano pełnej kompilacji, ponieważ obecnie zatrzymałaby się na manifeście LIE przed kompilacją. Nie modyfikowano źródeł ani manifestów innych właścicieli, nie uruchomiono dodatkowego CI ani nie oglądano PDF. Formalny DK-01 i DG-01/E3 pozostają otwarte. Następny krok: uzgodnić pokrycie pozostałych jednostek DK-01 i stan LIE; po usunięciu blokady najmniejszy rzeczywisty zakres kompilacyjny aa-tg-validation na aktualnych wejściach. Nie ponawiać odebranych 31 jednostek. 
