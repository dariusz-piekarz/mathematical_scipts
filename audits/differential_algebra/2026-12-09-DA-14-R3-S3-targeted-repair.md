# DA-14 — diagnostyka i naprawy kompletności R3/S3

Data: 2026-12-09. Właściciel DA-owner. Szkic `drafts/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex`, poprzedni blob 91ce6f379ea10f60b679b69cd49bfe84805edc3e (zgodny z punktem wznowienia w planie), aktualny 48735361d8f0dd686cf782cb03b7d4f42fb6ab17, commit 79fa2e7a74b18151e894662d91d725541a0838eb. Odczytano cały poprzedni szkic. W planie udokumentowano wcześniejsze 2+1 dla 7 grup teorii i 1+1 dla 3 przykładów, ale formalne E3/DG-01 i DK-01 nie zostały nadane; nie przypisuje się ich nowemu blobowi. Zachować udokumentowane odczyty zakresu niezmienionego, zweryfikować tylko zmienione sformułowania i dotknięte fragmenty, zgodnie z regułami dla szkicu. Bez ponownego liczenia przykładów, jeżeli dane i rachunki pozostały te same.

## Diagnostyka i zapisane poprawki

R3/S3 w tabeli dotyczą diagnostyki poprzedniego bloba; wszystkie zmienione jednostki mają otwarty odbiór po korekcie.

| Jednostka | R3 | S3 | Poprawka |
|---|---|---|---|
| da:def:partial-differential-field | bez wykrytego defektu | defekt | Typ rodziny derywacji rozszerzenia, zgodność z K, konwencja D_j^0 i indeksów. |
| da:thm:partial-polynomial-universal | bez wykrytego defektu | defekt | Jawne K, m, formalne zmienne, indeksy i typ ewaluacji R→E, f(a). |
| da:lem:partial-dickson | bez wykrytego defektu | defekt | Jawny zbiór B, definicja minimalności i relacji, pusty przypadek. |
| da:def:partial-reduced | bez wykrytego defektu | defekt | f∈R, gamma∈N_0^s i właściwy ideał R. |
| da:thm:partial-characteristic-existence | bez wykrytego defektu | defekt | Jawny zakres i, ustalony porządek w tekście poprzedzającym. |
| da:lem:partial-separant | bez wykrytego defektu | defekt | Oddzielono zakres twierdzenia o I_A,S_A od wzoru dla dowolnego A∈R\K; B_gamma∈R. |
| da:thm:partial-parametric-jets | bez wykrytego defektu | defekt | Ustalono E/K, a∈E^m, p, A, L_i i r, zakres alfa. |
| da:thm:partial-kolchin-polynomial | defekt brzegowy | defekt | Jawnie dopuszczono wielomian zerowy, typ T i mu_H, zakres r i i. |
| da:thm:partial-differential-dimension | bez wykrytego defektu | defekt | Typ E, d, rodzina indeksowana przez J×N_0^s, dopuszczono J pusty. |
| da:ex:partial-one-equation | bez wykrytego defektu | defekt | R i Delta, indeksy, singleton generatora, E i jądro ewaluacji jako złożenie. |
| da:ex:partial-two-cones | bez wykrytego defektu | defekt | Jawne dziedziczenie danych i ideał z dwuelementowym zbiorem generatorów, typ ewaluacji. |
| da:ex:partial-incompatible-equations | bez wykrytego defektu | defekt | t formalna, Delta, R i ideał generowany przez oba wielomiany. |
| Tekst ciągły: ideał różniczkowy | bez wykrytego defektu | defekt | Ustalenie kontekstu po twierdzeniu, zakres generatorów, przypadek pusty, typ jądra. |
| Tekst ciągły: porządek i ranga | bez wykrytego defektu | defekt | Zbiór zmiennych i porządek leksykograficzny, jawna para rangi. |
| Tekst ciągły: filtracja | bez wykrytego defektu | defekt | Typ E/K, a, p, A, L_i; indeksy i zakres obowiązywania. |
| Tekst ciągły: granice zakresu | bez wykrytego defektu | defekt | Powrót do ogólnego kontekstu po przykładach. |

Łącznie 30 kontrolowanych zamian w 16 grupach (9 formalnych jednostek teorii, 3 przykłady, 4 grupy tekstu ciągłego). Nie wprowadzono nowych przykładów ani nowych wyników. Formuła wielomianu wymiaru i historyczne rachunki bez zmian; wzór separantu ujednoznaczniono w zakresie już dowiedzionym. 13/13 etykiet zachowanych, środowiska zbilansowane. Po zmianie 545 wierszy. R3/S3 i rewalidacja otwarte na aktualnym blobie.

## Odrębne bramki

Zbiorcze niezależne CI DA-01–13 #48282199014 na zleceniu ed704daafb6ec8336663a38a48b6864579f5b7d4: success, artefakt 16271772395. Wizualny odbiór PDF jeszcze nie wykonany. Globalna bramka terminologiczna #48282198999 failure; przyczyny nie zbadano w tym kroku. Nie zmieniano aktywnego DA, manifestu ani rejestrów formalnych.

Własność lematu Dicksona: wcześniejszy preflight w planie wskazuje DA-14 jako kandydata właściciela, lecz pełny grep archiwów i źródeł pozostawał otwarty. Bieżące wyszukiwanie tekstowe GitHub hasła Dickson zwróciło 0 wyników; obejmuje domyślną gałąź, nie jest dowodem braku wcześniejszego właściciela na ITER6. Nie zamknięto tej blokady ani nie aktywowano szkicu.

Następnie: odczyt zmienionych jednostek i konstrukcji na aktualnym blobie, uzgodnienie wcześniejszych dowodów i konkretnych zastosowań DA-01,02,10,13; domknięcie wymaganych odczytów wyłącznie w dotkniętym zakresie. Kontrola właściciela Dicksona i odbiór techniczny osobno.
