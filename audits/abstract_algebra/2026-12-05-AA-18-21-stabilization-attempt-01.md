# AA-18–21 — próba stabilizacji 1, audyt naprawczy (2026-12-05)

Nie zaliczamy czystego odczytu: każdy z czterech rozdziałów wymagał koniecznych uzupełnień. Wszystkie bloby wejściowe zgodne z raportem poprzedniej iteracji.

| Rozdział | Blob wejściowy | Blob po poprawce | Stabilizacja |
|---|---|---|---|
| AA-18 | 175f0eb0007c6d04f8b21fbb29012a04869f8228 | f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f | 0/2 |
| AA-19 | 13bc25c081b62bc17dafc3c1e32d89c8ced20177 | 6c3168fdb5170625112b35f855137f31011dc7ee | 0/2 |
| AA-20 | 01d06bc16772f769502ac05539ec9b98a287f6ca | 907ce71ffc90f0dab6962b8732601880a0a6f313 | 0/2 |
| AA-21 | 09db8f7b9a14c219a79f1ab1d7f8e263f4049cc3 | 6ca214b4608359ce02ebbe42c5fb2e8368852f8c | 0/2 |

## Ustalenia
- AA-18: 12 dowodów, 7 przykładów, 2 uwagi. Po ponownej kontroli ilorazu nie stosujemy jeszcze niezdefiniowanego G do klas, lecz odejmujemy proponowane wartości; płaskość K wykazano dla właściwej kolejności czynników przez naturalną symetrię; jawny przypadek zerowego wymiaru. Przejrzano zbilansowanie, uniwersalność, działanie skalarów na ilorazie, sumy proste, łączność, dokładność, lokalizację, sprzężenie Hom i bazę tensorową. Kontrprzykład utraty iniekcji, n=1 i przykład Q nadal poprawne.
- AA-19: 9 dowodów, 5 przykładów, 1 uwaga. Uzupełniono istniejącą uwagę o kwaternionach o jawny wzór na odwrotność i nieprzemienność. Ponownie przejrzano równość ułamków, działania, homomorfizm uniwersalny, charakterystykę, Frobeniusa, konstrukcje C oraz przykłady z dzielnikami zera. TG-01 zawiera konstrukcję formalnego pierwiastka.
- AA-20: 2 dowody, 7 przykładów, 2 uwagi. Poprawiono określenie M_a jako wielomianu jednorodnego, zgodność gramatyczną; doprecyzowano założenia uwagi o Galois, działanie automorfizmu na pierwiastkach i redukcję do wielomianu unormowanego (bez zawężania do monicznych). Ponownie sprawdzono eliminację, jednoznaczność i rachunki Viète'a, także w dodatniej charakterystyce i nad Z/4.
- AA-21: 7 dowodów, 7 przykładów, 1 uwaga. Ujawniamy zależności po wydzieleniu TG, definicje algebraiczności i transcendentalności, argument o podciele elementów algebraicznych; podano dokładny odsyłacz do lematu o usuwaniu mianowników AA-11 i szczegółowy dowód niezależności po wymianie. Ponownie przejrzano maksymalność, Zorna, przecięcie ciał wymiernych, wymianę, skończone i nieskończone bazy, wieżę i wszystkie przykłady (w tym czystą nierozdzielczość).

## Zależności
- AA-11: 2f2acd42686a863c26294c0dcdf44ccad76a0954, aa:lem:gauss-denominators — dziedzina z jednoznacznym rozkładem, wielomian pierwotny, czynniki dodatniego stopnia.
- TG-01: 7f5a40d32455edb3dd1958b3f1561892d33b8218 — aa:def:algebraic-element, aa:lem:minimal-polynomial, aa:tw:simple-algebraic-extension, aa:st:finite-implies-algebraic, aa:wn:finite-algebraic-generators, aa:tw:adjoin-root-abstract, aa:tw:splitting-existence.
- TG-02: ffacce6e06954c0ab4a43cb297027befc0f6515f — przechodniość algebraiczności w kroku 2 dowodu aa:tw:algebraic-closure-exists (skończone rozszerzenie generowane współczynnikami i elementem); aa:def:normal-separable-galois i aa:tw:galois-group-degree. Nie jest to pełny audyt TG.
- Pozostałe zależności i odsyłacze: poprzedni raport; pełne potwierdzenie wszystkich zależności przy czystym odczycie.

## Kontrole
Po ponownym pobraniu nowych blobów: 64 unikatowe etykiety, środowiska zbilansowane, 29 wystąpień odsyłaczy (nowy odsyłacz do istniejącego lematu AA-11). Nie dodano nowych przykładów ani twierdzeń. Nie uruchomiono pełnego CI ani kontroli PDF; manifesty do weryfikacji. Nie przyznano E3 ani DG-01. Następnie pierwszy czysty odczyt na aktualnych źródłach.
