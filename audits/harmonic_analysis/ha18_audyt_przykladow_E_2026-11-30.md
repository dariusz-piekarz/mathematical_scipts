# HA-18 — audyt przykładów E i dodanie jawnego jądra Bessela (30.11.2026)

Blob po zmianie: b0add98159aaba876406a447d5249fbb9f1bcbe1. Źródło nie miało formalnych środowisk przykładów, ale zawierało dwa obliczenia pełniące ich funkcję: przypadek równości w nieoznaczoności dla Gaussa oraz konstrukcję jądra Bessela i dokładnej normy splotu na Lp. Dodano formalne \`ex:ha-bessel-yukawa\`, aby pokazać jądro w szczególnym wymiarze.

- Gauss w dowodzie ostrej nierówności: sprawdzono rozdzielenie $f=e^{-\lambda x_j^2/2}g(x')$, przynależność do S przez seminormy, warunek $\partial_jf=-\lambda x_jf$, równość w obu nierównościach i ostrość stałej 1/2.
- Jądro Bessela dla d=3, α=2: sprawdzono podstawienie $u=r/(2\sqrt t)$, funkcję $J(r)$, różniczkowanie pod całką, równanie $J'=-J$, warunek początkowy $J(0)=\sqrt\pi/2$ i wynik $G_2(x)=e^{-|x|}/(4\pi|x|)$. Następnie bezpośrednio całkowano w sferycznych współrzędnych, otrzymując masę 1; współczynnik transformaty wynika z twierdzenia o jądrze Bessela.
- Tożsamość splotu: z twierdzenia o normie operatora uzyskuje się dokładną normę 1 na wszystkich Lp; nie twierdzimy, że norma osiąga się na Lp dla każdego p przez niezerową funkcję.

Uzupełnienie przykładu i rozpisanie całki Yukawa zapisano w źródle. Po ostatniej zmianie licznik czystych odczytów wynosi zero; konieczne dwa pełne czyste odczyty, sceptyczne potwierdzenie i wspólny CI/PDF.