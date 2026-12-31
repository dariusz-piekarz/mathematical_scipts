# ANI2 — globalna spójność 42 rozdziałów

Bazowy ITER6 631938199086f7bf9429b2be81cdda11f34ac8fb.
42/42 odbiorów lokalnych. Przed korektami i po nich
sprawdzono rzeczywiste bloby wszystkich źródeł i bezpośrednich
zależności; brak niezwiązanych zmian w materiałach innych tomów.

## Korekta matematyczna ANI2-33

- Doprecyzowano definicję R-analityczności przez normalizację
  monomialną zmiennej. Źródło pierwotne: Shamseddine–Berz,
  AMBP 12(2005), 309–329, Def.1.3, 4.1/4.2, s.310, 321–322;
  finite dodatni oznacza v=0. W arXiv:2506.13930v2 Def.1.6
  pominięto wyraz stały i zapis normalizacji. Nie utożsamiamy
  regularności a_n z regularnością t^(nα) a_n.
- Przykład exp(x/t) na [0,t] z prawidłowo znormalizowaną
  rodziną 1/n!, podczas gdy nieznormalizowane t^-n/n!
  nie są wspólnie skończone z lewej strony.
- Dokładny dowód ograniczenia do domkniętego podprzedziału;
  zmiana skali i regularność z użyciem progu. Uzasadniono
  równoważność normalizacji afinicznej: jednostka z ogonem
  o dodatnim wartościowaniu, monoid nośników skończony
  z lewej strony, odwrotna jednostka analogicznie.
- Pełny dowód skończoności zer: skończone pokrycie
  rzeczywistego odcinka [0,1] dodatnimi promieniami
  mniejszymi od słabych promieni; obejmuje także monady.
  Graf przecięć spójny, przecięcia zawierają nieskończenie
  wiele punktów rzeczywistych, lokalne twierdzenie
  ANI1-31 dla niezerowego regularnego szeregu.
- Pełny dowód istnienia pierwotnej przez skończony
  podział i sklejanie lokalnych pierwotnych (stałe
  dobrane dzięki twierdzeniu o wartości średniej).
  Jednoznaczność z wartości średniej.
- Własności pozostawione jawnie zewnętrzne, z dokładnym
  źródłem: algebra, złożenie, pochodne (AMBP §4,
  Lem.4.3/4.5, Cor.4.4/4.6, Thm.4.10); wartości pośrednie,
  ekstrema i wartość średnia (Shamseddine 2013, §2.2,
  Thm.2.12/2.14, Cor.2.16; prace 2007 i 2011 wskazane).
- Stan ANI2-33: zmieniony blob 83548bd21cddeb64f46b03339300d2a07110b37d;
  16 jednostek, 11 dowodów, 2 przykłady, 29/29 odsyłaczy,
  7 zależności. Poprzedni raport pozostawiono jako
  historyczny. Ponowny audyt zmienionego fragmentu:
  E3/DG-01/S3/R3 lokalny PASS (autorski odczyt, nie
  niezależna recenzja ludzka). Regresje rozszerzone
  o normalizację, progi i nośniki potęg jednostki:
  8783 dokładnych asercji PASS.
- Bezpośredni konsumenci ANI2-34, 35, 37: ponownie
  sprawdzono poziomice (skończoność zer i IVT), Newtona–Leibniza,
  regiony z analitycznymi granicami, afiniczne zamiany i
  warunkowe złożenia funkcji pierwotnych. Ich źródła
  pozostają bajtowo identyczne; odświeżono tylko macierze.
  Regresje odpowiednio 26964, 4478, 37551 PASS.

## Terminologia i spójność techniczna

- ANI2-05: „włączenie” → „zanurzenie” ciał.
- ANI2-14/15: „włączając” → „w tym”, bez zmiany warunków
  na wartościowanie i zerowy argument.
- ANI2-25: „ciągłe gęste włożenie” → „ciągłe gęste zanurzenie”.
- ANI2-23: texorpdfstring dla symbolu ell w tytule
  (w poprzednim diagnostycznym PDF zakładka gubiła literę);
  treść matematyczna i etykiety zachowane.
- Rewalidowano macierze 05,08,14,15,23,25,26,33,34,35,37,38,42.
  Pozostałych macierzy nie przepisywano.
- Globalna macierz: 42 rozdziały, 664 etykiety,
  1087/1087 odsyłaczy (832 wewnętrzne, 255 kwalifikowanych),
  424 dowody, 100 przykładów, 96 różnych ścieżek zależności.
  Etykiety i właściciele istnieją, wszystkie bloby zgodne.
  Kontrole kontekstu, terminologii, nagłówków i surowych
  quad/qquad: zero naruszeń.
- Diagnostyczny skład po zmianach matematycznych i językowych
  (przed naprawą zakładki ANI2-23): 295 stron, 832 linki,
  1189 nazwanych celów, 234 zakładki; brak błędnych celów,
  tekstu poza stroną, przepełnień i krótkich stron według
  progu kontroli. Obejrzano 43 strony rozdziałów 05/14/15/25/33.
  SHA256 1e9dfd912825d0ce8f25e3cef750149e1f56158c1fed9eb4b3ae554ac82e9d09.
  Zakładka ANI2-23 do ponownej weryfikacji w produkcyjnym PDF.
- To jest odbiór spójności źródeł, nie odbiór produkcyjny.
  Rejestry formalne po rzeczywistym CI, Reader i pełnym PDF.

ANI3 zatwierdzono 31 XII 2026 21:00:45 CET do natychmiastowej
realizacji po pełnym dostarczeniu ANI2, nie przedtem.
