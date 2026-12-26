# DA-16 — domknięcie pierwszej stabilizacji i druga stabilizacja, partia 01

2026-12-09. Podstawa 635954817ea17ae380beaf0ee01de76b30cb1666; odczytany blob 802f57a78ffbad94f51fadbb774472b01feaa982, identyczny z blobem commitu 2d6f68191d058a5dbd80516f77a082e0f1e4bd7a. Odczyt AGENTS i planu; standardy, rejestry i pięć zależności zgodne z poprzednim odczytem. Nie zmieniano TeX.

## Domknięcie pierwszego czystego odczytu

da:thm:ppv-constant-groups: R3 PASS, S3 PASS. Zmienione zastosowanie stwierdzenia da:st:differential-localization z DA-02 jest poprawne: R_X jest dziedziną, R_X bez zera jest multiplikatywny z 1, Q jest jego lokalizacją, a każda już skonstruowana derywacja na R_X ma jedyne przedłużenie według reguły ilorazu. Komutator przedłużeń jest derywacją, zeruje się na C_0 oraz wszystkich niezależnych x_ab, więc na Q; znak warunku kompatybilności poprawny. Q stanowi rozszerzenie z komutującymi derywacjami Pi, a nie rozszerzenie PPV, i tylko tego wymaga różniczkowa domkniętość C_0. Nierówność det X≠0 i mn^2 równań zapewniają P w GL_n(C_0); V=UP rozwiązuje wszystkie równania. Odwrotna implikacja przez E^G=K i zejście współczynników na C zgodne z poprzednim odczytem. Pierwsza stabilizacja 17/17 grup zakończona na aktualnym blobie, z uwzględnieniem poprzednich odbiorów niezmienionych jednostek.

## Druga stabilizacja sekcji 1–3

| Jednostka | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|
| Wstęp i kontekst sekcji 1 | PASS | PASS | Charakterystyka 0 i m,n dodatnie, zakres Delta i Pi, wszystkie rozszerzenia mają komutujące przedłużenia; typy A,Y i macierzy jawne. |
| da:def:ppv-constants | PASS | PASS | E/K włącznie z E=K; oba zbiory stałych określone przez odpowiednie jądra. |
| da:st:ppv-constant-field i dowód | PASS | PASS | Podciało dla pojedynczej derywacji, zamknięcie przez pozostałe z komutowania; przecięcie ciał stałych ograniczeń; przypadek E=K. |
| da:def:ppv-parameter-closed | PASS | PASS | F niezależne od K, lokalna rodzina Pi, wszystkie skończone układy, kwantyfikatory r,u,v oraz rozwiązanie w F lub rozszerzeniu, przypadki puste; ewaluacja z DA-14. |
| Tekst po definicji domknięcia | PASS | PASS | Redukcja nierówności przez iloczyn w tym samym pierścieniu, L jest ciałem; v=0 daje 1; hipoteza domknięcia dotyczy C_0, nie K. |
| da:def:ppv-extension | PASS | PASS | Przecięcie podciał niepuste jako rodzina, generatory wszystkich rzędów i ich domknięcie na derywacje, warunek braku nowych D_0-stałych; składanie i odwracanie automorfizmów. |
| da:st:ppv-matrix-representation i dowód | PASS | PASS | D_0(U^{-1})=-U^{-1}A, kolejność czynników w rho, działanie sigma na C_0 trywialne, jądro trywialne dzięki generowaniu różniczkowemu, P w GL_n(C_0) i V generuje to samo ciało. |
| Tekst sekcji 3, topologia i grupa | PASS | PASS | Ewaluacja w punkcie z odwrotnością wyznacznika; aksjomaty dla pustych i dowolnych przecięć oraz skończonych sum; usunięcie mianowników przez indukcję, podprzestrzeń; sprzężenie przez P jest homeomorfizmem także gdy D_iP≠0, bo współczynniki i ich pochodne leżą w C_0. |
| da:thm:ppv-fundamental i uwaga źródłowa | PASS | PASS | Jawna różniczkowa domkniętość C_0, istnienie i jednoznaczność PPV, reprezentacja, odwrotna odpowiedniość, E^G=K, normalność i surjekcja ograniczenia; wynik zewnętrzny pozostaje oznaczony. Wykorzystano uprzedni udokumentowany odczyt Cassidy–Singera 3.5 i 9.5, bez ponawiania analizy publikacji. |

Druga stabilizacja 9/17 grup, bez nowych defektów i bez zmian tekstu. Sekcje 4–5 oczekują drugiego odczytu (8 grup), następnie odrębny sceptyczny odbiór. Kontrola statyczna 13 etykiet, 32 wystąpień odsyłaczy i 17 różnych celów (zgodność ze sprawdzonym wcześniej blobem i zależnościami), zbilansowane środowiska. Nie ponawiano odbiorów DA-01–15. Brak nowych przykładów; pełne przeszukanie archiwów, formalne DK-01/E3/DG-01, integracja i CI/PDF pozostają otwarte. Globalny routing odrębny.

## Bloby zależności
- chapters/pl/differential_algebra/01-ciala-rozniczkowe-derywacje-i-rozszerzenia.tex: c0d502ae1e1295121ed1b18bbe9ee745d37f6886
- chapters/pl/differential_algebra/02-pierscienie-i-wielomiany-rozniczkowe.tex: 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539
- chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex: 727df7ec9ed0345022bdb511849dd683b7688179
- chapters/pl/differential_algebra/12-rozniczkowa-geometria-algebraiczna-i-topologia-kolchina.tex: 145a959374721b5f81ff33cd1ec6c51665337f76
- chapters/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex: 582c2304bcf8d70dad3f10eec2190fd030b99969
