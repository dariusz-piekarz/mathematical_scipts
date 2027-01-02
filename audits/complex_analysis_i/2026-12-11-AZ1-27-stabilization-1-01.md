# AZ1-27 — pierwsza stabilizacja, partia 1/3

11.12.2026. Wejście 24b1c2c1e257cc39b7e51ab4538db32fb41fb944, blob f19033a5807266b14fb54c081d2e270e55e1c867. Zakres: sekcje 1–3, sześć dowodów, po zmianach w. 1–585. Sekcje 4–6 zachowane bajtowo. Odczyt aktualnych standardów i planu; sprawdzono 17 różnych celów kwalifikowanych wejściowej partii w 10 źródłach (wszystkie deklaracje istnieją), nowy cel GT-12 w 11. źródle. Sprawdzenie statyczne, nie produkcyjny resolver.

## R3/S3 — ponowny odczyt
| Jednostka | R3 | S3/DG-01 |
|---|---|---|
| Kontekst, normalność, lokalna ograniczoność i równociągłość | bez nowego defektu | bez nowego defektu; typy, metryka, kwantyfikatory |
| Równoważność ograniczoności na zwartych | bez defektu; skończone pokrycie, pusty K | bez nowego defektu |
| Normalność a względna zwartość | teza prawdziwa, brakująca udokumentowana zależność do implikacji odwrotnej | naprawa; GT-12 dla kierunku zwarte ⇒ ciągowo zwarte, drugi kierunek lokalnie w istniejącym dowodzie |
| Montel | bez nowego defektu; pogrubienie K, Cauchy, Ascoli, zagnieżdżenie i Weierstrass | naprawa odsyłacza GT-12 przy wyborze podciągu i jawny typ f∘gamma |
| Vitali | bez nowego defektu; punkt skupienia i spójność, unikatowość granicy | bez nowego defektu |
| Wniosek o zbieżności punktowej z ograniczeniem | bez nowego defektu; istnienie granicy, dowolny podciąg | bez nowego defektu |
| Baire — zbiór otwarty gęsty | bez nowego defektu; E_m domknięte, pokrycie, przecięcie dopełnień | bez nowego defektu |
| Wniosek o granicy punktowej | bez nowego defektu; ograniczoność i Montel na G | bez nowego defektu |

## Domknięcie brakującego argumentu
GT-12, lem:topog-jednostajne-zwarta-ciagowa, blob 13597073db07742089b82ae3fc9878733dea5e88, w. 430–461: pełny dowód tylko kierunku od zwartości do zwartości ciągowej. Dalszy odczyt AM1-07,16, FA-03,04, OP-04, GT-13,21,25,26 oraz wyszukiwanie tekstowe na domyślnej gałęzi (brak wyników wyszukiwarki) nie potwierdziły pełnego dowodu kierunku odwrotnego. Nie twierdzimy, że brak go w całej bibliotece. W obrębie istniejącego dowodu AZ1-27 uzupełniono argument: ciągowa zwartość daje skończoną sieć dla każdego promienia (ciąg oddzielony byłby bez podciągu Cauchy'ego), następnie wspólny promień kul podporządkowanych dowolnemu otwartemu pokryciu (kontrciąg i zbieżny podciąg), w końcu skończone podpokrycie. Nie dodano odrębnego twierdzenia ani nowej etykiety. Właściciel pełnej równoważności nadal do uzgodnienia z GT; gdy będzie potwierdzony, zastąpić lokalny argument odsyłaczem przy koordynacji. Argument nie wymaga struktury liniowej i uzasadnia również istniejące zastosowanie w sekcji 4, bez edycji tej sekcji.

Po zmianie sprawdzono lokalnie argument: A niepuste w tej gałęzi dowodu, kule w metryce ograniczonej, dodatnie promienie, indukcja, sprzeczność z ciągiem Cauchy'ego, otwartość w A, skończony wybór. Cztery zamiany tekstu, w tym dwie aplikacje GT-12. W tej partii wystąpiła naprawa, więc nie oznaczono odczytu jako czystej stabilizacji; punktowa rewalidacja wykonana, niezależny czysty odczyt zmienionych jednostek nadal potrzebny przed zaliczeniem rundy. Narastająco 1615 wierszy, 14 dowodów, 25 etykiet, 27 odsyłaczy lokalnych, 46 kwalifikowanych wystąpień (28 celów); w partii 18 różnych celów. Wszystkie lokalne cele istnieją, środowiska zbalansowane. Bez nowych przykładów, aktywacji, CI/PDF, pełnego skanu archiwów, uzgodnienia aktualnego ITER6 i formalnych awansów.

Następnie czysty odczyt zmienionych jednostek sekcji 1–2 (bez powtarzania sekcji 3) i pierwsza stabilizacja sekcji 4, dwa dowody.