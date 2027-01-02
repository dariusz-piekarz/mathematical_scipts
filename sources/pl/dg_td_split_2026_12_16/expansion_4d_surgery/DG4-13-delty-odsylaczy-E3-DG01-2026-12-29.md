# DG4-13 — etap 83c: jednorazowa rewalidacja delty odsyłaczy (29.12.2026)

Snapshot `c47078de474abc3db832839b21eaf739180c3739`; baza zapisu `0081bf6877ea680b9ba91a480badf7f1403e4b6b`. Zakres: wyłącznie 11 odsyłaczy zmienionych lub dodanych w etapach 75 i 80 oraz ich aktualne kontrakty. Historyczny blob `685e70d3edf35c972a129a31fbe4c4a5295bf888`, blob po etapie 80 `29a35eadb4a4ef46514f308fe714e081272b39e9`, nowy `8627435c3f0db0f0245b623243c920da2a3982b3`. Porównanie historycznego bloba z etapem 80: 15 grup różnic (11 jawnych odsyłaczy, 4 słowne wskazania właściciela), bez zmian dowodów. Nie ponawiano odbioru macierzystego ani E3 istniejących przykładów; nie nadano nowych statusów formalnych E3/DG-01.

## Odczyt kontraktów

| Cel | Zakres i wynik |
|---|---|
| `DG4-09::sec:tg-sw-equations` | Dane struktur i wiązek przypomniane z DG4-04; konwencja równania i perturbacji ustalona w DG4-09. Lokalny PASS. |
| `DG4-09::thm:tg-sw-dimension` | Rzeczywisty indeks (c²−2χ−3σ)/4; c² w DG4-13 oznacza liczbę; ujemny wymiar i generyczne dane bez redukowalnych. Lokalny PASS. |
| `DG4-11::prop:tg-sw12-hom-orient` | Orientacja H¹⊕H_g⁺ przenoszona z ustalonej maksymalnej dodatniej podprzestrzeni; zgodność przy zmianie metryki. Lokalny PASS. |
| `DG4-11::prop:tg-sw12-count` | Zwarte regularne nieredukowalne moduli wymiaru zero; zliczenie z orientacją, niezależność przy b₂⁺>1, komora przy b₂⁺=1. Lokalny PASS. |
| `DG4-12::sec:tg-sw-basic` | Egzystencjalna definicja klasy podstawowej wymiaru zero; nie sumujemy automatycznie po strukturach o wspólnym wyznaczniku. Lokalny PASS. |
| `DG4-04::def:dg4-spinc-data` | Wolne przechodnie działanie H² poprzez skręcenie i zmiana wyznacznika o 2c₁(M); przypadek niezerowej 2-torsji. Lokalny PASS. |
| `DG4-12::thm:tg-sw-taubes` | Konkretny kanoniczny Spinᶜ o −K oraz sprzężony o +K, możliwe pokrywanie się; niezerowanie nie dotyczy automatycznie innych struktur. Równość wymiarów i odrębny wynik o typie prostym. Lokalny PASS. |
| `DG4-11::prop:tg-sw-wall` | Znak w=−2πc·H_g−∫η∧ω_g, normalizacja H_g²=1 i ustalony stożek; η samodualna, nie wymaga zamkniętości. Lokalny PASS. |
| `DG4-11::thm:tg-sw-wallcross` | Różnica modułu 1 tylko przy b₁=0, b₂⁺=1, d=0; bez rozszerzenia hipotez. Lokalny PASS. |
| `DG4-11::prop:gw29-small-chamber` | Próg ścisły 2π√c², c²>0; znak −c·H_g jest stały w wybranym stożku. Warunek wystarczający, nie konieczny. Lokalny PASS. |
| `TD4-12::thm:tg-park14-taubes` | b₂⁺=1; orientacja symplektyczna i stożek zawierający [ω]; konkretna struktura kanoniczna i d=0 niezależne od b₂⁺. Minus Parka = w>0; η=−tω dla dużego t; bez wniosku o drugiej komorze. Lokalny PASS. |

### Dokładne bloby zależności

- DG4-12: `88c755a34c03ff8ee94b9753ead2ac052d7fe5be`
- DG4-09: `94829937057465759f998d753013bb620b185da8`
- DG4-11: `fc6672ad8cd336c29ddeea5c22d334d095239b1e`
- TD4-12: `5eda9c6ff80081c57ac907264b216a9b190476b9`
- DG4-04: `cdd650cc49491876114c22e086c9ba656504ceb3`

## Minimalne doprecyzowania DG4-13

- Własność struktur i wiązek przypomniana z DG4-04, równania ustalone w DG4-09.
- Jawnie rozróżniono konkretne struktury Taubesa od pozostałych o identycznym wyznaczniku; nie zakładamy ich różności.
- Przy b₂⁺=1 jawny rachunek wymiaru niezależny od b₂⁺ i identyfikacja komory minus Parka z w>0.

Wszystkie 8 środowisk dowodu pozostawiono identyczne; bez nowych przykładów i twierdzeń. Nie zmieniano żadnego odsyłacza w tej iteracji. Zachowano wszystkie 18 etykiet, 15 lokalnych odsyłaczy, 25 odsyłaczy kwalifikowanych, w tym 11/11 celów sprawdzonych w aktualnych źródłach (pozostałych 14 bez ponownego audytu). Lokalne odsyłacze mają istniejące etykiety, środowiska i klamry zbilansowane. Brak TikZ. Nie wykonywano produkcyjnego resolvera, CI/PDF, DK-01 ani aktywacji; etap nie jest formalnym odbiorem. Nadal 10/16 źródeł, 188/254 etykiet, 20/27 TikZ przygotowanych fizycznie.

## Następnie

Etap 84: TD4-14 — brakujące pełne pokrycie E3/DG-01 GW-34 oraz delta GW-28, w razie potrzeby w częściach; następnie S3/R3 z DK-01 i odbiór techniczny.
