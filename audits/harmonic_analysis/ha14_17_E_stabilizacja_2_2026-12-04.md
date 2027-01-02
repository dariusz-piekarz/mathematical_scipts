# HA-14 i HA-17 — drugi czysty odczyt E (2026-12-04)

Źródła odczytano ponownie na blobach zgodnych z pierwszym audytem. Zakres przykładów i kontrprzykładów, nie pełne dowody rozdziałów.

## HA-14 — 665588aedda95a180703e6cffc05e0ece405ae6a
ex:dt-cz-homogeneous-lp: jednorodność k stopnia −d daje gradient stopnia −d−1 przez zróżnicowanie tożsamości skalowania. C¹ na zwartej sferze gwarantuje ograniczenie modułu i pochodnych; w d=1 na każdej półprostej funkcja jest stałą razy |z|^(−1). Dla jądra sprzężonego odbicie i sprzężenie zachowują oba oszacowania. Zerowa średnia jest hipotezą twierdzenia o ograniczoności L², a nie skutkiem oszacowania rozmiaru. Wyniki słabego typu i Lp stosują się w podanym zakresie.
rem:dt-cz-endpoints: dla nieujemnego testu o masie 1 i nośniku w kuli jednostkowej błąd T12 f−K12 ograniczony przez C|x|^(−d−1); po wyborze promienia R>2C/c_d dodatnie dolne ograniczenie na stożku daje całkę dr/r. Dla d=2 w przykładzie kwadratu na podsektorze π/6<θ<π/3 licznik ≥r²/4, mianownik ≤16r⁴, więc całka ≥(1/64π)·(π/6)·log(1/(4t)); warunek t<1/8 gwarantuje niepusty sektor. Ciągłość poza kwadratem zamienia wzrost punktowy w istotną nieograniczoność. Wygładzenia mają normę L∞≤1, a w ustalonym punkcie poza nośnikiem różnica całek jest ograniczona przez stałą razy normę L¹ różnicy danych. Nie wykryto nowej usterki.
Zarejestrowane zależności: HA-12 3b8bb463b893f29c303bc55f1ceb3b873984fcdb, HA-13 7a20667c25aef469f05b0ef871f84c6b2ce504a2, GMT-02 3cc5e673bc5ea8f56ccdfecd205765d024695342 — zgodne.

## HA-17 — 5a9aad823ffbae538709490286cb7a398e88768a
ex:ha-hls-not-strong-one: dla |x|≥2 odległość |x−y|≤3|x|/2; ujemny wykładnik α−d odwraca kierunek oszacowania. Dla q0=d/(d−α) potęga radialna (α−d)q0+d−1=−1, więc rozbieżność w nieskończoności mimo skończonej masy wskaźnika. ex:ha-hls-not-infty z następującym dowodem: p=d/α>1 daje βp=(p+1)/2>1 i 1−β>0. Całka p-tej potęgi po kuli to s_(d−1)/(βp−1). W dolnym ograniczeniu potencjału po pierścieniu 2|x|<|y|<e^(−1) ujemny wykładnik ponownie odwraca nierówność odległości; potęgi radialne redukują się do r^(−1). Podstawienie u=log(1/r) daje dokładnie [(log(1/(2|x|)))^(1−β)−1]/(1−β). Przebita kula o dostatecznie małym promieniu ma dodatnią miarę, więc nieograniczoność jest istotna. Dla x≠0 funkcja f lokalnie ograniczona w kuli B(x,|x|/2); poza nią jądro ograniczone, a f∈L¹ dzięki skończonej mierze nośnika i p>1. Rachunek zastosowania Sobolewa: u(x) jako całka po promieniu, uśrednienie po sferze daje jądro |x−y|^(1−d), HLS stosuje się dla d≥2 i 1<p<d. Nie wykryto nowej usterki.
Zarejestrowana zależność HA-09 cad5a881e44603fe4c694d84369b513b0b6e5d03 — zgodna.

Wynik: drugi czysty odczyt E dla obu rozdziałów; bez zmian TeX. Pozostaje sceptyczne potwierdzenie i odbiór techniczny. Nie przyznano E3.
