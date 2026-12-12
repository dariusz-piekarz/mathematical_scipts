# DA-09 — pierwsza stabilizacja i audyt uzupełnionego przykładu

2026-12-08. Źródło cd7f029141563e040410b8cc56381a50992a7047, manifest 635884716759de4878b5afdc6113d9d45cb7ea811b7b1ac74ec6b6a0eedb7467, 24218 B. Zależności DA-05 2260abeb4b78e216e70a178743204965bd02cc3a, DA-06 dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a, DA-07 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed, DA-08 177f830939264ee79f6dbcace3767b20d3b170c9. Źródła zgodne z odbiorami. Zachowano trzy niezmienione dowody i cztery niezmienione przykłady z historycznego AA-50, raporty I–VIII.

## Zmieniony zakres teoretyczny
1. Wronskian dla układu fundamentalnego z'=v, v'=qz jest stały z uwagi na zerowy ślad macierzy układu; automorfizmy PV ustalają stałe, więc działanie ma wyznacznik 1. Projektywny obraz (w terminologii polskiej: obraz rzutowy) klasyfikowany jako A4, S4, A5; n=4,6,12 to wystarczające stopnie poszukiwanego rozwiązania, nie wszystkie możliwe stopnie. Klasyfikacja i listy lokalne nadal są cytowane.
2. Przy q=0 r=0, z=1; nie jest to przypadek prymitywny. Po wykluczeniu pierwszych dwóch gałęzi dodatni wynik algorytmu wraz z klasyfikacją DA-06 identyfikuje trzeci przypadek. Bez tego założenia daje tylko algebraiczne rozwiązanie Riccatiego. Negatywny wynik wszystkich trzech gałęzi wyklucza liouvillowskość.
3. Efektywny model DA-06,07 obejmuje dokładne działania i test równości, faktoryzację potrzebnych wielomianów po dołączeniu algebraicznych stałych, test nieujemnej całkowitości. Zastosowanie testu do h i -h rozpoznaje całkowitość ze znakiem. Stopień d jest konkretną liczbą, P moniczny; przy d=0 P=1. Redukcja mianownika potencjału i rzędy biegunów gwarantują wielomianowość S²q i Sθ. Rekurencja liniowa w P daje skończony układ afiniczny nad efektywnym ciałem; zgodność nad rozszerzeniem do C jest równoważna zgodności nad tym ciałem przez eliminację Gaussa. Dowody transportu i odzyskania pierwiastka z nierozkładalnego czynnika niezmienione.
4. Odzyskanie zarodka: F ma stopień n>0, współczynnik wiodący -S^nP≠0. Algorytm Euklidesa w efektywnym ciele funkcji wymiernych wystarcza do gcd(F,F_T). W charakterystyce 0 po podzieleniu i unormowaniu G ma dokładnie różne czynniki F, także po rozszerzeniu stałych do C, i niezerowy wyróżnik. G jest moniczny, więc specjalizacja w punkcie regularności zachowuje stopień. Bieguny q, współczynników G oraz zera i bieguny wyróżnika tworzą skończony zbiór; test kolejnych liczb całkowitych kończy się. Wyróżnik można obliczyć przez resultant, bez faktoryzacji nad C(x). Pierwiastek w0 istnieje w skończonym efektywnym rozszerzeniu współczynników, jest prosty; holomorficzne twierdzenie o funkcji uwikłanej daje zarodek w. Ponieważ F i G mają te same czynniki, w jest pierwiastkiem F w ciele zarodków. Lemat o pierwiastkach daje równanie Riccatiego. Wystarcza reprezentacja (G,x0,w0); nie zakładamy efektywnego rozkładu nad całym C(x).
5. Na dysku z holomorficznym w funkcja pierwotna R istnieje, a z=exp(R) spełnia z'/z=w i z''=qz. Wieża K⊂K(w)⊂K(w,z) jest różniczkowa, pierwszy krok algebraiczny, drugi wykładniczy. Wszystkie ciała mają stałe C, jako podciała zarodków meromorficznych zawierające C. Zgodność z DA-05. Wystarcza konstrukcja lokalna; nie wymaga globalnej jednowartościowości.

Pierwsza stabilizacja zmienionego dowodu 1/1 i obszarów integracji 5/5 PASS.

## Audyt przykładu n=6,12
Dla S=x²-x mamy S'=2x-1. Składnik -SP_i' wnosi j c_{i,j} -(j-1)c_{i,j-1}; składnik ((n-i)S'-Sθ)P_i wnosi (-(n-i)-A0)c_{i,j}+(2(n-i)-A1)c_{i,j-1}. Ostatni składnik jest splotem z B0,B1,B2. To dokładnie nowa rekurencja współczynnikowa. Ograniczenie stopnia n-i wynika indukcyjnie, gdyż pierwszy i drugi składnik podnoszą stopień najwyżej o 1, trzeci najwyżej o 2, a P_{i+1} ma stopień najwyżej n-i-1. Dla i=n ostatni składnik znika.

Wykonano niezależny rachunek Python/Fraction:
```python
from fractions import Fraction as Q
for n,A1,A0,B2,B1 in [
    (6,Q(7,2),Q(-3,2),Q(-15,64),Q(115,576)),
    (12,Q(7),Q(-3),Q(-6,25),Q(739,3600))]:
    B0=Q(-3,16)
    c={n+1:{},n:{0:Q(-1)}}
    for i in range(n,-1,-1):
        a,b=c[i],c[i+1]
        c[i-1]={j:(j-n+i-A0)*a.get(j,0)
          +(2*(n-i)-A1-j+1)*a.get(j-1,0)
          -(n-i)*(i+1)*(B0*b.get(j,0)+B1*b.get(j-1,0)+B2*b.get(j-2,0))
          for j in range(n-i+2)}
    assert all(v==0 for v in c[-1].values())
    print(n,c[n-1],c[n-2],c[-1])
```
n=6: P5=-3/2+7x/2, P4=-15/8+835x/96-325x²/32. n=12: P11=-3+7x, P10=-33/4+11539x/300-1122x²/25. Zgodne z czterema wzorami w TeX. Końcowe wektory: 8/8 i 14/14 zerowych współczynników; 20 kroków łącznie. Oba warianty przykładu PASS. Weryfikacja dodatkowa SymPy z obliczeniem części bezkwadratowej i wyróżnika przekroczyła limit wykonania, nie jest liczona jako zaliczona. Historycznych regresji nie powtarzano lokalnie.

## Technika
CI 48020708093 job 147320804015 completed/success, 3730 testów, PDF 70 stron, 722806 B, artefakt 16150365420. Globalna regresja 48020708090 job 147320803597: 5403 testy, 14 FAIL poza DA-09 (ALG/DT/AF). Bramka standardów 48020708128 job 147320803244: FAIL globalnie, brak zgłoszeń DA-09, trzy zgłoszenia DA-04 pozostają otwarte. Aplikacja 48020708002: index-and-test FAIL, pozostałe joby przy odczycie w toku; przyczyny nie ustalono. Odbiór wizualny PDF pozostaje otwarty. TeX niezmieniony. Następnie druga stabilizacja i sceptyczny odbiór uzupełnionego przykładu.
