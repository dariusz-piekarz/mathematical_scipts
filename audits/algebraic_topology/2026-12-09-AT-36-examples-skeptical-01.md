# AT-36 — sceptyczny odbiór przykładów (09.12.2026)

Odczyt wszystkich 8 przykładów na blobie f1f91f41d38f88d49405592c875fcd230cfa8ec4 zgodnym z examples-stabilization-01. Rachunków zweryfikowanych wcześniej nie powtarzano. Zbadano hipotezy, logikę, przypadki brzegowe, typy obiektów i adekwatność odsyłaczy.

| Etykieta | R3 | S3 | Sceptyczny odczyt |
|---|---|---|---|
| ex:at-mu-circle-normal | PASS | PASS | Zanurzenie okręgu ma parzysty kowymiar, nie zakłada struktury zespolonej na stycznej. Przeszkoda orientowalności nie twierdzi, że orientowalność wystarcza. Argument z nakryciem RP² działa dla każdej orientacji S². |
| ex:at-mu-signed-points | PASS | PASS | Rozróżniono strukturę normalną i orientację otoczenia, sprzężenie jest liniowe zespolenie między różnymi strukturami. Wniosek nie zakłada jeszcze obliczenia MU_0; przypadek pusty i addytywność uzasadnione. |
| ex:at-mu-projective-product | PASS | PASS | Zastosowano twierdzenie dla skończonych CW i orientowanego widma; stopnie oraz relacje są właściwe, znak znika dla parzystych klas, nie wymaga odwracalności 2. |
| ex:at-mu-additive-multiplicative | PASS | PASS | Łączność to tożsamość w pierścieniu formalnym; odwrotność 1+T istnieje także nad pierścieniami z torsją i dzielnikami zera. Nie utożsamia się prawa z funkcją analityczną. |
| ex:at-mu-lazard-low-degrees | PASS | PASS | Właściwa kategoria homomorfizmów bez gradacji, różne specjalizacje, grupy wolne i monomiany wynikają z twierdzenia, brak nieuprawnionej identyfikacji generatorów geometrycznych. |
| ex:at-mu-transport-calculation | PASS | naprawa S3 | Opis specjalizacji tensora podawał obrazy generatorów, ale nie nazywał jawnie homomorfizmu ani jego dziedziny i przeciwdziedziny; uzupełniono mapy φ,ψ:W→A, zgodność φη_R=ψη_L, χ:W⊗_L W→A i jej regułę, struktury obu czynników. Nie zmieniono rachunku ani konwencji. |
| ex:at-mu-hazewinkel-first | PASS | PASS | Dzielenie wyłącznie w racjonalizacji; wyjaśniono, dlaczego nie wolno przenosić tej operacji do F_p. Nie twierdzi się, że całe prawo wymaga odwrócenia p. |
| ex:at-mu-height-basic | PASS | PASS | Założono ciało charakterystyki p, uwzględniono p=2, wysokość nieskończoną i rozszerzenia ciała. Z niezmienniczości wynika nieizomorficzność, a nie klasyfikacja praw według wysokości. |

## Zmiana
Commit 8a63fb84d0faa7d8e8c6e7d46533c6a986d5c9c0, aktualny blob 9302090e2951f2a7d37df6cb558a4282f81467b0. Po ponownym pobraniu potwierdzono, że zmienił się wyłącznie przykład 6, teoria i pozostałe 7 przykładów identyczne znakowo. Nowy fragment odczytano lokalnie: reprezentowalność trójek daje φ,ψ, zgodność jednostek wynika z tego samego prawa G; tensor z η_R na pierwszej i η_L na drugiej kopii ma właściwą regułę χ; wszystkie nowe odsyłacze mają istniejące wcześniejsze cele. Lokalny pierwszy czysty odczyt poprawionego fragmentu R3/S3 PASS. Odrębny końcowy sceptyczny odbiór zmienionego przykładu pozostaje otwarty (nie ma jeszcze formalnego E3, więc nie stosujemy wyjątku dla odebranych E3/DG-01). Pozostałe 7/8 odebrane 1+1. Nie powtarzać rachunku ani siedmiu przykładów.

62 unikalne etykiety, 27 proof, 8 przykładów, poprawne begin/end i lokalne cele odsyłaczy. Teoria 2+1 bez zmian. Pełny skan archiwów i rozliczenie pokrycia DK-01 pozostają otwarte. Bez formalnych awansów, CI/PDF i aktywacji.
