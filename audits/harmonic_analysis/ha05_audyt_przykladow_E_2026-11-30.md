# HA-05 — pierwszy czysty audyt przykładów E (30.11.2026)

Blob HA-05: b6fb8274e1640fdd346d03ef8ac20e5d390ff748. Zależności: HA-01 square wave 35c71cffd86cc11ba4df694887f9517cbfecc19c; HA-03 Parseval 1a7fa377890d71689fdbe270fa29398d9e6c90a8.

- `ex:ha-linfty-means-failure`: sprawdzono przejście od normy istotnego supremum do ciągłych reprezentantów przez dobór punktów poza zbiorem miary zero w obu stronach skoku; granica przez ciągłość g daje dwie nierówności w punkcie 0, a nierówność trójkąta wymusza M≥1. Sprawdzono, że wielomiany Fejéra i funkcje Poissona dla r<1 są ciągłe, stąd oba dolne ograniczenia normy L∞.
- `ex:ha-mean-l2-errors`: sprawdzono współczynniki fali prostokątnej, dwustronny czynnik Parsevala, ogon dla sum częściowych, błąd mnożnika Fejéra, liczbę składników i oszacowanie 16/(π²N). Dla Poissona zweryfikowano rozcięcie w M=floor(1/(1-r)), nierówność 1-r^n≤n(1-r), ogon i oba ograniczenia M, co daje stałą 24/(π²)(1-r).
- Tekst ciągły: sprawdzono odwołania do HA-01 i HA-03 oraz kontrast L∞/L². Nie znaleziono dalszych obliczeń pełniących funkcję przykładów.

Nie znaleziono luk wymagających poprawek. Pierwszy czysty odczyt 1/3; drugi czysty odczyt, potwierdzenie sceptyczne i wspólne CI/PDF pozostają.