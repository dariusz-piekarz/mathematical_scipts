# AT-34 — wstępna inwentaryzacja materiałowa

Migawka: 1ed64c9efad572b136fcfe36d9cbb4b2f9bf6140. Zakres: wyłącznie odczyt przygotowawczy dla zatwierdzonego tematu „Homologia i kohomologia grup”. Nie przejęto przydziału AT-33 ani nie zmieniono planu właścicielskiego, rejestrów i źródeł matematycznych. W drzewie migawki nie znaleziono po nazwach istniejącego kandydata AT-34. Nie jest to pełne wyszukiwanie treści wszystkich archiwów.

## Stan wejściowy
AT-32 E3 i DG-01 odebrane. AT-33 E3 odebrane, DG-01 in_progress: pozostało uzgodnienie macierzy pokrycia z istniejącymi odczytami; nie powtarzać 16 dowodów i pięciu przykładów. Dodatek AT-31 pozostaje ostatni; AT-34 ma stały identyfikator, lecz w PDF otrzyma numer 33.

## Potwierdzone obszary istniejącego materiału
Odczytano nagłówki, etykiety i wystąpienia haseł w 12 źródłach; w AT-13 dodatkowo odczytano dowód konstrukcji EG i BG oraz konwencję monodromii. Właściciele podstaw (nie jest to formalne potwierdzenie wszystkich zależności dowodowych):

- AT-03: kompleksy, homologia, ciągi dokładne, homotopia łańcuchowa; blob 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1.
- AT-04: grupa podstawowa, nakrycia, CW; blob c121a2d27a0a95276f4cfdc0dbe512fd38261c2f.
- AT-08: kohomologia singularna, iloczyn kubkowy, Künneth; blob a0b3aa521a2b6eba7f6ddd57062f4decd47dc606.
- AT-12: ciąg Serre'a, lokalne współczynniki; thm:serre-general-v6; blob de5f8ed4ad6ecc3835f94fc97daeb4fb86141844.
- AT-13: model BG=K(G,1), twierdzenie thm:bar-BG-v6; blob aab968a4e677ea29594378a4d57261ac50772fcf. Nie powtarzać konstrukcji geometrycznej, wykorzystać łańcuchy EG. Dopilnować strony działania, konwencji monodromii i lokalnych współczynników.
- AT-33: rezolucja bar w kontekście algebry Hopfa, lem:at-adv-bar; blob 176066f05ce2c81fdda17f469a4058f73219eefb. W AT-34 jawnie rozgraniczyć wersję grupową i wyjaśnić relację; bez dublowania ogólnej kontrakcji, jeśli hipotezy i konwencje odpowiadają.
- AA-06: rozszerzenia grup i iloczyny półproste; blob 9986168862d3f576f5f6526eecba215c25a72f91.
- AA-15: pierścień grupowy aa:def:nc-group-ring; blob 466b858b938d36245160d3d6e019f0d8878e2d1d.
- AA-16: moduły rzutowe aa:def:modules-projective; blob c0ccd6903a604d28fa98c2e536dae5643c2561ef.
- KAT-23: rezolucje, cat:def:enough-projectives-injectives; blob de7fcd06f5b70959f6e1a20e8a56da4feb2bf598.
- KAT-24: Ext/Tor cat:def:ext-tor oraz ich własności; blob 9cde627131db132316eaf3b358343638bbdfbed8. Rozszerzenia modułów w KAT-24 odróżnić od rozszerzeń grup klasyfikowanych przez H^2.
- Reprezentacje, rozdział 01: Maschke, aa:tw:maschke, operator uśredniania aa:prop:reynolds-vectors; blob 031002259955bbe840587aacf0f72c8e103183a7.

## Proponowana realizacja zatwierdzonego tematu
1. Moduły nad Z[G], niezmienniki, koinwarianty, H_n=Tor_n^{Z[G]}(Z,M) i H^n=Ext^n_{Z[G]}(Z,M); strony działania i funktorialność.
2. Łańcuchy EG, grupowa rezolucja bar, kołańcuchy niejednorodne, normalizacja i porównanie z BG oraz lokalnymi współczynnikami.
3. Niskie stopnie: abelianizacja przy trywialnych współczynnikach, skrzyżowane homomorfizmy i H^1, rozszerzenia z abelowym jądrem i ustalonym działaniem oraz H^2; iloczyn kubkowy z odpowiednimi modułami współczynników.
4. Rezolucje obliczeniowe: grupa nieskończona cykliczna, grupa skończona cykliczna, działanie normy i różnicy g-1; zanik wyższej kohomologii po odwróceniu rzędu grupy skończonej. Konkretne przykłady i ich zakres doprecyzować w planie właścicielskim przed pisaniem.
5. Restrykcja, indukcja i koindukcja, lemat Shapiro, transfer i jego zgodność z restrykcją przy odpowiednich hipotezach; odróżnić homologię od kohomologii.
6. Ciąg spektralny Lyndona–Hochschilda–Serre'a dla rozszerzenia grup i jego ciąg pięciowyrazowy; relacja z AT-12, warunki zbieżności, jawny status przywoływanych twierdzeń zewnętrznych.
7. Synteza z topologią: H^*(BG), lokalne współczynniki, granica między grupami dyskretnymi a topologicznymi. Ekwiwariantne teorie odłożyć do kolejnego rozdziału.

Przed pierwszym zapisem TeX: potwierdzić przydział właściciela, zweryfikować pełne archiwa, konwencje i rzeczywiste cele odsyłaczy oraz bibliografię (np. Brown, Cohomology of Groups; Weibel, An Introduction to Homological Algebra, rozdz. 6). Przygotować szkic bez ingerowania w odebraną matematykę AT-32/33. Nie uruchomiono CI; brak zmiany wejść wykonawczych. Tryb pilotażu odczytowy: narzędzia CLI nie zostały uruchomione; użyto bezpośredniego odczytu przypiętej migawki przez API. Nie nadano nowych statusów audytowych.
