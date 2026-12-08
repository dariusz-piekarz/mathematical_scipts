# DK-01 — przekazanie napraw DA-01–04 właścicielowi DA

Aktualny punkt kontrolny ITER6: 978f70dcb3a4e004b715cdbb2c610e2ae91692e1. Porównanie drzewa z oboma raportami diagnostycznymi: wszystkie cztery bloby identyczne.

| Rozdział | Blob |
|---|---|
| DA-01 | 88b323410312d10d60d9fd39bf99ce2b6f4002b7 |
| DA-02 | 70b4f9096006590df3196ad5151792cabf5f5bb6 |
| DA-03 | 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f |
| DA-04 | bf0dd0d54eb63cb980365a2e8722c443555b3d1b |

Plan lokalny przypisuje kampanię DK-01 właścicielowi DA, najpierw DA-13, następnie DA-01–04. Zgodnie z AGENTS.md §2 nie dokonujemy równoległych modyfikacji źródeł. Poniższe dyspozycje to propozycje napraw, nie wykonane zmiany. Pełne listy miejsc: 2026-12-08-DA-DK-01-statement-scan.md i 2026-12-08-DA-DK-01-full-text-scan.md.

## Priorytet 1 — treść matematyczna i dobre określenie

- DA-01, da:tw:transcendence-basis-derivation: przed konstrukcją wprowadzić derywację z F do L względem ustalonego zanurzenia F⊂L: addytywne odwzorowanie δ:F→L z δ(ab)=aδ(b)+bδ(a) dla a,b∈F. W dowodzie zdefiniować δ:K[B]→L, potem δ:F=K(B)→L oraz δ_E:E→L. Wyraźnie odróżnić tę konstrukcję od derywacji ciała w sensie aa:def:differential-field. Nie jest konieczna zmiana globalnej definicji ciała różniczkowego.
- DA-01, aa:lem:primitive-extension-constants i aa:lem:exponential-extension-constants: dla t przestępnego najpierw określić rozszerzenie różniczkowe K(t)/K przez Dt=a lub Dt=ht. Formalna derywacja na K((t^{-1})) działa wyraz po wyrazie według już używanych wzorów, a każdy współczynnik obrazu pochodzi ze skończonej liczby wyrazów. Uzasadnić regułę iloczynu przez skończone sumy współczynników i zgodność z K(t) przez reguły iloczynu i ilorazu. Dla szeregu zerowego zastosować osobną konwencję. Nie zastępować tego argumentu analitycznym różniczkowaniem szeregu.
- DA-03, aa:lem:liouville-polynomial-parts: określić D na F(t) i F[t], pp_t:F(t)→F[t], a w dowodzie jawnie stosować deg 0=−∞ albo oddzielić przypadki zerowych wielomianów. W kroku wykładniczym dla P=0 dopuścić p_0=0 i m=0. W kroku logarytmicznym i wykładniczym podać skończony zakres sum oraz typy współczynników.
- DA-04, aa:tw:gaussian-nonelementary: literalne zdanie algebraiczne z samym Dt=−2xt jest za słabe, t=0 jest kontrprzykładem. Wprowadzić K=C(x) z D=d/dx, t∈L dla rozszerzenia różniczkowego L/K, t przestępny nad K (w szczególności niezerowy), Dt=−2xt oraz brak nowych stałych w K(t)/K; alternatywnie sformułować zdanie dla konkretnego t=e^{-x²} jako zarodka, którego przestępność i stałe uzasadnia wcześniejszy lemat. Zachować dwie interpretacje twierdzenia.
- DA-04, aa:lem:elliptic-charts i aa:tw:elliptic-integral-nonelementary: K=C(x)[T]/(T²−(1−x⁴)) po wykazaniu nierozkładalności, y obraz T, x zmienna przestępna; przedłużenie D z C(x) jest jedyne. Oznaczyć krzywą i jej punkty skończone/nad nieskończonością. W dowodzie dv=(Dv)dx jako tożsamość form meromorficznych: najpierw w punktach, gdzie x jest lokalną współrzędną, potem w pozostałych mapach przez zgodność tożsamości meromorficznej. Zdefiniować lokalny rząd i residuum formy.

## Priorytet 2 — lokalne konteksty i notacja

- DA-01: wieża elementarna podciał różniczkowych E, r∈N_0, θ_j∈K_j, 1≤j≤r. W przykładach formalne dołączenie lub wspólne ciało zarodków; p pierwsza w dodatniej charakterystyce; σ:M→M w drugim przykładzie automorfizmów.
- DA-02: lokalne R w przykładach Q[x] i Z[x]; w lokalizacji dziedziny r∈R, s∈S, D_S:S^{-1}R→S^{-1}R, zanurzenie r↦r/1 (nie rozszerzać bez potrzeby twierdzenia na wszystkie pierścienie); D_A jako derywacja A w dowodzie własności uniwersalnej; dla przykładu separantu L=K i a=0 wystarczają.
- DA-03: określić n∈N_0 przy postaci Liouville'a; t w rozszerzeniu F, rozróżnić formalny i analityczny logarytm, wspólny punkt bazowy dla lokalnych gałęzi; D=d/dx w przykładzie normy i dokładny kontekst kroku logarytmicznego.
- DA-04: w kryterium hiperwykładniczym i uwagach określić bazową derywację; erf, Si, Li, Ei — dziedziny, przeciwdziedziny oraz konwencje całek i punkt bazowy Ei. W rozkładzie na ułamki proste skończony zbiór biegunów, dodatnie całkowite krotności i zespolone współczynniki. Sprawdzić pozostałe punkty obu raportów bez mechanicznego powtarzania jawnych założeń sekcji.

## Odbiór po naprawie

Zachować etykiety, odsyłacze oraz dowody historyczne. Przed zapisem ponownie porównać bloby. Klasyfikować każdą zmianę pod kątem wpływu matematycznego i zależności; zmienione jednostki teoretyczne 2+1, przykłady 1+1, redakcyjne udokumentowane porównanie. Szczególna uwaga na odwołania do kryteriów DA-01 w DA-03–06 oraz do twierdzenia Gaussa w DA-05–06. Nie nadawać DK-01/DG-01/E3 PASS bez dowodów pokrycia. Manifest, rejestry i CI/PDF według właściwego etapu właściciela. Nie zlecono CI ani nie zmieniono TeX. Kolejny krok należy do DA-owner.
