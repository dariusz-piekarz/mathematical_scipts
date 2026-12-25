# AGRF-08 — odbiór kandydata: A*, dwukierunkowe wyszukiwanie i CH

Źródło kandydata `7cda1392b99d1fde8a4a2c867d28719164abdda2`;
historyczne GW-38 `552c62883ab668f62a3e68b7d09eaa790210ae03`,
fragment `b52511bb692ffd84decacfca04f9831ff1b34626`.
Zachowano wszystkie 5 historycznych dowodów, 2 przykłady,
1 TikZ i 11 starych etykiet. Dodano etykietę rozdziału,
podsekcję implementacji, jeden dowód o rodzicach (razem
6 dowodów, 14 etykiet). Historyczne dowody i przykłady
porównane dosłownie; wszystkie odsyłacze lokalne
(6 różnych celów) istnieją w kandydacie.

Podstawa historyczna: `2026-12-24-GW-38-rozbudowa-i-audyty.md`
M/DG-01/E3/R3/S3 oraz odbiór globalny GW na dokładnym blobie.
M1 delty: implementacja A* z aktualnymi wpisami, ścisłą
relaksacją i brakiem trwałego zbioru zamkniętego, co
pozwala ponownie otworzyć każdy poprawiony wierzchołek.
Niezmiennik rodzica g(v)>=g(p(v))+w(p(v),v); przy
równości etykiet obu wierzchołków waga zero i wcześniejszy
numer ostatniej poprawy rodzica. Leksykograficzny spadek
(g,tau) wyklucza cykle, źródło jedyne bez rodzica,
suma nierówności i optymalność kosztu dowodzą, że ścieżka
odtworzona z aktualnej tablicy rodziców jest optymalna.

M2: nieujemne wagi, dopuszczalność bez spójności,
nieosiągalne wierzchołki z dowolnymi nieujemnymi h,
s=t, wagi zerowe, powtórne otwarcia, dokładność porównań,
odrębny zapis poprzedniego g w kolejce. Kontrola dowodu
rodziców: ścisłość zmian g, przy g(v)=g(u) nie mogła
nastąpić późniejsza poprawa u, numer zdarzenia jest
ściśle wcześniejszy. Brak przenoszenia logarytmicznego
oszacowania Dijkstry na ogólną heurystykę niespójną.
DG-01 dwa przejścia: dziedziny s,t, h, zapisy None,
tau dla skończonych etykiet, porządek leksykograficzny,
moment zakończenia i ścieżka pusta/brak drogi.
E3/R3/S3: zachowanie kontrprzykładu, heurystyki euklidesowej,
CH, dwukierunkowego kryterium zakończenia, terminologii
i etykiet; nowe odsyłacze lokalne i listing sprawdzone.
Rozdział bez całek.

Test `test_agrf08_astar.py` wykonuje dokładny listing:
23401 przypadków wszystkich małych digrafów (do 3
wierzchołków) i dopuszczalnych całkowitoliczbowych
heurystyk z ograniczonym zakresem na nieosiągalnych
wierzchołkach, 3888 niespójnych; 31470 losowych zapytań
(w tym 22683 niespójnych), niezależny algorytm Floyda,
kontrola końców, prostoty, rzeczywistych łuków i sumy
wag zwracanej ścieżki; jawny kontrprzykład z ponownym
otwarciem (koszt 13, droga 0→2→1→3) PASS.
Ponowione przy AGRF-07 historyczne modele: 1190 dopuszczalnych
heurystyk, 174097 zapytań na 4113 grafach, 760 porządków
rang CH; bezpośrednio 366 kontroli rzeczywistego
silnika A*/Dijkstra wobec BFS i kontrprzykłady PASS.
Zachowana ilustracja gw_astar.html, kotwica
sec:tg-weighted-astar. Produkcyjny routing po pełnym podziale.

Podgląd 71 stron kumulacyjnie; SHA256
`56ec84fc5e716eae6890e5fe255a755db40bb7d44f20e8f86384b65933c73191`.
Przejrzano nowe strony, diagram, jednolity listing
i dowód. Bez ostrzeżeń i przepełnień; trzy łagodne
underfull w zachowanej treści (2 z AGRF-05).
