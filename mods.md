# Zmiany lokalne — onboarding Lean, 12.12.2026

Problem: lokalny WSL 2 działał, ale konto Ubuntu `dariusz` nie miało `elan`,
`lean` ani `lake`; brakowało zatem lokalnej ścieżki do odtworzenia kompilacji
formalizacji z `application/lean/`.

Rozwiązanie: zainstalowano elan w profilu użytkownika Ubuntu i przygotowano
odrębną kopię wejść Lean w `/home/dariusz/atlas-lean-pilot`. Lean 4.26.0 i
Mathlib przypięto istniejącymi plikami projektu; `lake update` pobrał zależności
i gotowe artefakty. Instrukcje oraz podział na polecenia wykonane i przygotowane
zapisano w `manual.md`.

Wpływ: lokalne narzędzia Lean i Mathlib są dostępne w WSL. Nie zmieniono kodu,
konfiguracji, manifestu formalizacji ani kanonicznych źródeł `.tex` w
repozytorium. Nie przyznano nowego statusu dowodowi ani certyfikatu aplikacji.

Kompromis: kopia w systemie plików WSL przyspiesza pracę na wielu plikach
Mathlib, lecz jest odrębna od checkoutu Windows i wymaga kontroli zgodności
źródeł przed dalszym użyciem. Pełny cache zajmuje kilka gigabajtów.

Sprawdzenie: `lake --version` podało Lean 4.26.0; `git rev-parse HEAD` w
`.lake/packages/mathlib` podało
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`; `lake update` zakończyło się
sukcesem po pobraniu i rozpakowaniu 7727 artefaktów. Krótki dowód
`example (p : Prop) : p -> p := by exact id` skompilował się kodem 0.
Próba kompilacji `LST01_SyntaxValuations.lean` trwała ponad 32 minuty bez
wyniku i została przerwana przy dużym zużyciu zasobów (ponad 80 GB odczytu,
około 0,5 GB wolnej pamięci hosta). Nie zaliczono lokalnego PASS tego pliku;
wcześniejsze wyniki CI z planu pozostają osobnymi dowodami dla swoich SHA.

## Kontrola LST-02 po onboardingu

Problem: pakiet niezależnej recenzji LST-02 dotyczy starszego commita, a
aktualny rozdział i manifest mają inne bloby. Porównano je z kandydatem:
cztery twierdzenia źródłowe i osiem deklaracji Lean nie zmieniły się;
różnice `.tex` dotyczą przykładów poza tymi twierdzeniami, a różnice
manifestu dotyczą wpisów LST-01. Wynik czterech kontroli zakresu, bloby i
ograniczenia zapisano w
`application/docs/LEAN_L13_LST02_CURRENT_SOURCE_CHECK_2026-12-12.md`.
W WSL uruchomiono 18 testów `tests.test_lean_ci_audit` — wszystkie przeszły.
Nie zmieniono statusów mapowań, źródeł matematycznych ani kodu aplikacji;
nie wykonano niezależnej recenzji semantycznej ani pełnego lokalnego Lean.
Sprawdzono ponadto, że audytor modeli skończonych i jego testy zachowały
historyczne bloby. Eksperyment z węższym importem Mathlib wykonano tylko
w pliku tymczasowym; zakończył się bez diagnostyki, więc nie przeniesiono
go do projektu ani nie przypisano mu wyniku kompilacji.
Zweryfikowano też, że defekt raportowania `draft` z issue #12 został już
naprawiony w przodku bieżącego HEAD i ma historyczny techniczny odbiór;
nie wprowadzono duplikującej poprawki.
