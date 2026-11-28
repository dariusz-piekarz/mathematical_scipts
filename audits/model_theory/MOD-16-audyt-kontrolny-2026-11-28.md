# MOD-16 — audyt kontrolny po stabilizacji (2026-11-28)

Źródło: chapters/pl/model_theory/35-podstawy-teorii-stabilnosci.tex.
Kontrolowany blob d4d01f029a2e1b117b10fb04b6ddc679a946c514,
z commitu d5ab2a770c0fdf40eeed4bd36732780eddf8a131;
zgodny z odczytem gałęzi roboczej podczas kontroli.

## Kontrola merytoryczna
W przebiegu kontrolnym ponownie przeanalizowano stacjonarność,
niezmienniczość rozszerzeń nad modelem, przenoszenie definicji
do bazy, kontrprzykład dla stacjonarności nad domkniętą bazą
w rzeczywistych sortach, rozszerzenie typu przez definicje,
symetrię, przechodniość oraz kryterium dividingu nad modelem.
Uwzględniono wyniki poprzednich przebiegów dotyczących rzędu
Morleya, silnej minimalności, lematu Kima, rachunku forkingu
nad dowolnymi bazami, ciągów Morleya i spektrum Shelaha
w języku przeliczalnym. Nie wykryto nowej usterki wymagającej
zmiany źródła w zakresie tej kontroli. Jedyny odsyłacz
do późniejszego lokalnego wyniku jest zapowiedzią przykładu
ex:mod-acf-acl-intersection-not-forking, nie przesłanką dowodu.

## Integralność
5902 wiersze (licząc końcowy pusty wiersz), 28 sekcji,
96 środowisk proof, 130 etykiet, 284 wystąpienia ref/eqref/pageref,
1 rysunek. Bilans środowisk oraz brak duplikatów etykiet: PASS.
W poprzednim przebiegu sprawdzono 16 plików MT: 496 unikatowych
etykiet, 807 wystąpień odsyłaczy, wszystkie cele znalezione
w MT albo w logice i teorii mnogości (11 odrębnych celów
zewnętrznych); wszystkie cele MOD-16 znajdują się w MT.

## CI
Dla commitu d5ab2a770c0fdf40eeed4bd36732780eddf8a131:
- Logic and model theory validation: 46194151527, success,
  w tym kompilacja MT i ponowna kompilacja z odsyłaczami
  między książkami oraz końcowa kontrola czterech PDF i logów.
- Polish mathematical terminology: 46194151519, success.
- Mathematical library application checks: cancelled;
  nie jest to potwierdzenie przejścia testów aplikacji.

Nie przeprowadzono wizualnej inspekcji stron PDF ani nie
uruchamiano ręcznie dodatkowych przebiegów CI.

Status: MOD-16 — kontrola merytoryczna i źródłowa po
stabilizacji zakończona bez nowych wykrytych usterek.
Do formalnego zamknięcia całej książki pozostają osobna
kontrola wizualna PDF oraz weryfikacja dokumentacji audytów
pozostałych rozdziałów (w katalogu audits/model_theory
nie znaleziono raportu kontrolnego MOD-15).
