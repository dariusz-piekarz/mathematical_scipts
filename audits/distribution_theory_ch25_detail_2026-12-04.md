# DT-25 — audyt szczegółowy DG-01 i przegląd przykładów, 04.12.2026

Odczyt wszystkich 1653 linii rozdziału 25 (odwracanie transformacji Laplace'a i całka Bromwicha). Blob przed 17f2971ec315a5b96ec05035279e1ee7a2d83efb, po cc6cd37bfc047d52917768d55132c699ae19d21d. Commit korekty dc1ec8b77c53e34fec9aaffd2bd25dc40241.

## Dowody
- Redukcja do Fouriera: normalizacja 1/(2*pi), orientacja pionowego odcinka w górę, odtworzenie ciągłego reprezentanta i równość w punktach ciągłości. Niezależność od prostej wynika z równości ciągłych reprezentantów prawie wszędzie.
- Całka Dirichleta: oszacowanie ogona 2/M niezależne od tłumienia, różniczkowanie całki tłumionej z całkowalną majorantą, granica pi/2. Dini: Fubini po sprawdzeniu 2R||g||_1, poprawna parzystość jądra, rozbicie na trzy składniki; oba składniki oscylacyjne mają całkowalne amplitudy. Warunek Höldera przenosi się na ważoną funkcję dzięki lokalnie ograniczonej pochodnej wykładnika.
- Dirichlet–Jordan: całkowanie przez części Stieltjesa dla ciągłej funkcji K_R i monotonicznej h, jednolite oszacowanie 3h(eta); rozkład Jordana części rzeczywistej i urojonej oraz odjęcie wspólnych granic uzasadniają zastosowanie lematu. Nie utożsamia się BV z warunkiem Diniego.
- L²: zgodność transformat L¹ i L² oraz unitarność, obcięcie widma należy do L¹ i L², dokładny błąd z czynnikiem 1/(2*pi). Podciąg: sumowalność kwadratów błędów i Tonelli, bez twierdzenia o zbieżności punktowej całej rodziny.
- Przesunięcie konturu: prawy bok w górę, lewy w dół; zanik boków poziomych przy ustalonym t. Zbieżność wzdłuż ciągu odróżniona od pełnej granicy. Wewnątrz pasa holomorficzność i jednostajny zanik na podpasie z DT-24.
- Domykanie: przy zaniku O(R^(-1-eta)) łuk zanika również dla t=0; kontur prawy ujemnie zorientowany. Przy O(1/R) oszacowanie Jordana z sin u >= 2u/pi daje C exp(at)/(2|t|R), nie obejmuje t=0. Rozkład na ułamki proste i residua przy biegunach wielokrotnych poprawne; przy różnicy stopni 1 odjęcie C/(s+p) daje różnicę stopni co najmniej 2 i wartość C/2 w zerze, a dolne oszacowanie modułu dowodzi braku zbieżności bezwzględnej.

## Przykłady
1. Biegun podwójny: transformata (s+p)^(-2), norma L¹ na pionowej prostej pi/(a+p).
2. Biegun prosty: dolne oszacowanie 1/(sqrt(2)*xi) na ogonie, brak bezwzględnej zbieżności.
3. Skok: średnia 1/2, bezpośrednio arctan(R/q)/pi; osobne półproste rozbieżne przez część urojoną.
4. Prostokąt: BV <=2, skoki w c,d, harmoniczne dolne oszacowanie całki z modułu transformaty.
5. BV bez Diniego: 1/log(1/u), wahanie 1, rozbieżność log log(1/epsilon), odzyskanie zera.
6. L²: dokładny błąd arctan(q/R)/(pi*q), granica R razy kwadrat błędu 1/pi.
7. Biegun prosty i podwójny: e^(-3t)/4 oraz e^(-t)(t/2-1/4); sprawdzenie przez transformację.
8. Trzy pasy: właściwe znaki residuów, wartości 0,-1/3,0 w zerze, trzy dokładne obszary zbieżności i bezpośrednie sprawdzenie transformat.
9. Opóźniona wykładnicza: jawnie dopisano a>-p, zachowane wzory; kontur zależy od t-h, wartość 1/2 w h. Pozostałe osiem bloków przykładów identyczne.

Trzy diagramy zgodne ze źródłem: pionowy odcinek w pasie, dodatnio zorientowany prostokąt, lewy półokrąg. 27 unikatowych etykiet, 29 ref, 6 atlasref, 15 dowodów, 9 przykładów, 79 wystąpień int ze wskazanym obszarem. Środowiska zrównoważone.

## Korekty
Zastąpiono angielskie integrand/integrator konkretnymi funkcjami K_R oraz h; doprecyzowano a>-p w przykładzie opóźnienia; poprawiono szyk „przy lokalnie ograniczonym wahaniu”. Bez zmian tez, wzorów, etykiet, odsyłaczy i rysunków. Nie dodano przykładów.

## Zależności
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex: f98dda3812c594d9ed423cae9899c85c06e1c9f1
- chapters/pl/distribution_theory/24-transformacja-laplacea.tex: 4ca5266db90c42893873bc17bd14dc7890e701c5

Bezpośrednio odczytano wszystkie sześć celów atlasref i potwierdzono ich zastosowanie. Ogólne wyniki z analizy (m.in. całkowanie Stieltjesa i twierdzenie o residuach) przyjęto jako wcześniejsze; nie audytowano ponownie ich źródeł.

**Stabilizacja ogólna 0/2.** Przegląd przykładów 9/9 wykonany, jeden przykład doprecyzowany — wymaga potwierdzenia po korekcie. CI i PDF otwarte. Nie uruchomiono CI ręcznie.
