# GLR-01 — audyt naprawczy, 21.12.2026

Odczyt: `47066a9604e98a305295e81d694c13883775963a`, źródło `drafts/pl/lie_groups/01-grupy-liego-i-podstawowe-grupy-macierzowe.tex`, blob `275cec366fc880fad9a5a7c44ebd1137f2e25083`, mapa materiału `d96260e2b2812a09bb90f3d922ea8ac6c4fcd2d5`. Baza `cd55787f1c2c73c91b8135a7aaaf4a2d67949356`. Lokalna rewalidacja poprawek: blob `a7e5e4981e2eec32f1d3e4bd5a0397e90cb5b62c`. Wykorzystano R29 `a543a0765ade880b52162f396701e2021580529a`, dodatek macierzowy C `b2188d7eef0a1f248bec3da2ef287142d732a78f` i DG-01 `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf`. Cały pierwszy rozdział przejrzany; GLR-02 nie otwierano.

| Jednostka | Wynik R3/S3 i ważny punkt kontroli |
|---|---|
| Definicja i konstrukcje | Hausdorff, przeliczalna baza, rzeczywisty wymiar i brak brzegu jawne. Dyfeomorfizmy translacji wynikają z gładkości mnożenia oraz jawnych odwrotności. Skończone iloczyny i otwarte podgrupy zachowują przyjętą konwencję. |
| Addytywne, dyskretne i torusy | Przeliczalność grupy dyskretnej zapewnia drugą przeliczalność; k=0 objęte. Torus wykorzystuje strukturę z DG-01, a zgodność grupowa wynika z wzoru składowego. Nie używa ogólnego twierdzenia o ilorazie Liego. |
| GL(n,K) | Otwartość z niezerowego wyznacznika. Gładkość odwrotności uzasadniona przez macierz dołączoną; dla C w rzeczywistych współrzędnych. Doprecyzowano definicję adj przed wzorem. |
| SL(n,K) | Rachunek współczynnika t w det(I+tB) poprawny, bo permutacja nieidentycznościowa przemieszcza co najmniej dwa indeksy. H=A(z/(n det A))I daje dowolną docelową wartość z; dla C to surjektywność rzeczywista i kowymiar 2. |
| O, SO, U, SU | dP_A(AS/2)=S dla S*=S i A*A=I; punkty styczne i wymiary się zgadzają także dla n=1. Obliczenie różniczki determinanty na U działa we wszystkich A. Dopisano uzasadnienie T_z T=ziR z krzywej t↦z exp(it) i jednowymiarowości okręgu. |
| SU(2) | Porównanie odwrotności z A* daje wiersz dolny (-bar b,bar a). Warunek metryczny jest równaniem sfery i zapewnia jednocześnie determinantę 1. Odwrotność identyfikacji liniowa po ograniczeniu; brak powołania na późniejsze nakrycie. |
| Sp(2n,R) | X=J⁻¹B/2 daje JX=B/2 oraz X^TJ=B/2 dla B skośnie symetrycznej. Kowymiar to 2n(2n−1)/2, wymiar n(2n+1). Dopisano domknięcie na iloczyn i odwrotność; nie zakłada się rozdziału o podgrupie domkniętej. |

**Wspólne doprecyzowanie dowodów:** fakt o gładkości odwzorowania do osadzonej podrozmaitości uzasadniono w mapie adaptowanej przed użyciem. Nie korzystamy z twierdzenia Cartana o podgrupie domkniętej, ogólnego gładkiego ilorazu ani wykładniczej grupy. Wszystkie poprawki są lokalne, bez zmiany tez, liczb, przykładów i etykiet. Ponowny sprawdzian objął zmienione sformułowania i ich zastosowania w SL, O/U/SU oraz Sp. Potwierdzono pięć celów odsyłaczy źródłowych. Brak nowej błędnej tezy lub istotnej brakującej hipotezy. Następnie wspólny odczyt E3/DG-01 dla GLR-01, bez nadawania formalnych statusów przed odbiorem technicznym.
