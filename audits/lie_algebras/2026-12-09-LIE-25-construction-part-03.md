# LIE-25 — tworzenie grupy 3 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Commit źródłowy 543373c35a43936babd8760b501eebeeb8cfdb41, blob eb444f37b54111ce947b3aff77157d557d60967b. Grupy 1–2 zachowane bajtowo (poprzedni blob ee5e39fd9d8b67cd27553f7c38c39170a12a8094). Odczyt AGENTS.md, standardów, planu i rejestrów; zgodność źródeł i bezpośrednich zależności sprawdzona przed zapisem.

## Kontrola R3/S3 przy tworzeniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji | Realizacja już injektywnie zanurzona; potrzeba dowodu największości | Jawne odziedziczenie A, h, Q i algebry wstępnej |
| lie:lem:kac-moody-ideals-graded | Rozdzielenie skończonego zbioru wag przez wybór parametru poza skończonym zbiorem miejsc zerowych, projekcja wielomianowa; przypadek x=0 i jednoelementowego nośnika | B, baza h, endomorfizm ad h, wielomian i dziedzina operatora |
| lie:thm:kac-moody-largest-ideal | Suma ideałów jest ideałem; rzut stopnia 0 znika; największość, jednoznaczność i niezmienniczość względem inwolucji | Rodzina ideałów, skończone sumy, rzut na h |
| lie:def:kac-moody-algebra | Istniejący ideał, iloraz bez symetryzowalności | Algebra nad C i kanoniczny homomorfizm |
| lie:thm:kac-moody-quotient-structure | Injektywność na h, gradacja ilorazowa, rozkład, niezerowe generatory, inwolucja, brak niezerowego ideału rozłącznego z h i własność końcowa dla ilorazów zachowujących h | Składowe, obrazy, przeciwobrazy i homomorfizmy z określonymi dziedzinami i przeciwdziedzinami |
| lie:lem:kac-moody-serre-commutators | Indukcja współczynnika -m(a_ij+m-1), przypadki k=i, k=j, k różne; m=1 wykorzystuje symetrię zer; inwolucja dla znaku ujemnego | Dodatni całkowity wykładnik, elementy w częściach jednego znaku i stopnie |
| lie:thm:kac-moody-serre-relations | Opis ideału dodatniego przez iterowane nawiasy, stabilność względem h, e i f; przypadek n=1, zerowe przecięcie z h, transport przez inwolucję | Rozróżnienie algebry wstępnej, ideału i ilorazu, zakresy indeksów |
| lie:def:kac-moody-serre-quotient i tekst | Istnienie ilorazu i własność uniwersalna przez jądro | Osobna algebra z relacjami Serre'a, rozróżnienie od g(A) |
| lie:cor:kac-moody-serre-surjection | Zawieranie ideałów, surjekcja, gradacja, jądro i równoważność izomorfizmu z równością ideałów | Jawny homomorfizm, klasy ilorazowe |
| Uwaga końcowa | Nie przypisuje dowodu Gabbera–Kaca ani nie zakłada równości ideałów dla dowolnej A | Oddzielenie konieczności relacji od ich wystarczalności |

Kontrola przy pisaniu, nie odrębna stabilizacja ani formalna DK-01. Grupa 3: 2 definicje, 6 dowodów, 644 dodatkowe wiersze. Łącznie 1605 wierszy, 15 dowodów, 24 etykiety, 30 różnych celów ref. Etykiety: 3: \label{lie:ch:kac-moody}; 30: \label{lie:sec:cartan-realization}; 33: \label{lie:def:cartan-realization}; 67: \label{lie:lem:cartan-realization-dimension}; 117: \label{lie:thm:cartan-realization-exists}; 174: \label{lie:thm:cartan-realization-unique}; 282: \label{lie:def:kac-moody-root-lattice}; 322: \label{lie:sec:kac-moody-preliminary}; 338: \label{lie:def:kac-moody-preliminary}; 392: \label{lie:prop:kac-moody-preliminary-universal}; 462: \label{lie:prop:kac-moody-sign-involution}; 519: \label{lie:thm:kac-moody-preliminary-triangular}; 645: \label{lie:thm:kac-moody-preliminary-tensor-module}; 777: \label{lie:thm:kac-moody-preliminary-free-parts}; 878: \label{lie:cor:kac-moody-preliminary-weights}; 964: \label{lie:sec:kac-moody-quotient}; 980: \label{lie:lem:kac-moody-ideals-graded}; 1075: \label{lie:thm:kac-moody-largest-ideal}; 1138: \label{lie:def:kac-moody-algebra}; 1152: \label{lie:thm:kac-moody-quotient-structure}; 1290: \label{lie:lem:kac-moody-serre-commutators}; 1390: \label{lie:thm:kac-moody-serre-relations}; 1508: \label{lie:def:kac-moody-serre-quotient}; 1544: \label{lie:cor:kac-moody-serre-surjection}.

## Zależności i kontrola techniczna

- LIE-01: 00d7ba943406312085218c36b25ec1664bbd7e42.
- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c.
- LIE-06: 503dadfefe755b62e34237a834c4329ce44ce1f1 (kontekst wcześniejszych relacji i składowych wag, nie zastosowano twierdzenia o skończonej półprostej algebrze do dowolnej A).
- LIE-07: 43dbbf00fe7400f236690ebd5f09f913117a61dd (rachunek komutatorów sprzed ilorazowania, bez przenoszenia wniosków zależnych od typu skończonego).
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4 (jednorodność i gradacja ilorazowa; zależność szkicowa).

5/5 kontrolowanych zależności zgodnych z przeglądem. 30/30 różnych celów ref istnieje w szkicu lub odczytanych źródłach. Stos środowisk i lokalna unikatowość etykiet PASS. Nie dodano przykładów. Pełny resolver i skan archiwów otwarte, brak wykonawczego checkoutu i P2. Bez aktywacji, formalnych E3/DG-01/DK-01, zmian rejestrów produkcyjnych i manifestów, CI/PDF.

## Punkt wznowienia

3/5 grup napisanych w LIE-25. Pokrycie ukończonego materiału i odbioru matematycznego 24/27 według planu. Następnie grupa 4 — przestrzenie korzeniowe, centrum, grupa Weyla, lokalna nilpotentność ad e_i/ad f_i, automorfizmy odbić i jednowymiarowość składowych korzeni rzeczywistych. Integracja LIE-18–24 odrębnie.
