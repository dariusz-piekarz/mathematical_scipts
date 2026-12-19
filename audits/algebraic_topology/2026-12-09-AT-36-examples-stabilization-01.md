# AT-36 — nowe przykłady, pierwszy czysty odczyt (09.12.2026)

Zgoda użytkownika na osiem propozycji z example-inventory. Commit tworzenia f67be128fe3f9842b6c49622c33ed7d2217410bf. Blob przed 28e7cc8bfc6a146fb11b59d231ecd9544d4b6fc2, po f1f91f41d38f88d49405592c875fcd230cfa8ec4. Po usunięciu wyłącznie ośmiu nowych środowisk i normalizacji pustych wierszy tekst wcześniejszy identyczny. Nie ponawiano odbioru 2+1 teorii. Po zapisie ponownie pobrano i przeczytano osiem przykładów. Jednorazowy rachunkowy odczyt i pierwszy czysty odczyt 1+1, bez dodatkowej zmiany źródła.

| Etykieta | R3 | S3 | Rachunek i hipotezy |
|---|---|---|---|
| ex:at-mu-circle-normal | PASS | PASS | Rzeczywista normalna rzędu 2, ortogonalność z (-y,x,0), J²=-1, orientacja indukowana; antypodyzm odwraca orientację S² przez znak (-1)^3, przecząc orientacji cofniętej z RP². |
| ex:at-mu-signed-points | PASS | PASS | J_±²=-1, sprzężenie jest liniowe zespolenie między wskazanymi strukturami, det=-1. Dwie mapy dysku modulo brzeg mają stopnie ±1, stabilizacja klasy włókna daje ± jednostkę; addytywność PT i przypadek pusty. Nie zakłada się przedwcześnie MU_0≅Z. |
| ex:at-mu-projective-product | PASS | PASS | E z orientacją, skończona baza, relacje u²=v³=0, 2×3 monomiany, współczynnik stopnia q−2(i+j). Iloczyn (u+v)(uv+v²)=2uv²; działa też przy 2=0 i nieparzystych współczynnikach. |
| ex:at-mu-additive-multiplicative | PASS | PASS | Dowolny przemienny pierścień z jedynką, aksjomaty zera i symetrii, łączność przez (1+X)(1+Y)(1+Z), formalna odwrotność −T/(1+T) bez dzielenia przez nieodwracalną stałą. |
| ex:at-mu-lazard-low-degrees | PASS | PASS | Dwa klasyfikujące homomorfizmy do Z różnią się na a_11, multiplikatywny nie zachowuje gradacji. Monomiany w stopniach 0,2,4,6,8 odpowiadają rozkładom 0,1,2,3,4; rzędy 1,1,2,3,5. Brak identyfikacji generatorów z CP^n. |
| ex:at-mu-transport-calculation | PASS | PASS | W Z[a,c] odwrotność T−aT²+2a²T³ mod T⁴; G=X+Y+2aXY mod (X,Y)³; złożenie k∘f=T+(a+c)T²+2acT³ mod T⁴. Tensor specjalizuje się dzięki zgodności celu i źródła, zgodność z Delta(b_1), Delta(b_2). |
| ex:at-mu-hazewinkel-first | PASS | PASS | pℓ_1=v_1, pℓ_2=v_2+ℓ_1v_1^p; ℓ_1=v_1/p, ℓ_2=v_2/p+v_1^(p+1)/p² w V⊗Q, gradacje poprawne. Brak dzielenia w V i brak mapy V⊗Q→F_p. |
| ex:at-mu-height-basic | PASS | PASS | Indukcja n≥0 dla obu praw, [p]_a=0, [p]_m=T^p przez charakterystykę p, włącznie z p=2; wysokości ∞ i 1, nieizomorficzność także po rozszerzeniu ciała. |

## Kontrola strukturalna i zależności
62 unikalne etykiety (54 zachowane + 8 nowych), 27 niezmienionych środowisk proof, 8 przykładów, 7 sekcji. Wszystkie odsyłacze nowych przykładów mają lokalny cel; nie dodano zewnętrznych zależności. Właściciele i celowany przegląd AT-17/18, ALG-07, DG-19 w example-inventory; pełny skan archiwów nadal otwarty. Nie wykonywano CI ani PDF. Raport nie jest formalnym E3, DK-01 lub DG-01 ani sceptycznym odbiorem. 
Następnie odrębny sceptyczny odbiór 8/8 (bez powtarzania już udokumentowanych rachunków), domknięcie archiwów i rozliczenie pokrycia DK-01, integracja i odbiór techniczny.
