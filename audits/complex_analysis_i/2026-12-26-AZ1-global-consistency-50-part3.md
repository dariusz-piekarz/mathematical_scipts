# AZ I — globalny S 50, etap 3: HA i AZ1-48/50

26.12.2026. **Globalny S nadal otwarty — zakończona delta historycznego zakresu S43.** Kontynuacja `2026-12-26-AZ1-global-consistency-50-part2.md` i commitu `3303afac66fa1d4f4d80dbe4deed296645d7e37c`. Kandydat `c2e426c9dbc7ec65ad36526b1599bb22cca92be5`: od poprzedniego zapisu zmiany wyłącznie HA-25 (poza właścicielami AZ), dwa rejestry (rekordy AZ identyczne), plan i raport HA. Nie zmieniono właściwych wejść.

## Pozostałe historyczne zależności

Odczytano cztery pary dokładnych blobów. 5 przypisań zależności, 6 różnych kwalifikowanych etykiet w 6 wystąpieniach; osobno delta źródła AZ1-48.

| Właściciel | Rozdziały AZ | Stary → nowy blob |
|---|---|---|
| `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex` | AZ1-20, AZ1-30 | `1a7fa377890d71689fdbe270fa29398d9e6c90a8` → `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` |
| `chapters/pl/harmonic_analysis/20-przestrzenie-hardyego.tex` | AZ1-20 | `af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa` → `f423edc06ac094a4ca56131885f96f527031658c` |
| `chapters/pl/complex_analysis_i/48-funkcja-dzeta-riemanna.tex` | AZ1-48, AZ1-50 | `4243185a48ab1836fd493dd08ea35715b680f5a4` → `1f114e7d41a2110b93c340ff5b17e753be8f4d3f` |
| `chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex` | AZ1-48 | `79b9e0493e4cde850a7070c0b2dda3591d7180a5` → `ef6e61bf4675a8ebfe18e37388ed8f814aa0f25d` |

- **HA-03 → AZ1-20 (w. 166 i 619):** `thm:dt-periodic-poisson` — doprecyzowano dziedzinę jądra, dodatniość, ciągłość, konwencję r⁰ przy r=0 oraz parametr δ w dowodzie. Wzór okresowy i normalizacja niezmienione; `cor:dt-poisson-abel` — doprecyzowano istnienie splotu dla każdego x i przestrzeń Lᵖ(T), teza oraz dowód zachowane. AZ1-20 używa zgodnej znormalizowanej miary kątowej i ciągłej funkcji brzegowej.
- **HA-03 → AZ1-30 (w. 2297):** `thm:dt-series-fejer` — jawna definicja średnich dla L¹ i całkowitego N≥0; zachowana jednostajna zbieżność dla C(T), gęstość zespolonych wielomianów i normalizacja miary. W AZ1-30 służy wyłącznie do gęstości w C(S¹,C) wraz z jednostajnym ograniczeniem mas.
- **HA-20 → AZ1-20 (w. 681):** `def:dt-hardy-poisson` — dodano definicję Gamma, ograniczoność jądra, skalowanie, niezależność splotu od reprezentanta L¹. Zmieniono termin „nietangencjalna” na „niestyczna”. Wzór jądra i stała niezmienione; dla d=1 c′₁=1/π, t=y daje dokładnie Q(z,t) z AZ1-20 (z uwzględnieniem zmiennej przesunięcia). AZ stosuje funkcję ograniczoną, nie korzysta z definicji funkcji maksymalnych na L¹; jego własne uzasadnienie całkowalności z L∞ i L¹ jądra pozostaje ważne.
- **HA-06 → AZ1-48 (w. 165):** `ex:dt-poisson-theta` — rozbudowano majorantę szeregu kratowego, uzasadniono klasę Schwartza funkcji Gaussa i zastosowanie A=2πaI_d. W DT-09 sprawdzono istniejącą etykietę `ex:dt-fourier-gaussian-matrix` i zgodną normalizację (2π)^{-d/2}. Wzór Θ_d(a)=a^{-d/2}Θ_d(1/a) oraz asymptotyka niezmienione. AZ1-48 korzysta z d=1 bez reprodukcji dowodu sumacyjnego.
- **AZ1-48 → AZ1-50 (w. 804):** `az1:def:complex-zeta` — całe środowisko identyczne w obu blobach. AZ1-50 wykorzystuje definicję dla Re s>1 w granicy wielologarytmu; nowe twierdzenie o liczbach pierwszych nie zmienia tego kontraktu.

## Źródło AZ1-48 — rewalidacja delty w S

Porównanie 567 → 1097 wierszy: zmiana nagłówkowego komentarza i deklaracji zakresu, zastąpienie dawnego zamknięcia (wyłączenie arytmetyki) trzema sekcjami obejmującymi 531 nowych wierszy: brak zer na Re s=1, analityczny lemat Tauberowski Newmana, twierdzenie o liczbach pierwszych. Wcześniejsze cztery sekcje merytoryczne, 11 etykiet, 7 wystąpień lokalnych odsyłaczy i 15 kwalifikowanych zachowane. Dodano 5 etykiet, 13 odsyłaczy lokalnych (wszystkie mają cel wewnątrz AZ1-48), 11 kwalifikowanych do 8 właścicieli, bez odsyłania do późniejszych pozycji.

| Nowy właściciel | Zweryfikowany kontrakt |
|---|---|
| AZ1-11 | `az1:cor:holomorphic-series-majorant`, `az1:thm:weierstrass-holomorphic-limit` — normalna zbieżność i holomorficzność sumy, granica lokalnie jednostajna. |
| AM2-11 | `ma2:thm:power-derivative` — różniczkowanie szeregów potęgowych na kole zbieżności. |
| AM1-09 | `ma1:thm:geometric-series` — suma szeregu geometrycznego dla modułu ilorazu <1. |
| AZ1-47 | `az1:thm:gamma-reciprocal-product` — zera 1/Gamma i niezerowość Gamma. |
| AZ1-05 | `az1:prop:contour-concatenation`, `az1:thm:contour-estimate` — konkatenacja, addytywność i oszacowanie całki po drodze. |
| AZ1-07 | `az1:thm:winding-integer`, `az1:thm:winding-homotopy` — przyrost argumentu i niezmienniczość indeksu w homotopii. |
| AZ1-16 | `az1:thm:residue-theorem` — cykl z indeksem zerowym poza dziedziną, wyizolowane osobliwości. |
| AM1-32 | `ma1:thm:improper-cauchy` — kryterium Cauchy'ego całki niewłaściwej funkcji rzeczywistej; w PNT f(t)=e^{-t}ψ(e^t)-1 jest rzeczywista. |

Wszystkie 11 etykiet istnieje w zweryfikowanych źródłach właścicieli. Umiejscowienie jest dydaktycznie zgodne: AZ1-47 daje Gamma przed reprezentacją przez theta, AZ1-48 rozwija dzeta i jej implikacje arytmetyczne, AZ1-50 nie wymaga tych nowych twierdzeń. Kwerenda 50 aktywnych źródeł AZ dla nazw twierdzenia o liczbach pierwszych, lematu Newmana, funkcji von Mangoldta i oszacowań Czebyszewa wskazuje tylko AZ1-48; AM1-35 zachowuje jedynie rzeczywistą dzeta/eta. Nie jest to dowód braku dowolnego niejawnego powielenia w całym repozytorium.

Rozdzielono symbole Λ (uzupełniona dzeta), Λ_vM (von Mangoldt), π(x) (liczba liczb pierwszych) i π (stała). Wprost zaznaczono, że hipoteza Riemanna nie jest przesłanką twierdzenia o liczbach pierwszych. Kolejność: logarytm iloczynu Eulera → brak zer na granicy → lemat Newmana → oszacowania Czebyszewa → PNT. Nie ponawiano E3/DG-01/S3/R3: formalne świadectwo AZ1-48 `2026-12-17-AZ1-48-prime-number-theorem-final-scope.md` jest na dokładnie nowym blobie, 5/5 jednostek i dowodów delty, 15 jednostek łącznie. Historyczny komentarz w pierwszej linii źródła nadal mówi o otwartym odbiorze technicznym, lecz formalny rejestr ma R/CI/PDF pass i DG verified na tym blobie. Nie zmieniano technicznego komentarza (niewidoczny w składzie), żeby nie unieważniać formalnych świadectw przed końcowym odbiorem. Brak wystąpień wariantu „nietangencjalna” we wszystkich 50 aktualnych aktywnych źródłach AZ.

## Stan

Łącznie 34/34 zmienionych historycznych przypisań zależności rozliczone (4+25+5), 43/43 wcześniejszych rozdziałów z zachowanymi lub rozliczonymi kontraktami, w tym delta źródła AZ1-48. Nie nadawano jeszcze formalnie nowych statusów S. Do globalnego odbioru pozostał nowy zakres **AZ1-40–46** (pierwszy końcowy S) oraz końcowa aktualizacja rejestru dla całych 50 pozycji. Nie zmieniono żadnego źródła matematycznego, nie wykonano ponownego CI, PDF ani globalnego resolvera.
