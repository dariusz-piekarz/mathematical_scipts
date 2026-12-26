# AZ1-48 — przygotowanie rozszerzenia o twierdzenie o liczbach pierwszych

17.12.2026. Przywrócony zakres docelowy 50 rozdziałów, AZ1-40–46 według planu na 0256964bf466e8b37a37d0587e60423d4d2783da. Aktualna baza 0cec6c3794c3f5a92c8a67ee519bdb9d3de48b87. Aktywny AZ1-48 4243185a48ab1836fd493dd08ea35715b680f5a4 zachowany; materiał przygotowano w drafts/pl/complex_analysis_i/48-rozszerzenie-twierdzenie-o-liczbach-pierwszych.tex, blob 0aabe5285f3acb10ae377c920b3e27bebcbafbe6, do włączenia po odbiorze. Nie modyfikowano produkcyjnych źródeł ani rejestrów (obecny zakres 43).

## Rozpoznanie i przygotowanie

- Obecny AZ1-48 zawiera iloczyn Eulera, przedłużenie, równanie funkcyjne i zera trywialne; końcowe zdania dotychczas wyłączały zastosowania arytmetyczne. Wznowienie wykorzystuje te wyniki i wcześniejszy odbiór techniczny 49923552276, nie otwiera ponownie dziewięciu dowodów.
- Kwerenda nazw i indeksu kodu GitHub (twierdzenie o liczbach pierwszych, Newman, von Mangoldt) nie wykazała istniejącego właściciela; lokalny odczyt 43 rozdziałów AZ I nie wykazał konkurencyjnego dowodu. Kwerenda indeksu nie jest pełnym skanem historii ani wszystkich źródeł archiwalnych; rozliczyć dokładne zależności i pozostałe trafienia przed aktywacją. AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe i AZ1-16 d1a4fdb4883d3250f72366190751fe294fb2c04e sprawdzono względem przypiętych źródeł b1718bc71ce3376b95ba094679c52d8df65b04cc; ponownie potwierdzić bloby na wejściu odbioru.
- Nowa metoda: logarytm iloczynu Eulera, nieujemny wielomian trygonometryczny i brak zer na Re s=1; analityczny lemat Tauberowski Newmana z dokładnym konturem; oszacowania Czebyszewa; transformata Laplace'a i monotoniczność, przejście psi -> theta -> pi. Bez hipotezy Riemanna, bez użycia twierdzenia o liczbach pierwszych w lemacie pomocniczym.
- W interpolacji OP-21 (blob 914b21362f0cc1b3822691baf806bf04dae1104e) zawiera thm:op21-pick, cor:op21-singular-pick i dwa przykłady; rozliczyć analityczny dowód Schura i parametryzację jako odrębną metodę, zachować istniejące dowody operatorowe.

Statyka dopisku: 5 nowych unikatowych etykiet, 8/8 lokalnych ref rozwiązywalnych na złożonym źródle, stos środowisk zbilansowany; pięć dowodów. Nie uruchomiono CI/PDF ani resolvera, nie przeprowadzono jeszcze audytów naprawczego, E3/DG-01, S3/R3. Nie jest to formalne PASS.

Następny krok: pojedynczy audyt naprawczy wszystkich nowych jednostek; sprawdzić hipotezy, parametry całek, orientację konturów, przejścia graniczne i brzeg Re s=1. Uzgodnić bieżący stan równoległej pracy nad wykresami przed zmianą aktywnego źródła.
