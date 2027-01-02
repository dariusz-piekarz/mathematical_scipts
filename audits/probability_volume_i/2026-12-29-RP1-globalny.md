# RP1 — integracja i audyt spójności

Wstęp oraz 21 rozdziałów: 589 jednostek formalnych, 257 środowisk dowodu, 198 przykładów/kontrprzykładów. 536/536 odsyłaczy Reader (405 wewnętrznych, 131 zewnętrznych, 35 właścicieli), 419/419 fizycznych odsyłaczy LaTeX (14 międzytomowych, chronionych warunkami istnienia AUX). 130 unikatowych etykiet.

Aktywacja RP1-16–21 zachowuje identyczne bloby odebrane w raportach rozdziałowych. P1-10, P1-12 i P1-15 otrzymały wyłącznie następujące odsyłacze zapowiadające późniejsze rozdziały; nie są zależnościami dowodowymi. Rewalidacja delty DG-01/E3/S3/R3: poprawne cele, brak zmiany dowodów i numeracji.

- RP1-10: `1bc7b012beaf5639cc1b932a56f499b678f8276b` → `c8880ae5824fe7e53288df9a2675bb84afa6b528`, Jednoczesną konstrukcję regularnych rozkładów warunkowych dla rodziny zdarzeń przedstawimy w rozdziale~\ref{ch:probability-kernels}.
- RP1-12: `d54a5b17f015ca2d62b1c3ab82756ceba435aa57` → `c953802d5a1e8596bda68f7b4296b31aa3f86076`, miarą probabilistyczną w $A$ (rozdział~\ref{ch:probability-kernels}). Przy czasie ciągłym
- RP1-15: `5ff5034b1633cbf4efe7a2cb12e4aeffd7ba4c42` → `d5e8bf6b64481f6ea5e229518c02581f7f6766d3`, udowodnimy w rozdziale~\ref{ch:tail-events-series}.

Każdy rozdział ma odrębny wcześniejszy odbiór; wstęp osobny. Zakres statystyki i procesów ciągłych pozostaje w tomach II–IV. Odbiór produkcyjny PDF/CI pozostaje do wykonania.

## Delta składu po pierwszym CI

Pierwszy przebieg 52475113935 wygenerował 269 stron, ale bramka odnotowała 3 przepełnione pola oraz powtórzony cel page.1. PDF nie został wydany.
- RP1-07: podział długiej nierówności całkowej na trzy wiersze z zachowaniem wszystkich składników; `6cee52467041a949ffeca457020f37730c63843f` → `cbb20fa4693b850523602ec808a320b29bb0bd09`. Odbiór zmienionego fragmentu: M/DG-01/E3/S3/R3 bez zmiany matematyki.
- RP1-09: przeniesienie identyczności dla reszty funkcji charakterystycznej do wzoru wydzielonego; `d03d48f70daea658df738c4d6dd8101068a18b45` → `c3b22b4b9acbb53b4cc8f2c2559cb32a31a470a2`. Odbiór zmienionego fragmentu: M/DG-01/E3/S3/R3 bez zmiany matematyki.
- RP1-10: wydzielenie trójki definiującej przestrzeń probabilistyczną; `c8880ae5824fe7e53288df9a2675bb84afa6b528` → `eca85f95bdfbb5c44ff715cc52a9a05f1b193a9e`. Odbiór zmienionego fragmentu: M/DG-01/E3/S3/R3 bez zmiany matematyki.
- W masterze wyłączono kotwiczenie strony tytułowej i przywrócono je po niej. 536/536 Reader i 419/419 fizycznych odsyłaczy nadal poprawne.

## Delta bramek standardów i routingu

- RP1-02: nagłówek „Zasada włączeń i wyłączeń dla prawdopodobieństw” (nie chodzi o zanurzenie). `179c5e4e7e5e5607f9b7e266464be105d3ba932a` → `c9944675d157910b303ecfcd7b48077ca4413f31`. Jedyna zmiana terminologiczna; dowód bez zmian.
- Test globalny P1 przypisano jawnie do zakresu referencyjnego P1; nie jest wejściem PDF innych tomów. Poprzednie awarie routera wynikały z niezarejestrowanego testu, nie z kompilacji innych tomów.

## Delta po oględzinach PDF

W PDF po naprawie składu stwierdzono trzy strony końcowe o 2, 5 i 4 wierszach (06, 16, 21).
- RP1-06: rozszerzono kolumny tabeli modeli w granicach pola tekstowego; `7857893919e4efcacc444f42432edae2aba502ee` → `9bbe6c82672ad239c9fa75da4fc2f2d9efc8b1dc`. Wszystkie twierdzenia, dowody, przykłady, etykiety i odsyłacze bez zmian. Lokalny odbiór delty DG-01/E3/S3/R3.
- RP1-16: scalono powtarzające się podsumowanie z wprowadzeniem, zachowując rozróżnienie dezintegracji i konstrukcji praw trajektorii; `d1e37cb6788c964e0fd7c4b02439eab5663d0d94` → `6fd0bc139906b9b5caef018941adcc3cf5b7f223`. Wszystkie twierdzenia, dowody, przykłady, etykiety i odsyłacze bez zmian. Lokalny odbiór delty DG-01/E3/S3/R3.
- RP1-21: scalono powtarzające się podsumowanie z wprowadzeniem, zachowując rozróżnienie praw wielkich liczb, CTG/LIL i skali wykładniczej; `f7f5082b4712e323ac3cabaa8d0eacf8d5ebf508` → `e9f0e1cb9fb4c19655631e261da6b332d01ee050`. Wszystkie twierdzenia, dowody, przykłady, etykiety i odsyłacze bez zmian. Lokalny odbiór delty DG-01/E3/S3/R3.
