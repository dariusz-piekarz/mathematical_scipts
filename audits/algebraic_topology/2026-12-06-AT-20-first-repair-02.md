# AT-20 — pierwszy audyt naprawczy, część 2 (2026-12-06)

Kontynuacja raportu 2026-12-06-AT-20-first-repair-01.md. Odczytano aktualny AGENTS.md i powiązane standardy oraz rejestry. Odrębnego planu lokalnego AT nie ustalono. Przed zapisem potwierdzono zgodność źródła z ostatnią własną zmianą. Zmiana bf7cfb1955e0f4fab8eb20a0656e3aafb5c76ac8 -> be7ef3508a6f209d477bde6fb9dab555f1348444, commit e91fc2e49b00d8e518958aefe7ebb95586024c31.

## Pokrycie i naprawy
- cor:morse-rigid-finite-v11: przypadek pustej przestrzeni, istnienie i jednoznaczność reprezentanta na regularnym poziomie, zbieżność punktów przekroju z użyciem ścisłej monotoniczności oraz wykluczenie akumulacji różnych trajektorii na podstawie lokalnych gałęzi rozmaitości stabilnej i niestabilnej. Nie utożsamiamy bez argumentu topologii immersowanej z topologią podprzestrzeni. Wniosek opiera się na twierdzeniu o zwartości z łamaniem z poprzedniej części audytu i wymiarze przekroju.
- lem:morse-exponential-v11: hiperboliczność ujemnego gradientu, samosprzężoność hesjanu, przypadki zerowymiarowe, jawna nierówność dla czasu ujemnego. Udowodniono zbieżność całki macierzowej, dodatnią określoność P, równanie Lapunowa przez całkowanie po skończonym przedziale i granicę, kontrolę nieliniowej reszty, wykładnicze oszacowanie normy i porównanie odległości riemannowskiej z normą współrzędnych. Wspólne stałe dla obu kierunków.
- lem:morse-scalar-green: definicja normy supremum i działania operatora; po obu stronach znaku parametru uzasadniono różniczkowanie całki niewłaściwej przez sprowadzenie do różniczkowania całki na skończonym przedziale. Sprawdzono oszacowanie, jednoznaczność, liniowość i zgodność z translacją. Dwie następujące uwagi nie są traktowane jako dowód sklejania.

## Zależności i kontrola
- AT-18: blob dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328, istnieje prop:morse-dimension-v10; dodano jawny odsyłacz.
- DG-18: blob 28c46447501f1bccb80d5ccf4b5eec34d47c92c5, istnieje thm:stable-morse-17; dodano kwalifikowany atlasref. Pełny audyt zależności pozostaje otwarty.
- Zachowano wszystkie 12 etykiet. Kontrola par środowisk PASS. Nie dodano nowych przykładów, nie zmieniono innych rozdziałów ani wykresu w tej części. CI i PDF nie sprawdzono; brak lokalnego checkoutu. Pierwszy audyt naprawczy trwa; brak czystego odczytu, 0/2. Formalne E3/DG-01 otwarte.

## Następnie
Twierdzenie o sklejaniu, jego rzeczywiste hipotezy i źródło zewnętrzne, normalizacja parametru i orientacje. W szczególności nie traktować warunkowego schematu sklejania jako pełnego dowodu; sprawdzić rachunek znaków w przykładzie płaskiego torusa i bilans logicznych zależności AT-18–20. Następnie ponownie odczytać wszystkie zmienione fragmenty, wykonać pełną stabilizację i odbiór.
