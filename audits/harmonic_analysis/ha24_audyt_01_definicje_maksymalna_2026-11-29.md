# HA-24 — audyt 01: definicje, dystrybucje, zupełność, nierówność maksymalna

Źródło przed kontrolą: da08d5f1164da3cc7270e3798b645c0bff3cff48. Po poprawkach: 1dedc4284349bf67e5cea11bcf57b93b4db85ae5, 2464 wiersze, 31 etykiet. Commit 4d8d041106a999c801285abb5e0e1ec601fd7e3b.

Zakres: wprowadzenie i cztery pierwsze podsekcje (do końca wektorowej nierówności maksymalnej). Sprawdzono 2 definicje i 7 dowodów: prop:ha-bf-diagonal, lem:ha-bf-test-decay, prop:ha-bf-tempered-bound, thm:ha-bf-banach, cor:ha-bf-bessel, lem:ha-bf-maximal-density, thm:ha-bf-vector-maximal. Także rachunki w tekście poprzedzającym definicje oraz po nich.

- Normy mieszane: doprecyzowano zakres p, wyłączenie q=1 w skali F jest świadomym ograniczeniem zakresu, nie wadą definicji. Ustalono notację symboli p_j i dystrybucji regularnej T_f, ciągłość przez oszacowanie Höldera. Określoność norm wynika z rekonstrukcji HA23; równość przekątniowa z Tonellego.
- Zanik bloków testu: kontrola symbolu |ξ|^{-2L}ψ, skalowania normy L1 jądra, niskich indeksów 0–2 oraz stałej niezależnej od j. Bez zmian.
- Parowanie: rozwinięto transpozycję mnożnika przy zespolonej liniowości, używając odbicia R i F²=R. Sprawdzono punktową tożsamość symboli, zbieżność geometryczną s+2L>0 oraz skrajne p=1,∞.
- Zupełność: zdefiniowano seminormę Q_{M,N} i jawnie zidentyfikowano granice bloków po sparowaniu z testem, w tym dla L∞. Sprawdzono oszacowania skończonych podciągów, monotoniczną granicę dla F i supremum dla B.
- Identyfikacja F_{p,2} z H^{s,p}: dokładnie twierdzenie HA23; przekątna dla p=2, bez zmian.
- Oszacowanie z dowolną gęstością: sprawdzono pokrycie 3B, oszacowanie Mw przez kulę 4B, rozłączność, wyczerpanie zbioru otwartego, obcięcie f_t i stałą 4^d 2^r r/(r-1). Rozpisano tożsamość warstwową, wspólną mierzalność i sigma-skończoność miary.
- Nierówność wektorowa: sprawdzono wszystkie cztery przypadki. Dla q<p rozwinięto rachunek funkcji normującej w i sprzężonego wykładnika; dla p<q<∞ doprecyzowano mierzalność faktoryzacji, zbiór zerowy i skończoność H. Dla q=p i q=∞ kontrola skalarna; przejście do ciągu nieskończonego przez zbieżność monotoniczną.

Kontrola strukturalna: 31 unikatowych etykiet, środowiska zbilansowane. Nie przeprowadzono kompilacji, audytu niezależnego ani kontroli PDF. Pozostałe podsekcje od niezależności rozkładu, wszystkie cztery przykłady i uwagi końcowe wymagają dalszego przeglądu. Brak odbioru E3. Nie poszerzano zakresu.
