# RP4-09 — moc jednostronnego testu normalnego

Ilustracja przy twierdzeniu thm:normal-power, przed wnioskiem o liczebności. Źródło LaTeX bez zmian, blob 242fbed49d5dd59247978fa843c69a0c7919dc08. Baza 06a86c30623c63f4c8786f07ee36fa59737db16b.

- **Rachunek:** w jednostronnym teście średniej przy znanej wariancji statystyka standaryzowana względem \(\mu_0\) ma rozkład \(N(0,1)\) na granicy hipotezy zerowej oraz \(N(\sqrt n\,(\mu-\mu_0)/\sigma,1)\) pod wybraną alternatywą. Błąd I to prawy ogon przy \(\mu_0\), błąd II lewy ogon przy wybranej alternatywie. Zgodnie z oznaczeniami rozdziału \(\beta(\mu)\) oznacza moc; błąd II oznaczono \(1-\beta(\mu)\). Ogony obliczono numerycznie, nie z pola widocznego na ograniczonym obszarze wykresu.
- **Kontrole:** 441 kombinacji względem niezależnych funkcji NormalDist.inv_cdf i erfc; strona obu zacieniowanych ogonów i wysokość gęstości. Dla efektu standaryzowanego 0,3 i poziomu 5% liczebność 68 nie osiąga mocy 80%, a 69 ją osiąga, zgodnie z przykładem w rozdziale. Testy RP IV, rejestracji zasobów i kontraktu przeglądarkowego zaliczone. Chromium 1024 i 412 px: unikatowe osadzenie, zmiana efektu, liczebności i poziomu, aktualizacja progu i cieniowania, zamknięcie ramki.
- Bez ponawiania PDF ani odbioru treści matematycznej. Licznik rejestrów po zmianie: 363.
