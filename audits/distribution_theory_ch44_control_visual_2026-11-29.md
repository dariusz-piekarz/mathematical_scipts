# DT-44 — audyt kontrolny i wizualny (2026-11-29)

## Wersja
- Zweryfikowany commit: 8abf86d9c2850bb2372de27b5bc8dc8dde0572a5.
- Źródło: chapters/pl/distribution_theory/44-transformacja-hilberta.tex.
- Blob: 3b8bb463b893f29c303bc55f1ceb3b873984fcdb.
- 1068 wierszy, 21 unikatowych etykiet, 7 podrozdziałów, 13 środowisk dowodu.
- 16 unikatowych zwykłych odsyłaczy sprawdzono w plikach docelowych; brak zależności wprzód.

## Zakres matematyczny
Transformacja Hilberta na prostej i okręgu: normalizacja Fouriera, obcięcia, reprezentacja dystrybucyjna, projekcje częstotliwościowe, jądra Poissona i sprzężone, całka Cauchy'ego, twierdzenie Paleya--Wienera dla H² na półpłaszczyźnie, wartości brzegowe na kole, projekcje Riesza.
W audycie poprawiono znak w słabym równaniu Cauchy'ego--Riemanna i wprowadzono jawną definicję stałej M w dowodzie Paleya--Wienera. Ponowna kontrola potwierdziła zgodność znaku z konwencją iloczynu skalarnego liniowego w pierwszym argumencie.
Sześć wyników dotyczących Lp, maksymalnych obcięć i przypadków końcowych przeniesiono do zastosowań DT-46, zachowując etykiety oraz aliasy DT-44 → DT-46; bez zmiany kryteriów regresji.

## CI
- Run 46259913529: success, 38/38 plików regresyjnych, kompilacja AF i DT, ponowna kompilacja AF oraz diagnostyka końcowa — success.
- Run 46259913518: terminologia — success.
- Run 46259913526: aplikacja — cancelled, nie jest to PASS; wcześniejszy run 46259125206 zakończył się success.

## PDF
Artefakt 15308619902 z powyższego commitu; książka DT ma 289 stron.
Sprawdzono rendery wszystkich 11 stron zawierających DT-44 (209–219) oraz 4 stron zawierających przeniesiony materiał DT-46 (246–249). Nie stwierdzono widocznych ucięć wzorów, kolizji tekstu, problemów z rysunkiem ani błędnego podziału sekcji. Kontrola dotyczy układu całych stron, nie każdego glifu w powiększeniu.

## Wniosek
DT-44 jest merytorycznie domknięty w zaplanowanym zakresie, z kontrolą źródła, pełnym CI książki i kontrolą wizualną dla wskazanego commitu. Nie przeprowadzono recenzji przez odrębnego recenzenta; testy aplikacji w tym konkretnym przebiegu anulowano. Status katalogowy active_expanded_pending_audit pozostaje zgodny z istniejącą taksonomią. Kolejny etap: wydzielenie DT-45 (transformaty Riesza).
