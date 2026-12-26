# RTPC-29 — audyt naprawczy, partia 2 (15.12.2026)

Podstawa ITER6 8c71b85dbecbb579e532e5c91e2b539c6656cfdf, blob b7175f9b8debc1d3bc79ccbc10eaf76a89e85c33; nowy blob 0f12b4f46eb1b25495e536f57f6f878c2d886222. Zakres: wyłącznie trzy pozostałe jednostki sekcji 3 i ich trzy dowody. Partia 1 oraz sekcja 4 pozostają znakowo niezmienione.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| rtpc:thm:vector-stieltjes-measure | PASS po naprawie | PASS po naprawie | Jawna sigma-algebra, typy i kwantyfikatory, addytywność wahania, prawostronna ciągłość, przypadek jednopunktowy, konstrukcja miary dodatniej, rozszerzenie z algebry przez przybliżenia, jednoznaczność przez dual, dowód równości wariacji. |
| rtpc:cor:vector-integrator-ks | PASS po naprawie | PASS po naprawie | Konkretna funkcja skalarna na uzupełnieniu, rozszerzenie miary wektorowej, regularność przez borelowskie obwiednie, cechowanie funkcji charakterystycznej, minimum cechowań i oszacowanie błędu L1, przedział jednopunktowy. |
| rtpc:cor:vector-stieltjes-converse | PASS po naprawie | PASS po naprawie | Normalizacja G(a)=0, odtwarzanie z dokładnością do stałej, kwantyfikacja dla dowolnego integratora, istnienie granicy lewostronnej w normie, wzór na atom i niezależność wartości przy zerowej masie. |

Odczyt właścicieli: RTPC-03 8e17a40b15e2d5a461a8f089388c51553dfbc8e2 (addytywność wahania), RTPC-10 6a2152541a224046b85a11986d38876408edacd7 (miara Stieltjesa i konwencja końców), RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77 (wariacja miary), RTPC-28 3d30a3f4e98962fb85c78245c078327b4952cc22 (uzupełnienie miary). Wykorzystano RTPC-11 odebrany zakresowo w partii 1. Nie ponawiano odbioru właścicieli ani pierwszej partii.

Kontrola statyczna: niezmienione 11 etykiet, sekwencja środowisk, zbilansowane klamry; identyczny tekst poza zakresem. Nie uruchomiono CI/PDF; E3 i DG-01 formalnie otwarte. Odbiór naprawczy nie jest czystą stabilizacją.

Kumulatywnie 9 jednostek R3/S3 i 6 dowodów. **RTPC-29 — Następnie:** audyt naprawczy sekcji 4: całka z parowaniem dwuliniowym, całkowanie przez części, uwaga o RNP i reprezentacja przez gęstość Bochnera; cztery jednostki, trzy dowody. Bez ponawiania sekcji 1–3.
