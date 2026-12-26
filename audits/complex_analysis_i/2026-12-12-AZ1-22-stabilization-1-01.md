# AZ1-22 — pierwsza stabilizacja, partia 1: sekcje 1–2

12.12.2026. HEAD 7f7c2ac6915e86dc241e2d5aa96b0a509a29d451; blob 202f2fb34e7bee523eca5a6d54b4e606abe7d39b → 8472ac5a9c4b9b17d02d52548691b008e1b8b6ee; sekcje 3–5 zachowane bajtowo. 1889 wierszy, 13 dowodów, 21 etykiet, 26/26 lokalnych i 59 kwalifikowanych wystąpień (37 różnych celów). Odczyt wszystkich sześciu dowodów po audycie naprawczym. Cztery dowody bez zmian i czyste; dwa wymagają lokalnego ponownego odczytu po 13 lokalnych zastąpieniach obejmujących również kontekst. Żadna teza nie uległa zmianie. Statusy dotyczą odczytu lokalnego, nie formalnego DG-01/E3.

| Jednostka | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| Kontekst U, miary, przestrzenie testowe, dodatniość | PASS | PASS | wcześniejsze naprawy skuteczne; brak nowych zmian |
| az1:lem:potential-positive-distribution-measure | PASS | defekt | poprawiono zakres oszacowania dla każdego K, typ f_n, masę i nośnik przeskalowanego jądra, rozróżnienie wspólnego nośnika i wspólnego ograniczenia nośników; odcięcie, jednostajna aproksymacja, dodatniość, niezależność i jednoznaczność poprawne; ponowny odczyt |
| Regularna dystrybucja, laplasjan i dystrybucja miary | PASS | defekt | jawny odsyłacz do lokalnego kryterium, stała dodatnia także dla miary zerowej; lokalny odbiór styku z twierdzeniem o mierze Riesza otwarty |
| az1:thm:potential-riesz-measure | PASS | PASS | 2π, dodatniość i jednoznaczność poprawne; treść dowodu niezmieniona, warunkowy odbiór lokalny po uwzględnieniu powyższego styku |
| Kontekst i az1:def:logarithmic-potential | PASS | PASS | K,S, log 0, borelowskość i skończona część dodatnia, przypadek zerowy |
| az1:thm:logarithmic-potential-usc | PASS | PASS | DCT na zwartym zakresie, malejące obcięcia przez MCT po odjęciu od C_R, podpoziomice otwarte |
| az1:thm:logarithmic-potential-integrable | PASS | PASS | produkt borelowski, radialna całka 1/4, jednolity B_L, Tonelli i przeliczalne pokrycie |
| az1:thm:logarithmic-potential-subharmonic | PASS | PASS | pełna średnia, nieujemne przesunięcie jądra, Tonelli, brak ∞−∞ i warunek składowych |
| az1:thm:logarithmic-potential-laplacian | PASS | defekt | ustalono B_L przed użyciem, miary produktowe i skończoność całki produktowej przez Tonellego, przejście E→C, Dirac przed użyciem; znak i przesunięcie poprawne; ponowny odczyt |
| Przejścia i motywacja | PASS | PASS | zgodne |

Sprawdzono 20 różnych kwalifikowanych celów sekcji 1–2 w rzeczywistych źródłach: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf, AZ1-21 989ee77f4feaa99b345173c047a2871ef1a37d2b, DT-01 4ffef9134b31be75daf4d26c07d4baf70ab90448, ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, ME-13 29a2ddd208d01b7a28d6fb8083b9cc0426d092c4 (eq:polar-13 istnieje i obejmuje mierzalne nieujemne funkcje), ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c, ME-21 87a497048f3ffde0bffb4898d00dfe6e92eb80be, PDE-07 dfd8c662d38147ae1a02d655aafdb2d69e24dc22 (także nowe odsyłacze thm:pde7-local-order i eq:pde7-regular). Statyczna kontrola lokalnych ref, etykiet i środowisk bez zgłoszeń. Nie wykonano pełnego skanu archiwów, formalnego DG-01/E3, CI/PDF ani resolvera produkcyjnego. Brak nowych przykładów. Pierwsza stabilizacja: odczyt 6/13, czyste dowody 4/13 (w tym miara Riesza z otwartym stykiem); konserwatywnie 3/13 bezwarunkowo, do lokalnego zamknięcia dwa zmienione dowody i styk miary Riesza. Następnie lokalny czysty odczyt tych jednostek i sekcje 3–4. Nie powtarzać niezmienionych dowodów.
