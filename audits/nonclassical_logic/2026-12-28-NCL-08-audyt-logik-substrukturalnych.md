# NCL-08 — logiki substrukturalne: odbiór źródłowy

- Wejście: `c1a79f692b5b9836fc7857c31f1d7eb315226d25`.
- Wyjście: `10421d12f0e70c62ff62a887c898831f0143af97`.
- Wszystkie 25 pierwotnych dowodów przeczytano i zweryfikowano, po uzupełnieniach 28 dowodów, 7 przykładów.
- M: sprawdzono residuację w nieprzemiennym monoidzie, osłabianie/kontrakcję/wymianę, kresy i przykłady niezależności, poprawność i pełność rachunku Lambeka z jedynką oraz wszystkich jego rozszerzeń strukturalnych, konstrukcję monoidu Lindenbauma, szczegółową eliminację cięcia ze znakowanymi wystąpieniami formuł (każda reguła lewa, prawa, przypadki główne, puste konteksty), własność podformuły, oszacowanie drzewa i algorytm przeszukiwania. Nie wyciągano automatycznych wniosków o eliminacji cięcia w rozszerzeniach z kontrakcją.
- Uzupełnienia: pełny dowód uzupełnienia monoidu residuowanego do zupełnej kraty zbiorów dolnych, jawne prawa operacji, zanurzenie głównych zbiorów dolnych oraz zachowanie wszystkich warunków strukturalnych; pełność względem zupełnych krat rezyduowanych, dopuszczalność wymiany przy osłabianiu i kontrakcji nawet bez założenia kraty; w miejscu powtórzonego oszacowania rozmiaru dowodu, zachowując etykietę, wykazano dokładną identyczność wagi korzenia z liczbą węzłów wewnętrznych i sumą wag liści oraz kwadratowe ograniczenie sumy wag sekwentów.
- DG-01: jednoznaczność obu residuów, kolejność mnożenia, element neutralny, puste rodziny i konteksty, działanie na zbiorach dolnych, odzwierciedlenie porządku, typy i pozycje wszystkich wystąpień w eliminacji cięcia.
- E3/S3/R3: 64/64 odsyłaczy rozstrzygnięte, 48 etykiet, parser bez ostrzeżeń, standardy 0/329 usterek, terminologia 0 naruszeń.
- Kontrole uzupełniające: wszystkie tabele mnożenia małych łańcuchów do 3 elementów spełniające warunki monoidu residuowanego, zachowanie operacji przez główne zbiory dolne, łączność i residuacja uzupełnienia; 34/34 testy NCL.
- Odbiór lokalny źródła: PASS; globalny techniczny i PDF po domknięciu tomu.
