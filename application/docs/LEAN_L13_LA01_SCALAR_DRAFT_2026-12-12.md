# L1.3 — szkic LA-01: konsekwencje aksjomatów

Data: 12.12.2026. Zakres: wyłącznie `lem:lin-aksjomaty-konsekwencje` z
`chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex` (blob Git
`c23cdc57f12d5737669fab1ef4cbd558e4bd9424`, SHA-256
`d1996ce7c081751e39812eafb70b19a6661386c95996c5233361c4300aac4d77`).
Aktywny właściciel AL prowadzi rewizję tekstu rozdziału; źródła LaTeX nie
zmieniono. Przed zapisem kolejnej partii należy ponownie sprawdzić jego blob.

`application/lean/src/LA01_ScalarConsequences.lean` zawiera cztery deklaracje
odpowiadające kolejno: `0_K v = 0_V`, `a 0_V = 0_V`, dwóm równościom z minusem
oraz `a v = 0_V → a = 0_K ∨ v = 0_V`. Założenia Lean to `Field K`,
`AddCommGroup V`, `Module K V`; nie ma założenia skończonego wymiaru ani
charakterystyki różnej od 2. Manifest ma jeden nowy wpis LA-01 i cztery nazwy
deklaracji. `statement_status=needs_review`, bez skrótu zatwierdzonego źródła.

Wykonano lokalnie w WSL Ubuntu 24.04 `lake env lean LA01_ScalarConsequences.lean`
z Lean 4.26.0 i Mathlib przypiętym do
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`: kod wyjścia 0. `#print axioms`
wykazał `propext` dla pierwszych trzech deklaracji oraz `propext`,
`Classical.choice`, `Quot.sound` dla czwartej. Wykonano też
`python3 -m unittest tests.test_lean_ci_audit -q`: 19 testów, OK.
Komunikat o brakującym logu w teście negatywnym jest oczekiwanym wynikiem tego
testu; WSL zgłosił znane ostrzeżenie o sesji użytkownika systemd.

To lokalny wynik kompilacji i kontrola rejestru, nie niezależny odbiór
semantyczny, 2+1 na niezmiennym commicie ani certyfikat aplikacji. Następny
krok: CI dla opublikowanego SHA i niezależna recenzja zgodności czterech
deklaracji z aktualnym źródłem, gdy będzie dostępna. Do tego czasu
`certificate=false`; statusów `approved`/`stable` nie przyznano.

## Kontrola CI po publikacji

Na dokładnym commicie `6977f9b8794f5fd52215e2a619f617d7344da337`
[Lean 4 — kernel and axiom audit #48979798251](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48979798251)
zakończył się `completed/success`. Zadanie `lean-pilot` potwierdziło checkout,
przypięte wersje, kompilację wszystkich zarejestrowanych plików i audyt
aksjomatów. To zamyka techniczną kontrolę tego szkicu na wskazanym SHA;
nie jest niezależną recenzją zgodności z LaTeX. Osobny pełny CI aplikacji
[#48979798246](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48979798246)
zakończył się `failure` w testach czytnika oraz regresjach Linux/Windows;
nie przypisano mu PASS ani nie wykorzystano go jako dowodu Lean.
