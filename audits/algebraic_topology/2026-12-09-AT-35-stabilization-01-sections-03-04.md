# AT-35 — pierwsza stabilizacja teorii sekcji 3–4

Data 09.12.2026, baza 0b2dfe43415910a9250fe28b00a9a7954756c8bc, blob wejściowy 9d48f6d5e3823d55f57eace1e173072b88434b9b, blob po naprawach ecb04e2241a3c24d54dacb28d0ceff7b9142679a. Odczytano 17/17 jednostek, 7/7 dowodów. 15 jednostek bez defektu merytorycznego lub semantycznego, 2 (U30 i U33) wymagają ponownego czystego odczytu po naprawie. U27: wyłącznie korekta gramatyczna (bez zmiany twierdzenia ani dowodu).

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| U18 | PASS | PASS | EG i BG, działanie prawe jako odwrotność lewego, nakrycie uniwersalne. |
| U19 | PASS | PASS | Dwa rzuty, relacja ilorazowa, ciągłość przez iloraz. |
| U20 | PASS | PASS | Trywializacja i odwrotność, swoboda, otwarte arkusze i ciągłość na nasyconym zbiorze. |
| U21 | PASS | PASS | Gradacja i działanie pierścienia przez p_X^*, przypadek pusty. |
| U22 | PASS | PASS | Homotopia nad BG i odwrotność homotopijna; algebra przez naturalność. |
| U23 | PASS | PASS | Nakrycie dla swobodnego działania, kontraktywne włókno, pi_0 oraz pi_n, niezmienniczość singularna. |
| U24 | PASS | PASS | Transport punktów L_(g^-1), transport kohomologii L_g^*, odwrotność transportu zgodnie z AT-34; Z[G], filtracja pierwszej ćwiartki i stabilizacja dwustopni. |
| U25 | PASS | PASS | Odsyłacze KAT-03/04/09 odpowiadają definicjom. |
| U26 | PASS | PASS | Morfizmy i składanie w skończonej kategorii orbit. |
| U27 | PASS | PASS | Składanie gk, warunek sprzężenia, niezależność reprezentantów; korekta fleksji bez zmiany matematyki. |
| U28 | PASS | PASS | Wariancja, niezależność od reprezentanta, ciągłość i składanie. |
| U29 | PASS | PASS | Naturalność na orbitach i wykrywanie słabych równoważności. |
| U30 | naprawiono | naprawiono | Brak typu dziedziny w twierdzeniu o zbiorze równości odwzorowań; poprawiono z dowodem przez k-przekątną i domkniętą podprzestrzeń. |
| U31 | PASS | PASS | Elmendorf, tw. 1 i wniosek, dwie transformacje, własność dwóch z trzech. |
| U32 | PASS | PASS | Wariancja systemów i typ morfizmów. |
| U33 | PASS | naprawiono | Jawnie związano H,L,J w sprawdzeniu składania. |
| U34 | PASS | PASS | Addytywność, ewaluacja w identyczności, odwrotność i naturalność. |

Źródła: C. Rezk, Compactly generated spaces (2018), s. 3 i 14, stw. 4.2 i 11.2, https://ncatlab.org/nlab/files/Rezk_CompactlyGeneratedSpaces.pdf (odczyt obrazu stron); A.D. Elmendorf, Systems of fixed point sets, s. 276, tw. 1 i wniosek, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/elmendorf-fixed.pdf (odczyt obrazu); H.R. Miller, Lectures on Algebraic Topology, tw. 67.2, https://math.mit.edu/~hrm/papers/lectures-905-906.pdf (odczyt tekstu, obrazy z poprzedniej kontroli); Hatcher, Prop. 4.21 (potwierdzono treść wyniku w wyciągu). Odsyłacze do AT-06/07/12/13/34 i KAT-03/04/09 odczytano na c4daf2f1ae1a6069029125ea3fb56a82b3cc7cd0; wszystkie 12 różnych celów w zakresie obecne. Pełny globalny skan pozostaje otwarty. Sekcje 1–2 oraz 5–7 identyczne bajtowo. Kontrola strukturalna: {"sections":7,"labels":64,"unique":true,"missing":[],"balanced":true,"prefixUnchanged":true,"suffixUnchanged":true}. Bez CI, formalnego awansu lub powtarzania przykładów.

Następnie czysty odczyt U30 i U33, potem pierwsza stabilizacja sekcji 5–6. Zachować 15 czystych odczytów, o ile zależności pozostaną bez zmian.
