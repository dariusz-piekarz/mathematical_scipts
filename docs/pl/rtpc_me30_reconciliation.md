# Uzgodnienie ME-30 i RTPC

Baza 3cd0fc848c27e1da62a33b38630fa83bb10f4f8e. Mapa wyników odpowiadających sobie tematycznie, nie mechaniczna równoważność wszystkich hipotez. ME-30 zachowuje konstrukcję miar wektorowych, wariację, półwariację, własność Radona–Nikodyma i geometryczne dowody. RTPC zawiera szczegółowy rachunek funkcji całkowalnych, a wyniki o miarach generowanych przez całki są interfejsem obu skryptów. Przed usunięciem duplikatów należy sprawdzić hipotezy oraz przepiąć wszystkie odsyłacze. Szczególnie: Bochner w ME-30 ma dowolną dodatnią miarę, AF-15B zwykle zakłada zupełną skończoną; do RTPC dodano jawne rozszerzenie Bochnera i wariacji na dowolną miarę. W Birkhoffie i słabych całkach nie zakładać automatycznie tej generalizacji.

| Etykieta ME-30 | Odpowiednik RTPC (do uzgodnienia hipotez) |
|---|---|
| `def:bochner-30` | `def:bochner15b`, `rtpc:thm:bochner-arbitrary-measure` |
| `thm:bochner-basic-30` | `thm:bochner-criterion15b`, `rtpc:thm:bochner-arbitrary-measure` |
| `thm:variation-density-30` | `thm:bochner-measure15b`, `rtpc:cor:bochner-arbitrary-variation` |
| `lem:bochner-differentiation-30` | `thm:bochner-lebesgue-differentiation15b` |
| `def:birkhoff-30` | `def:birkhoff15b` |
| `thm:birkhoff-basic-30` | `thm:birkhoff-basic15b` |
| `thm:birkhoff-measure-30` | `thm:birkhoff-vector-measure15b` |
| `thm:bochner-birkhoff-30` | `thm:bochner-implies-birkhoff15b` |
| `thm:birkhoff-pettis-30` | `thm:birkhoff-hierarchy15b` |
| `ex:birkhoff-infinite-variation-30` | `ex:birkhoff-not-bochner15b` |
| `ex:birkhoff-not-strong-30` | `ex:birkhoff-not-strong15b` |
| `def:birkhoff-sum-set-30` | `def:birkhoff-sum-set15b` |
| `lem:birkhoff-refinement-30` | `lem:birkhoff-refinement15b` |
| `eq:birkhoff-uniform-tail-30` | `eq:birkhoff-uniform-tail15b` |
| `thm:birkhoff-convex-30` | `thm:birkhoff-convex15b` |
| `thm:birkhoff-limit-30` | `thm:birkhoff-limit15b` |
| `cor:birkhoff-dct-30` | `cor:birkhoff-dct15b` |
| `thm:birkhoff-strong-pettis-30` | `cor:birkhoff-strong-pettis15b` |
| `thm:birkhoff-seminorm-30` | `prop:birkhoff-seminorm15b` |
| `thm:birkhoff-multipliers-30` | `thm:birkhoff-multipliers15b` |
| `ex:pettis-not-birkhoff-30` | `ex:pettis-not-birkhoff15b` |
| `ex:birkhoff-q-incomplete-30` | `ex:birkhoff-q-incomplete15b` |
| `thm:rnp-lipschitz-equiv-30` | `thm:rnp-lipschitz15b` |

Wszystkie identyfikatory istnieją w źródłach. Nie wprowadzono aliasów bez audytu zakresu. Nie zmieniono oryginalnego ME-30 ani AF-15B. W szczególności pełne dowody RNP i warunki mierzalności pozostają do porównania przed redukcją. Etykiety AF-15B: 118 zachowanych w siedmiu plikach. Nowe: 2.
