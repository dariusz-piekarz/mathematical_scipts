# LIE-21 — konstrukcja, partia 03 (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/21-twierdzenie-ado.tex, wejście 020afabbf34a40475817bcaf465a081ca8963407, commit da2997ed8e0c6018168def74574fdcb930b752d8, odczytany blob 9010e2af5daf479fceaea36fcf3318f9bbe99974. Pierwsze trzy sekcje zachowane bez zmian (porównanie prefiksu z commitem e8c1f119da5bae145046c6947bd9c5dde1de64d9). Dodano sekcje 4–5, cztery dowody i cztery etykiety. Konstrukcja 5/5 grup, 12 dowodów, 14 etykiet, 600 wierszy w odczycie, 25/25 różnych celów ref jednoznacznych w odczytanych źródłach, brak lokalnych kolizji etykiet, stos środowisk zrównoważony po zapisie. Przykłady: 0.

Zależności 4/4 zgodne z przeglądem materiałowym: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, LIE-20 874dc9a53b47c5ff7da00e20798862e61823222a. Nie powtarzano dowodów istnienia radykału, PBW, nilpotentności [g,r] ani rozkładu Leviego.

## Zakres grup 4–5; kryteria uwzględnione przy pisaniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji 4 | skończony wymiar, char. 0, istnienie radykału | K, g, r, nawias podprzestrzeni |
| lie:lem:ado-nilpotent-ideal | ideałowość sumy, centrum zawarte w radykale, równość dolnych szeregów od drugiego wyrazu, przypadek b=0, abelowość ilorazu | n, b, Z(g), gamma_j(l), indeksy, klasy ilorazowe |
| lie:prop:ado-radical-representation — teza i baza indukcji | k>c, c=0 dla n=0, wierność i wspólny wykładnik | niezerowe V_r,V_0, dziedziny rho, wszystkie z_i |
| Konstrukcja łańcucha | przeciwobrazy flagi są ideałami, dopełnienie jednowymiarową podalgebrą, sprawdzenie nawiasów mieszanych | p, m, t_i, a_j, indeksy i pusta baza |
| Indukcja i synteza | wszystkie założenia lematu przedłużenia, ten sam ideał i k, przypadki m=0 oraz r=0, brak założenia rozszczepienia r/n | V_j,rho_j; odróżnienie nowej reprezentacji od przedłużenia na tej samej przestrzeni |
| lie:thm:ado | zastosowanie Leviego nad K char. 0, przejście z r do g i redukcja do centrum, g=0, niezerowa skończenie wymiarowa V | r,n,k,s,W,sigma,V,rho, jawny wzór i typy |
| Kontekst macierzowy i lie:cor:ado-matrix | N dodatnie, izomorfizm endomorfizmów z macierzami, zachowanie komutatora, injektywność i podalgebra obrazu | M_N(K), gl_N(K), baza, macierz operatora i zakresy indeksów |
| Synteza końcowa | odróżnienie istnienia od minimalnego wymiaru, rola PBW, Leviego i ad | zakres twierdzenia, bez nowych rozszerzeń |

Tabela opisuje konstrukcję, nie odrębny odczyt audytowy ani formalny PASS R3/S3. Materiał zaplanowany dla LIE-21 ukończony w szkicu. Audyt naprawczy, stabilizacja 2+1, DK-01, pełny skan archiwów, globalny resolver, P2, CI/PDF i formalne E3/DG-01 pozostają otwarte. Bez aktywacji i zmian manifestów, rejestrów i inwentaryzacji aktywnej. Pierwsza próba zapisu raportu zwróciła 409 wskutek równoległego przesunięcia gałęzi; ponownie potwierdzono niezmienione bloby szkicu i planu oraz brak raportu. Następnie pełny audyt naprawczy pięciu sekcji, 12 dowodów i wszystkich jednostek formalnych oraz istotnych grup tekstu ciągłego, z osobnymi R3/S3, następnie pierwsza stabilizacja. Integracja LIE-18–20 pozostaje oddzielną kolejką techniczną.
