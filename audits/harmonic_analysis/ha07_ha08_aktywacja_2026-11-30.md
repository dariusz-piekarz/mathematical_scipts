# HA-07/08 — aktywacja (30.11.2026)

CI kandydata 46323546219 PASS, oba bloby zgodne z przebiegiem. Kontrola wizualna PDF (250 stron), strony 44–53: skład matematyki i listing w ramce z kolorowaną składnią bez widocznych usterek; brak nagłówka części II poprawiono w masterze. Ponowny odczyt zmienionych rachunków i dowodu Shannona nie ujawnił potrzeby dalszych zmian matematycznych. CI pełnej książki, aplikacji i kontrola PDF po aktywacji oczekują.

## Kontrola po aktywacji

- Pełna książka HA: [46368829330](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829330) PASS.
- Integracja DT/HA i indeks: [46368829297](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368829297) PASS; ponowna integracja 46368892038 PASS.
- Druga stabilizacja obu rozdziałów: [46368857249](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46368857249) PASS.
- PDF z artefaktu 15353836548: 250 stron, zakładki wszystkich 25 rozdziałów i 4 części, część II na stronie 44. Obejrzano render stron 43–55, w tym całe HA07/08 (44–53) oraz listing Python (50); brak widocznych usterek w sprawdzonym zakresie.
- Globalne CI aplikacji: 46368829362 anulowane; 46369261085: jedyny niezaliczony test dotyczył odsyłacza OP10 do lem:op09-neumann, nie HA. Commit 8e0f2c7315e0dc9dff1b96c78f355a0b706027a5 przywraca odsyłacz. Przebieg 46369646976: in_progress, wynik nieustalony.

HA07/08: stabilizacja matematyczna i PDF zakończona; globalna walidacja aplikacji jest odrębnym warunkiem domknięcia projektu. Nie utożsamiać aktywacji 25 rozdziałów z pełnym audytem wszystkich starszych rozdziałów HA.
