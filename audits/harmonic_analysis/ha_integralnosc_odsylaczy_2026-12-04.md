# HA — przekrojowa kontrola integralności źródeł i odsyłaczy (2026-12-04)

Zakres: HA-01–25, po uzgodnieniu pokrycia dowodów i kontroli bezpośrednich zależności. Nie powtarzano 316 dowodów ani audytu E3. Nie jest to nowa kompilacja, niezależna recenzja DG-01 ani audyt całego grafu Atlasu.

## Wyniki

- 25/25 aktualnych blobów źródłowych w rejestrze M i kontroli zależności. Wszystkie zapisane bloby bezpośrednich zależności zgodne z drzewem repozytorium.
- 316 środowisk proof zgodnych z liczbami w rejestrze pokrycia.
- 457 etykiet lokalnych HA, bez duplikatów między rozdziałami i bez kolizji z 33 importami DT; odczyt obu partii 01–12 i 13–25.
- 421 różnych zwykłych odsyłaczy w obrębie poszczególnych rozdziałów oraz 39 kwalifikowanych, łącznie 460 par rozdział–odsyłacz. Zestawy zgodne z rejestrem; wszystkie cele istnieją w wskazanych źródłach. 75 odsyłaczy do DT (w tym 1 kwalifikowany); 28 kwalifikowanych do pozostałych skryptów poza HA i DT. Wszystkie 33 importy DT mają dokładnie jeden cel w sprawdzonych rozdziałach DT, są używane i uwzględnione w masterze DT.
- Master HA 2f40944280d6c3c44da42bd25fdc981e50862456, master DT ebb32e954961825f86ec5413901708f969519c2a. Wszystkie 25 rozdziałów HA występują w tej samej kolejności w masterze, books.json i trzech rejestrach audytowych.
- Graf odsyłaczy pomiędzy rozdziałami HA (bez pętli własnych): odsyłacze wyprzedzające 05→15, 10→19 i 17→18. Jedyny nietrywialny silnie spójny składnik to {10,19}: HA-10 wskazuje rozszerzenie teorii Lorentza, HA-19 wykorzystuje definicje HA-10; to nie jest kołowe uzasadnienie. HA-05 wykorzystuje projekcje Riesza z HA-15, których dowód nie wymaga HA-05. HA-17 wskazuje dalszy temat Bessela w HA-18. Kontrola dotyczy grafu jawnych odsyłaczy, nie formalnego grafu wszystkich przesłanek dowodów.
- HA-11 i HA-18: E3 historyczny na starszym blobie. Środowiska przykładów identyczne; istniejąca source_revalidation potwierdza równoważność zakresu matematycznego. Aktualna regresja aplikacji 47330447883 anulowana. Nie nadpisano blobów odbioru E3 ani dowodów historycznych. Aktualność techniczna pozostaje otwarta.

## Decyzja

PASS w zakresie źródłowej integralności odsyłaczy HA (O). Nie przyznano formalnego DG-01, nie zmieniono statusów M ani E, nie zmieniono TeX. Sprawdzenie etykiet ograniczone do HA, wskazanych celów zewnętrznych oraz whitelisty DT, a nie globalnej unikatowości etykiet całego Atlasu. Kwalifikowane atlasref mają w masterze HA postać opisową; istnienie celu źródłowego nie dowodzi hiperłącza w PDF. Pozostaje bieżące CI, PDF i niezależna recenzja.
