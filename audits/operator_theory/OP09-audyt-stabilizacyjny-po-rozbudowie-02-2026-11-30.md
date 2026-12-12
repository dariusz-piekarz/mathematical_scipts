# OP09 — druga czysta stabilizacja po rozbudowie, 30.11.2026

Blob a7ab69bee92edb2f604e7ecfbd01e1da797587f6 zgodny z rewizją źródłową 523be9520ebb796cb5feafc66ab1f811a46a479c. Bez zmian źródła.

Druga kontrola matematyczna: sprawdzono zakres założeń (niezerowa zespolona unitalna algebra Banacha), kolejność czynników w tożsamości rezolwenty, zbieżność geometryczną rozwinięcia i oszacowanie reszty, argument Liouville'a przez funkcjonały, poprawność kierunku nierówności odległości od widma, widmo w C(K) i algebrze dyskowej. W formule Gelfanda rozkład n=qm+r daje granicę równą infimum, szereg zbiega dla |z|>L, całkowanie przez funkcjonały na pierścieniu jest poprawne, a oszacowanie po okręgu daje L≤R dla każdego R>r(a). W przykładzie Volterry normy potęg są dokładnie 1/n!, a operator nie jest nilpotentny. Wielomianowe odwzorowanie widma uwzględnia wielomian stały; odwrotności przemiennych czynników skonstruowano obustronnie. Dla macierzy Jordana jawna rezolwenta i normy na e1/e2 dają poprawne oszacowania, a N²=0 uzasadnia przykład wielomianowy. Nie wykryto nowej usterki.

Pięć aliasów AF31 do OP09 zachowano (kontrola z poprzedniego przebiegu na identycznym blobie). Pozostałe fragmenty AF31 w OP10/12/13 pozostają do odbioru.

Artefakt 15334477619 z CI książki 46323105813: pobrano ZIP, PDF 185 stron. Wyrenderowano i obejrzano wszystkie pięć stron OP09: PDF 61–65, numeracja drukowana 55–59. Brak widocznych kolizji, obciętych wzorów i nierozwiązanych numerów odsyłaczy. Ostatnia strona częściowo zapełniona przez zakończenie przykładu; nie jest to błąd. W logu nie znaleziono overfull, undefined references ani błędów LaTeX rozpoczynających się od !.

CI w chwili kontroli:
- Mathematical analysis I validation 46323114297: completed/skipped
- Mathematical analysis II validation 46323114298: completed/skipped
- Polish mathematical terminology 46323105800: queued/brak wyniku
- Mathematical library application checks 46323105740: completed/cancelled
- Operator theory - migrated AF30 audit 46323105791: completed/success
- Operator theory book 46323105813: completed/success
- Operator theory - AF31 migration audit 46323105779: in_progress/brak wyniku

Licznik czystych stabilizacji matematycznych 2/2; kontrola wizualna zakończona. Formalny odbiór OP09 pozostaje otwarty do potwierdzenia CI terminologii i migracji AF31. Globalnego odbioru aplikacji nie deklarujemy. Nie jest to recenzja zewnętrzna.
