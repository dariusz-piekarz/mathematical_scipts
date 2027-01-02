# DT – pierwsza korekta składu i zakresu CI

Pełny techniczny przebieg źródła 948d4ebb2f2b6af65d8c706145b69365850c0c93:
run 52244147514, kompilacja AF AUX i DT PASS; kontrola logu
FAIL przez pojedynczy Overfull hbox 21.29536 pt, DT-17 w. 467.
Rozdział 17 blob fd15f0b0de25b05960772ff77db763bce42e7e5b
zmieniono na f399fc7c36fbb72b696a335ed4a085799d52a029:
rozdzielono definicję p_k(a) i s(I) na dwa wzory. R3/S3
lokalnie PASS, ta sama definicja skończonych ważonych supremów;
nie zmieniono dowodu nuklearności s(I) ani innych jednostek.
Odbiór PDF wymaga nowej kompilacji aktualnych wejść.

Pierwszy router 52244147880 FAIL: nowy dedykowany workflow
DT nie miał zadeklarowanego właściciela, błąd scope
„unresolved input ownership/impact”. Naprawa
a7bf03fec983ec055b86a0df9e2c25d55ea40364 jawnie przypisuje
workflow tylko distribution_theory. Lokalne testy routing
22/22 PASS i nowy test wąskiego właściciela PASS;
route(catalog,catalog,{workflow}) zwraca scope_resolved=True,
books=[distribution_theory], compile_books=[distribution_theory],
full=False, bez nierozpoznanych ścieżek. CI contract
52244651050 pozostaje do weryfikacji. Nie przypisujemy
PASS pierwotnemu nieudanemu przebiegowi.
