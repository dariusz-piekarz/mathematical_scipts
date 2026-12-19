# AT-36 — lokalny odbiór 5–6 i druga stabilizacja 7 (09.12.2026)

Odczyt aktualnego kandydata `sources/pl/algebraic_topology_candidate/36-kobordyzmy-zespolone-i-formalne-prawa-grupowe.tex`, blob a0d9552214e205ede4bf6e96e181f51efc2b0fa2. Rozliczenie zmian z f3da9c7fd74eede023e44ad6e388cea9513efa14 i raportu 02c; sekcje 1–4 zachowują poprzednie świadectwa.

## Lokalny odbiór sekcji 5–6
- Zmiana oznaczeń generatorów Lazarda na g_n i rozróżnienie od współczynników logarytmu: zgodność twierdzenia, komentarza i podstawienia w dowodzie wielomianowości.
- Konwencja przeciwnego grupoidu: odwrócenie strzałek odwraca porządek złożenia, nie zmienia zapisanej relacji równoważącej. Zgodność z konwencją źródła/celu w definicji algebroidu i w sekcji 7.
- Naturalność: specjalizacja współczynników zachowuje oba równania odwrotności, a jednoznaczność identyfikuje odwrotność po specjalizacji.
- Identyfikacja algebroidów: typy epsilon_MU, c_MU, Delta_MU zgodne; sprawdzenie na eta_L(L) uzupełnia sprawdzenia na b_n. Kojednostka wynika z jednostki mnożenia, sprzężenie zamienia jednostki, koprodukt zachowuje pierwszy czynnik i wstawia dwie jednostki. Relacja tensorowa zgodna z eta_R i eta_L. Brak nowego defektu R3/S3.

## Druga stabilizacja sekcji 7
- Kontekst lokalizacji: ustalone p, Z_(p) odróżnione od Z_p, teleskop odwraca każdą liczbę pierwszą różną od p dowolnie wiele razy; pi_k i iloczyn zgnieciony zachowują wskazaną granicę. Mnożenie wynika z lokalizacji jednostki. PASS.
- lem:at-mu-formal-log: formalna reguła łańcuchowa przez skończone obcięcia, d(0)=1, pochodna z łączności; całkowanie i jednoznaczność korzystają z odwracalności dodatnich liczb całkowitych. Racjonalizacja beztorsyjnej algebry jest injektywna. PASS.
- def:at-mu-p-typical i prop:at-mu-p-typical-log: moniczny wielomian daje wolność i injekcję także z dzielnikami zera; suma formalna jest skończona i naturalna. Po racjonalizacji suma potęg wynosi q lub 0; wykluczenie wykładników podzielnych przez q różne od p pozostawia dokładnie potęgi p. Brak dzielenia przez p w algebrze z torsją. PASS.
- fact:at-mu-hazewinkel: typizacja przez uniwersalne prawo L_(p), naturalność po specjalizacji, identyczność na uniwersalnym V przeniesiona przez injekcję do racjonalizacji; rekurencja Hazewinkela nie jest przedstawiona jako samodzielny dowód całkowitości. Stopnie zgodne: 2(p^i-1)+p^i 2(p^(n-i)-1)=2(p^n-1). PASS w lokalnym odczycie, zachowane wcześniejsze świadectwa źródeł zewnętrznych.
- prop:at-mu-p-idempotent: alpha_* klasyfikuje uniwersalne prawo p-typowe, beta_* typizację uniwersalnego prawa nad L_(p); alpha_* beta_*=id_V przez naturalność i uniwersalność. Obraz idempotentu i charakterystyka po racjonalizacji poprawne. PASS.
- fact:at-mu-bp i komentarze: realizacja widmowa przywołana odrębnie od konstrukcji algebraicznej; multiplikatywność przekroju wynika z alpha beta=id i e beta=beta; nie wnioskuje się E_infty. Współoperacje odróżnione od współczynników; odwrotny szereg sumowany względem F_L ma cel F_L, log_L po f^{-1}=log_R. Współczynnik T^(p^n) daje sumę po i+j=n, bez dzielenia przed racjonalizacją. PASS.
- def:at-mu-n-series i prop:at-mu-n-series: grupa abelowa na ideale szeregów o zerowej stałej, własności całkowitych wielokrotności i naturalność względem morfizmu; liniowy współczynnik n1_A także dla ujemnych n. PASS.
- lem:at-mu-height-leading: porównanie najniższego stopnia, skrócenie a w ciele, rozkład d=p^h e i współczynnik e niezerowy dla e>1. PASS.
- def:at-mu-height i prop:at-mu-height-invariant: zerowy szereg odrębnie, zanik liniowego współczynnika w charakterystyce p, sprzężenie przez odwracalny szereg daje a b^(1-p^h), rozszerzenie ciała zachowuje pierwszy niezerowy współczynnik. PASS.
- Kontekst chromatyczny: specjalizacja do ciał nie przypisuje wysokości całemu BP_*; wolność dla lewej jednostki i zamiana czynników zapewniają płaskość dla prawej. Nie ma twierdzenia o klasyfikacji nad dowolnym ciałem ani dowodu okresowości. PASS.

## Wynik
R3/S3 lokalnie bez nowego defektu. Brak zmian TeX. Statyczna kontrola całego źródła przez zliczenie sekcji, unikalnych etykiet i środowisk: 7/7 sekcji, 54/54 unikalne etykiety, 27 środowisk proof, stos begin/end pusty, brak niezgodności. Pierwsza stabilizacja 7/7 (z poprzedniego rozliczenia), druga stabilizacja 7/7 w rozliczeniu jednostkowym. Nie wykonywano CLI, CI, PDF ani świeżego odczytu zewnętrznych PDF, nie awansowano formalnych E3/DG-01/DK-01. Pełny przegląd archiwów pozostaje otwarty. Następnie sceptyczny odbiór teorii całego AT-36.
