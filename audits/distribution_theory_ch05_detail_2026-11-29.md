# DT-05 — audyt szczegółowości i kontrolny

- Blob zweryfikowany: 75bf3a55bef52f4d79224715e175b754141a5d03; commit 4a28ad2df929eff033307c698ec6a7add41cfcbb.
- Zakres: 13 dowodów, 9 przykładów, 29 etykiet, 53 odsyłaczy zwykłych, 1 kwalifikowany. Kontrole obejmują pochodne, skoki, mnożenie, transpozycję, pierwotne i równania różniczkowe.
- Zmiany: cc6961d, 4d06f22, 4a28ad2. Pochodne wyższych rzędów przy skończenie wielu skokach, szczegółowe obliczenia drugiej i trzeciej pochodnej, algebra transpozycji, równanie z pochodną delty, jądro mnożenia przez x^k i rozwiązania xT=1.
- Kompilacja w kontekście DT-01–04 i AF oraz diagnostyka: PASS [46316489647](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46316489647); artefakt 15331928848.
- Kontrola wizualna: render 1,7 px/pt, oględziny wszystkich 13 stron DT-05 (36–48 z 48) na czterech arkuszach kontaktowych; rysunek i podpis razem na s. 38, brak widocznych kolizji lub obcięcia wzorów.
- Integracja DT/HA: PASS [46316489543](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46316489543). Wspólny workflow [46316489586](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46316489586): kompilacje AF/DT/HA i końcowa diagnostyka PASS, etap regresji niezaliczony; nie oznaczamy globalnego CI jako zaliczonego.
