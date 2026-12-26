# AA-07 — integracja iloczynów wolnych (2026-12-06)

## Stan wejściowy i właściciele

Kanoniczny AA-07: `1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3`. Odbiór 2+1 dotychczasowego rozdziału w rejestrach z 05.12.2026. Szkic `c5f8993fc1ee112a19d76e49472ff0d80ebd5f8c`: dwa czyste odczyty i sceptyczny odbiór E3/DG-01 w `drafts/pl/abstract_algebra/PLAN_UZUPELNIEN_AA.md`. Zatwierdzony zakres to iloczyn wolny dowolnej rodziny grup. Nie otwierano wcześniejszych dowodów AA-07 ani nie dodawano nowych przykładów poza zatwierdzonym szkicem.

Przeszukano pełne teksty wszystkich 26 aktywnych rozdziałów AA z migawki 0c474f88617dce7ba2d5dd11eae63f39fdcfd16b według rdzeni nazw i nowych etykiet. Brak trafień. Porównano DG-05 (e1ef1364b070613912267ef40398eb7b70302935), DG-07 (856152c1bd0b74115cb442baf8f5ffeb8116ca70), KAT-06 (8dcb2d82d09e8f217d85ad7453b3533ff7076aa7), KAT-07 (274f99947ab1e12faeb254f33b192a7ae51c436b) i AT-04 (2e080724ae143e5f8b4e33b263ef2477f37d8011). Sprawdzono również archiwalne źródła DG-05, DG-07, teorii kategorii i topologii algebraicznej.

W DG-05 istnieje pełny dowód postaci normalnej i własności uniwersalnej dla dwóch czynników (prop:free-product-normal-5), z tym samym niezmiennikiem stosu. DG-07 odwołuje się do niego. AA-07 ustanawia ogólniejszą wersję dla dowolnej rodziny jako naturalnego właściciela teorii. KAT-06 pozostaje alternatywną konstrukcją przez prezentację. AT-04 używa postaci normalnej w van Kampenie. DG-05 i DG-07 pozostawiono bez zmian: później uzgodnić powtórzony dowód binarny i zachować historyczne etykiety oraz lokalną ciągłość. Nie wycofano żadnego istniejącego dowodu. Pełne przeszukanie pozostałych archiwów całej biblioteki pozostaje otwarte.

## Integracja

Włączono sekcję po prezentacjach grup, przed grafem warstw. Po usunięciu wstawionej sekcji odzyskujemy bajtowo identyczny stary rozdział; jej treść matematyczna jest identyczna z odebranym szkicem. Jedyna adaptacja: końcowy akapit tematyczny zawiera kwalifikowane odsyłacze KAT-06::def:koprodukt, DG-05::prop:free-product-normal-5, AT-04::thm:van-kampen, których cele odczytano. Nie są przesłankami dowodu. Brak cyklu logicznego w dodanym zakresie.

Nowy blob: `80e92d9218640b868fec364f02ed9ad75e878119`. SHA-256: 4d68067d7133a2d2daa4e759b5dee7475ccf50e87976a7ef9f5ce5f0855a92c2; 90605 bajtów. Wcześniejszy SHA-256 i długość zgodne z manifestem przed integracją. 85 unikatowych etykiet (79 + 6), 38 bloków proof (35 + 3), 8 jawnych przykładów (7 + 1), 72 wystąpienia lokalnych odsyłaczy, wszystkie rozwiązywalne; zagnieżdżenie środowisk poprawne. Zaktualizowano manifest, inwentaryzację, dwa rejestry audytowe i plan. Nie zmieniono kolejności rozdziałów. Dodano trzy regresje do testu AA-07 (kolejność etykiet, redukcje w S3*C3, powtórzone czynniki C2*C2*C3 i wartość w S3); ich wynik repozytoryjny oczekuje na CI. Wcześniejsze pomocnicze kontrole wykonano podczas stabilizacji szkicu, nie są wynikiem nowego CI.

Merytoryczny odbiór szkicu zachowany. Formalne E3/DG-01 na nowym blobie, CI/PDF oraz rewalidacja zależności kolejnych rozdziałów oczekują. Wcześniejszy audyt AA-05 po zmianie notacji pozostaje otwarty. Nie modyfikowano DG, AT, KAT ani kanonicznych AA-16–18. Globalny audyt całego AA po domknięciu uzgodnionych uzupełnień.

## Pierwszy odbiór techniczny i naprawa bramek (2026-12-06)

Run 47641075962: manifest PASS, 3730 testów, 1 niepowodzenie w przekrojowym teście AA-06/07/15/TR-01 (stary licznik etykiet 93 zamiast 99). Kompilacja pominięta. Run 47641075997: globalne bramki zależności i integralności PASS, suita narzędzi 5402 testy, 4 niepowodzenia: ten sam licznik i trzy wcześniejsze niepowodzenia DT/AF-24 poza zakresem. Run 47641075993: self-test PASS, 2 REVIEW dla niezmienionych fragmentów Banacha–Tarskiego, których identyfikatory zmieniły się z blobem. Run 47641076022: terminologia PASS.

Naprawiono ścisłe oczekiwane liczby w teście przekrojowym (93+6=99 etykiet, 42+5=47 lokalnych odsyłaczy); zachowano pozostałe asercje. Po indywidualnym odczycie wierszy 1039 i 1424 dodano dwa rozstrzygnięcia PASS w catalog/math_standards_reviews.json: oba użycia dotyczą uwzględnienia słowa pustego w rozkładzie, nie zanurzenia. Nie zmieniano źródła TeX ani bramek. Nowe CI oczekuje.

AA-05: ponowiony run 47636949345 zakończony sukcesem, w tym testy i kompilacja; wizualny odbiór PDF tej wersji nadal do przeprowadzenia. Formalne E3/DG-01 obu aktualnych wersji nadal otwarte.
