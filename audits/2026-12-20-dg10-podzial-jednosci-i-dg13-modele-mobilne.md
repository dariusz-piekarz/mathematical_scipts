# DG-10: podział jedności; DG-13: mobilny wybór modelu

Zmiana ilustracji czytnika na bazie ITER6 `04fbe285efd45f81f5dafc6900e20cf390ee7836`.
Źródła TeX bez zmian: DG-10 `fd6563b1969cfbedf9fd9d0635786e2fec6c9661`,
DG-13 `f5709468c5d9b0cf15dd436f8feacd606f147a33`.

- DG-10, `thm:podzial-jednosci-formy`: okrąg pokrywają dwa otwarte łuki
  określone przez cos θ > −3/4 i cos θ < 3/4. Gładkie funkcje odcinające
  h(1/2 ± cos θ) mają nośniki zwarte w odpowiednich łukach. Ponieważ
  argumenty funkcji h sumują się do 1, co najmniej jeden jest dodatni.
  Dzielimy przez dodatnią sumę; normalizacja nie zmienia nośników.
  To wizualizacja danego twierdzenia, nie dodatkowy dowód rozdziału.
- DG-13, `fig:geodezyjne-dysk-hiperboloida`: wąski czytnik pokazuje po
  jednym modelu, a szeroki porównanie czterech. Przełącznik zachowuje
  współrzędne punktów i odległość. Azymut jest nieaktywny przy zerowym
  promieniu. Odległość liczona formułą z asinh zachowuje działanie także
  dla bliskich punktów. Przerywany odcinek euklidesowy jest tylko w dysku Poincarégo.

Odbiór lokalny: 7200 kątów podziału jedności, 49 par punktów (w tym
identycznych i bliskich), kontrola normy i odległości na hiperboloidzie,
odległości w półpłaszczyźnie i prostoliniowości w dysku Kleina.
Chromium: osadzenie przy właściwych etykietach, trzy szerokości
(320, 412, 1024 px), wszystkie cztery modele w wąskim trybie, zachowanie
punktów i odległości przy zmianie modelu i szerokości. Bez kompilacji
PDF i bez zmiany statusów audytu rozdziałów.

Doprecyzowanie po odbiorze: zastąpiono dwa azymuty jednym kątem między
promieniami (0°–180°). Wspólny obrót nie zmienia odległości, a zmiana kąta
względnego przy ustalonych dodatnich promieniach ją zmienia. Suwak jest
nieaktywny, jeśli jeden punkt jest środkiem dysku; zachowuje ostatnią wartość
po odsunięciu punktu od środka. Testy: niezmienniczość przy wspólnym obrocie,
porządek odległości dla 0°/90°/180°, dokładne końce średnicy oraz zachowanie
punktów i kąta przy zmianie modelu w czytniku.
