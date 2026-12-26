# AP-07 — kandydat wstępny i ograniczony pakiet przekazania

Podstawa deb6028d54f34a32fe60adf933796419149f14b3. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan AP af4f107f6b766313fe4ab29bb7aba62bb05bdf18. Odczytano plany AA (plan_algebry_abstrakcyjnej_aa43_plus.md) i ALG, DG-01, DK-01, E3, standard terminologiczny, CI, plan globalny, rejestry. Poprzednie ograniczone przekazanie AP-01–06 nie obejmuje usuwania jednostek AP-07 z AA/ALG. Wymaga rozszerzenia przydziału wyłącznie w poniższym zakresie.

## Przygotowane na osobnej gałęzi
ap-07-atomic-migration-2026-12-12, HEAD 2b5c920581a5124c6a85a9565642ceb5475e3199. Pięć plików zmienionych względem podstawy:
- źródło AP-07 w chapters/pl, identyczny blob 65a88b9cf166cad7f943664ca1cd16389f6f3db9;
- master, katalog i manifest: 7/7 rozdziałów, dotychczasowe 6 bez zmian; SHA256 AP-07 127befc34399e8d77def9618d362ea63dcffa69147469f79fe4967a7a2b11a6b, 31901 bajtów. Implementację SHA256 sprawdzono na istniejącym wpisie AP-06 (hash i liczba bajtów);
- projekt aliasów: audits/commutative_algebra/2026-12-12-AP-07-alias-proposal-07.json na gałęzi kandydata. 26 nowych kluczy (18 AA-24, 8 ALG), 3 zastąpienia istniejących AA-40→AA-24 bezpośrednimi AA-40→AP-07. 19 różnych celów AP-07; brak kolizji z istniejącymi kluczami; alias do aa:prz:integral-cusp-normalization pozostaje w AA-24.

Kandydat wstępny, jeszcze nie spójny produkcyjnie: powielenie właścicieli, niezmienione aliasy, brak aktualnych rejestrów i testów. Nie otwarto PR ani nie zlecano CI przed ukończeniem migracji. ITER6 nadal ma 6 aktywnych rozdziałów AP.

## Wnioskowane ograniczone przekazanie
Wyłącznie na potrzeby migracji przygotowanego AP-07, bez przejmowania innych prac i bez edycji poza niezbędnym zakresem:
| Źródło / blob | Zakres |
|---|---|
| AA-24 49e3e0dcebe71906fce364886758af8818248e56 | Wydzielić 18 etykiet; zachować 5 etykiet i pełne 3 dowody/2 przykłady AP-09, geometryczne powiązanie ALG-03 (w.724) i wymagany kontekst. Usunąć powtórzenie definicji domknięcia całkowitego przez jawny odsyłacz. Zachować ścieżkę i identyfikator AA-24 do AP-09. |
| ALG-01 da7675e758248f007579117ca24aac2ca5d0e860 | W.856–927: trzy lematy całkowitości, odsyłacze w.1000–1014 w lemacie Zariskiego. Zachować lemat Zariskiego i lemat o lokalizacji, pozostałą geometrię. |
| ALG-03 0c592cd50458d9d4b24101e242012de536a46bf3 | W.455: jeden odsyłacz do wycofywanego lematu ALG-01. Zachować normalizację ostrza i odsyłacz AA-24 do przyszłego AP-09. |
| ALG-04 9e933296573b0d0bba354304302295250625f8bf | W.558–647: definicje, kryterium skończonego modułu, uwaga i rachunek całkowitości; w.942–1042: cztery lematy/twierdzenia. Historyczny nieetykietowany przykład moniczności odpowiada AP-07; zachować jego istotny kontrast 2T-1 poprzez odsyłacz/przypomnienie bez utraty treści. Zachować etykiety sec:integral/subsec:going-up, przykład normalizacji, wymiar, geometrię oraz pozostałe jednostki. |
| ALG-12 92b4f89e6d47824a582eef0b80eaba39c3f188b6 | W.800,831: wyłącznie dwa odsyłacze AA-24→AP-07. |

W chwili przygotowania wszystkie powyższe bloby zgodne z raportami. Nie zmieniać AA-22/23, ALG-05/16 ani odsyłaczy do nieaktywnego AP-09. Dalsze etapy: po uzgodnieniu przydziału odczytać aktualne plany i bloby, zastosować zakres na gałęzi kandydata, zachować archiwa, zaktualizować aliasy, manifesty, rejestry bez formalnych awansów, test tożsamości 7 rozdziałów i regresje historycznych celów. Jeden przypięty odbiór centralny, CI/PDF i resolver; nie ponawiać odebranych audytów matematycznych. Nie scalać przed poprawnym odbiorem.
