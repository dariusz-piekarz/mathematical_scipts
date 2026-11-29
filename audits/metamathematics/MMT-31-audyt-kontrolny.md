# MMT-31 — audyt kontrolny źródeł

Sprawdzony stan: 7f4dbbf9cd64f821dc4b2226209966ba79325556.
Blob rozdziału: 41ae49c4406827cc42aa1fef2b75a877f45c5522.

## Kontrola matematyczna
- Sprawdzono gramatykę typów prostych i rozszerzenia, reguły typowania, osłabienie i ograniczenie kontekstu, jednoznaczność i rekurencyjne sprawdzanie typowania.
- Korespondencja zdaniowa: sprawdzono oba kierunki przekładu wszystkich reguł ND i typowania; odpowiedniość dotyczy etykietowanych drzew z ustaloną konwencją dostępnych założeń, nie dowolnej równości dowodów.
- Zamieszkałość: sprawdzono redukcję do wyprowadzalności LJ, rekonstrukcję dowodu z algorytmu skończonych stanów MMT-29 i ograniczenie do fragmentu implikacyjnego dzięki własności podformuły.
- Podstawienie i redukcje: sprawdzono zachowanie typu, przeniesienie słabej normalizacji z MMT-30 oraz zakres silnej normalizacji (implikacja i produkt, bez eliminatora typu pustego). Postacie kanoniczne i niezamieszkałość typu pustego wynikają z braku zamkniętego neutralnego dowodu.
- Sprawdzono przykłady składania, rozdzielności, samostosowania, typowanych liczb Churcha i przenoszenia świadka.
- Kwantyfikatory: sprawdzono tożsamość przekładu z podstawieniem oraz oba kierunki odpowiedniości w ograniczonym rachunku z osobną składnią indywiduów, formalnymi rodzinami predykatowymi i eliminacją egzystencjalną do typu niezależnego od lokalnego świadka. Ogólne reguły konwersji teorii typów zależnych nie należą do tego rachunku.
- Brak DNE: sprawdzono podstawienie typu za atom w całym drzewie, typ termu podwójnie zanegowanego prawa wyłączonego środka i sprzeczność z kanonicznością sumy oraz poprawnością klasyczną LK.
- Przykłady Lean 4: ręczny przegląd konstruktorów, typów i redukcji; uwzględniono także bieżącą zmianę układu listingu. Nie kompilowano kodu. Rozróżnienie Prop/Type, nieistotność dowodów i ograniczenie eliminacji Exists zostały wyraźnie zaznaczone.
- Porównano zakres z MOD-26 oraz NCL-03 i NCL-09: reguły ND pozostają w MOD, BHK, semantyka Kripkego i translacje negatywne w NCL-03, logika liniowa w NCL-09. MMT-31 rozwija formalne typowanie i interpretację obliczeniową; ponowne uzyskanie własności alternatywy jest konsekwencją normalizacji, nie powtórzeniem semantycznego dowodu NCL.
- Nie wykryto nowych usterek matematycznych w przeglądzie źródeł.

## Integralność
20 etykiet MMT-31, 36 wystąpień odsyłaczy (wszystkie mają cele w MMT). W 16 rozdziałach MMT 242 etykiety, bez duplikatów. Brak błędów zagnieżdżenia środowisk MMT-31. Rozdział włączony dokładnie raz po MMT-30. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania w MMT-31.

Wynik: zero nowych usterek w audycie źródeł MMT-31. Wszystkie dziewięć nowych rozdziałów przeszło audyt kontrolny źródeł. Następny etap: globalny audyt całego MMT, w tym siedmiu rozdziałów przeniesionych, integralność między skryptami i kompilacja PDF/CI. Nie wykonano kompilacji PDF, CI ani kompilacji Lean w tym audycie; nie jest to formalna weryfikacja twierdzeń.
