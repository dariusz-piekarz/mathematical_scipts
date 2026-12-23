# RU — końcowy odbiór techniczny i rejestry

Data: 23 XII 2026. Zweryfikowany commit: `7f5de94cdb0c22edbb30cc93174204e89787b31e`.
Zakres: 12 aktywnych rozdziałów rachunku ułamkowego, wyłącznie ich formalny odbiór.

- Dwa niezależne audyty matematyczne i dwa DG-01, E3, R3/S3 dla każdego rozdziału. Dowody w 12 raportach rozdziałowych; trzy oddzielne globalne odczyty i rewalidacja zmian: `audits/fractional_calculus/2026-12-23-RU-audyty-globalne.md`.
- 382 jawne całki po rewalidacji (334 w pierwszych 10 przed rozszerzeniem wzoru K; 33 w RU11, 14 w RU12). Każda zawiera dziedzinę/granice, zmienną, miarę/różniczkę. Automatyczny test regresji PASS 2/2; semantyka sprawdzona niezależnie.
- 211 unikalnych etykiet; 257 lokalnych odsyłaczy, 95 zewnętrznych (80 różnych). 0 braków/duplikatów po delcie.
- Dedykowany RU 51441044905 PASS: manifest, test notacji całek, skład 12 rozdziałów bez błędów; artefakt 17709460531.
- Produkcja 109 stron, artefakt 17709460531, SHA256 b2af5c883e6b14bcb0d400cd546d7ae1c3647b21b00475f274c9dc802ab8429d; wszystkie strony zrenderowane i obejrzane.
- Canonical 51441044856: indeks, resolver, odrzucanie nowych braków i graf PASS, 0 braków, 0 nieprawidłowych powiązań; końcowa bramka chart FAIL wyłącznie w archiwalnych plikach DG Donaldsona, poza RU.
- Bramka notacji 51441044850 PASS, terminologii polskiej 51441044830 PASS.
- Poprawiono jedyny nowy brak odsyłacza: FA-13 zamiast AF-13. Końcowy kanoniczny indeks 928 rozdziałów, 0 unresolved; graf 0 invalid reading references.
- Rejestry M, E, J, R, CI, PDF, S aktualizowane tylko dla RU na dokładnych blobach. O zachowuje dotychczasowy stan (brak osobnej kontroli). Repozytoryjna bramka chart poza zakresem RU nie jest zaliczona.

## Źródła objęte odbiorem
- RU-01: `f0587b9b89744cba7a88f22be2b6874ebc165b96` — 9 dowodów, 2 jawnych przykładów, 39 całek.
- RU-02: `fad6ac7092fa664e51157663f7996a4059669f4b` — 12 dowodów, 4 jawnych przykładów, 12 całek.
- RU-03: `d6bdc84343c2415af4fcfecd948c70b43852aba2` — 9 dowodów, 4 jawnych przykładów, 28 całek.
- RU-04: `4ce2d5a65d86fffc418494e9eb37bf9d09a42bfb` — 11 dowodów, 4 jawnych przykładów, 51 całek.
- RU-05: `5c5b5dbd6070a6e65c77e8e590d4543ebfc307d8` — 12 dowodów, 6 jawnych przykładów, 12 całek.
- RU-06: `4d93d85be5e6e54c7f50cfb9575da316b0956318` — 11 dowodów, 4 jawnych przykładów, 13 całek.
- RU-07: `62c5038afc150b22940d52dd426cd277078dcf0b` — 12 dowodów, 5 jawnych przykładów, 30 całek.
- RU-08: `1fd3692800b7c3c52967bd0e551e71e99c0952cd` — 20 dowodów, 4 jawnych przykładów, 63 całek.
- RU-09: `4ba3843c0070e0f9892644df26757315efd8c638` — 9 dowodów, 6 jawnych przykładów, 54 całek.
- RU-10: `ad4b37cf9e9a91957a5c25317103720b56581bff` — 10 dowodów, 7 jawnych przykładów, 33 całek.
- RU-11: `2d13602872d3d4ef62aea251357de7a905f1c0ed` — 8 dowodów, 5 jawnych przykładów, 33 całek.
- RU-12: `31006e16cf2eb891fb55ee394c49dec2051f39cd` — 10 dowodów, 6 jawnych przykładów, 14 całek.
