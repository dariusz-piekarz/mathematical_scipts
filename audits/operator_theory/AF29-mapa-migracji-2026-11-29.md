# AF29 → OP04/05/06 — mapa migracji, 29.11.2026

Migawka e2f3d7ef8cbb2e3eae840afcbb6faffabf142bbd; AF29 blob 3170f46d2594cc2693678d2425b28a94c95199e8. Zidentyfikowano wszystkie 23 historyczne etykiety, cele istnieją w aktywnych źródłach OP. Mapa jest kandydatem do migracji, nie potwierdzeniem pełnej równoważności treści. Szczególnie uwaga rem:fredholm-next29 ma jedynie odpowiednik na poziomie rozdziału.

| AF29 | Cel OP |
|---|---|
| `sec:operatory29` | `ch:op04` |
| `thm:compact-criteria29` | `thm:op04-compact-criteria` |
| `lem:riesz29` | `lem:op04-riesz` |
| `thm:identity-compact29` | `thm:op04-identity-compact` |
| `thm:ideal-compact29` | `thm:op04-ideal-compact` |
| `ex:volterra29` | `ex:op04-volterra` |
| `lem:restrictions29` | `lem:op04-restrictions` |
| `thm:schauder-adjoint29` | `thm:op04-schauder-adjoint` |
| `cor:schauder-iterated29` | `cor:op04-schauder-iterated` |
| `thm:weak-norm29` | `thm:op04-weak-norm` |
| `def:completely-continuous29` | `def:op04-completely-continuous` |
| `ex:weak-vs-compact29` | `ex:op04-weak-vs-compact` |
| `thm:reflexive-complete-cont29` | `thm:op04-reflexive-complete-cont` |
| `thm:tails29` | `thm:op04-tails` |
| `ex:diagonal29` | `ex:op04-diagonal` |
| `thm:hilbert-schmidt29` | `thm:op06-integral-compact` |
| `rem:nonapproximable29` | `rem:op04-nonapproximable` |
| `def:operator-ideal29` | `def:op04-operator-ideal` |
| `thm:ideals29` | `thm:op04-ideals` |
| `def:essential-norm29` | `def:op04-essential-norm` |
| `thm:essential-identity29` | `thm:op04-essential-identity` |
| `lem:compact-eigenvalue29` | `lem:op05-compact-eigenvalue` |
| `rem:fredholm-next29` | `ch:op05` |

Bramka usunięcia: porównać całe twierdzenia, hipotezy i dowody (w szczególności przypadek Banacha i transpozycję), zachować materiał swoisty dla AF i zweryfikować odsyłacze do całego rozdziału FA-29; następnie przenieść aliasy lub przekierować wszystkie odsyłacze przy zachowaniu unikatowości etykiet, zaktualizować entrypoint i katalog AF, wykonać regresję grafu oraz CI i kontrolę PDF AF/OP. Usunąć dopiero po przejściu bramek. AF29 pozostaje aktywny. Następne partie: AF30, AF31 (kolizje etykiet AM2-07), AF32, AF33. Nie czekać na OP28; prowadzić równolegle z rozbudową OP.
