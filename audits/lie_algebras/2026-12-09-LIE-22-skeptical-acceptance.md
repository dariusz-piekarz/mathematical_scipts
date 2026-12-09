# LIE-22 — sceptyczny odbiór i DK-01 (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-22-skeptical-confirmation-2026-12-09. Odrębny sceptyczny odczyt na blobie 3581d3b675c49809f6590b6f228e3fc5ba1f09fe po dwóch czystych stabilizacjach: 5/5 sekcji, 22/22 jednostek etykietowanych, 17/17 dowodów, tekst ciągły. Brak koniecznych poprawek. TeX niezmieniony. Teoria 2+1 zakończona merytorycznie. DK-01 PASS dla szkicu; formalne E3/DG-01 dla aktywnego rozdziału nie nadane.

| Etykieta | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| lie:def:complexification | PASS | PASS | Rozszerzenie skalarów nad R; istnienie i jednoznaczność działań nie są postulowane bez dowodu. |
| lie:prop:complexification | PASS | PASS | Baza tensorowa (także pusta), zgodność współrzędnych, antysymetria i Jacobi przez C-trójliniowość; brak zależności od bazy. |
| lie:prop:complexification-universal | PASS | PASS | Rozkład jednoznaczny, sprawdzenie nawiasu i wymuszony wzór przedłużenia. |
| lie:cor:complexification-morphism | PASS | PASS | Składanie, identyczność i odwrotność mają zgodne dziedziny. |
| lie:def:real-form | PASS | PASS | Suma prosta przestrzeni nad R; nie wymaga się, by i u było podalgebrą. |
| lie:prop:real-form-complexification | PASS | PASS | Injektywność dokładnie przy zerowym przecięciu i surjektywność dokładnie przy pełnej sumie. |
| lie:def:real-form-conjugation | PASS | PASS | Antyliniowość, zachowanie nawiasu, inwolucja; przypadek zera. |
| lie:thm:real-form-conjugation | PASS | PASS | Wzór na y z mianownikiem 2i uwzględnia zmianę znaku przy sprzężeniu; oba kierunki i jednoznaczność. |
| lie:cor:canonical-conjugation | PASS | PASS | Zastosowanie do obrazu rzeczywistego zanurzenia, nie do dowolnej podalgebry. |
| lie:thm:real-form-isomorphism | PASS | PASS | Izomorfizm rzeczywisty rozszerza się dzięki własności uniwersalnej; transport sprzężeń i punktów stałych. |
| lie:prop:complexification-killing | PASS | PASS | Ślad zespolenia operatora rzeczywistego bez czynnika 2; transport przez izomorfizm i sprzężenie wartości. |
| lie:thm:complexification-semisimple | PASS | PASS | Jądro formy Killinga nie jest utożsamiane z radykałem rozwiązalnym; Cartan ma zastosowanie nad R i C. |
| lie:thm:real-form-ideals | PASS | PASS | Stabilność ideału potrzebna, by obie części z i σz pozostały w ideale; oba kierunki zachowują inkluzje. |
| lie:lem:semisimple-simple-ideals-unique | PASS | PASS | Niezerowa składowa daje niezerowy nawias dzięki zerowemu centrum; nie zakłada się automatycznie, że rzut ideału leży w ideale. |
| lie:thm:real-simple-complexification | PASS | PASS | Prostota obejmuje nieabelowość; jedna orbita inwolucji ma 1 lub 2 elementy; rzut stałych zachowuje nawias. |
| lie:thm:complex-simple-realification | PASS | PASS | Algebra sprzężona jest dobrze określona, D ma jawną odwrotność; wymiana składników wyklucza właściwy stabilny ideał. |
| lie:def:split-real-form | PASS | PASS | Warunek toralności dotyczy zespolenia, rzeczywistość wartości korzeni dotyczy rzeczywistej podalgebry. |
| lie:prop:split-real-root-decomposition | PASS | PASS | Stabilność prostych korzeniowych, wymiar rzeczywisty 1, diagonalizacja i normalizator; przypadek zerowy. |
| lie:thm:split-real-form-existence | PASS | PASS | Relacje Serre'a sprawdzone nad C w sprzężonej strukturze, nie zakłada się prezentacji nad R; jednoznaczność tylko przy ustalonych generatorach. |
| lie:def:compact-real-form | PASS | PASS | Ujemna określoność rzeczywistej formy Killinga, bez twierdzenia o zwartości topologicznej. |
| lie:prop:compact-real-form-hermitian | PASS | PASS | Sprzężona liniowość w drugim argumencie i znak -τ(a); tożsamość z nawiasem nie wymaga dodatniości. |
| lie:thm:compact-real-form-existence | PASS | PASS | Wszystkie rodziny relacji i kwadrat τ; ortogonalność z sumy wag α-β; dodatniość na h z rozpinania przez korzenie; κ(h_j,h_j)=2κ(e_j,f_j); nieproporcjonalność β i α_j pozwala użyć ciągu korzeniowego; FE=l(m-l+1)>0 z nieprzywiedlnego L(m), nie z dodatniości H; przeniesienie przez τ i suma ortogonalna. Brak użycia inwolucji Cartana lub klasyfikacji form rzeczywistych. |

Tekst ciągły: 6/6 bloków (wstęp, G1–G5), R3/S3 osobno PASS: ciała i skończony wymiar, identyfikacja z j, struktury R/C, dwa radykały, zakres korzeni i ograniczenie jednoznaczności, granica klasyfikacji w LIE-23. Nie ma osobnych przykładów ani rachunków przykładowych, E3 zakres pusty. Brak przykładu nie oznacza formalnego E3.

Zgodność 7/7 zależności z poprzednimi odczytami, drzewo f2edbda4cff8d2b17a0b76dacfc4a019933d7065: LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-04 60631c157127233a44827c472ed5f17fa94b1344; LIE-05 b5b68e3ded6467214fa4012decc77bc2fb960f02; LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1; LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd; LIE-08 374bf68e02057b1321b87316cf4a984f684ec71d; AL-10 4914539f93225e5a5af56eb6e6d122787408a420. Kontrole źródłowe 37/37 celów odsyłaczy i 23 etykiet zachowują ważność. Brak potrzeby powtarzania odebranych zależności. Nie wykonano pełnego resolvera, pełnego skanu historii, P2, CI/PDF ani aktywacji; rejestry produkcyjne pozostają niezmienione. Merytoryczny DG-01 pozytywny dla szkicu; formalny odbiór po integracji. Następnie uzgodnienie wpisu szkicu DG-01, przegląd materiałowy LIE-23 (inwolucje Cartana, rozkłady Cartana i podstawy klasyfikacji rzeczywistej), niezależnie od integracji LIE-18–22.
