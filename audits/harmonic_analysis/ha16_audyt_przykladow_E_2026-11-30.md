# HA-16 — audyt przykładów E i dodanie przykładu ciepła (30.11.2026)

Blob po uzupełnieniu: 31d2e230fd39d5ff97fbb0d24167d170feed2e43. W pierwotnej wersji nie było formalnych przykładów. Dodano \`ex:ha-heat-gaussian\`, ponieważ rozdział przedstawia twierdzenie o wygładzaniu przez półgrupę ciepła, a jego zastosowanie warto zobaczyć na konkretnej funkcji.

Sprawdzono:
- unitarne transformaty Gaussa $f_a$ i $p_t$ oraz współczynnik $(2\pi)^{-d/2}$;
- czynnik $(2\pi)^{d/2}$ w twierdzeniu o transformacie splotu i identyfikację mnożnika $e^{-t|\xi|^2}$;
- wzór $E_tf_a=(a/(a+t))^{d/2}\exp(-|x|^2/(4(a+t)))$;
- normę $L^p$ i stosunek norm $(a/(a+t))^{d(1-1/p)/2}$, w tym końce p=1 i p=∞;
- jawny wzór na pochodną przestrzenną.

Przykład jest zgodny z twierdzeniem o wygładzaniu, pokazuje zachowanie masy w L1 i ścisłe zmniejszanie normy dla p>1. Nie stwierdzono potrzeby dalszej korekty. Po zmianie źródła wymagane dwa czyste odczyty, sceptyczne potwierdzenie i wspólny CI/PDF.