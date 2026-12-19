# AL — globalna spójność i kolejność rozdziałów (07.12.2026)

## Zakres i dowody
Źródła 27 rozdziałów z artefaktu AL/TS 16067182844, CI 47837064715. Zgodność 27/27 SHA-256 z manifestem na migawce 87228e290a5ab95da1a2ca7603bbb5d50741850f. Indeks globalny: artefakt 16069015773, CI 47837847345. Nie powtarzano audytów matematycznych 2+1 ani przykładów 1+1.

## Odsyłacze i zależności
Lokalna kontrola źródeł bez komentarzy: 944 etykiety, 742 wystąpienia zwykłych odsyłaczy, 37 atlasref, 86 skierowanych par rozdziałów dla zwykłych odsyłaczy. Brak powtórzonych etykiet i nierozwiązanych zwykłych celów. Jedyny cykl grafu zwykłych odsyłaczy: AL-08 → AL-10 → AL-08. W AL-08 wiersz 19 zapowiada przyszłą konstrukcję tensorową, jawnie bez zakładania jej istnienia; AL-10 wiersze 14,39 odwołują się do uprzednio zdefiniowanych odwzorowań wieloliniowych. Brak cyklu merytorycznego w tej parze. Globalny indeks 715 dokumentów, 17836 etykiet, zero braków i niejednoznacznych odsyłaczy, 1549 kwalifikowanych odsyłaczy czytelniczych, zero błędnych; wszystkie 27 LA bez braków. Wynik indeksu nie jest wynikiem całej suity aplikacji.

## Duplikaty
Porównano znormalizowane treści środowisk (bez etykiet, komentarzy i białych znaków, długość >60 znaków): 353 proof, 211 twierdzenie, 181 przyklad, 106 definicja, 55 wniosek, 10 lemat. Brak dokładnie powtórzonej treści środowiska pomiędzy rozdziałami. Jedyny identyczny tytuł nazwany w sprawdzanych środowiskach w różnych rozdziałach: „Operator diagonalizowalny” (AL-14 definicja, AL-21 wniosek o wymiarze komutantu) — różne wyniki, bez duplikatu. Kontrola dokładnych powtórzeń nie rozstrzyga wszystkich równoważności matematycznych formułowanych różnymi słowami.

## Rekomendacja kolejności
AL-26 (macierze dodatnie i rachunek blokowy) zależy przez zwykłe odsyłacze od 01,04,06,13,14,15. AL-27 (wartości własne i nierówności) od 01,02,03,04,06,07,12,13,14,15. Oba po AL-15; przeniesienie wcześniej nie jest zasadne bez reorganizacji przesłanek. Proponowana kolejność: 01–15 bez zmian, stare 26→16, 27→17, stare 16–25→18–27. Symulacja na grafie odsyłaczy nie dodaje odsyłaczy do przodu (pozostaje wyłącznie zapowiedź 08→10). Zachować etykiety semantyczne. W globalnym grafie artefaktu 23 krawędzie z innych skryptów do zbioru zmienianych numerów LA-16–27; przy migracji trzeba rozliczyć cele, identyfikatory, aliasy, rejestry, manifest, testy i numery w tekście. Nie renumerowano bez decyzji użytkownika. Globalny audyt zależności dowodowych poza grafem zwykłych odsyłaczy i pełna kontrola równoważności nie są jeszcze zakończone.
