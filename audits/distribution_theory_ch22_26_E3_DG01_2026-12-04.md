# DT-22–26 — uzgodnienie E3 i DG-01 (2026-12-04)

Porównano aktualne bloby rozdziałów z wcześniejszymi odbiorami technicznymi. Zachowano historyczne audyty 2+1 oraz bezpośrednie odbiory przykładów, nie powtarzano stabilizacji.

| DT | Aktualny blob | Historyczny raport |
|---|---|---|
| 22 | 53b560518e54d33d10a044086330201a76d402e4 | distribution_theory_ch22_technical_2026-12-04.md |
| 23 | 703b8352dcbf1393f36e2a4402c6f129c14b2ff1 | distribution_theory_ch23_technical_2026-12-04.md |
| 24 | 4ca5266db90c42893873bc17bd14dc7890e701c5 | distribution_theory_ch24_odbior_2026-12-04.md |
| 25 | cc6cd37bfc047d52917768d55132c699ae19d21d | distribution_theory_ch25_ch26_odbior_2026-12-04.md |
| 26 | c513879a9b61d8a9eb6d26fa4452ace9394cfcbf | distribution_theory_ch25_ch26_odbior_2026-12-04.md |

Porównanie pełnych źródeł zależności, linia po linii:
- DT-02: 641eb73f55994c6fb71fad389a2997d3c8ccc1de -> 22df660b717037c6abeff910cf2d5fd72971acc2; jedyna różnica w l. 875: mapa -> odwzorowanie.
- DT-06: e3b0e34782710d3ab3c32b024c2680459382dbc4 -> b85a2ebe6bcf18be1ad9e350c9f18b08c1ee6baa; wyłącznie l. 567–568, mapa -> odwzorowanie oraz ciągła -> ciągłe.
- AM2-30: 4e60dc6a42f34cdd53c31aff96609a19524c2439 -> 41c3fdc8c4243461c7390879b9b590f94d4c3e2c; wyłącznie l. 140 i 1535, zmiana klucza aktualizacji tytułu Plotly z dict(title=...) na {"title.text":...}. Nie zmienia twierdzenia o zamianie zmiennych ani jego dowodu.

DT-22: pozostałe 9 z 11 zależności zgodne; DT-23: pozostałe 9 z 11 zgodne; DT-24 i DT-25 wszystkie zapisane zależności zgodne; DT-26 pozostałe 5 z 6 zgodne. Wszystkie trzy różnice są matematycznie neutralne. DT-22–24: historyczne odbiory 28 jawnych przykładów, 54 dowodów, 9 diagramów, 51 stron PDF. DT-25–26: historyczny odbiór formalny obu standardów, 33 strony PDF; pełny PDF historyczny DT-26 sprzed dwóch korekt gramatycznych, aktualny PDF samodzielny po korektach zgodnie z raportem odbioru.

Nie przeprowadzano nowego audytu dowodów ani przykładów, nie uruchamiano CI, nie oglądano nowego PDF. Bez zmian TeX. Uzgodnienie nie jest nowym formalnym odbiorem całego tomu i nie zmienia automatycznie rejestrów.
