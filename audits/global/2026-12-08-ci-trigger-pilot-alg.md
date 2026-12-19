# Pilotaż ograniczenia wyzwalaczy CI: ALG-15–24 i odbiór globalny

Data: 08.12.2026. Baza: c7da97988b7fac839322dce8ccdf3c991fbc1cb4. Status: kandydat, bez odbioru wykonawczego.

## Cel
Wykonać AGENTS.md §6 i §11: rozdzielić edycję, odbiór rozdziału i odbiór globalny. Zachować istniejące zadania, testy, artefakty, nazwy workflow, ręczne workflow_dispatch i historyczne dowody. Zmiany tylko w wyzwalaczach; nie zmieniać matematyki ani statusów.

## Zakres
- 10 workflow ALG-15–24: zwykłe zmiany rozdziałów nie wyzwalają kompilacji. Po odbiorze należy uruchomić właściwy istniejący workflow. Obecnie kompiluje on cały odpowiedni tom, nie izolowany rozdział; izolacja pozostaje osobnym zadaniem.
- Dwa workflow globalne ALG: uruchomienia na żądanie po globalnym audycie. Zachowane celowe wyzwalacze zmian zależności wspólnych, testów i resolvera.
- Manifesty ALG pozostają automatyczne jako lekka bramka; nie zmieniono ich.
- Pozostałe 196 workflow pozostawiono bez zmian, w tym ALG-00–14, aplikację i globalne standardy. Pełne oszczędności nie są jeszcze osiągnięte.

## Żądanie CI
Użyj workflow_dispatch na bieżącym refie albo, jeżeli klient nie obsługuje dispatch, zapisz lub zmień dokładnie jeden plik .github/ci-requests/<nazwa-workflow-bez-yml>.json na gałęzi biblioteka-matematyczna-iteracja-6. Przykład: .github/ci-requests/algebraic-geometry-ch24.json. Treść dokumentuje scope, reason i reviewed_sha (SHA źródła przed żądaniem); zmiana pliku uruchamia workflow na SHA pusha. To znacznik wyzwalacza, nie automatyczny dowód zgodności SHA ani matematycznego odbioru. Przed przyjęciem wyniku porównaj rzeczywisty head_sha przebiegu, wejścia kompilacji i zakres z wersją odebraną. Nie powtarzaj identycznego żądania, jeżeli istnieje ważny dowód. Żądania nie nadają statusów E3 ani DG-01.

## Bramki przed scaleniem
1. Porównanie wszystkich 12 plików z bazą: zmieniono wyłącznie blok push; zachowano zadania i workflow_dispatch.
2. Walidacja składni i semantyki GitHub Actions (np. actionlint).
3. Sprawdzenie wymagań ochrony gałęzi, dostępności sposobu wywołania, aktualnych zmian równoległych.
4. Próba pozytywna (żądanie konkretnego workflow) i negatywna (zwykła edycja/raport nie uruchamia tych workflow), oraz próba zmiany zależności wspólnej. Na gałęzi przygotowawczej produkcyjny filtr gałęzi celowo nie uruchamia tych prób; potrzebna kontrolowana walidacja przed przyjęciem migracji.
5. Odbiór rzeczywistej kompilacji i zachowanie wszystkich bramek. Nie uznawać pilota za wdrożony bez dowodów wykonawczych. Nie wyłączać zabezpieczeń w celu uzyskania PASS.

Następnie: pozostałe ALG, AT, DT, FA, ME, PDE i inne workflow; osobno ograniczyć szeroki zakres AA/TG/TR/LIE/DA oraz aplikacji. Uzupełnić izolowany kompilator rozdziału z kontekstem odsyłaczy i testy regresji routingu. Zmiany raportów i rejestrów nie powinny uruchamiać kosztownych zadań, lecz mają zachować lekką walidację danych.
