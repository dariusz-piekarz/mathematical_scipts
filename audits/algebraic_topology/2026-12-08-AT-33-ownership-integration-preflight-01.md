# AT-33 — właściciele i przygotowanie integracji (01)

08.12.2026. Migawka przeszukiwania ba939698a9931a9f009830c38bf93085776dd28f (pełne drzewo, 7038 wpisów, nietrunkowane); aktualny rodzic b3a749c35b73a2f77aa3f15568c868ab9a16cb84. Kandydat przed 9a6ce634af10bc0f3404d089be1eed069405cff2, po e3135093e817233a02e8e3ff8bfc715537e2ebfd. Obecny katalog AT na rodzicu: 32 aktywnych rozdziałów. Zakres: wyłącznie AT-33 i dokumentacja; bez ingerencji w równoległą integrację AT-32.

## Kanoniczni właściciele
Przeszukano treść 11 aktywnych rozdziałów AT-03,06,07,08,12,14,15,16,17,18,30, siedmiu KAT-21,24,25,39,43,44,46, aktywnego GD-06, kandydata 32, sześciu archiwalnych źródeł GD-06,07,08,09,17,19 i dwóch monolitów źródłowych AT oraz KAT. Odczyty pełnych plików (w tym 943366 bajtów sources/pl/topologia_algebraiczna(2).tex, blob 16aec93ec6786de10d559621e77489b2c71d25fa) sprawdzano przez rozmiary drzewa, z wyjątkiem KAT monolitu i GD-06 aktywnego, dla których odczytano odpowiednio 123400 i 77530 bajtów. Wyszukiwanie po nazwach konstrukcji w języku polskim i angielskich nazwach własnych; nie jest to dowód braku dowolnego semantycznego duplikatu w całej bibliotece. Nie wykonano pełnego odczytu wszystkich AA/ALG i innych skryptów.

| Materiał | Właściciel / rozgraniczenie |
|---|---|
| Kwadraty i Cartan | AT-14; bez powtarzania konstrukcji |
| Adem i redukcja dopuszczalna | AT-15, ch:operacje-v8; wcześniejsze twierdzenie o rozpięciu explicite nie dowodzi niezależności. AT-33 przytacza pełną strukturę z niezależnością, nie powtarza dowodu redukcji |
| Dokładne pary i ciąg Serre'a | AT-12; zastosowanie do wieży w AT-33 |
| Pierwszy stabilny pień i eta | AT-16; AT-33 oblicza uzupełnione niskie kolumny metodą Adamsa |
| Widma, zwartość sfery | AT-17 |
| Pontriagin–Thom | AT-18; MU/BP i formalne prawa grupowe pozostają w planowanym osobnym rozdziale AT |
| Ext, Tor, iloczyn Yonedy | KAT-24, ogólna teoria; AT-33 specjalizacja z gradacją i konkretny kompleks bar/cobar |
| Komonoidy i koalgebra tensorowa | KAT-21 i KAT-43; ogólne pojęcia, odmienny zakres niż struktura Hopfa Steenroda |
| Adams, Milnor dla algebry Steenroda, cobar, Eilenberg–Moore, May, Adams–Novikov | W sprawdzonym zakresie brak wcześniejszego pełnego właściciela; AT-33. Archiwalny monolit AT tylko zapowiada Adamsa na l.16991–16992 i l.24483. |
| Milnor dla granic odwrotnych | AT-30; inny wynik, bez zastępowania |

## Lokalna adaptacja
Cztery wystąpienia zwykłego ref do trzech etykiet KAT-24 (cat:def:ext-tor dwukrotnie, cat:thm:derived-well-defined, cat:thm:yoneda-product) przekształcono na atlasref KAT-24:: z zachowaniem tożsamości celów. Potwierdzono wszystkie trzy etykiety w blobie 9cde627131db132316eaf3b358343638bbdfbed8. Dodano jawny odsyłacz do rozdziału AT-15, blob 24f4f8f7c24ed930d74c0fdc6377b124163ca09c, z informacją o wcześniejszym dowodzie redukcji. Dwie zamiany językowe wyrażenia „tensorowanie” na zastosowanie iloczynu tensorowego. Oryginalny angielski tytuł publikacji Milnora pozostawiono bez zmian. Porównanie: 54/54 etykiet, 16/16 bloków proof identyczne bajtowo, pięć przykładów zachowanych (cztery identyczne, w jednym wyłącznie wymieniona fraza), wszystkie środowiska w tej samej kolejności, stare cele zachowane, dodano jeden istniejący cel AT-15. Po adaptacji 12 różnych zewnętrznych celów zwykłych ref w AT oraz 3 kwalifikowane cele KAT (4 wystąpienia). To korekta techniczna i językowa, bez zmiany matematyki; zachowano 2+1 teorii i 1+1 przykładów zgodnie z AGENTS.md §5.1. Pełny odbiór formalny pozostaje otwarty.

## Integracja
Rekomendowana aktywacja AT-33 po AT-32 na jednym uzgodnionym stanie katalogu, bez przesuwania dotychczasowych rozdziałów lub aliasów. Skontrolować na faktycznej gałęzi integracyjnej kolizje wszystkich 54 etykiet z aktywnym AT (w tym 32), import/interpretację atlasref w aplikacji i PDF, wejścia książki i katalog, rzeczywiste bloby właścicieli w E/M i inwentaryzacji, zakres testów oraz kompletność wpisów E0, DG-01 in_progress, rejestru centralnego i inwentaryzacji. Bramki zakresowe już adaptowane w równoległej pracy AT-32; nie zmieniać ponownie bez konkretnego błędu. Nie uruchomiono CI ani nie zmieniono aktywnych katalogów, rejestrów i wspólnych bramek. Globalne wyszukiwanie i audyt logicznych cykli po ukończeniu zakresu rozszerzenia; nie nazywać lokalnego przeszukania globalnym odbiorem. 
