# LIE-23 — sceptyczny odbiór i DK-01 (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-23-skeptical-acceptance-2026-12-09. Odrębna kontrola 5/5 sekcji, 19/19 jednostek, 18/18 dowodów, 6/6 bloków kontekstu na źródle po dwóch czystych stabilizacjach 55eb1f8f906537fff9da123b64d11c8288cd308c. W szczególności atakowano niedozwolone uogólnienia, brak dodatniości, kolejność i typ złożeń, przypadek zera, domniemane zachowanie formy zwartej przez dowolny izomorfizm, zależność od klasyfikacji oraz nieabelowość w prostocie. Tezy i dowody bez zmian.

Jedna korekta wyłącznie redakcyjna w tekście ciągłym G4: zdanie o konstrukcji sprzężeń z prezentacji Serre'a zastąpiono precyzyjnym stwierdzeniem, że wcześniej wykazano istnienie sprzężenia zwartego, a obecny dowód dotyczy dowolnych dwóch. Lokalny odbiór zmienionych dwóch zdań PASS: zakres kwantyfikacji i właściciel istnienia LIE-22 zgodne, treść wynika z już dowiedzionych twierdzeń. Kontrola identyczności wszystkich 37 bloków teorii/dowodów, etykiet i celów odsyłaczy; nowy blob 6c246c658e8882623793daf84f165ef25b3be5c5. Dwie stabilizacje zachowane dla niezmienionych jednostek matematycznych; nie przedstawiamy nowego blobu jako dwukrotnie stabilizowanego w całości. Odbiór matematyczny 2+1 zakończony, DK-01 PASS dla szkicu. DG-01 rejestr drafts in_progress, formalne awanse po integracji.

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| lie:lem:killing-automorphism-invariance | PASS | PASS | Nie zakłada się półprostoty ani zmiany ciała; ślad zachowany przez sprzężenie endomorfizmów tej samej przestrzeni. |
| lie:def:cartan-involution | PASS | PASS | Identyczność dopuszczona; symetria niezależna od dodatniości, warunek dodatniości dla każdego niezerowego x; nie zakłada się istnienia. |
| lie:prop:cartan-decomposition | PASS | PASS | Suma nad R, nie suma ideałów; p podalgebrą dokładnie gdy nawias p,p zerowy; znaki form i przypadki zerowych składników. |
| lie:prop:cartan-adjoint | PASS | PASS | Znak minus wynika z niezmienniczości κ; sprzężony ad względem Bθ, a nie względem samej κ. Dla dowolnego x nie zakłada się samosprzężoności. |
| lie:cor:cartan-negative-killing | PASS | PASS | Id jest inwolucją dokładnie gdy κ ujemna; p musi być zerowa, nie zakłada się z góry jedyności. |
| lie:lem:automorphism-eigenspace-bracket | PASS | PASS | Nie potrzeba półprostoty ani niezmienniczości h; widmo rzeczywiste i niezerowe z dwóch hipotez. Brak λμ w widmie wymusza nawias zerowy. |
| lie:thm:spectral-automorphism-powers | PASS | PASS | Dopuszczono ujemne λ, nie stosowano λ^t do ujemnego λ. Multiplikatywność |λ|^t i znaku na wszystkich parach; S i P_t odwracalne, nie rozszerzono wyniku na dowolną funkcję widma. |
| lie:lem:spectral-automorphism-involution | PASS | PASS | J nie musi zachowywać nawiasu ani h; rzeczywistość λ pozwala na antyliniowość J; J(Vλ)=V_{1/λ} przez inwolutywność. |
| lie:prop:compact-conjugation-adjoint-automorphism | PASS | PASS | Hτ dodatnia z wcześniejszego LIE-22; τF^{-1}τ liniowy, nie wprowadza się sprzężonego operatora antyliniowego. Zachowanie κ daje dokładnie F*. |
| lie:lem:commuting-compact-conjugation | PASS | PASS | A=στ jest samosprzężony, lecz nie zakłada się jego dodatniości. Potęgi |A| są automorfizmami. σPσ=τPτ=P^{-1}; τ'=Pτ jest zwarte dzięki transportowi przez P^{1/2}; oba iloczyny równe sgn(A). |
| lie:thm:cartan-involution-existence | PASS | PASS | Półprostota zespolenia i istnienie τ z LIE-22, a nie z dowodzonej tezy. τ' stabilizuje punkty stałe σ; ograniczenie R-liniowe i inwolutywne, Bθ=Hτ' na a. |
| lie:thm:cartan-compact-conjugation-correspondence | PASS | PASS | Hτ jest hermitowska już dla dowolnego sprzężenia, nie wymaga wcześniejszej zwartości. Wyrazy mieszane znikają dzięki symetrii Bθ, pozostałe dodatnie. Odpowiedniość odwrotna; k⊕ip jako suma nad R. |
| lie:thm:cartan-involution-conjugacy | PASS | PASS | A=θ1θ2, B1(x,Ay)=B2(x,y); symetria i dodatniość B2, a nie domniemana komutatywność θj. F=A^{-1/2}, właściwy znak. Nie twierdzi się wewnętrzności F. |
| lie:cor:cartan-decomposition-dimensions | PASS | PASS | Automorfizm F transportuje przestrzenie własne; sygnatura określona jako (n+,n−) i niezależna przez argument o maksymalnych podprzestrzeniach dodatnich/ujemnych. |
| lie:thm:compact-real-form-conjugacy | PASS | PASS | Hσ(z,z)=Hτ(z,A^{-1}z), rzeczywista λ niezerowa; dodatniość obu form wymusza λ>0. F=A^{1/2}; τ'=σ. Dla dowolnych form zastosowano odpowiedniość, nie tylko konkretne generatory Serre'a. |
| lie:prop:real-form-from-compact-involution | PASS | PASS | η_C komutuje z τ przez rzeczywisty rozkład u+iu; σ_η sprzężenie, aη punkty stałe, półprostota z zespolenia; θη to ograniczenie τ, nie założono że aη jest zwarta. |
| lie:thm:real-form-compact-involution-existence | PASS | PASS | Nie zakłada się, że pierwotna σ komutuje z ustaloną τ; najpierw τ0, potem transport F; E=σ'τ liniowy i inwolutywny; u stabilna, η_C=E. |
| lie:thm:real-form-compact-involution-classification | PASS | PASS | Z dowolnego f nie wnioskuje się zachowania u. Koryguje się przez Q z twierdzenia o sprzężoności Cartana, potem F transportuje σj i ηj,C, stąd τ=ηj,C σj zachowana; obie implikacje i surjektywność na klasach niezależnie. |
| lie:cor:real-simple-classification-reduction | PASS | PASS | Prostota oznacza nieabelowość. Dwa przypadki rozłączne przez prostotę zespolenia; kryterium ograniczenia skalarów z prostych składników. Można dodatkowo uprościć s≅bar t do s≅t przez istnienie sprzężenia zwartego na t, lecz pozostawione równoważne kryterium jest prawdziwe; nie dodano tezy poza planem. |

Konteksty 6/6: wstęp i G1–G5, R3/S3 osobno PASS (w tym lokalnie poprawiony tekst G4). Ciała i typy algebr, form, endomorfizmów i sprzężeń ustalone; wykluczono utożsamianie klasyfikacji z jej redukcją. Brak przykładów, zakres E3 pusty, bez formalnego awansu. Wszystkie 4/4 bezpośrednie zależności zgodne na drzewie 470b7e91a02654eb9301dfc15b7ab7b4683ea5cb:
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex`: 38b59ecd39ae7f09516d79fa3bb283cba368c11e
- `chapters/pl/linear_algebra/15-rozklady-macierzy.tex`: b499617f174ee6ddab712ca76043b1c55a67c90e
- `drafts/pl/lie_algebras/22-zespolenie-i-formy-rzeczywiste.tex`: 3581d3b675c49809f6590b6f228e3fc5ba1f09fe
Poprzednia kontrola 34/34 różnych celów odsyłaczy i 20 etykiet pozostaje ważna; żadnego odsyłacza nie zmieniono. Nie powtarzano odbiorów zależności. Bez pełnego resolvera, P2, CI/PDF, skanu historii, aktywacji i formalnych E3/DG-01. Następnie przegląd materiałowy LIE-24, niezależnie od integracji LIE-18–23.
