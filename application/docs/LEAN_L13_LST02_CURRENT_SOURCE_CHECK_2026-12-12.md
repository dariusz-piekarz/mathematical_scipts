# L1.3 / LST-02 — kontrola aktualnych źródeł, 12.12.2026

Zakres: cztery istniejące mapowania LST-02, bez zmiany rozdziału,
formalizacji i manifestu. Bieżący HEAD gałęzi
`biblioteka-matematyczna-iteracja-6` podczas odczytu:
`22beaa554e59b11eb61e4c6317b8e9a690c498ba`.
Punktem porównania jest kandydat z
[pakietu do niezależnej recenzji](LEAN_L13_LST02_INDEPENDENT_SEMANTIC_REVIEW.md),
`44cc2031d9e62ad0158dbea5cc59462e7bc6124a`.

## Bloby i zakres różnic

| Wejście | Kandydat 44cc2031 | Bieżący HEAD | Wynik porównania |
| --- | --- | --- | --- |
| Kanoniczny LST-02 `.tex` | `000ad4c0185eb2296ad7af3523ad30b08dfeebaf` | `6a55f9ca1931744afceba197a0225dd74bc3fdf0` | Zmieniły się przykłady i objaśnienia poza czterema sformułowaniami twierdzeń. |
| `application/lean/src/LST02_Quantifiers.lean` | `7249e7410d4f76fa205793280fddc99f7d86f325` | ten sam blob | Osiem deklaracji bez zmian. |
| `application/lean/manifest.json` | `f267dd9ff0a34aeda5b1598721e1210705d31667` | `289abb7e093e4ce8e2d2fc15a43e01c83ce43151` | Zmieniły się wpisy LST-01; cztery wpisy LST-02 bez zmian. |

SHA-256 całego bieżącego rozdziału LST-02:
`f6a64db30e5662a6855f5b1ea3c4fa86da26edd0ff42e2ef9f505faf1f157041`.
Nie należy automatycznie przypinać go do manifestu: mapowania nadal wymagają
osobnej, niezależnej decyzji semantycznej.

## Odczyt czterech powiązań

| Etykieta źródłowa | Sprawdzone stwierdzenie Lean | Wynik obecnej kontroli zakresu |
| --- | --- | --- |
| `thm:negation-quantifiers` | `lst02_not_forall`, `lst02_not_exists` | Obie równoważności odpowiadają wzorom w źródle; `D : Type u` dopuszcza pusty zakres. Pierwszy dowód jawnie używa logiki klasycznej. |
| `thm:same-quantifier-order` | `lst02_swap_forall`, `lst02_swap_exists` | Zachowano oba rodzaje kwantyfikatorów oraz kolejność argumentów predykatu `P x y`; brak założenia niepustości. |
| `thm:swap-mixed` | `lst02_mixed_quantifier_forward` i dwa pomocnicze kontrprzykłady | Formalizacja dowodzi tylko kierunku ze wspólnym świadkiem `y`. Kontrprzykład na `ℕ` używa dokładnie warunku `x < y` ze źródła; pusty zakres jest dodatkowym przypadkiem pomocniczym. |
| `thm:unique-expansion-xli` | `lst02_unique_exists_expansion` | Obie strony zawierają istnienie i warunek `∀ y, P y → y = x`; dopuszczono pusty zakres. |

Porównano całe bloki twierdzeń z bieżącego `.tex` z kodem Lean, a nie tylko
nazwy etykiet. Wynik jest **kontrolą wewnętrzną aktualności i zakresu**.
Nie jest decyzją niezależnego recenzenta ani nowym dowodem kompilacji Lean.

## Test i następna bramka

W Ubuntu WSL, na bieżącym checkoutcie Windows, wykonano
`python3 -m unittest tests.test_lean_ci_audit -v` z katalogu `application`:
**18 testów, OK**. Test obejmuje między innymi obecność etykiet LST-02 i
pełność grup deklaracji; nie kompiluje Mathlib. Próba uruchomienia `python`
w PowerShellu nie wystartowała, ponieważ dostępny tam program jest tylko
aliasem sklepu Microsoft. Lokalna pełna kompilacja LST-01 była wcześniej
przerwana z powodu obciążenia komputera; nie jest tu liczona jako PASS.

Nadal obowiązują `statement_status=needs_review` dla czterech mapowań i
`certificate=false`. Pakiet odbiorowy wymaga uwierzytelnionej decyzji osoby
niezależnej od autorów zmian. Przed taką decyzją trzeba wskazać dokładny
oceniany SHA oraz uwzględnić powyższą zmianę całego źródłowego dokumentu.
Po ewentualnym zatwierdzeniu należy przypiąć SHA-256 aktualnego `.tex` i
ponowić techniczne 2+1 na commicie zawierającym zmieniony manifest.

## Dalsza kontrola lokalna

Audytor modeli skończonych i jego testy mają bieżące bloby
`edc49416319d6c105ef76329e3f24f4bbc4667ba` oraz
`2c743967697ab30e1a79c5d894ad87ea1c527a18`, identyczne z
blobami opisanymi w
[historycznym raporcie](LEAN_L13_LST02_FINITE_MODEL_AUDIT_2026-11-23.md).
Brak zmiany tych wejść i czterech sformułowań LST-02 nie uzasadniał
ponownego liczenia 31 / 689 modeli tylko dla nowej daty raportu.

W odrębnym pliku tymczasowym poza repozytorium zastąpiono `import Mathlib`
przez `import Mathlib.Data.Nat.Basic` i spróbowano skompilować kopię
`LST02_Quantifiers.lean` w WSL. Próba zakończyła się kodem 1 bez diagnostyki
Lean przy około 0,5 GB wolnej pamięci hosta; nie stanowi ani PASS, ani
wiarygodnego stwierdzenia niezgodności węższego importu. Kod projektu
pozostał bez zmian. Kolejna próba pełnej lokalnej kompilacji wymaga
stabilniejszego zapasu pamięci lub środowiska CI.

## Stan odrębnego defektu aplikacji

Zgłoszenie [#12](https://github.com/dariusz-piekarz/mathematical_scipts/issues/12)
opisuje kontrolę kanonicznego TeX po odczycie katalogu dla wpisów `draft`.
Jego późniejszy wpis potwierdza już poprawkę i techniczne 3/3 na
`ca6165bcd0f59aa6fb836e1922b51aeba51be193`. Ten commit jest
przodkiem bieżącego HEAD; w `lean_chapter_report.py` warunek obejmuje
`ready` i `draft`, a `test_lean_catalog.py` zawiera test zmienionego oraz
niezmienionego pliku kanonicznego. Nie dopisywano drugiej poprawki ani
nie utożsamiano tego odbioru technicznego z niezależnym odbiorem LST-02.
