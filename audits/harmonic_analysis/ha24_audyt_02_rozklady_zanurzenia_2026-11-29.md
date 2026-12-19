# HA-24 — audyt 02: rozkłady, Bernstein, zanurzenia

Źródło przed kontrolą 1dedc4284349bf67e5cea11bcf57b93b4db85ae5; po poprawkach 9559370264a31e7abbd42248ca95dc63e2f59b0a, 2547 wierszy i 31 etykiet. Commit aa0f0ac2b5db3e50df06f229a6b02d0a84fcc703.

Zakres: podsekcje o niezależności rozkładu, podstawowych zanurzeniach i nierówności Bernsteina oraz zanurzeniach Sobolewa. Przeczytano definicję dopuszczalnego rozkładu, 10 dowodów (lem:ha-bf-partition-overlap, lem:ha-bf-admissible-kernels, thm:ha-besov-partition-independence, thm:ha-tl-partition-independence, prop:ha-bf-mixed-embeddings, prop:ha-bf-smoothness-embeddings, lem:ha-bf-bernstein, thm:ha-besov-sobolev-embedding, thm:ha-tl-sobolev-embedding, cor:ha-bf-bessel-embedding), przykład ex:ha-bf-shifted-partition oraz rachunki w tekście.

- Lokalna skończoność rozkładu: dodano jawny przedział indeksów, wartość symbolu zerowego i wspólne zanikanie wysokich symboli na ograniczonych zbiorach.
- Nakładanie pasm: jawna liczba D z czterech logarytmów i sufitu, sprawdzenie obu przypadków indeksu zero oraz punktowych tożsamości mnożników.
- Realizacja splotowa: rozwinięto dowód przez obcięcia dla wszystkich skończonych r, w tym r=1, z dwoma przejściami do granicy po testach. Oddzielny argument dla L∞ pozostaje poprawny. Kontrola majoranty radialnej oraz normy L1.
- Równoważność norm B i F: sprawdzono regularność bloków, skończone sumy i przesunięcia indeksów, wykładnik 2^{D|s|}, przypadek q=∞, wspólny zbiór wyjątkowy oraz zastosowanie nierówności wektorowej. Dopisano stałe w obu kierunkach.
- Przykład przesunięcia: sprawdzono dokładne tożsamości dla Q0,Qj oraz odzyskiwanie P0,P1. Obie stałe, także dla ujemnego s, są poprawne. Nie jest to jeszcze niezależny odbiór przykładu.
- Normy mieszane: kontrola monotoniczności ℓ^q, obu przypadków Minkowskiego oraz q=∞; dopisano całkowalność skończenie wymiarowej funkcji wektorowej. Zmiana gładkości: sprawdzono sumę geometryczną i złożenia włożeń.
- Bernstein: kontrola mnożnika odcinającego równego 1 na otoczeniu nośnika, tożsamości splotowej, skalowania i Younga; rozpisano wykładniki skrajne p=r oraz p=1,r=∞ i uzasadnienie nośnika P_j u.
- Sobolew B: jawne stałe w przypadkach krytycznym i ścisłym; kontrola p0=p1, p1=∞ i q1=∞.
- Sobolew F: kontrola redukcji do prostej krytycznej, zastosowania Bernsteina, rozdziału sumy na j≤m i j>m, także dla m<0, obliczeń geometrycznych i potęgi p0/p1. Doprecyzowano hipotezy i sytuację H=0. Identyfikacja Bessela z F_{p,2} poprawna.

Nie wykryto błędu w tezach. Zmiany dotyczą kompletności uzasadnień i jawności stałych. Struktura środowisk i 31 etykiet PASS. Pozostały podsekcja Höldera–Zygmunda, końcowe przykłady, niezależny odbiór przykładów, CI i PDF. Nie poszerzano zakresu.
