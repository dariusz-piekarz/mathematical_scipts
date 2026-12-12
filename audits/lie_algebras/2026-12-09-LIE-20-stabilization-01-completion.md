# LIE-20 — domknięcie pierwszej czystej stabilizacji (09.12.2026)

Właściciel LIE-owner. Źródło drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex, blob 07134a2859e018491ccb0571179d0ccdd07ca9d6, po poprawce 333fa16bb0c55bb987b6b448fa331f3dece2ca16. Raport bazowy 803e54f5f0f897ae66ec91b398f0953f7add4f3c, blob 65ea4b368c6843e9e6d507b3e250a72a9a644619. Zakres nowego odczytu: wyłącznie lie:lem:levi-exp-product, w. 636–702 (teza i dowód). Pozostałe 32 grupy teorii i 16 dowodów mają udokumentowany pierwszy czysty odczyt na identycznym aktualnym blobie; nie powtarzano go.

## Odczyt lokalny

| Kryterium | Wynik | Uzasadnienie |
|---|---|---|
| R3 | PASS | Hipoteza jednolitej nilpotentności iloczynów N czynników wystarcza we wszystkich użytych pierścieniach wielomianowych. Char. 0 uzasadnia wszystkie dzielenia przez całkowite współczynniki. Przypadek N=1 jawny. Teza nie wymaga, aby A,B były derywacjami. |
| S3 | PASS | V, K, N, podalgebra łączna i podprzestrzeń Liego są ustalone; eksponent z dziedziną N zdefiniowany przed tezą, I przed P,U,Z. Rozszerzenia na N[t] i N[u,t] podane przed użyciem wraz z pierścieniami macierzystymi i uzasadnieniem nilpotentności; komutator wielomianowy ma jawną dziedzinę i przeciwdziedzinę. Indeksy sum, współczynniki i formalne zmienne określone. |
| Dowód | PASS | Skończony logarytm Z(t) jest dobrze określony, bo U=P−I należy do N[t]. Tożsamość exp(log(1+X))=1+X sprawdzona formalnie przez pochodną; podstawienie nilpotentnego U do obciętych szeregów jest legalne. P'P^{-1}=A+exp(tA)Bexp(−tA), a rozwinięcie przez iterowane komutatory daje W∈l[t]. Dla F=(∂t exp(uZ))exp(−uZ) reguła Leibniza daje ∂uF=Z'+ZF−FZ, F(0,t)=0. Rekurencja współczynników u daje współczynniki 1/(k+1)!; końcowe człony z co najmniej N czynnikami znikają. p(ad_Z) jest odwracalny przez q(ad_Z), gdyż p(0)=1 i ad_Z jest nilpotentny. Indukcja po j używa wyłącznie Z_i z i<j dzięki Z(0)=0, więc jZ_j∈l i Z_j∈l. C=Z(1) spełnia tezę. |
| Powiązanie z Malcewem | PASS | Teza i rachunki lematu niezmienione; wystarczy zachowane zastosowanie do ad(n). Nie ponawiano dowodu Malcewa. |

Nie wprowadzono poprawek. Lokalny odczyt jest czysty i zalicza pierwszy odczyt zmienionej jednostki po ostatniej poprawce.

## Stan łączny
Pierwsza czysta stabilizacja 33/33 grup teorii (21 formalnych + 12 grup tekstu ciągłego) i 17/17 dowodów. R3 33/33 i S3 33/33 w pierwszym czystym odczycie, formalny DK-01 pozostaje otwarty do kolejnych etapów. Druga stabilizacja 0/33, sceptyczny odbiór 0/33. Kontrola statyczna: 23 unikalne etykiety, 51/51 różnych celów odsyłaczy źródłowo, zbilansowane środowiska; 0 przykładów/kontrprzykładów. Zależności: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c; LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994; szkic LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b — 4/4 zgodne. Nie zmieniano TeX, rejestrów, nie uruchamiano CI/PDF/P2 ani globalnego resolvera. Pełny skan historii Git pozostaje otwarty; aktywacja zależna od integracji LIE-18–19, niezależnej od odbioru matematycznego LIE-20.

Następnie drugi odrębny czysty odczyt 33 grup i 17 dowodów, a później sceptyczny odbiór i uzgodnienie DK-01/E3/DG-01.
