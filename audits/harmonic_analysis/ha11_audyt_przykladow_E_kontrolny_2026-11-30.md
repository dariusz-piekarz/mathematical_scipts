# HA-11 — drugi czysty audyt przykładów E (30.11.2026)

Blob: c4cb692aa25f9ee8fd0fcd510b1fe6d3758cc833. Zależność normalizacji transformaty: DT-11 blob de51a58fcffac8c45f34049eb363265e9a770c55. Ponownie sprawdzono dwa przykłady.

- Brak skracania: po całkowaniu radialnym $\int_a^b dr/r=\log(b/a)$; symbol obciętego jądra jest ciągły przez L¹, zatem supremum istotne dominuje wartość w zerze. Norma operatora L² ma dolną granicę $|c|\log(b/a)$. Dla testu stałego w otoczeniu zera wyraz logarytmiczny diverguje, a zewnętrzna część jest niezależna od a.
- Projekcja pasmowa: funkcja $\chi_{[-b,b]}\widehat f$ jest w L¹∩L²; odwrócenie i zgodność transformacji dają całkę po paśmie. Fubini ma majorantę $2b|f|$ całkowalną, całka wykładnika to $2\sin(b(x-y))/(x-y)$ z granicą $2b$ na przekątnej. Czynniki $(2π)^{-1/2}$ występują dwukrotnie, dając dokładnie $1/π$.
- Tekst ciągły: nie znaleziono pominiętych rachunków, które tworzyłyby odrębny przykład.

Drugi czysty odczyt 2/3, bez zmian. Osobne potwierdzenie sceptyczne i wspólne CI/PDF nadal wymagane.