# AM1 — naprawa bramek i ujednolicenie funkcji specjalnych

Podstawa 56f865fc5b9c88cf95da7dd08bfef264ea423210. CI integracji d1687d5: bramka notacyjna 47502387049, job 145619081241 — embedding-context w AM1-30, wiersz 172, wyrażenie „Włączamy do podziału”; zastąpiono przez „Do podziału dodajemy”. Regresja 47502386943, job 145619081234 — stary test ME-25: właścicielem etykiety thm:lebesgue-diff-25 jest aktualnie GMT-02, potwierdzono deklarację w źródle. Test sprawdza aktualny rozdział oraz brak deklaracji w aktywnych rozdziałach ME.

AM1-35: zastosowano nowe twierdzenia do erf, Bessela, polygamma, Ei, dzeta, polilogarytmu, Airy'ego i funkcji hipergeometrycznych. Zachowano majoranty i sprawdzenie hipotez, zastąpiono lokalny dowód różniczkowania szeregu Bessela odsyłaczem. Wszystkie etykiety AM1-30 i AM1-35 zachowane. Zmiany wymagają odbioru zmienionego zakresu, rejestracji aktualnych blobów i CI/PDF. Nie uruchomiono lokalnych testów. AM2 bez zmian; migracja aproksymacji niezamknięta.
