# RP4-24 — skala kroku losowego Metropolisa

Wykres po przykładzie „Dwie propozycje i ich konsekwencje”. Źródło LaTeX bez zmian, blob e9fd639b185baab21c842793ccceb3bdceb13afe. Baza 6eed250794645843f3cd0f2cd9dfa51d88c7aad6.

- **Rachunek:** rozkład docelowy \(N(0,1)\); propozycja \(Y=X+sZ\) z \(Z\sim N(0,1)\) jest symetryczna. Akceptacja ma prawdopodobieństwo \(\min(1,\exp((X^2-Y^2)/2))\); przy odrzuceniu stan zostaje bez zmiany. Porównanie w skali logarytmicznej zapobiega problemom z wykładnikiem. Start jest losowaniem z \(N(0,1)\); zmiana skali korzysta z tych samych liczb pseudolosowych i tego samego startu.
- **Zakres:** panel trajektorii pokazuje pierwsze 320 kroków symulacji o 2048 przejściach. Częstość akceptacji używa wszystkich przejść, a empiryczna autokorelacja opóźnień 0–60 wszystkich stanów wraz z początkowym i wspólnej średniej. Ani akceptacja, ani autokorelacja jednej symulacji nie stanowią dowodu zbieżności lub uniwersalnej rekomendacji skali.
- **Kontrole:** odtworzono wszystkie decyzje akceptacji i autokorelacje dla dziesięciu skal niezależnym rachunkiem. Testy RP IV, rejestracji zasobów i kontraktu przeglądarkowego zakończone. Chromium 1024 i 412 px: jedna ramka, dziesięć położeń suwaka, aktualizacja decyzji i ACF, ten sam stan początkowy, zamknięcie ramki.
- Bez PDF i ponawiania odbioru treści matematycznej. Liczba wpisów w rejestrach wykresów po zmianie: 366.
