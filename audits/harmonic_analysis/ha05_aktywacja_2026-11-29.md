# HA-05 — aktywacja

Dwa przebiegi kandydata PASS: 46317045310 i 46317434472 (oba 14/14 kroków). Audyt kontrolny i kontrola wizualna opisane w oddzielnych raportach. Przed aktywacją zweryfikowano niezmienność blobów kandydata i obu źródeł względem manifestu. Drugi przebieg obejmował ten sam materiał rozdziału i źródeł; inne zmiany w repozytorium mogły się różnić.

Atomowa aktywacja: usunięto dwa przenoszone fragmenty z HA03/HA04, zachowując obie historyczne etykiety, dodano 5 nowych etykiet, przekierowano 2 aliasy historyczne i dodano 2 aliasy HA. Katalog, master, plan i manifest zaktualizowane; brak łańcuchów aliasów. Workflow próbny usunięty, ponieważ skrypt staging wymaga manifestu draft. Stały workflow PDF pozostaje aktywny.

HA: 22/25 rozdziałów. Regresja po aktywacji oczekuje. HA06 jest kandydatem; jego relokacja wymaga osobnego audytu i aktualizacji względem nowych blobów HA03/HA04.
