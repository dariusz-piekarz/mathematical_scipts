# GLR-01 — lokalny odbiór techniczny

- Źródło: commit `ea61cbee1f17785e10043e126bdea577e1e8a994`, blob `f106dad7b54f7bfd133c1d32d883ad32fa7c1996` (potwierdzony przez `git hash-object` przed składem).
- Próbny skład w izolacji, z preambułą tomu GRTOP i standardowym blokiem Atlasu; trzy przebiegi pdfLaTeX, 4 strony A4. PDF SHA-256: `4c4027b3ffe48cbd11bb5e2e444eaef92c31a3858844073f1c62b93499621f58`. W końcowym logu nie ma ostrzeżeń ani przepełnień.
- Ogląd wszystkich czterech wyrenderowanych stron: bez ucięć, wzory i tabela w obszarze składu, ostatnia strona zawiera pełną sekcję o grupie symplektycznej i zakończenie przykładu z SU(2).
- Izolowany test Readera: niezmieniony parser z ITER6, pliki pod płaskimi nazwami obsługiwanymi przez parser. Odsyłacz wewnętrzny `glr:thm:sl` ma status `resolved`; pięć odsyłaczy zewnętrznych ma status `external_resolved`. Cele w źródłach:

| Cel | Blob rozdziału |
| --- | --- |
| DG-01 (trzy cele) | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` |
| AL-06 | `f2365d6008aaa8954edd5170d0934cf9e7ba8b5c` |
| AL-12 | `b54051914767b60af4d130374d73bcf0132fc5c7` |

Skład próbny nie jest publikacją tomu. GLR-01 nie jest jeszcze w produkcyjnym katalogu Readera, a skład nie zastępuje produkcyjnego CI. Nie zmieniano treści rozdziału ani wcześniejszych statusów audytowych.
