# AM2-25–27 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 13 formalnych przykładów, konstrukcje nieoznaczone, wzory i źródła wizualizacji oraz wskazane etykiety. Nie jest to pełny ponowny audyt dowodów ani odbiór techniczny PDF.

## AM2-25 — e8771dbf5e2fdbc352a17d5cec6dd7a4cd2364d7

Cztery formalne przykłady:
- τ(t)=(sin t,sin 2t) na (-π/2,π): pochodna nigdy nie znika; równość obu współrzędnych przy niezerowym sinusie wymusza równość cosinusów, a długość przedziału wyklucza różne parametry modulo 2π. Ciąg π-1/j daje nieciągłość odwrotności w początku.
- Ta sama krzywa na R: samoprzecięcie w zerze, prędkości (1,2),(-1,2) o wyznaczniku 4 wykluczają jednowymiarową podrozmaitość.
- Paraboloida: T_pS={(h,k,2ah+2bk)}, N_pS=span{(-2a,-2b,1)}, w zerze płaszczyzna z=0. Równanie płaszczyzny stycznej w (a,b,a²+b²) to z=2ax+2by-a²-b².
- Okrąg jako regularny poziom F=(x²+y²-1,z): dwa niezależne gradienty, jądro rozpięte przez (-b,a,0), normalna przez (a,b,0),(0,0,1).
- Sprawdzono źródło rysunku statycznego i kod interaktywny paraboloidy. Ujednolicono początkową normalną oraz orientację w interakcji: s=+1 oznacza (-2a,-2b,1)/sqrt(4a²+4b²+1), s=-1 wektor przeciwny. Zmiana 990def4e7f6efd307b387d3ca89b8c7af0281cec dotyczy wyłącznie wizualizacji, nie przykładów. Kod nie został uruchomiony w przeglądarce.
- Etykiety DG-01 i DG-16 oraz AM2-23 cor:rank-maximal istnieją.

## AM2-26 — 1cd153aad0f5821ea3a8bfd3e9ff50893472daad

Pięć formalnych przykładów:
- f=x, G=x²+y²: singleton dopuszczalny i brak mnożnika przy DG=0, Df≠0.
- f=x+y na okręgu: p±=±(1,1)/sqrt(2), λ±=±1/sqrt(2), jądro u+v=0; Q=-2λ||h||² daje odpowiednio maksimum i minimum, globalność i jednoznaczność z Cauchy'ego–Schwarza.
- f=y, G=y-x²: λ=1, Q(u,0)=2u², globalne ścisłe minimum na paraboli mimo zerowego hesjanu funkcji celu.
- f=x przy x²≤0: brak LICQ i brak rozwiązania 1+μg'(0)=0.
- Najbliższy punkt koła dla f=(x-2)²+y²: wnętrze wykluczone przez stacjonarność, na brzegu LICQ, p=(1,0), μ=1, hesjan Lagrange'a 4I, stożek krytyczny h_1=0. Wypukłość i bezpośrednie oszacowanie dają jedyne globalne minimum 1.

Dodatkowo: przykład nieskończenie wymiarowy z AM2-20 na l²×R przy G(x,t)=t, λ=0, Q(h,0)=sum h_n²/n dodatnia bez koercywności i wartości -1/(2n³) w dopuszczalnych punktach (e_n/n,0). Elipsa: p=(2cos α,sin α), gradienty (1,1),(cos α,2sin α), determinant 2sin α-cos α, ekstrema ±sqrt(5). Wizualizacja koła: wysokość na brzegu R²+4-4R cos t, minimum w (min(R,2),0), maksimum w (-R,0), zgodność wzorów i zakresów. Sprawdzono źródła dwóch wizualizacji i odsyłacze FA-11 oraz AM2-20.

## AM2-27 — b9c9a102287b1d1d4a302e316d74382fbba668b5

Cztery formalne przykłady:
- Rzut radialny F(x)=x/||x||: dF_x(h)=(h-<p,h>p)/r, jądro span p, surjektywność na p^perp, ograniczenie do sfery ma różniczkę identycznościową.
- Wysokość na sferze: gradient styczny e_3-p_3 p, norma sqrt(1-p_3²), dokładnie dwa punkty krytyczne; kierunek największego wzrostu z Cauchy'ego–Schwarza.
- Wykres funkcji: macierz Grama I+gg^T ma wartości własne 1+||g||² i 1 na dopełnieniu ortogonalnym; czynnik pola sqrt(1+||g||²), także przy g=0.
- Parametryzacja sfery: wyłączony półokrąg odpowiada cięciu argumentu i biegunom, pochodne ortogonalne o normach 1 i sin θ, macierz Grama diag(1,sin²θ), czynnik pola sin θ, iloczyn wektorowy sin θ σ jest skierowany na zewnątrz.

Konstrukcje nieoznaczone: f(x)=x, σ(t)=t+t² na (-1/4,1/4) i identyczność mają tę samą pochodną w 0, ale drugie pochodne złożeń 2 i 0, co wyjaśnia konieczność krytyczności. Hesjan wysokości na biegunach to ∓ iloczyn skalarny przy λ=±1/2. Dla p=(3/5,0,4/5), g=(-12/25,0,9/25), e_1=(-4/5,0,3/5), e_2=(0,-1,0) stanowią prawidłowy układ styczny z normalną p; ||p+tg||²=1+t²||g||². Wzory statycznego i interaktywnego rysunku są zgodne; suwaki pomijają bieguny. Etykieta sphere-orientation w AM2-38 istnieje.

## Wynik

13/13 formalnych przykładów spełnia merytoryczne wymagania E3. Brak nowych przykładów i rozbudowy istniejących. Bez dodatkowej stabilizacji przykładów; zmieniono jedynie kod i opis orientacji normalnej w AM2-25, odbiór techniczny tej zmiany pozostaje otwarty. CI, finalny PDF i działanie interakcji nie zostały potwierdzone.

## Korekta techniczna po audycie — 04.12.2026

CI 47331884240, job 145038392294: pdfLaTeX przerwał kompilację na listingu AM2-25 (linia 402, Invalid UTF-8 byte sequence). Zamieniono wyłącznie polskie znaki w etykiecie sterowania normalną na sekwencje Unicode ASCII w kodzie Pythona; po interpretacji łańcucha etykieta jest identyczna. Commit 2ab96769630117c4403e24d32663ae11de706771, blob 0874a534446cb9ea59a940c774ec4bdeb78fa5e4. Porównanie całych źródeł przed i po zmianie potwierdza jedyną zmianę etykiety, bez zmian matematyki, orientacji, parametrów i interakcji. Zaktualizowano blob odbioru merytorycznego oraz zależności AM2-27 i AM2-31. Formalny odbiór techniczny pozostaje otwarty.
