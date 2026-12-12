# DT-04–06 — E3 i DG-01, kontrola pokrycia (2026-12-04)

Porównano źródła z historycznymi raportami z 29.11.2026. Sprawdzono 17 jawnych przykładów oraz wskazane argumenty i uwagi nieoznaczone jako przykłady. Nie powtarzano całego audytu 2+1.

| Rozdział | Historyczny blob | Aktualny blob | Jawne przykłady |
|---|---|---|---:|
| DT-04 | 90721ae4092ec7edfd0bc8b90232f71d176464e5 | 90721ae4092ec7edfd0bc8b90232f71d176464e5 | 4 |
| DT-05 | 75bf3a55bef52f4d79224715e175b754141a5d03 | c6c6a4acd43aa160438236599faceab0bbe95bad | 9 |
| DT-06 | 462658a6b964977ab8421df5a722a3563233f749 | b85a2ebe6bcf18be1ad9e350c9f18b08c1ee6baa | 4 |

## DT-04
Sklejenie: zgodność na przecięciu i partycja jedności z dodatnim mianownikiem. Nośniki: funkcja stała, funkcja charakterystyczna, delta, PV; odróżnienie nośnika od osobliwego. Przedłużenie 1/x: kontrola ilorazu przez p_1 i niejednoznaczność. Przedłużenia 1/x²: reszta Taylora, ograniczenie p_2, struktura różnicy skupionej w zerze, testy x*theta*eta z jednostajnym p_1 i rozbieżnością logarytmiczną. Przejrzano również argument o nośnikach w prop:support-examples19, oszacowanie zwartego nośnika i konstrukcję braku przedłużenia exp(1/x²) w thm:restriction25 (częściowo). Źródło identyczne z historycznym; bez zmian.

## DT-05
Heaviside, sign i moduł: znaki i wyrazy brzegowe. Funkcja częściowo gładka: skok 1. Wyższe pochodne: skoki 1,-3,1 i znaki działania delt. Pochodne delty: test x*eta. Mnożenie: wielowskaźnikowy Leibniz i znak (-1)^|beta|. Jądro x^k: współczynniki silniowe, wymiar k; rozwiązania xT=1 i nieregularność. Transpozycja: dywergencja i brak sprzężenia. Równania z deltą i pochodną delty: czynnik całkujący, przypadek lambda=0, bezpośrednia kontrola całkowania przez części. Sprawdzono również regularizacje H*delta z jednostronnymi mollifierami (dwie różne granice), argument o zerowej pierwszej pochodnej na produkcie, przykład y_1 oraz indukcję w prop:dt-higher-jumps. Rysunek Heaviside na poziomie TeX: pełny punkt w 0 i pusty w 1, podpis zgodny z konwencją. Historyczna zmiana wyłącznie trzy zamiany włożenie -> zanurzenie.

## DT-06
Dystrybucja punktowa: rząd 2, znaki działania, wykładnicza, jednomiany również n=0,1. Regularna o zwartym nośniku: momenty 2^(n+2)/(n+2), oszacowanie p_0. Delty uciekające: silna zbieżność w D' i brak słabej-* w E'. Ilorazy różnicowe: znak, reszta Taylora |h|p_2/2, skok rzędu przy wspólnym zwartym nośniku, konieczność wspólnej stałej. Sprawdzono uwagę o działaniu na funkcjach gładkich, zgodność topologii przy ustalonym nośniku i argument domkniętości zbioru z jednostajnym oszacowaniem. Historyczna zmiana wyłącznie cztery zamiany włożenie -> zanurzenie. Poprawiono ponadto „mapa ... jest ciągła” na „odwzorowanie ... jest ciągłe” (commity 5249515b1c1782ec8bb95ac7eec9f3d55b8d1ff7 i a97f49e20b6ac13ad9f1d81b506e15688db028fe). Bez zmian wzorów i etykiet.

## Status
Nie wykryto błędów w 17 jawnych przykładach; bez nowych przykładów. Kontrola dodatkowych jednostek jest częściowa; nie przyznano formalnego E3 ani nowego DG-01/2+1. Historyczne dowody zachowano. Otwarte: pozostałe nieoznaczone jednostki, aktualne zależności, CI i PDF. Nie uruchomiono CI ani nie oglądano aktualnego PDF. Następna partia DT-07–09.
