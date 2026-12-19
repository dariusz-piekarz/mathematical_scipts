# Rozdział 18 — audyt naprawczy, 08.12.2026

Zakres: wszystkie sześć sekcji szkicu `drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex`. Blob wejściowy a0f28d48260b08496a4557bfa127f46de47ff2bc; blob po korektach 345bb948899fe7f5afeb6530775abd174b14824d, commit b862c3a6b235669928083c6e9316893e6538e289. Odczyt naprawczy, nie czysta stabilizacja.

| Sekcja | Kontrola i rozstrzygnięcie |
|---|---|
| 1 | Własność uniwersalna: jądro homomorfizmu zawiera generatory ideału, przejście do ilorazu i jednoznaczność poprawne. Dodano argument właściwości ideału przez rzut na stopień zero. Doprecyzowano zgodność skalarów przy odpowiedniości modułów i sprawdzono K-liniowość operatorów. |
| 2 | Baza słów: odsyłacz do wielokrotnej własności uniwersalnej AL-10, w tym dla nieskończonej bazy; doprecyzowano dobrze ufundowaną indukcję. Redukcja odwróconej pary zmniejsza inwersje, składnik nawiasowy długość. Rozłączne redukcje komutują; dla trzech liter różnica dwóch dróg wynosi po normalizacji minus sumę Jacobiego. Sprawdzono znaki wszystkich sześciu wyrazów, przypadki równych indeksów i charakterystykę 2 (alternowanie). N zeruje ideał dzięki liniowości, więc uporządkowane słowa są niezależne. Wniosek o injektywności i przypadek zerowy poprawne. |
| 3 | Filtracja: iloczyn klas nie zależy od reprezentantów, także gdy p=0 lub q=0; rozpisano dwuliniowe przedłużenie, łączność i jedynkę. Izomorfizm kanoniczny z algebrą symetryczną: porównanie baz na każdym stopniu, przy bazie nieskończonej użycie rzutu na skończony nośnik i własności uniwersalnej. |
| 4 | Dwa przykłady: abelowy — równość ideałów, dopisano zachowanie mnożenia dla odwzorowania wielomianów; Heisenberg — sprawdzono kolejno yx²=x²y−2xz i y²x²=x²y²−4xyz+2z², komutację z i stopnie 4,3,2. Rachunki zweryfikowano ręcznie w tym odczycie, bez odrębnych testów symbolicznych. Przypadek zerowy i nieprzemienność Heisenberga uzasadnione. |
| 5 | U(h)→U(g) jest zanurzeniem przez podrodzinę bazy PBW, wolność prawego modułu wynika z jednoznacznego grupowania słów. Dopisano zgodność skalarów i addytywność indukowanego działania oraz liniowość izomorfizmu sumy prostej. Sprawdzono zbilansowanie obu konstrukcji i odwrotność odwzorowań. Własność uniwersalna indukcji: przedłużenie uf(m), dobrze określone, zgodne z działaniem i jednoznaczne. Przypadki h=0, h=g, M=0 nie wymagają dodatkowych hipotez. |
| 6 | Moduł jednowymiarowy: dobrze określone działanie dzięki rozkładowi prostemu i zerowaniu nawiasu. Dwa homomorfizmy między konstrukcjami Verma zachowują generatory; sprawdzono warunki twierdzeń 06, 12 i indukcji. Dopisano definicję wagi i argument, że odpowiednie podrodziny bazy PBW rozpinają całe przestrzenie wagowe, nie tylko są niezależne. Skończoność liczby rozkładów wynika z wysokości; uwzględniono beta poza kratą wag. |

Weryfikacja rachunkowa przykładów: 2/2 w zakresie powyższych danych i metod. Dalszy odczyt ma wykorzystywać te rachunki, o ile przykład i jego zależności pozostają niezmienione; nie oznacza to czystego odbioru E3 1+1. W teorii nie zaliczono żadnej stabilizacji, ponieważ wprowadzano korekty.

Kontrola statyczna po korektach: 6 sekcji, 9 dowodów, 2 przykładów, 15 etykiet, 25/25 różnych celów odsyłaczy znalezionych w odczytanych źródłach, 0 lokalnych duplikatów etykiet, 0 błędów zagnieżdżenia środowisk.

## Bloby zależności
- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 98ad29e456a50565615d318245de4735151ca760
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b65d87c07483a37724a0d43bec925a797496cb0f
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb
- `chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex`: c9685c4eb2db414904ff47174ca616fe0172ea20
- `chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex`: 02c558c6f468eb4b15291f7868cfd64b7b8b5bed
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f
- `chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex`: ff1ca39cbd4b715c610635abe9ed8768206656d4
- `chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex`: be03b5ffdaef6e8833da46e147799df82b0c322c

## Otwarte
- Pierwsza i druga stabilizacja teorii, sceptyczny odbiór oraz czysty i sceptyczny odczyt przykładów.
- Importy etykiet AL i AA, integracja, manifest, CI oraz kontrola PDF. Nie uruchomiono pełnego walidatora ani kompilacji szkicu.
- Formalne E3 i DG-01 nie zostały nadane; aktywne rozdziały 01–17 i ich rejestry niezmienione. Następny krok: pierwszy czysty odczyt wszystkich sześciu sekcji.
