# LIE-25 — tworzenie grupy 4 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Commit źródłowy 163d8827577b8c1e7f07538ba9f79c3698e085f0, blob e6a05a446e6fe34ed6a00f85ff0c7940f090c588. Grupy 1–3 zachowane bajtowo (poprzedni blob eb444f37b54111ce947b3aff77157d557d60967b). Odczyt AGENTS.md, standardów, planu i rejestrów; zgodność źródeł i bezpośrednich zależności sprawdzona przed zapisem.

## Kontrola R3/S3 przy tworzeniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji | Nie zakłada się symetryzowalności; realizacja zanurzona w ilorazie | Jawne rozróżnienie generatorów algebry wstępnej i właściwej, oznaczenie inwolucji |
| lie:def:kac-moody-root-space | Wyłączenie zera ze zbioru korzeni; niezerowość przestrzeni korzeniowej | Funkcjonały na całej h, przestrzenie wag, krotność jako wymiar |
| lie:thm:kac-moody-root-decomposition | Przejście przez iloraz, oba zawierania, wagi poza Q, skończoność wymiarów i niezerowość generatorów prostych | Rozróżnienie gradacji i przestrzeni wag, stopień zero, znaki korzeni |
| Kontekst korzeni dodatnich i ujemnych | Rozłączność i pokrycie, symetria znaku | Podzbiory Q i Delta, brak założenia euklidesowego układu korzeni |
| lie:thm:kac-moody-center | Oba zawierania, komutowanie z generatorami, wymiar przez surjekcję, jądro A transponowanej | Centrum, p, U i kolumna współczynników |
| lie:def:kac-moody-weyl-group i lie:prop:kac-moody-simple-reflections | Inwolutywność, zachowanie kraty, hiperpłaszczyzna ustalona, zgodność działania | Dziedziny h i h*, grupa GL, indeksy |
| lie:lem:kac-moody-locally-nilpotent | Indukcja wzoru Leibniza, stabilność zbioru wektorów zerowanych przez potęgę, argument generowania | Derywacja, potęgi, kwantyfikatory, X |
| lie:prop:kac-moody-local-exponential | Skończoność sum na każdym wektorze, liniowość, zachowanie nawiasu i odwrotność | Parametr t, dziedzina, brak warunku topologicznego |
| lie:thm:kac-moody-simple-ad-nilpotent | Sprawdzenie wszystkich rodzajów generatorów, dodatnie wykładniki, transport przez inwolucję | Operatory na g, odwołanie do relacji Serre'a |
| lie:thm:kac-moody-weyl-automorphisms | Rachunek na h_i, dopełnienie w jądrze alfa_i, działanie na całej h, oba zawierania dla przestrzeni wag | Jawna kolejność składania automorfizmów, działanie na h i h* |
| lie:cor:kac-moody-weyl-invariance | Iteracja po generatorach, niezerowość i zachowanie wymiaru | Nie utożsamia wyboru automorfizmu g z elementem W(A) |
| lie:def:kac-moody-real-imaginary-roots | Orbity korzeni prostych zawierają się w zbiorze korzeni, dopełnienie | Zbiory Delta_re i Delta_im |
| lie:cor:kac-moody-real-root-multiplicity | Jednowymiarowość przez transport; niezmienniczość obu zbiorów względem W i znaku | Rozróżnienie krotności korzeni rzeczywistych i urojonych |

Kontrola przy pisaniu, nie odrębna stabilizacja ani formalna DK-01. Grupa 4: 3 definicje, 9 dowodów, 652 dodatkowe wiersze. Łącznie 2257 wierszy, 24 dowody, 37 etykiet, 43 różne cele ref. Etykiety: 3: \label{lie:ch:kac-moody}; 30: \label{lie:sec:cartan-realization}; 33: \label{lie:def:cartan-realization}; 67: \label{lie:lem:cartan-realization-dimension}; 117: \label{lie:thm:cartan-realization-exists}; 174: \label{lie:thm:cartan-realization-unique}; 282: \label{lie:def:kac-moody-root-lattice}; 322: \label{lie:sec:kac-moody-preliminary}; 338: \label{lie:def:kac-moody-preliminary}; 392: \label{lie:prop:kac-moody-preliminary-universal}; 462: \label{lie:prop:kac-moody-sign-involution}; 519: \label{lie:thm:kac-moody-preliminary-triangular}; 645: \label{lie:thm:kac-moody-preliminary-tensor-module}; 777: \label{lie:thm:kac-moody-preliminary-free-parts}; 878: \label{lie:cor:kac-moody-preliminary-weights}; 964: \label{lie:sec:kac-moody-quotient}; 980: \label{lie:lem:kac-moody-ideals-graded}; 1075: \label{lie:thm:kac-moody-largest-ideal}; 1138: \label{lie:def:kac-moody-algebra}; 1152: \label{lie:thm:kac-moody-quotient-structure}; 1290: \label{lie:lem:kac-moody-serre-commutators}; 1390: \label{lie:thm:kac-moody-serre-relations}; 1508: \label{lie:def:kac-moody-serre-quotient}; 1544: \label{lie:cor:kac-moody-serre-surjection}; 1608: \label{lie:sec:kac-moody-roots-weyl}; 1629: \label{lie:def:kac-moody-root-space}; 1650: \label{lie:thm:kac-moody-root-decomposition}; 1753: \label{lie:thm:kac-moody-center}; 1827: \label{lie:def:kac-moody-weyl-group}; 1850: \label{lie:prop:kac-moody-simple-reflections}; 1905: \label{lie:lem:kac-moody-locally-nilpotent}; 1957: \label{lie:prop:kac-moody-local-exponential}; 2025: \label{lie:thm:kac-moody-simple-ad-nilpotent}; 2072: \label{lie:thm:kac-moody-weyl-automorphisms}; 2178: \label{lie:cor:kac-moody-weyl-invariance}; 2204: \label{lie:def:kac-moody-real-imaginary-roots}; 2218: \label{lie:cor:kac-moody-real-root-multiplicity}.

## Zależności i kontrola techniczna

- LIE-01: 00d7ba943406312085218c36b25ec1664bbd7e42.
- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c (centrum, derywacje, algebraiczny argument wzoru Leibniza; bez przenoszenia hipotezy skończonego wymiaru).
- LIE-06: 503dadfefe755b62e34237a834c4329ce44ce1f1.
- LIE-07: 43dbbf00fe7400f236690ebd5f09f913117a61dd (rachunek odbić rozszerzony na całą przestrzeń realizacji).
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4 (zależność szkicowa).

5/5 kontrolowanych zależności zgodnych z przeglądem. 43/43 różnych celów ref istnieje w szkicu lub odczytanych źródłach. Stos środowisk i lokalna unikatowość etykiet PASS. Nie dodano przykładów. Pełny resolver i skan archiwów otwarte, brak wykonawczego checkoutu i P2. Bez aktywacji, formalnych E3/DG-01/DK-01, zmian rejestrów produkcyjnych i manifestów, CI/PDF.

## Punkt wznowienia

4/5 grup napisanych w LIE-25. Pokrycie ukończonego materiału i odbioru matematycznego 24/27 według planu. Następnie grupa 5 — typ skończony, afiniczny i nieokreślony, z jawnymi hipotezami kryteriów macierzowych oraz porównaniem z wcześniejszą teorią skończoną. Integracja LIE-18–24 odrębnie.
