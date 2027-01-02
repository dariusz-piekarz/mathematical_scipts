# GMK-39 — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: c69c850db156ffaf42701e4c462a41f3ad1a0d84.
## Zakres
PGL i PSL, reprezentacja do skalaru, zachowanie incydencji i gładkość; ramy rzutowe w dowolnym wymiarze, normalizacja i jednoznaczne obrazy ramy, stabilizator hiperpłaszczyzny idealnej i grupa afiniczna. Fundamentalne twierdzenie geometrii rzutowej nad R w wymiarze >=2, dowód z twierdzenia afinicznego 34.13. Punkty stałe, niezmiennicze podprzestrzenie, sprzężenie, homologie i elacje oraz kryterium centralnej kolineacji i jednoznaczności jej osi/centrum. Przypadek RP¹: dwustosunek, postać ułamkowo-liniowa i liczba punktów stałych. Pięć rysunków.
## Audyty
Dwa niezależne odczyty (matematyka oraz hipotezy/semantyka i rysunki) PASS po korektach: odróżnienie obrazu zwykłej prostej od jej rzutowego dopełnienia, doprecyzowanie wymiaru, jednoznaczności centrum i osi, warunków lokalnej gładkości, uzupełnienie brakującej komendy zamknięcia wzoru. Rysunki homologii i elacji wykonane z jawnych macierzy, współrzędne punktów obrazów sprawdzono dokładnie.
- 12 000 prób dokładnych w rodzinach macierzy centralnych/odwrotnych (3898 konfiguracji dopuszczalnych), reprezentantów do skalaru (3987) i blokowych macierzy afinicznych (4000): PASS.
- Reader: 39 dokumentów, 1975 obiektów, 680 etykiet, 632/632 odsyłaczy; zero duplikatów, błędów i ostrzeżeń.
Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
Na życzenie autora zaznaczono rozdzielenie podstawowych rzutowych kryteriów własnych od klasyfikacji izometrii i stabilizatorów w części Kleina (GMK-44–47).
## SHA256 źródeł
3bffd3e0cac4cf7593c6a426a68a538aa141e96a68fc3d5e2fb4a4313f5aad87  39-przeksztalcenia-i-ramy-rzutowe.tex
7611d7ff3a3e90b3ecd206fccfa50ac8b8cdc5976edc9a2f59c6b927fe895593  podglad-01-39.tex
d8cac1a96c63e6be806bfa3ba6448f821fab5f6554324e09e51e7688497d7b25  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
392 strony, GMK-39 od s. 384; 918 wewnętrznych linków, 0 błędnych. Ostatni przebieg pdflatex bez przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Wszystkie strony 384–392 obejrzano, powiększono pięć ilustracji. Usunięto samotną stronę z ostatnim akapitem i skorygowano widoczną komendę odstępu; kontrola całego PDF: brak surowych komend TeX i dawnej terminologii.
