# Rewalidacja terminologii AT-30 i AT-31 — 08.12.2026

Punkt odniesienia roboczy 94f10b0e87e46f0328167e8498dd717ce015691d; 18 nowych commitów, 13 zmienionych ścieżek, brak nakładania się z 222 zmianami przygotowawczymi. Uzgodniono wszystkie na drzewie przygotowawczym. Plan AT ogranicza aktualny przydział innej sesji do kandydata AT32, więc nie edytowano kandydata ani innych aktywnych rozdziałów.

CI 48077405343 PASS; 48077405335: alias DA10, indeks, graf, odsyłacze PASS, terminologia FAIL. Wykonano cztery korekty zgodnie z §5 standardu terminologicznego: AT30 w.874 karcie→mapie; AT31 w.18 kart→map, w.101 karty→mapy, w.124 kartach→mapach. Bez zmiany liczby wierszy. Sprawdzono dokładne cztery różnice liniowe, identyczność wszystkich pozostałych linii, etykiet, odsyłaczy i tokenów matematycznych; zachowano 18 etykiet, 13 przykładów, 11 dowodów. Nie ma zmiany semantycznej, więc nie zerowano merytorycznych stabilizacji 2+1 i 1+1. Historyczne bloby i wyniki formalne zachowano; w rejestrach zapisano rewalidację lokalnej różnicy i oczekujący odbiór techniczny aktualnych blobów. Nie przypisano wcześniejszych CI/PDF do nowych źródeł.

- 30-dalsze-narzedzia-homotopii-granice-odwrotne-przeszkody-operacj.tex
  - stary blob: aacd16fb572f7232dda6079d7ac880ce200c1cea
  - nowy blob: 87a149cdf47a1419372371f3a40776e5b8670c42
- 31-minimalne-przypomnienie-geometrii-rozniczkowej.tex
  - stary blob: 0f31174e18f3e938ed04d383c7952dea5857141d
  - nowy blob: f8299aa8e1629f667114c2311753d5b91ad65584

Następnie aktualny CI treści, lokalna kompilacja AT30/31 oraz odbiór PDF, potem formalne uzgodnienie i kontrolowane wdrożenie. Pozostałe źródła i wpisy rejestrów niezmienione. Bez scalenia produkcyjnego.
