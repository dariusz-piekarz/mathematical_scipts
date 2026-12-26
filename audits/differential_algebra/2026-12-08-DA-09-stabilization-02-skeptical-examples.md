# DA-09 — druga stabilizacja teorii i sceptyczny odbiór przykładu

2026-12-08. Źródło cd7f029141563e040410b8cc56381a50992a7047 identyczne z pierwszą stabilizacją. Zależności DA-05 2260abeb4b78e216e70a178743204965bd02cc3a, DA-06 dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a, DA-07 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed, DA-08 177f830939264ee79f6dbcace3767b20d3b170c9 zgodne z drzewem gałęzi i raportem pierwszej stabilizacji. Zachowano odbiory 3 niezmienionych dowodów i 4 przykładów.

## Druga stabilizacja — zmieniony dowód i 5 obszarów integracji
1. Wronskian jest stały i niezerowy dla układu fundamentalnego; działanie PV ma wyznacznik 1. Przejście do PSL2 poprawne; klasyfikacja i stopnie 4,6,12 pozostają cytowane, nie wynikają z testów.
2. q=0 ma rozwiązanie 1 i należy do wcześniejszej gałęzi. Dodatni test nie klasyfikuje grupy przed wykluczeniem obu wcześniejszych przypadków. Negatywny wynik wszystkich trzech wykorzystuje cytowaną kompletność.
3. Po redukcji mianownika q warunki rzędów zapewniają wielomianowość S²q i Sθ. Skończone listy i dokładny test h,-h dają skończoną liczbę kombinacji. Moniczność P i znany d (w tym d=0) dają układ afiniczny w jego współczynnikach; eliminacja nad efektywnym ciałem wystarcza, ponieważ rozszerzenie ciała nie zmienia rzędu macierzy. Liniowość rekurencji dotyczy P; po ustaleniu współczynnika wiodącego zależność od p_j jest afiniczna, zgodnie z sensem układu liniowego w tekście.
4. F ma stopień n i wiodący współczynnik -S^nP. Część bezkwadratowa G obliczona przez gcd jest separowalna także po rozszerzeniu stałych; wyróżnik nie jest identycznie zerowy. Moniczność zapobiega spadkowi stopnia w punkcie regularności. Skończona liczba wykluczonych punktów umożliwia poszukiwanie całkowitego x0. Pierwiastek prosty określa zarodek przez twierdzenie o funkcji uwikłanej. F i G mają te same pierwiastki nad domknięciem algebraicznym K. Niezmieniony lemat o czynnikach F daje równanie Riccatiego bez potrzeby efektywnej faktoryzacji nad C(x).
5. Lokalna funkcja pierwotna istnieje na dysku; z=exp(R) nie znika i z''/z=w'+w²=q. Wieża ciał zarodków jest różniczkowa i ma stałe dokładnie C; pierwszy krok algebraiczny, drugi wykładniczy. Nie zakłada się globalnej jednowartościowości.

Wynik: 5/5 obszarów integracji, 1/1 zmieniony dowód PASS. Bez korekt TeX. Sceptyczny odbiór teorii jako osobna trzecia faza pozostaje otwarty.

## Sceptyczny odbiór uzupełnionego przykładu
Niezależnie od poprzedniego rachunku współczynnikowego wykonano bezpośrednią rekurencję wielomianową w SymPy (dokładne liczby wymierne), wyprowadzając A=Sθ i B=S²q z potencjałów, nie z zapisanych współczynników.
```python
import sympy as s
x,T=s.symbols('x T'); S=x*(x-1)
for n,C in [(6,s.Rational(101,576)),(12,s.Rational(611,3600))]:
    q=-s.Rational(3,16)/x**2-s.Rational(2,9)/(x-1)**2+C/S
    B=s.cancel(S**2*q)
    A=s.expand(n*s.Rational(1,12)*(3*(x-1)+4*x))
    b=s.limit(x*x*q,x,s.oo)
    ds=[s.Rational(1,2),s.Rational(1,3),s.sqrt(1+4*b)]
    E=[sorted({h for k in range(-n//2,n//2+1)
       if (h:=6+s.Rational(12,n)*k*d).is_Integer}) for d in ds]
    P={n+1:s.S.Zero,n:-s.S.One}
    for i in range(n,-1,-1):
        P[i-1]=s.expand(-S*s.diff(P[i],x)+((n-i)*s.diff(S,x)-A)*P[i]
                       -(n-i)*(i+1)*B*P[i+1])
    assert P[-1]==0
    F=sum(S**i*P[i]*T**i/s.factorial(n-i) for i in range(n+1))
    F2=s.Poly(F.subs(x,2),T)
    assert F2.degree()==n and s.gcd(F2,F2.diff()).degree()==0
    H=-n*T+n*s.diff(S,x)/S-A/S
    assert s.Poly(s.expand((s.diff(F,x)+(q-T*T)*s.diff(F,T)-H*F).subs(x,2)),T).is_zero
```
n=6: różnice 1/2,1/3,1/4; E0=[3,4,5,6,7,8,9], E1=[4,6,8], E∞=[5,6,7]; A=7x/2-3/2, B=-15x²/64+115x/576-3/16. P5=7x/2-3/2, P4=-325x²/32+835x/96-15/8.
n=12: różnice 1/2,1/3,1/5; E0=[3,4,5,6,7,8,9], E1=[4,5,6,7,8], E∞=[5,6,7]; A=7x-3, B=-6x²/25+739x/3600-3/16. P11=7x-3, P10=-1122x²/25+11539x/300-33/4.
Oba wybory e0=3,e1=4,e∞=7 dają d=0. P_{-1}=0 w obu wariantach (8+14 współczynników zerowych); bezpośrednie rozwinięcia zgodne z TeX. W x=2 wielomiany F mają odpowiednio stopnie 6 i 12, gcd z pochodną względem T stopnia 0, więc wyróżnik jako funkcja wymierna nie jest zerem. Równanie transportowe po specjalizacji x=2 potwierdzone dokładnie dla wszystkich współczynników; nie jest to samodzielny dowód globalnej tożsamości (ten daje lemat). Nie utożsamiamy wyniku rekurencji z klasyfikacją pełnych grup, która pozostaje cytowana.

Wynik: 1/1 uzupełniony przykład (2/2 warianty), sceptyczny odbiór PASS. Historyczne 4 przykłady bez ponownego audytu.

## Stan techniczny
Nie uruchamiano CI ponownie dla niezmienionego TeX. Wcześniejszy lokalny CI 48020708093 PASS, PDF 70 stron; globalne niepowodzenia i wizualny odbiór PDF pozostają otwarte zgodnie z raportem pierwszej stabilizacji. Następnie osobny sceptyczny odbiór teorii i lokalny odbiór techniczny/formalny.
