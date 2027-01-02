# TD4-19 — pojedynczy audyt naprawczy, część 2 (20.12.2026)

Baza odczytu `88fee773746afad7f5d466cfde95674e4161f9d8`, baza integracji `3d784dd7d37d2c502d42f3e3c1a41919164c087a`.
Blob przed `09f3eee7799b86b261952f82fb554bc38240fff8`, po `c3e6e3949116539787b977f05fdcdeeb6180adae`.

Zakres: sekcje 7–10, 12/12 jednostek, 4 dowody, 3 przykłady, tekst ciągły. Sekcje 1–6 zachowane bajtowo, wykorzystano wynik partii 1.

| Etykieta | Odczyt / korekta |
|---|---|
| `def:td4-trisection-diagram` | Ustalono orientację normalną i brzegową par, zwrot orientacji względem konwencji Heegaarda oraz jawny zakres parametrów. Warunek typu Y_k niezależny od zwrotu orientacji. |
| `thm:td4-trisection-reconstruction` | Opis pogrubienia przez Σ×D² i trzy produkty; jednoznaczność produktów, planarnego przekroju kołnierza i sklejania przez przedłużenia (f'_i)^−1 f_i; trywializacja wiązki normalnej przez pierwszy promień. |
| `thm:td4-trisection-handles` | Zewnętrzne wejście MSZ: tw. 2.7 i definicja 4.5 oraz lemat 4.6. Standardowy model k₂ zgodnych i g−k₂ dualnych par; jawne obramowanie powierzchniowe, liczby 1,k₁,g−k₂,k₃,1. |
| `cor:td4-trisection-rank` | Ranga π₁ dla każdego sektora przez cykliczne przestawienie i model komórkowy przy k_i=0. Euler zgodny z częścią 1. |
| `thm:td4-gay-kirby-existence` | Gay–Kirby, tw. 4, istnienie zrównoważonych trisekcji jako wejście zewnętrzne; nie utożsamiano z samym odtwarzaniem diagramu. |
| `def:td4-i-stabilization` | Jawnie zdefiniowano właściwy łuk poprzeczny do centralnej powierzchni i dysk świadczący o równoległości z brzegiem. |
| `st:td4-stabilization-parameters` | Uzasadniono kołnierzowe zagłębienie, zmianę g i k_i, oraz zapisano lokalny ruch diagramowy z torusem: para zgodna i krzywa dualna (MSZ def. 3.8, st. 3.9). |
| `thm:td4-trisection-stable-uniqueness` | Gay–Kirby tw. 11 i MSZ tw. 3.10; rozróżnienie izotopii po stabilizacji od izotopii bez stabilizacji. |
| `cor:td4-trisection-diagram-moves` | Zgodny typ brył po przesunięciach, pas dopuszcza przecięcia krzywych innych układów; przeniesienie orientacji i oznaczeń; użycie wyniku o przesunięciach układów dysków. |
| `prz:td4-trisection-s4` | S⁴: rzeczywisty model sektora w C, przecięcie kul i konkretny gładki radialny dyfeomorfizm po wygładzeniu. |
| `prz:td4-trisection-cp2` | CP²: w mapach afinicznych meridiany (1,0),(0,1),(1,1); obliczono normalne promienie i znak orientacji powierzchni w bazie faz. Wyznaczniki par mają moduł 1. |
| `prz:td4-trisection-s2xs2` | S²×S²: jawne końce odcinka R₁∩R₃ we wnętrzu kwadratu, zanik włókien, model otoczenia rury i trzy bryły rodzaju 2. Narysowany diagram pozostaje odsyłaczem do rys. 6 Gay–Kirby (nie zrekonstruowano dokładnych wyborów dysków dla tamtego rysunku). Minimalność 0,1,2 z Eulera. |

## Weryfikacja zewnętrzna
- D. T. Gay, R. Kirby, *Trisecting 4-manifolds*, https://arxiv.org/abs/1205.1565, tw. 4, 11, wn. 12, §2 i rys. 4–6.
- J. Meier, T. Schirmer, A. Zupan, *Classification of trisections and the Generalized Property R Conjecture*, https://arxiv.org/abs/1507.06561, tw. 2.7, def. 3.7–3.8, st. 3.9, tw. 3.10, def. 4.5 i lemat 4.6 z konstrukcją poprzedzającą. Przywołane wyniki pozostają jawnie zewnętrzne.
- Weryfikacja obliczeń: dla CP² kierunki promieni w log-modułach są (-1,0),(0,-1),(1,1); iloczyny wyznaczników kolejnych promieni dodatnie, wyznaczniki par meridianów mają moduł jeden (1,1 jest parą nawinięć, nie znakiem formy). Dla S²×S² końce odcinka x+y=1, |x−y|≤c wynoszą ((1±c)/2,(1∓c)/2). Rodzaje 0,1,2 minimalne; Euler 2,3,4.
- 13 przypiętych źródeł: SHA identyczne. Delta równoległego HA-16 i późniejszych zmian ilustracji bez kolizji z TD4 i zależnościami.
- 48/48 etykiet w zachowanej kolejności, 51/51 lokalnych i 18/18 kwalifikowanych wystąpień, 15 różnych celów źródłowo; grupowanie środowisk i klamer zbilansowane. Nowy lokalny odsyłacz do definicji Heegaarda.

## Zamknięcie rundy
Obie partie: 10/10 sekcji, 37/37 jednostek, 18/18 dowodów, 4/4 przykłady. 2184 wiersze. Bez formalnego odbioru E3/DG-01 i S3/R3, aktywacji i kompilacji. PDF TD4-19 nie był wcześniej dostępny; nie uruchamiano kompilacji na życzenie użytkownika. Następnie jeden wspólny E3/DG-01.
