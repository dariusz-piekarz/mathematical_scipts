# AT — mapa AT-14 i odbiór końcowego PDF AT-00–04 (15.12.2026)

Kontynuacja 2026-12-14-AT-global-registry-reconciliation-02.md. Przypięte wejście 71ad26fd9ddb8c512e877d096e5be2b0af41c609; porównanie do bieżącej ITER6 przed zapisem wykazało wyłącznie nowe raporty RTPC i AT-13, bez zmiany źródeł. AGENTS, plan, standardy i wcześniejsze dowody pobrano. Nie ponawiano matematyki, E3/DG-01, kompilacji ani resolvera. Nie zmieniano źródeł, przydziałów ani formalnych statusów.

## AT-13
Niezależna kontrola 11 pełnych sformułowań/etykiet (AT-07: 2, AT-11: 6, AT-12: 3): identyczne znakowo. W międzyczasie na ITER6 pojawił się raport [AT-13](2026-12-15-AT-13-dependency-delta-reconciliation.md) z dokładniejszą kontrolą dowodów; zachować go, nie dublować zmian. Nie oznacza to pełnej mapy zależności niejawnych.

## AT-14 — jawne cele
Aktualny blob 29dafc67bd825c449fc2b59ee54174ce25254379. Wyodrębniono unikatowe cele ref/eqref/autoref poza rozdziałem oraz atlasref. Zestaw 14 jawnych celów znajduje się w sześciu źródłach, których bloby na commicie lokalnego odbioru 843bfbc0b90ae792b3da0b3ab9ab893e5a94a373 oraz aktualnym wejściu są identyczne:
- AT-06 39c91f05c6c841b0e85e7709ea35c574ad8b629c: thm:przyblizenie-komorkowe, lem:zwartosc-cw-pi, thm:whitehead, thm:hurewicz-wzgledny, lem:hep-cw.
- AT-07 219564f485aa8370427054f4be40b0207358a199: thm:hopf-v4, lem:fib-zwarto-otwarta.
- AT-08 b804bb787655339604ffc691a851e3fb10d7ae54: thm:ez-v4, TOP-08::thm:at-kunneth-cohom-field.
- AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a: prz:formy-przeciecia-cp2-s2, thm:euler-zeros-16.
- AT-13 baa937f791cd4c54ee310d1b652bb2758e280c6f: thm:rep-coho-v6.
- KAT-33 68f0c4ec35ce6c337f75640407dad74159e84166: cat:lem:ez-degeneracy, cat:thm:realization-sing-adjunction.
14/14 znalezionych celów, sześć zgodnych blobów. Nie zastępuje pełnego grafu zależności niejawnych ani ponownego resolvera. Zachować istniejące oględziny 32/32 i dowody CI AT-14.

## AT-00–04 — istniejący końcowy PDF
CI [49400451999](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49400451999), oba jobs success (152048520211 i 152048520743). Pobrano artefakt 16812924156, plik books/pl/algebraic_topology.pdf, 883 strony, SHA256 a1f867bd27418e97e4d500346671e311dcc2d2b9acd1922783ca776f0a32c53f. Granice ustalono z zakładek PDF. Fizyczne strony: AT-00 8 (1), AT-01 9–14 (6), AT-02 15–25 (11), AT-03 26–45 (20), AT-04 46–63 (18). Render PyMuPDF 0,72x, siedem plansz po osiem stron; obejrzano wszystkie plansze. Brak widocznych obcięć, nałożeń, pustych stron lub uszkodzonych rysunków w skali przeglądowej; krótkie końce rozdziałów 14,25,45,63 nie są pustymi stronami. Odczyt tekstu: 0 pustych stron, 0 znaków zastępczych U+FFFD w zakresie. Log pass3: brak dopasowań Overfull, undefined references, Label(s) may have changed, LaTeX Error, Missing character. 56/56 stron — oględziny układu w skali przeglądowej. Nie jest to osobny test wykonawczy kodu interaktywnego ani pełny odczyt typografii przy powiększeniu każdej strony.

## AT-02 — pozostała delta przykładu AT-07
Odczytano pełne historyczne i aktualne środowisko prz:fib-klein-monodromia z blobów a186c4026ff3b0f15a9a78bd763bab9709914a7c oraz 219564f485aa8370427054f4be40b0207358a199. Konstrukcja, projekcja, odbicie włókna, relacja aba^{-1}=b^{-1}, rozszczepienie i postać normalna zachowane; jawnie dopisano działanie na H_1 przez -1, typy, ciągłość, regułę mnożenia i abelianizację Z ⊕ Z/2. Brak zmiany wyniku używanego w AT-02. Nie powtarzano dowodu.

## Decyzja
Zapis dowodów technicznych i jawnych zależności. Nie awansowano reviewed_blob bez uzgodnienia pozostałych zależności i wymagań rejestrowych; pełny graf niejawny i wykonawcza kontrola przykładów interaktywnych nie są zaliczone przez oględziny PDF. Następnie formalizacja wyłącznie potwierdzonych zakresów po rozliczeniu braków oraz AT-05–12.
