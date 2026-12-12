# AT-08 — DK-01, sekcja 6 i lokalne domknięcie

Wejście fabdc9457c8e226e0ff04401c0321792cef9bbd4; (ponowienie na aktualnym HEAD, zgodność źródła, planu i trzech zależności); blob 2ec7145724b2a95e3d332d6d83e3ea18f40a8e72 -> b804bb787655339604ffc691a851e3fb10d7ae54. Przydział właściciela AT-05–08. Odczyt wierszy 2405–2621 wejścia, 28 grup korekt i 8 końcowych doprecyzowań. Wejściowa sekcja identyczna znakowo z historycznie odebranym blobem a0b3aa521a2b6eba7f6ddd57062f4decd47dc606. R3/S3 PASS lokalnie: definicja kohomologii de Rhama, zapowiedź addytywnego porównania, warunkowe porównanie iloczynów, kompleks gładkich par, gładkie homotopie AW/sh i modele, orientacja przeplotów, ewaluacja i diagonalne cofnięcie, generator okręgu, końcowa uwaga. Sprawdzono AT-09 def:forma-rozniczkowa, thm:formy-d, def:de-rham-cohomology, def:singular-cohom-r, thm:de-rham (fa0fe87987b414ab527d8d811f1e12e16ce9b4d1), AT-03 thm:field-hom-dual i thm:at-kunneth-complex-field (0d9e32a21c87f5f4e3d8f76cef84a17d073f427b), AT-05 thm:homotopia-singularna (8e5558ec03ae8327dd58ee6bb9735f5e85077370), lokalne twierdzenia i przykład torusa. Stokes na sympleksie pozostaje jawną hipotezą warunkowego porównania; nie utożsamiano rozmaitości z narożami z rozmaitością z brzegiem. Zachowano 12/12 etykiet i sekwencję środowisk, sekcje 1–5 znakowo niezmienione; bez nowych przykładów i twierdzeń. Historyczne E3/DG-01 zachowano bez ponawiania rachunków. Na podstawie lokalnych odczytów sekcji 1–6 (w tym pięciu grup sekcji 5) AT-08 lokalnie domknięty w R3/S3, 2717/2717 wierszy (100%), 6/6 sekcji. Globalny lokalny odbiór 9/37 (24,32%). Bieżące CI/PDF, pełny resolver, skan archiwów, uzgodnienie rejestrów i wykonawcze walidatory pozostają otwarte (brak checkoutu); nie nadano nowego formalnego DG-01 ani E3. Raport: [domknięcie AT-08](../../audits/algebraic_topology/2026-12-10-AT-08-DK01-section-06-final.md). Następnie AT-09 — diagnostyka R3/S3 form różniczkowych, po potwierdzeniu przydziału właściciela.

| Jednostka | R3 | S3 | Rewalidacja |
|---|---|---|---|
| Definicja | PASS | PASS | rzeczywiste przestrzenie form, stopnie, d, jądro i obraz |
| Zapowiedź | PASS | PASS | gładkie sympleksy, addytywność i multiplikatywność rozdzielone |
| Stwierdzenie warunkowe | PASS | PASS | r, I, S, stopnie, hipoteza Stokesa, mnożenia |
| Gładkie pary | PASS | PASS | E, brzeg, rzuty, U i zamkniętość |
| Gładkie EZ | PASS | PASS | pryzmat, modele wypukłe, homologia punktu i tensor nad ciałem |
| Ewaluacja iloczynu | PASS | PASS | orientacje, przeplot, Fubini, stopnie zerowe i niezgodne |
| Diagonalne porównanie | PASS | PASS | kubek, dualność nad ciałem, izomorfizm, jedynka |
| Generator okręgu | PASS | PASS | typy, orientacja, okresowość, zejście funkcji, zachowany rachunek |
| Uwaga końcowa | PASS | PASS | typ formy, rozróżnienie gładkich i ciągłych sympleksów |

Odczyt ręczny na przypiętych blobach. Po końcowych korektach sprawdzono typy rzeczywistych kołańcuchów, regułę Leibniza, klasy homologii, włączenie okręgu, kierunki odsyłaczy i niezmienność pozostałych sekcji. Pokrycie rozdziału jest lokalnym rozliczeniem na podstawie planu wcześniejszych partii, nie nowym pełnym audytem dowodów. Nie uruchomiono CLI, resolvera ani CI/PDF. Rejestry formalne pozostają do uzgodnienia.
