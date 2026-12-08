# DA-04 — pierwsza stabilizacja korekt i pierwszy odbiór przykładów

2026-12-07. Źródło bf0dd0d54eb63cb980365a2e8722c443555b3d1b; DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7; DA-03 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f. Wykorzystano historyczny odbiór AA-45 i DA-04-repair. Ponowne porównanie z blobem 88ead81ea03cb01a39ee35bd28973d10f75d87b4: 12/12 środowisk proof, 27/27 etykiet i 33/33 wystąpień odsyłaczy identyczne.

## Pierwsza stabilizacja zmienionego zakresu
1. Wstęp i komentarz: rzeczywistymi poprzednikami są DA-01 i DA-03, a twierdzenie Liouville'a w DA-03 dotyczy dokładnie rozszerzeń elementarnych bez nowych stałych. Neutralna zapowiedź klasycznych przykładów obejmuje zarówno przeszkody wykładnicze, jak i algebraiczną.
2. Uwaga o regularności h: w C(x), przy r=1, h=s=1/x, r'=0 i hr=1/x=s. Punkt a=0 jest biegunem prostym s oraz h, czyli odpada dokładnie hipoteza regularności h. Dla r=1/x zachodzi r'=-1/x² i hr=1/x², co ilustruje mechanizm kasowania, ale nie jest samo w sobie kontrprzykładem z biegunem prostym s. Oba przykłady pełnią różne role.
3. Dziedzina exp(x)/x: każdy niepusty otwarty przedział rzeczywisty z dziedziny funkcji leży w jednej z dwóch składowych R\{0}. Tożsamość w C(x) wymuszona przez kryterium hiperwykładnicze obowiązuje jako tożsamość funkcji wymiernych, nawet gdy przedział nie zawiera zera. Warunki h=1 i s=1/x spełniają lemat w a=0. Podstawienie x=exp(u) dla logarytmu całkowego zachowuje rozpatrywane dziedziny.
4. Wstęp do całki eliptycznej po migracji: 2yDy=-4x³, zatem Dy/y=-2x³/(1-x⁴), a D(1/y)/(1/y)=2x³/(1-x⁴). Oba elementy są hiperwykładnicze, lecz algebraiczne, więc kryterium zakładające przestępność generatora nie ma zastosowania.
5. Uwaga o residuach: U_nu jest iloczynem całkowitych potęg elementów K^×; brak biegunów wymusza U_nu w C^×, niekoniecznie w R. Usunięcie słowa „rzeczywiste” jest poprawne. Niezależność nad Q dotyczy wybranej bazy rozpiętości współczynników, nie dowolnej listy c_j; główny dowód zachowuje to rozróżnienie.

## Pierwszy audyt przykładów (E3, etap 1+1)
- aa:prz:hyperexp-positive-controls: dopisany wzór (1/2)exp(x²)+C ma pochodną x exp(x²), gdyż pochodna exp(x²) to 2x exp(x²). Zgadza się z r=1/2 i h=2x. Funkcja pierwotna istnieje na całej R. Pozostałe rachunki zachowano.
- aa:prz:sine-integral-dirichlet: zmiana nazwy na sinus całkowy jest zgodna z definicją Si(x)=całka od 0 do x z sin(u)/u; rachunki, założenia i granice nietknięte.
- Trzy pozostałe przykłady identyczne tekstowo. Nie ponawiano rachunków historycznych.

## Integralność
9 sekcji, 12 dowodów, 5 przykładów, 3 uwagi, 27 etykiet, 33 odsyłacze do 17 celów. Zero brakujących celów; brak jawnego odsyłacza DA-01/03 do DA-04. Manifest zawiera właściwy zapis z commitu af688fb41c103c376223342bb1f9b0ac9ddee2e1. Pierwsza stabilizacja i pierwszy odbiór zmienionego przykładu: PASS bez zmian TeX. Druga stabilizacja, sceptyczny odbiór, aktualne CI/PDF i formalne E3/DG-01 pozostają otwarte. Globalny audyt zależności niejawnych osobno.
