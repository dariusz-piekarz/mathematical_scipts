# DT-01 — audyt szczegółowości i kontrolny

- Blob zweryfikowany: 66c910c9b85aa74463487d8909e076d2fdb71152; commit 9bd0dd9f6a634db38a1c88e7a7cba3d0a5815a6a.
- Zakres: 12 dowodów, 5 przykładów, 21 etykiet, 16 odsyłaczy zwykłych. Kontrole obejmują metryzację i zupełność, odcięcia, gęstość, funkcjonały, seminormy Schwartza, operatory i brak normowalności.
- Zmiany: d454506, e7781ec, 9bd0dd9. Szczegółowa metryzacja, gładkość odcięć, rzeczywisty przypadek nienormowalności, kontrprzykłady zbieżności i przedłużania funkcjonału.
- Samodzielna kompilacja i diagnostyka: PASS [46308930583](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46308930583); artefakt 15329122265.
- Kontrola wizualna: render 8 stron przy 120 dpi, oględziny wszystkich stron; nie stwierdzono widocznych kolizji ani obcięcia wzorów. Strona 8 ma tylko trzy wiersze zakończenia (samodzielny rozdział).
- Integracja DT/HA: PASS [46308930442](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46308930442). Pełny workflow [46308930465](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46308930465): kompilacje i diagnostyka końcowa PASS, regresja AF FAIL. Nie oznaczamy globalnego CI jako zaliczonego.
