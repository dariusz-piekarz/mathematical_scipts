# HA-02 — pierwsza stabilizacja i kontrola PDF

Kandydat: blob `9f265df4fa767d49692871fc28f62ce627fc1b76`, commit `ba2f5c44807e306b745be857d1318735738abfbb`.
Przebieg 46308609995, job 141489612808: 15/15 kroków success. Relokacja w izolowanym checkout, integralność katalogu i aliasów, test indeksu SQLite, kompilacje AF/DT/HA oraz końcowa diagnostyka logu i TOC PASS.

Artefakt 15327949460: ZIP 1760372 B, PDF 1753752 B, 232 strony. Faktycznie pobrano i rozpakowano artefakt. Spis treści: HA01 od s. 5, HA02 od s. 11, HA03 od s. 17, HA04 od s. 25. Wyrenderowano i obejrzano 13 stron (5–17) w trzech arkuszach kontaktowych, w tym cały materiał HA01 i HA02 oraz początek HA03. Rysunek D2/D6 na s. 12, wzory, przykłady, nagłówki, przejścia rozdziałów i marginesy bez widocznych usterek na podglądach. Nie jest to kontrola wizualna wszystkich 232 stron.

Sprawdzono na bieżącym HEAD, że blob kandydata i oba źródła relokacji są identyczne z manifestem. Drugi przebieg CI zostanie wyzwolony zmianą komentarza workflow (bez zmian kodu ani kandydata). Nie jest to drugi przebieg na identycznym SHA całego repozytorium: inne równoległe zmiany w gałęzi mogą wpływać na kontekst. Status aktywacji nadal draft.
