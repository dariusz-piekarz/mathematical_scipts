# AM1-09/19 — częściowy odbiór techniczny

Migawka d667475532b28a936cc600bb6abac85068570cbd. AM1-09 448446410d5cd31bcf3dd46ed52cbad84ad88065; AM1-19 534c410685e87f8f3a1c62c7853ab2c3217ded56. Wykonano niezależny test rachunków w JavaScript z dokładną arytmetyką wymierną BigInt, odtwarzający zakres pięciu nowych testów AM1-09 (test_extended_series_criteria.py, blob 2227ec674190b91ac451eb2a767a80ee883838d2) oraz kontrolujący dwie nowe etykiety i odsyłacz AM1-09/19 na rzeczywistych źródłach.

- Etykiety i odsyłacz: 13 asercji.
- Kummer/Raabe: 972.
- Próg Gaussa: 120.
- Skończone iloczyny: 426.
- Dokładne wagi i próg Bertranda: 238.

Łącznie 1769 asercji PASS, pięć grup. Jest to dodatkowa kontrola skończonych rachunków, nie uruchomienie oryginalnego zestawu unittest ani pełne CI. Oryginalna suita AM1-09/19 i kompilacja nie zostały wykonane. Lokalny kontener ma pdflatex, ale brak checkoutu i dostępu DNS do github.com (git ls-remote: Could not resolve host). Konektor nie udostępnia workflow_dispatch. Run 47507387901 (commit d0c3a51) i 47507459252 (d667475) są pull_request, SKIPPED przez warunek dla roboczego PR. Nie zmieniano workflow ani bramek. Potrzebny manualny dispatch na gałęzi roboczej; następnie rzeczywisty wynik CI i wizualna kontrola PDF. Formalne E3/DG-01 pozostają otwarte.