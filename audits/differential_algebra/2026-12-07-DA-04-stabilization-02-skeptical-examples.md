# DA-04 — druga stabilizacja teorii i sceptyczny odbiór przykładów

2026-12-07. Aktualny blob bf0dd0d54eb63cb980365a2e8722c443555b3d1b, DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7, DA-03 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f. Wykorzystano AA-45 iteration_03, DA-04-repair oraz DA-04-stabilization-01-examples. Odczyt zmienionych fragmentów w kontekście hipotez i skutków, bez powtarzania historycznych dowodów.

## Druga stabilizacja (5 obszarów)
1. Wstęp: twierdzenie Liouville'a z DA-03 wymaga braku nowych stałych i współczynników z ciała stałych. Wstęp utrzymuje te warunki, zaś kryteria DA-04 zawężają bazę do C(x), z D=d/dx. Nie wprowadzono zależności od późniejszych rozdziałów.
2. Przeszkoda bieguna prostego: zmieniona uwaga dotyczy samego równania wymiernego, nie kryterium całkowalności z generatorem przestępnym. Dla h=s=1/x, r=1, s ma dokładnie biegun prosty w zerze, a r jest regularna. Nie ma sprzeczności z lematem, ponieważ h nie jest regularna. W przypadku r=1/x znika człon rzędu -2; jest to osobna ilustracja, nie próba wykazania biegunowości s=0. Nie narusza uwagi o nowych stałych dla Dt=t/x.
3. Zakres e^x/x: każde otwarte I w R bez zera zawiera zwykły punkt i leży po jednej stronie zera; nawet lokalna funkcja pierwotna elementarna dawałaby rozszerzenie ciała zarodków z C jako stałymi. Wymuszone równanie wymierne obowiązuje w całym C(x) dzięki injekcji do ciała zarodków. Zatem położenie zera poza I nie unieważnia przeszkody. Dla I w (0,1) lub (1,∞) log(I) jest otwartym przedziałem odpowiednio ujemnym lub dodatnim, więc podstawienie nie wychodzi poza dziedzinę.
4. Hiperwykładniczość y i 1/y: niezerowość jest własnością elementu ciała, a nie wartości funkcji w każdym punkcie. Oba elementy są algebraiczne; nie wolno zastosować argumentu o porównywaniu niezależnych potęg t. Osobny dowód eliptyczny korzysta z DA-01 (stałe rozszerzenia algebraicznego) i DA-03 (Liouville), nie z kryterium przestępnego generatora.
5. Uwaga o residuach: całkowite wykładniki Mq_nuj mogą być ujemne, co jest dozwolone dla u_j w K^×. Wniosek U_nu w C^× eliminuje dU_nu, bez potrzeby żądania rzeczywistości współczynników lub funkcji. Holomorficzność formy sama nie zapewnia jej zerowości. Zmiana tekstu zachowuje właściwą rolę argumentu.

## Sceptyczny odbiór przykładów (1+1)
- hyperexp-positive-controls: dopisany wzór jest dokładnie konsekwencją uprzednio sprawdzonego r=1/2, t=e^{x²}; C jest dowolną stałą. Dziedzina R, brak osobliwości, poprawny znak. Po usunięciu dopisanej frazy źródło przykładu identyczne z poprzednim. Nie przeliczano ponownie rachunków historycznych.
- sine-integral-dirichlet: po odwróceniu wyłącznie zmiany nazwy środowisko przykładu jest tekstowo identyczne. Definicja Si, przedłużenie w zerze, założenia różniczkowania i oszacowanie ogonów pozostają nienaruszone.
- Pozostałe trzy przykłady identyczne. Zachowano wcześniejszy odbiór AA-45; łącznie 5/5 przykładów merytorycznie przyjętych. Procedura 1+1 lokalnych zmian zakończona.

## Integralność i CI
12/12 środowisk proof identyczne z blobem przed korektami, 27 unikatowych etykiet, 33 odsyłacze do 17 istniejących celów, brak jawnego odwrotnego odsyłacza DA-01/03 -> DA-04. Manifest wskazuje 28665 bajtów i SHA256 2c28a2a96af724c5c829d0a6d3dd30fd42e9bda3a60ae9c7da25877c3061f01d. Rewizja źródłowa af688fb41c103c376223342bb1f9b0ac9ddee2e1: Algebra books validation 47926923591 success; Algebra split regression validation 47926923462 failure w kroku Run repository tool tests. Nie ustalono jeszcze konkretnego testu ani związku błędu z DA-04. PDF nie został wizualnie odebrany.

Druga stabilizacja zmienionej teorii PASS; sceptyczny odbiór przykładów PASS; TeX bez zmian. Pozostaje sceptyczny odbiór teorii (ostatni etap 2+1), uzgodnienie regresji, PDF i formalny zapis E3/DG-01. Globalny odbiór odrębnie.
