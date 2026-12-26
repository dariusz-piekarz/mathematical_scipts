# AT — konsolidacja kolejki zależności niejawnych i etap 1 poprawek

Źródła: siedem raportów 2026-12-07-AT-implicit-dependencies-01-preliminary.md, 02.md, 03.md, 04.md, 05.md, 06.md, 07.md w tym katalogu. Zakończono kontrolę krytycznych łańcuchów, nie pełny audyt wszystkich dowodów. Zachować zaliczenia E3/DG-01 materiału niezmienionego.

## Zbiorcza kolejka

| ID | Zakres | Zadanie | Stan |
|---|---|---|---|
| C01 | AT-00 | Numeracja 30/31, widma i uogólnione teorie | wdrożone |
| C02 | AT-02/08/10/13 | Stabilne wskazanie dowodu wolności podgrup dowolnej rangi, nie wersji skończonej rangi | otwarte |
| C03 | AT-04/05/06/07/09/10/13/16/20 | Właściciele liczby Lebesgue'a i lematu o sklejaniu; dokładne odsyłacze w miejscach użycia | otwarte |
| C04 | AT-09/11/18/22/23/29/31 | Właściciele podstaw geometrycznych i analitycznych: triangulacja, otoczenie tubularne, transwersalność, osadzenie Whitneya, lokalny stopień, algebra zewnętrzna; odróżnić przypomnienie od dowodu | otwarte |
| C05 | AT-11/12/15 | Uściślić kolejność klasy Thoma, dualności, zbieżności filtracji malejącej oraz konstrukcji Thoma dla nieskończonej bazy i UCT nad ciałem | otwarte |
| C06 | AT-14/16 | Właściciele normalizacji symplicjalnej, Eilenberga–Zilbera, zgodności iloczynów, realizacji Sing oraz kryterium Lucasa; dokładny odsyłacz do stabilności kwadratów | otwarte |
| C07 | AT-16/17 | Aktualizacja wskazania formalizmu spektralnego, odsyłacze do dokładnej pary i stopnia stabilnego | częściowo wdrożone (AT-16) |
| C08 | AT-18 | Trzy nieaktualne relatywne wskazania na AT-16 | wdrożone |
| C09 | AT-19/21 | Hipotezy geometrycznego kołnierza DG-18, konwencje znaków i źródło twierdzenia Webera; nie usuwać warunkowego statusu lematu analitycznego | otwarte |
| C10 | AT-20 | Właściciel własności ENR skończonych CW | otwarte |
| C11 | AT-23/24/25/28 | Charakter porównawczy zapowiedzi, odsyłacze do przyjętych wyników, zakres sześciu operacji i Verdiera, spójność CAT/KAT i AT/TOP po resolverze | otwarte |
| C12 | AT-26/27 | Grothendieck, Hodge, Dolbeault, Ehresmann, względna zmiana podstawy, konwencje monodromii Picarda–Lefschetza | otwarte |
| C13 | AT-29 | Właściciel normalizacji c_1, topologiczna formuła wiązki rzutowej; rozdzielić analityczne i algebraiczne wersje | otwarte |
| C14 | AT-30 | Właściciele Bocksteina, Adema i Blakersa–Masseya; naturalność dwóch Bocksteinów | wdrożone, lokalna kontrola nowego diagramu i CI otwarte |
| C15 | Globalny | Klasyfikacja krawędzi dowodowych i porównawczych, resolver, spójność terminologii, formalne odbiory AT-13/17, PDF i CI | otwarte |

## Etap 1

Commit 369bcac90f330094f3240042cadbf3b756ece26f modyfikuje wyłącznie AT-00,16,18,30. Porównanie z 24977572b1aaa8d6e2bf04a765115bebbd2c555b: zachowano wszystkie 42 istniejące etykiety tych czterech plików; sześć nowych wystąpień ref prowadzi do pięciu wcześniej istniejących etykiet. W AT-30 dodano diagram naturalności Bocksteina (redukcja modulo 2, modulo 4 i identyczność), który wymaga lokalnej kontroli redakcyjnej i technicznej. Nie zmieniano rejestrów E3/DG-01 ani globalnych rejestrów.

## Uzgodnienie równoległych zmian

Wspólny przodek: 817bbe478531304b75158c873ba11d7b6de2e711. Pierwsze porównanie: gałąź biblioteka-matematyczna-iteracja-6 38 commitów przed i 27 za at-17-renumbering-staging; odpowiednio 29 i 68 zmienionych ścieżek. Wspólne ścieżki:
- catalog/example_detail_audit.json
- catalog/global_detail_audit.json
- catalog/global_library_inventory.json
- chapters/pl/algebraic_geometry/05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex
- chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex
- chapters/pl/algebraic_geometry/07-teoria-przeciec-grupy-chowa-i-klasy-cherna.tex
- chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex
- chapters/pl/algebraic_geometry/09-geometria-algebraiczna-a-analiza-zespolona-analityfikacja-chow.tex
- chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex

Nie są to automatycznie konflikty tekstowe: trzeba porównać obie strony ze wspólnym przodkiem, zachowując wyniki ALG i DA oraz zmiany migracyjne TOP/AT. W pierwszym porównaniu strona główna nie modyfikowała ścieżek algebraic_topology. Ostatnie porównanie po etapie 1: 39 przed, 28 za. Przed scaleniem odświeżyć oba końce i porównanie. Nie wykonano scalenia ani nadpisania gałęzi głównej. CI/PDF niepotwierdzone.
