# R27/R28/R30 — DG, DG4 i rozliczenie zaplecza analitycznego

Baza rozpoznania: `0b0b635f0523a2ae42524c406d1cf1f54f37d9e7`. Nieaktywny etap 8. Odczytano 68 źródeł, w tym 3 kompletne rozdziały historyczne; wszystkie 3 kopie surowe mają bloby identyczne z odzyskanymi źródłami. Rejestr wskazuje 79 środowisk matematycznych, 9 figur, 34 zakresy rozdziałów/sekcji/podsekcji, 206 wystąpień etykiet oraz 236 wystąpień odsyłaczy (143 unikatowe cele liczone osobno dla każdego źródła). Wszystkie 143 mają co najmniej jednego kandydata w odczytanym korpusie; 5 nazw ma po dwóch kandydatów DG/AT. Nie jest to pełny resolver ani dowód równoważności. Odnotowano 22 odsyłacze przychodzące z innych przeczytanych źródeł.

| Źródło | Jednostki | Figury | Docelowy zakres |
|---|---:|---:|---|
| R27 | 10 | 4 | DG-14 |
| R28 | 43 | 4 | DG-15/16, DG4-01/05, kandydat do dodatku DG-19 |
| R30 | 26 | 1 | DG-18 |

## Granice własności i zależności

- **DG-14:** R27 uzupełnia przyjęte wcześniej wejścia DG14 (Pfaffian i CGB): transgresja, znormalizowana forma kątowa, identyfikacja klasy Eulera i poprawka brzegowa. AT11/13 zachowują topologiczne klasy Thoma/Eulera; ALG07/10 klasy algebraiczne i zastosowania. Dwuwymiarowe CGB z narożnikami pozostaje w geometrycznej części DG-09. R27 używa Morse'a (gęstość, uchwyty) i względnej transwersalności; zapewnić dostęp do TD-02/06 przed odbiorem dowodu CGB, bez cyklu na poziomie dowodów. Zachować etykiety, nie usuwać starej wersji przed atomowym odbiorem.
- **DG-15:** R28:1–678 obejmuje formy harmoniczne, eliptyczność i Weitzenböcka/Bochnera. Alternatywa eliptyczna dla laplasjanu na formach jest wyraźnie przyjęta. RRC12/13/15/16/18 zawierają odpowiednie elementy analityczne, lecz nie utożsamiać skalarnego problemu brzegowego z pełnym twierdzeniem dla gładkich wiązek na zamkniętej rozmaitości. AT09 zachowuje de Rham, ALG09 i AT26–29 Hodge'a zespolonego i struktury Hodge'a.
- **DG4-01:** R28:679–817, harmoniczny rozkład formy przecięcia i przykład S²×S². GT28 ma już dowód wymiaru przestrzeni harmonicznych samodualnych; porównać hipotezy przed zastąpieniem powtórzenia odsyłaczem.
- **DG-16:** R28:1646–2613, operator Diraca, wzór Lichnerowicza, indeks de Rhama, McKean–Singer, skręcony Dirac, przypadki 4D i 8D. Rozliczyć pokrycie koneksji spinorowej DG12 i LA27. Rachunek indeksowy przyjmuje analityczne oszacowanie Getzlera, a nie ogólne twierdzenie Atiyaha–Singera; 8D nie należy do DG4. DG4-05 stosuje przypadek 4D.
- **DG4-05/07/08:** R28:2614–2889, indeks deformacji ASD oraz przykład na sferze. Indeks dla dowolnej koneksji nie dowodzi regularności moduli ASD. GT30 ma pokrewną analizę symbolu kompleksu SW, ale nie jest tym samym operatorem. R34 ma jawne odsyłacze do tego wyniku. DG4 przejmuje konstrukcję, TD4-07 konsekwencje.
- **DG-19 (kandydat na dodatek):** R28:818–1645, relatywistyczne równanie Diraca, fale, sprzężenie ładunkowe, atom wodoropodobny i FLRW. Zachować cały materiał, ale nie aktywować go mechanicznie jako rdzenia DG bądź DG4. Przed aktywacją uzgodnić zakres fizycznych zastosowań; żadnej rozbudowy kursu fizyki.
- **DG-18:** R30 w całości; krótki czas istnienia via DeTurck oraz przedłużenie przy ograniczonej krzywiźnie wykorzystują odrębne przyjęte twierdzenia (quasiliniowe układy paraboliczne i ciepło dla odwzorowań, oszacowania Hamiltona–Shiego). RRC20 zawiera liniowy problem Dirichleta, nie pełne te wejścia. Przykład Bergera pozostaje w DG; TG3-07/08 wykorzystują wyniki. R30:1013 ma tylko porównawczy odsyłacz do niezwartych walców w R30a: nie stanowi logicznego warunku dowodu R30.

[Rejestr](register.json) przypina ścieżki, bloby, zakresy, jednostki, etykiety, odsyłacze i uzasadnienia dyspozycji. [Mapa złożenia](assembly.json) nie jest aktywnym tomem ani kompilowalnym źródłem. Surowe R27/28/30 pozostają bez zmian. Nie nadawano E3, DG-01, R3/S3, nie uruchamiano CI/PDF i nie modyfikowano katalogu. Następnie: R31–36 i GT22–34, DG4/TD4 (z osobnym rozliczeniem R34 oraz GT28–30).
