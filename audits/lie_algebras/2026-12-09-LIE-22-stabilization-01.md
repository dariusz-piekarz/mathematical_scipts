# LIE-22 — pierwsza czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-22-stabilization-01-2026-12-09. Odrębny pełny odczyt 5 sekcji, 22 jednostek etykietowanych, 17 dowodów i tekstu ciągłego. Blob 3581d3b675c49809f6590b6f228e3fc5ba1f09fe bez zmian. Brak koniecznych poprawek. Stabilizacja 1/2.

| Etykieta | R3 | S3 | Kontrola |
|---|---|---|---|
| lie:def:complexification | PASS | PASS | Tensor nad R; jednoznaczne przedłużenia na tensorach prostych. |
| lie:prop:complexification | PASS | PASS | Baza rzeczywista i zespolona, niezależność wyboru bazy, Jacobi, n=0. |
| lie:prop:complexification-universal | PASS | PASS | Dobre określenie, liniowość, nawias, ograniczenie, jednoznaczność. |
| lie:cor:complexification-morphism | PASS | PASS | Identyczności, składanie, odwrotność i typ obrazu. |
| lie:def:real-form | PASS | PASS | Suma prosta nad R; i u nie musi być podalgebrą. |
| lie:prop:real-form-complexification | PASS | PASS | Injektywność i surjektywność oddzielnie, wzór na wymiar. |
| lie:def:real-form-conjugation | PASS | PASS | Antyliniowość, nawias, inwolucja; przypadek zerowy. |
| lie:thm:real-form-conjugation | PASS | PASS | Znaki części urojonej, punkty stałe, zerowe przecięcie i odwrotność konstrukcji. |
| lie:cor:canonical-conjugation | PASS | PASS | Kanoniczny obraz j jest formą rzeczywistą. |
| lie:thm:real-form-isomorphism | PASS | PASS | Kompozycja Phi_v f_C Phi_u^{-1} i ograniczenie F; wszystkie kierunki. |
| lie:prop:complexification-killing | PASS | PASS | Macierze ad nad R/C, ślad, transport przez Phi, sprzężenie wartości. |
| lie:thm:complexification-semisimple | PASS | PASS | Jądro N+iN, kryterium Cartana nad R i C. |
| lie:thm:real-form-ideals | PASS | PASS | Obie konstrukcje zachowują ideały i inkluzje; wymiar. |
| lie:lem:semisimple-simple-ideals-unique | PASS | PASS | Zerowe centrum składnika, przecięcie ideałów, orbity i pusty rozkład. |
| lie:thm:real-simple-complexification | PASS | PASS | Nieabelowość, półprostota, jedna orbita, rzut na składnik. |
| lie:thm:complex-simple-realification | PASS | PASS | Sprzężona struktura C, D i odwrotność, wymiana składników, prostota nad R. |
| lie:def:split-real-form | PASS | PASS | Maksymalna toralna po zespoleniu, rzeczywiste wartości korzeni. |
| lie:prop:split-real-root-decomposition | PASS | PASS | Stabilność, wymiar jeden, równoważności, samonormalizowanie i nilpotentność. |
| lie:thm:split-real-form-existence | PASS | PASS | Relacje Serre'a nad C, sprzężona algebra, kwadrat, baza h_j i całkowite wartości. |
| lie:def:compact-real-form | PASS | PASS | Ujemna określoność, przypadek zerowy, odróżnienie zwartości topologicznej. |
| lie:prop:compact-real-form-hermitian | PASS | PASS | Hermitowskość, znak −τ(a) bez założenia dodatniości, diagonalne wyrażenie dla x+iy. |
| lie:thm:compact-real-form-existence | PASS | PASS | Znaki relacji, ortogonalność wag, suma kwadratów na h, 2κ(e,f), indukcja na W≅L(m), FE=l(m−l+1)>0 niezależnie od H, korzenie ujemne. |

Tekst ciągły: wstęp i konteksty G1–G5 odczytane, R3 PASS i S3 PASS osobno (6/6 bloków): ciała i ograniczenie skalarów; identyfikacja j; rzeczywiste i zespolone struktury; radykały i prostota; zakres korzeni i ograniczenie jednoznaczności; forma Killinga i granica LIE-23. Brak nowych przykładów i odrębnych rachunków przykładowych.

Zależności 7/7 zgodne z audytem naprawczym (drzewo 523943f817e0c8a5ca9154561d54c9e112388274): LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-04 60631c157127233a44827c472ed5f17fa94b1344; LIE-05 b5b68e3ded6467214fa4012decc77bc2fb960f02; LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1; LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd; LIE-08 374bf68e02057b1321b87316cf4a984f684ec71d; AL-10 4914539f93225e5a5af56eb6e6d122787408a420. Wynik źródłowej kontroli 37/37 celów ref i 23 etykiet z audytu naprawczego zachowuje ważność na identycznych wejściach. Bez ponawiania odbiorów zależności.

Bez pełnego resolvera, pełnego skanu historii, P2, CI/PDF, aktywacji i formalnych E3/DG-01/DK-01. Następnie druga odrębna czysta stabilizacja i sceptyczny odbiór. Integracja 18–21 niezależnie.
