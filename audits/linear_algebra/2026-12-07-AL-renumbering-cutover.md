# AL — właściwa renumeracja (07.12.2026)

Migawka przed migracją fe159519589381e2e1eb25a5cd89e229a1409af0. Preflight CI 47841311031 PASS, artefakt 16068437747. Raport pełnego skanowania: 310 etykiet, zero konfliktów aliasów, dziewięć bezpośrednich kwalifikowanych odsyłaczy do zmienianych numerów i jeden odsyłacz historyczny LA-31::prz:lin31-spin3. Poprzedni szacunek 13 kwalifikowanych zastępuje odczyt raportu pełnego skanowania.

## Migracja
- LA-16 → LA-18: 16-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex → 18-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex
- LA-17 → LA-19: 17-postac-jordana.tex → 19-postac-jordana.tex
- LA-18 → LA-20: 18-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex → 20-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex
- LA-19 → LA-21: 19-postac-frobeniusa-i-czynniki-niezmiennicze.tex → 21-postac-frobeniusa-i-czynniki-niezmiennicze.tex
- LA-20 → LA-22: 20-dzielniki-elementarne-i-bloki-pierwotne.tex → 22-dzielniki-elementarne-i-bloki-pierwotne.tex
- LA-21 → LA-23: 21-komutant-operatora-i-centralizatory-macierzy.tex → 23-komutant-operatora-i-centralizatory-macierzy.tex
- LA-22 → LA-24: 22-grassmanniany.tex → 24-grassmanniany.tex
- LA-23 → LA-25: 23-algebry-clifforda.tex → 25-algebry-clifforda.tex
- LA-24 → LA-26: 24-grupy-pin-spin-i-spinory.tex → 26-grupy-pin-spin-i-spinory.tex
- LA-25 → LA-27: 25-twistory.tex → 27-twistory.tex
- LA-26 → LA-16: 26-macierze-dodatnie-i-rachunek-blokowy.tex → 16-macierze-dodatnie-i-rachunek-blokowy.tex
- LA-27 → LA-17: 27-wartosci-wlasne-i-nierownosci-macierzowe.tex → 17-wartosci-wlasne-i-nierownosci-macierzowe.tex

Zachowano wszystkie etykiety. 11 przeniesionych rozdziałów zachowuje identyczny blob, w dawnym AL-25 (nowy AL-27) poprawiono tylko dwa wystąpienia numeru AL-22 na AL-24. Siedem zewnętrznych rozdziałów zaktualizowano wyłącznie w zakresie kwalifikowanych odsyłaczy (10 wystąpień). Zwykłe odsyłacze bez zmian. Manifesty AL, AA, LIE i TR zaktualizowano; księga i katalog w nowej kolejności. Dodano 310 aliasów kwalifikowanych, przepięto pięć istniejących bez łańcuchów i bez kolizji z etykietami kanonicznymi. Aktualizacje testów i historycznych endpointów nie zmieniają matematyki. Nie zmieniano historycznych raportów ani etykiet. Kontrola kandydatów notacji: brak kandydatów wymagających przeniesienia w 12 migrowanych rozdziałach i 7 edytowanych rozdziałach zewnętrznych.

## Rejestry
Przeniesiono ścieżki w czterech rejestrach, zachowano poprzednią dokumentację dowodową. Odbiory niezmienionych blobów pozostają ważne. Zmienione źródła z wcześniejszym formalnym odbiorem oznaczono do technicznej rewalidacji, bez ponawiania rachunków i dowodów. Zależności o identycznym zakresie matematycznym i potwierdzonym starym blobie przepisano na aktualne. E3/DG-01 AL: 26/27 i 26/27; nowy AL-27 oczekuje na techniczny odbiór. Stan CI/PDF i pełnego resolvera po migracji: otwarty. Preflight nie jest odbiorem nowej wersji. Należy zweryfikować nowy PDF, pełny indeks oraz testy aliasów i regresje.
