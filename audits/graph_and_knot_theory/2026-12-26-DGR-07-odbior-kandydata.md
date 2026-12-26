# DGR-07 — krzywizny grafów

Nieaktywny kandydat, blob
`737f241e56fd817c521872e4dc2d502fceb8a79b`.
Podstawa: cały GW51 (blob
`6e818763cc415c186154d8c536075a65c65d0232`),
z zachowaniem 25 etykiet, wszystkich głównych
dowodów, przykładów i rysunku. Zewnętrzne
odsyłacze kwalifikowane do faktycznych
właścicieli GW08 i GW50 oraz PRMO05.
Dodano skończoną dualność Kantorowicza–Rubinsteina,
kontrakcję ciągłoczasową, iloczynowy wzór Gamma2
i skończony parametr wymiarowy kostki.
30 etykiet (25 historycznych, 5 nowych),
18 dowodów, 5 przykładów, 1 TikZ.

M1 ponowna kontrola dowodów GW51: metryka W1,
sklejanie sprzężeń także dla zerowych marginesów,
lokalna/globalna kontrakcja transportu, luka
spektralna w przypadku samosprzężonym,
oszacowanie średnicy, transport na ważonym
drzewie, przykłady pełnego grafu i gwiazdy,
definicja wag Formana i ścisła normalizacja.
Dla Bakry'ego–Émery'ego rozdzielono generator
ujemny półokreślony od laplasjanu dodatniego,
sprawdzono czynniki 1/2 w Gamma i Gamma2,
skalowanie generatora, różniczkowanie półgrupy,
równoważność CD(K,infty) i oszacowania gradientu,
sumowanie przez miarę, dolną granicę widma,
obliczenia dla grafów pełnych, gwiazdowych i kostek.
Kostka: sprzężenia transportowe i niezależna
dolna granica przez funkcję współrzędnej,
różne znaki trzech krzywizn zgodne z wzorami.

M2 nowe twierdzenia: dualność LP zastosowano
do sprzężeń z nieujemnością i równymi
marginesami (górne ograniczenie 1 automatyczne).
Niepustość/zwartość i skończony koszt spełniają
hipotezy rzeczywistego PRMO-05 strong duality.
Zmienne dualne równości nie mają ograniczeń
znakowych. Funkcja f=min_y(d(x,y)-b_y)
jest 1-lipschitzowska przez nierówność trójkąta;
a_x<=f(x)<=-b_x, więc wartość co najmniej W1,
a nierówność transportowa daje odwrotność.
Dla kontrakcji wykorzystano równoważność W1
i połowy normy l1 przez dodatnią najmniejszą
odległość oraz skończoną średnicę. Zupełność
sympleksu daje jedyny punkt stały P. Nie zakładamy
samosprzężoności P do tego twierdzenia.
Półgrupa e^{t(P-I)} jest mieszaniną potęg P
z wagami Poissona; mieszanka optymalnych sprzężeń
ma właściwe marginesy, a jej koszt nie przekracza
e^{-Kt}W1. Obsłużono K=1 i j=0.
W grafie produktowym masy i wagi dają dokładnie
generator sumy, intensywności jednego czynnika
nie zależą od drugiej współrzędnej. Sprawdzono
mieszany wyraz Gamma2: każdy z dwóch wyrazów
daje 1/4 sumy iloczynu intensywności i kwadratu
mieszanej różnicy, razem 1/2. Nieujemność oraz
Cauchy–Schwarz dają CD(min K,N1+N2), osobno
przypadek parametru nieskończonego.
Dla kostki CD(2−2d/N,N) wynika z Gamma2>=2Gamma
i (Delta f)^2<=2d Gamma; funkcja odległości
Hamminga od badanego wierzchołka osiąga
równość w obu, więc stała jest optymalna.
Miara stopniowa skaluje generator przez 1/d.

DG-01 dwa przejścia: skończona metryka, marginesy
z domkniętymi zerami, K<=1 lub 0<K<=1 zgodnie
z tezą, spójność i liczba wierzchołków >=2
dla średnicy d_min oraz dodatniej wartości własnej,
stochastyczność wierszowa, miara stacjonarna
bez twierdzenia o dodatniości, t>=0 oraz
j całkowity, iloczynowe wagi symetryczne i miary
dodatnie, N_i∈(0,∞], hipotezy samosprzężoności
jedynie tam, gdzie konieczne. Przypadek d=1 kostki
i N=∞ uwzględnione.
E3/R3/S3: pełne nazwy, identyczność, odróżniona
dualność optymalizacyjna od sprzężenia, brak
całek. Brak duplikatów etykiet, wszystkie lokalne
oraz kwalifikowane cele zidentyfikowane.
Test test_dgr07_curvature_products.py: 90 porównań
transportowych LP z dualem, 50 modeli kontrakcji
cieplnej i 1414 dokładnych współrzędnych Gamma2
produktów — PASS. Pełny historyczny test GW51:
55 ważonych drzew, 220 transportów/1144 krzywizny,
46 macierzy przejścia, 362 pary wierzchołków,
230 par rozkładów, 52 LP, 567 macierzy CD,
36 nierówności gradientu, 635 kontroli Formana.

Skład kumulatywny 58 stron, SHA256
`902f1bff5464ef18382c61826bdb21b714ff6f4153dff2d486fda744a95d0a1a`.
Oględziny 47–58, dodatkowo strony 53–54 po
redakcji jednego akapitu (usunięcie przepełnienia
3,69pt). 3 odziedziczone łagodne underfull;
brak overfull i ostrzeżeń LaTeX o referencjach.
Bez częściowego PDF.
