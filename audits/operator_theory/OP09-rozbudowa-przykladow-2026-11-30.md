# OP09 — rozbudowa i kontrola migracji, 30.11.2026

Źródło 523be9520ebb796cb5feafc66ab1f811a46a479c, blob a7ab69bee92edb2f604e7ecfbd01e1da797587f6. Poprzedni blob 94d22bcecacb565a5fc5ac4e3f0ddcb66f91b6c7.

- Dodano wniosek o dolnym oszacowaniu normy rezolwenty przez odwrotność odległości od widma wraz z dowodem przez faktoryzację i szereg Neumanna.
- W przykładzie C(K) obliczono dokładną normę rezolwenty, korzystając ze zwartości K.
- Dodano szczegółowy przykład macierzy Jordana T=2I+N: norma N, jawna odwrotność, widmo, ścisłość nierówności rezolwentowej, potęgi i promień spektralny, wielomianowe odwzorowanie widma oraz rozróżnienie zerowania na widmie i zerowania operatora.
- Uporządkowano definicję widma operatora ograniczonego i nieaktualny komentarz o aktywnym AF31.
- Kontrola archiwum AF31 (59d3d68e2df12d1dca10f266df37b121f5422c16): pięć aliasów prowadzących do OP09 zachowano, w tym definicję widma, twierdzenie o niepustości, przykład C(K), wzór Gelfanda i etykietę rozdziału. Uwaga o algebrze dyskowej i nieetykietowany przykład Volterry również zachowane, z rozbudowanym dowodem norm potęg. Definicje i szereg Neumanna pozostają w AM2-07; pozostałe części AF31 są w OP10, OP12, OP13 i wymagają osobnego odbioru.
- Kontrola statyczna: 389 wierszy, 11 unikalnych etykiet, trzy środowiska przykładów; stos środowisk zbilansowany; pięć zwykłych ref ma cele w OP07/09. Nie uruchomiono lokalnej kompilacji ani globalnej suity.

Czyste stabilizacje nowego bloba: 0/2. Odbiór, CI i PDF pozostają otwarte. Nie zmieniano manifestu migracji ani zakresu pozostałych rozdziałów.
