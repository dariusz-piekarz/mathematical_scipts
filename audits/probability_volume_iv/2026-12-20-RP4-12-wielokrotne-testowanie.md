# RP4-12 — porównanie procedur wielokrotnego testowania

Wykres przy przykładzie „Te same cztery testy, inny cel”. Źródło LaTeX bez zmian, blob 052d12577c69422a66cafe97239d5f3c844d6f3d. Baza 5f6ccbbe7b993bf0fbe5124e1905b2bdc9668e6c.

- **Rachunek:** Bonferroni stosuje poziomy próg \(\alpha/m\), Holm kończy przy pierwszym niespełnieniu nierówności \(p_{(i)}\le\alpha/(m-i+1)\), a BH bierze największe \(i\) spełniające \(p_{(i)}\le iq/m\) i odrzuca cały początkowy segment. Suwak wybiera tę samą wartość liczbową \(\alpha=q\) tylko na potrzeby porównania; nie utożsamia FWER z FDR. Wielokrotności jednej tysięcznej są porównywane przez całkowite iloczyny krzyżowe; równość z progiem jest uwzględniona.
- **Przykłady:** przy 5% wartości \(0{,}003,0{,}018,0{,}041,0{,}20\) dają odpowiednio \(1,1,2\) odrzucenia. W wariancie \(0{,}004,0{,}029,0{,}035,0{,}20\) BH daje trzy odrzucenia mimo niespełnienia własnego progu na drugiej pozycji; Holm zatrzymuje się na drugiej pozycji.
- **Kontrole:** oba przykłady i 40 poziomów porównane z formułami skorygowanych wartości p. Zgodność punktów z decyzjami i przypadek równości z progiem. Testy RP IV, rejestracji zasobów i kontraktu przeglądarkowego zakończone. Chromium 1024 i 412 px: jedna kotwica, przełączanie przykładów i poziomu, aktualizacja macierzy decyzji, zamknięcie ramki.
- Bez ponawiania PDF ani odbioru treści matematycznej. Licznik rejestrów po zmianie: 364.
