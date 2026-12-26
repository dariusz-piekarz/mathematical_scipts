# GMT-15 — korekta odsyłacza do twierdzenia Riesza

Produkcja commitu a083c1fdd3c0f098445800fd70b2a1c51ab80482:
canonical 51978853953, job 160710428041, FAILURE — 1 nierozwiązany
odsyłacz GMT-15, linia 296, `AF-13::thm:riesz-hilbert13`.
Nie zaliczamy tego gate jako PASS ani rozdziału jako formalnie odebranego.

Sprawdzono rzeczywisty identyfikator dokumentu, mapowanie parsera
functional_analysis → FA i istniejącą etykietę
w `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex`.
Zastąpiono błędny prefiks przez `FA-13::thm:riesz-hilbert13`
i odpowiadający mu napis odsyłacza. Dowód matematyczny bez zmian,
nie dodawano aliasu dla literówki. Poprzedni blob
`ac5648548e713e631da2d791191137844fb0f580`, poprawiony
`b7653938920109b7723edffdddc820aeea798a42`.

Zmieniony test `test_remaining_measure_cross_volume_links` potwierdza
dokładnie dwa nowe cele z GMT15: FA-13 i GRTOP-07 oraz ich
rozwiązywanie w indeksie i grafie; 24/24 ścieżek PASS.
Lokalna notacja 338/338, preflight 0, pełny lokalny skład 179 stron,
745 odsyłaczy, 109 zakładek, 227 celów indeksu. Wcześniejszy audyt
matematyczny dla niezmienionego dowodu zachowany; powtórzono kontrolę
zmienionego odsyłacza, nie wszystkie audyty merytoryczne.
Nowa produkcja oczekuje.
