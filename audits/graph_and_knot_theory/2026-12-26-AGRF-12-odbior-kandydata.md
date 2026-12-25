# AGRF-12 — odbiór kandydata: przepływy minimalnego kosztu

Źródło `7bf4026829b4642f2a83d6baa23d3b8a3437089b`;
historyczne GW-48 `ee32c2bae890cb6ab75f3c4369bb3812dee8ad4d`,
wydzielony fragment `c97902600499f6ed38557ce2d65d101553fbbccc`.
Zachowano wszystkie 7 dowodów, 4 przykłady, 1 TikZ i
18 historycznych etykiet fragmentu. Część o algorytmie
węgierskim jest w AGRF-10. Dodano podsekcję porównania
z certyfikatem LP i jeden dowód; razem 8 dowodów,
20 etykiet. 13 lokalnych celów odsyłaczy oraz
kwalifikowane do PRMO-40, GW-05 i GW-46 zweryfikowane.
Oryginalne dowody/przykłady/rysunek identyczne.

Podstawa historyczna: `2026-12-24-GW-48-rozbudowa-i-audyty.md`
(pełne M/DG-01/E/R/S i późniejszy odbiór globalny).
M1 delty: konwencja macierzy incydencji PRMO
wpływ minus wypływ daje Bf=-∂f; po przesunięciu
x=f-ℓ i U=u-ℓ, Bx=-b-Bℓ, koszt różni się o stałą
k^Tℓ. Koszt zredukowany r=k-B^Tp. Dla każdej
krawędzi r>=0 gdy x<U, r<=0 gdy x>0.
Konstrukcja z=max(0,-r) daje dopuszczalność
i obie równości komplementarne, z powrotem
wynika dokładnie certyfikat resztowy.
M2: stały łuk U=0, dolna granica dodatnia,
brak przesunięcia, ujemne koszty, oba dodatnie
przejścia (r=0), r=0 na granicy. Porównanie
algebraiczne działa również z osobnymi rekordami
równoległymi. Nie przywołujemy poza zakresem
twierdzenia LP wymagającego konkretnych
hipotez i nie dowodzimy ponownie dualności.
DG-01 dwa przejścia: dziedziny B, ∂, b, p, k,
zakres A, ℓ,u, przesunięte zmienne, znaki
i warunki komplementarności. E3/R3/S3:
przejrzano cztery przykłady, rysunek, nowy
odsyłacz do PRMO-40 i powiązanie z AGRF-10,
doprecyzowano sformułowanie całkowitości w SSP
dla lepszego złamania wiersza, hipotezy bez zmian.
Rozdział bez całek.

Test `test_agrf12_lp_bridge.py`: 1155 wyczerpujących
przypadków granic, przesuniętych zmiennych i kosztów
zredukowanych oraz 1000 losowych sieci (incydencja,
bilans, stała kosztu i znaki) — PASS.
Ponowione historyczne modele: 4600 bilansów i 1342
ujemne cykle, 1232 żądane wartości SSP (991
niewykonalnych, 622 augmentacje); 921 przydziałów
z AGRF-10 — PASS. Redukcja ważonego skojarzenia
zachowana bez powtarzania algorytmu węgierskiego.

Podgląd 116 stron; SHA256
`8aeecd011dc429681323ff97104cac992bce64b9f30388d67f641813010c7365`.
Nowe strony i rysunek sprawdzone wizualnie.
Bez przepełnień i ostrzeżeń; dziewięć łagodnych
odziedziczonych underfull. Produkcyjny CI po podziale.
