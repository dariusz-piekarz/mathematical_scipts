# AT — globalny audyt spójności, etap 31: pierwsza partia napraw D02/D07/D10–D12

09.12.2026. Wejście 7fec9bc8d02fe495867473a5487bf5326bb64877. Właściciel AT, zakres czterech źródeł AT-08,09,11,32. Bez zmian innych skryptów.

## Zmiany i lokalna kontrola podczas redakcji

| ID | Zmiana | Kontrola matematyczna i zakres |
|---|---|---|
| D02 | AT-08 jawnie korzysta z elementarnej definicji Tor i niezależności prezentacji AT-02 def:at-wolna-prezentacja; cykliczny wzór przytoczony z wcześniejszego rachunku. | Zachowano wzór jądra i dowód bifunktorialności dla dowolnych h,g. Dla dwóch podniesień różnica w stopniu zero ma obraz w im u', więc jest u't; injektywność u' daje różnicę w stopniu jeden tu. Po tensorowaniu różnica znika na jądrze. Zanik dla wolnego drugiego argumentu pozostaje lokalnie uzasadniony. |
| D07 | AT-32 wykorzystuje AT-03 prop:acykliczny-sciagalny zamiast ponownego jawnego wzoru kontrakcji acyklicznego składnika. | Zachowano wybór dopełnień, rozkład na reprezentantów kohomologii i acykliczny podkompleks, zmianę indeksowania z kołańcuchowego na łańcuchowe, kontrakcję i pełny rachunek znaków tensoru. Odrębne topologiczne twierdzenie Künnetha nad Q nadal jawnie przyjęte (D09). |
| D10 | AT-08 nowa etykieta def:at-singular-cohomology; AT-09 def:singular-cohom-r zamiast ponownej definicji wskazuje przypadek G=R i kanoniczny izomorfizm po przedłużeniu skalarów. | Obie grupy Hom mają identyczne wartości na bazie singularnej; przedłużenie R-liniowe i ograniczenie są odwrotne, komutują z kobrzegiem. Lokalna notacja całkowania i historyczna etykieta zachowane. |
| D11 | AT-11 zastępuje powtórzony dowód ewaluacji na homologii nad ciałem zastosowaniem AT-03 thm:field-hom-dual. | Kompleks skończonej triangulacji spełnia hipotezy dopełnień w każdym stopniu. Zachowano postać naturalnej ewaluacji, kontekst parowania i uwagę o Ext. |
| D12 | AT-08 nowa etykieta prop:at-singular-cup-leibniz; AT-11 zachowuje prop:kubek-leibniz-16 i zamiast powtórzenia rozwinięcia sum przenosi tożsamość przez restrykcję. | Uporządkowane afiniczne sympleksy są różnymi generatorami łańcuchów singularnych na |K|; przedłużenie kołańcucha przez zero jest możliwe w każdym stopniu, także dla nieskończonego K. Restrykcja komutuje z kobrzegiem i kubkiem (def:kubek-16). Przeniesienie tożsamości zachowuje znak (-1)^p; zachowano dowód dobrego określenia na klasach i łączności. Nie wnioskowano o równości na kołańcuchach jedynie z izomorfizmu kohomologii. |

To naprawa duplikacji, nie wyłącznie R3/S3; §5.1 AGENTS rozróżnia istotnie zmienione dowody od jednorazowego wyjątku R3/S3. Powyższy odczyt wykonano podczas redakcji, nie jest niezależnym formalnym 2+1. Następnie odczytać wyłącznie nowe fragmenty i ich rzeczywiście dotknięte użycia, rozstrzygnąć zakres wymaganej stabilizacji oraz wykonać brakujące potwierdzenia. Nie ponawiać odebranych rachunków ani niezmienionych dowodów. Zachować historyczne wpisy E3/DG-01; aktualność nowych blobów i odbiór techniczny pozostają otwarte.

## Bloby
- chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex: a0b3aa521a2b6eba7f6ddd57062f4decd47dc606 -> f8c5011bbb7d0207122d6d02070b28dde179cfd0
- chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex: ef783929f6b66df8c70bec302a5740c1ad5a1005 -> fa0fe87987b414ab527d8d811f1e12e16ce9b4d1
- chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex: 7edb84c3eded92d6379c1df7cf9e4f0b681b1b3d -> 9721170f5fd49d69e9c99137bd05e534d8c32ccf
- chapters/pl/algebraic_topology/32-wymierna-teoria-homotopii.tex: d3af05b8e25ae7e2b247713717daf9050738f673 -> 6c058306a33637b2b2e5dd7992e822782d1e1ac1

Kontrola statyczna kandydatów: zachowano 169/169 etykiet wcześniejszych, dodano 2 w AT-08; każda z czterech list etykiet jest lokalnie unikalna i stos środowisk begin/end jest zbilansowany. Liczby wierszy 1603->1608, 2644->2654, 4075->4066, 573->573. Liczba wierszy nie jest miarą skrócenia matematycznego (dodano jawne zależności i identyfikacje). Nie sprawdzono globalnej unikalności nowych etykiet ani pełnego resolvera. Manifesty i rejestry wymagają aktualizacji na nowych blobach po lokalnym odbiorze; nie przypisano im fikcyjnych nowych odbiorów. CI/PDF nie uruchomiono w tej partii. Następnie odczyt po zapisie D02/D07/D10–D12 i sprawdzenie nowych celów, potem D32–D35.
