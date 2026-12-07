# AT-27 — zakończenie drugiej stabilizacji i sceptycznego odbioru
2026-12-07. Źródło niezmienione: 15298d86fdf559ffdc4be7a585cbbbab858287d7. Zależności AT-23 a0b8fab593b99ad688428c7a9cbe187a4a88cbbb i AT-25 9d968947839e5c04d0c4df82ba1a814540024e48 zweryfikowane w aktualnym katalogu. Kontynuacja raportu 2026-12-07-AT-27-stabilization-02-sections-01-06.md.

## Drugi odczyt teorii §§7–10
- §7: zmiana podstawy zachowuje właściwość; dla skończonej projekcji dyskretnej obrazy są skończonymi sumami i dokładność nie wymaga dodatkowych założeń, również dla m=0. Naturalny morfizm projekcji ma właściwy kierunek; nośnik iloczynu jest domkniętym podzbiorem właściwego nośnika, więc pozostaje właściwy. Ograniczenia otwarte zachowują iniektywne, a lokalna trywializacja skończonego rzędu redukuje porównanie do identyczności składników. Ogólna zmiana podstawy i wzór projekcji pozostają jawnymi zewnętrznymi twierdzeniami.
- §8: zmiana podstawy przez punkt daje kompleks globalnych sekcji na zwartym włóknie, dokładność kiełka pozwala przejść do kohomologii; dla kompleksu użyto hiperkohomologii. Zwykły Leray wynika z zachowania iniektywnych przez f_*; wariant zwarty ze składania Rf_! i kanonicznych obcięć, bez nieuzasadnionego przypisania f_! zachowania iniektywnych. Pierwsza ćwiartka i skończona filtracja zapewniają zbieżność.
- §9: obraz odwrotny na uniwersalnym nakryciu, jednostka adjunkcji i ograniczenie do X_0 mają zgodne dziedziny. Działanie automorfizmu nakrycia zachowuje specjalizację; funktorialny model stożka, nie sam aksjomat trójkąta, uzasadnia monodromię na Rφ. Porównanie z włóknem Milnora ograniczone do stałych współczynników i izolowanego punktu krytycznego w gładkim otoczeniu; ogólna konstruktybilność nie jest wyprowadzana z definicji.
- §10: diagram jest schematem pojęć, nie diagramem morfizmów; odróżniono klasyczną, étale i koherentną teorię snopów oraz zakres R^q i H^q. Status twierdzeń wejściowych pozostaje jawny.

## Sceptyczny odbiór teorii §§1–10
Niezależna kontrola potencjalnych kontrprzykładów i zależności po zakończeniu drugiego odczytu:
- §1: sprawdzono znak d^2 stożka i znak mapy łączącej; nie utożsamiono dowolnej kategorii pochodnej z ograniczoną konstruktybilną.
- §2: dokładność f^* nie oznacza dokładności f_*; zachowanie iniektywnych uzasadnia pierwszą adjunkcję pochodną. Istnienie drugiego adjunktu nie jest przyjmowane jako automatyczne następstwo lewostronnej dokładności.
- §3: oba trójkąty mają inne funktory przy zamkniętym zanurzeniu; użycie wiotkiej rezolucji oraz dokładnego j_! daje poprawny model Rj_*j^*. W szczególności nie zastępuje się Rj_* przez j_* w drugim trójkącie.
- §4: przesunięcie czystości ma znak +d dla submersji, w przeciwieństwie do lokalnego kopiełka punktu; nieorientowalność wymaga systemu orientacji. Globalne sklejenie jest twierdzeniem wejściowym.
- §5: formuła Verdiera daje algebraicznie sprzężoną przestrzeń H_c^q, nie wymaga odwracania podwójnego sprzężenia w nieskończonym wymiarze; stopień -q i skręcenie orientacyjne poprawne.
- §6: izomorfizmy Hom naturalne w B i A pozwalają zastosować Yonede; oba obiekty konstruktybilne. Nie ma koła: ogólny wzór projekcji i składanie są zewnętrznymi wejściami, nie skutkami wymiany obrazów.
- §7: nie rozciągnięto właściwej zmiany podstawy dla Rf_* na przypadek niewłaściwy. Przypadek lokalnego systemu nie dowodzi ogólnego wzoru dla kompleksu konstruktybilnego; różnica została wyraźnie wskazana.
- §8: puste włókno i stopnie ujemne nie naruszają formuły; wariant zwarty Leraya wykorzystuje właściwy funktor i zbieżność, nie założenie o f_! iniektywnych.
- §9: znak konwencji monodromii zgodny z AT-25; stożek bez przesunięcia; brak twierdzenia o automatycznym zachowaniu konstruktybilności dla dowolnego f i dowolnej stratyfikacji.
- §10: ograniczenia kategorii i rozróżnienie wyników dowiedzionych oraz przyjętych zachowane.

## Sceptyczny odbiór ostatnich trzech przykładów
Wykorzystano rachunki poprzedniego audytu, bez ponownego pełnego przeliczania.
- x²: w zerze przeciwobraz przedziału jest spójny mimo dwóch gałęzi nad dodatnią półprostą; właściwość i zanik wyższych obrazów uzasadniono bez użycia algebraicznego twierdzenia dla rzeczywistych przestrzeni.
- zw=t: warunek 0<|t|<ε²/2 zapewnia dwa dodatnie pierwiastki; promień retrakcji leży wewnątrz pierścienia. Specjalizacja w H^0 jest izomorfizmem, więc Rφ ma jedynie H^1. Obrót z zachowaniem normy kończy się identycznością; lokalnej monodromii nie utożsamiono z globalną transwekcją.
- z²=t: specjalizacja diagonalna jest iniektywna również w charakterystyce 2; różnica współrzędnych identyfikuje iloraz, zamiana punktów działa przez -1, co w charakterystyce 2 oznacza +1.

Bez koniecznych zmian w TeX. Druga stabilizacja 10/10; sceptyczny odbiór teorii 10/10; czysty audyt przykładów 9/9 i sceptyczny 9/9. Odbiór techniczny i formalne E3/DG-01 nadal otwarte. Ostatni wcześniej wskazany globalny run 47857767064 ma status failure (przed korektą 5e13ca6); nie potwierdzono aktualnej pełnej regresji. Nie uruchamiano kompilacji ani nie oglądano PDF w tym etapie. Następnie aktualny CI AT-27, regresje AT, PDF, listingi/przeglądarka, formalny odbiór.
