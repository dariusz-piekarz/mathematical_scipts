# GOM — globalny odbiór źródłowy

26/26 rozdziałów z indywidualnymi raportami i regresjami. Zgodność całych plików produkcyjnych z wersjami zweryfikowanymi w drafts (jedyna delta GOM15: kwalifikowane właściciele Reader TOP-04/06 zamiast tytułowego AT, bez zmiany matematyki). Szczegółowa macierz jednostek, właścicieli, zależności i blobów: 2026-12-29-GOM-globalny-zakres.json.

- 368 jednostek formalnych; 251 własnych dowodów; 48 przykładów; 394 unikatowe etykiety.
- 427/427 rozwiązanych odsyłaczy (397 wewnętrznych, 30 zewnętrznych, 14 dokładnych właścicieli); test z parserem i katalogiem PASS.
- 6 zamierzonych odsyłaczy do późniejszych rozdziałów: GOM03→05 wskazuje wzajemną indukcję U,D,C i dowód jednostajności; GOM05 nie zakłada dowodzonego U_m poza wcześniejszym poziomem indukcji. GOM11→13 wskazuje pełny dowód triangulacji, który nie korzysta z twierdzenia Hardta. Nie pozostawiono niezamkniętej zależności.
- DG-01/S3/R3: skaner kontekstowy wszystkich 26 źródeł bez naruszeń, zgodne typy i hipotezy; lokalne raporty dokumentują szczegółowe własne dowody i zewnętrzne twierdzenia. E3: przykłady sprawdzone w raportach; 26/26 zestawów regresji, 120/120 testów; nie zastępują one audytów matematycznych.
- Regresja integracji źródeł, identyfikatorów, kolejności, preambuły i właścicieli 4/4 PASS; router 23/23 PASS.
- Diagnostyczny izolowany skład z 26 rozdziałów: 189 stron bez Overfull, niezdefiniowanych odsyłaczy i brakujących znaków; nie jest artefaktem produkcyjnym. Odbiór CI i pełnego PDF pozostaje osobnym krokiem.

## Korekta po pierwszym składzie produkcyjnym

Run 52425270823 ujawnił ostrzeżenie hyperref w nagłówku GOM09 i niemal puste strony 89/106 artefaktu diagnostycznego 18105375376 (194 strony). Artefaktu nie wydano. Wprowadzono jawny tekst zakładki GOM09, zwięźlejsze zakończenie GOM11 oraz przeniesienie zastrzeżenia GOM13 do wstępu; bez zmian twierdzeń i dowodów. Regresje dotkniętych rozdziałów 14/14 PASS, zaktualizowana macierz blobów i manifest. Ponowny skład diagnostyczny 189 stron bez ostrzeżeń; wymagany odbiór nowego artefaktu produkcyjnego.

Drugi skład produkcyjny (52425966506, 18104013503) przeszedł wszystkie bramki CI; 193 strony, 554 poprawne odsyłacze wewnętrzne, bez ostrzeżeń. Pozostały dwie linie przykładu GOM11 na osobnej stronie 89, zatem dodatkowa redakcja typograficzna tego przykładu i poprzedzającego dowodu bez zmiany matematyki (4/4 regresji); globalna macierz nadal 427/427, 251 dowodów, 48 przykładów. Artefakt zastąpiony po ponownym składzie.
