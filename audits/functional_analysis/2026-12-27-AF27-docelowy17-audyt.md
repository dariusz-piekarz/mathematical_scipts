# AF-27 (docelowy AF-17) — bazy Schaudera
Przed: 75a64ad4a55fd8b917b2249aa256253efa8eb598.
Po: 90db5d5e7363a74183dacac0168102b15325fffa.

- Audyt matematyczny całości: przestrzeń współczynników i jej
  zupełność, ciągłość współrzędnych, kryterium ciągu bazowego,
  bezwarunkowość przez sieć zbiorów skończonych, konstrukcja
  permutacji blokowej, kryterium Jamesa dla baz. Uzupełniono
  jawne warunki niezależności, ciągłości rzutów i przypadek
  baz skończenie wymiarowych.
- Dodano pełną konstrukcję bazy Faber–Schaudera w C([0,1])
  przez interpolację odcinkami afiniczną i bazę Haara w Lᵖ
  (1≤p<∞) przez średnie na partycjach diadycznych, z dowodami
  monotoniczności, zbieżności i jednoznaczności. Dokładny odsyłacz
  do ME-14 o gęstości funkcji gładkich i przedłużenie przez zero.
  Przykład warunkowości bazy Haara w L¹ ze zmianą znaków;
  jawna dolna granica normy transformacji.
- Pełna charakterystyka baz bezwarunkowych przez mnożniki
  o ograniczonych współczynnikach; oszacowania 2U (R) i 4U (C)
  przez kombinacje wypukłe znaków. Równoważne normy czyniące
  bazę monotoniczną i mnożniki kontrakcjami. Charakterystyka
  baz ściągających przez ogony oraz baza przestrzeni sprzężonej
  o tej samej stałej bazowej.
- DG-01, E3, S3, R3: sprawdzono dowody, dziedziny, przypadki zerowe,
  notację miary, indeksy i terminologię. Usunięto przepełnienie
  nagłówka i błąd z nawiasem kwadratowym w tytule przykładu.
  0/338 uwag standardów. Odsyłacz do kolejnych rozdziałów
  zgodny z planowanym rozdziałem o ciągach bazowych oraz
  rozdziałem o aproksymacji; konstrukcja kontrprzykładu Enflo
  pozostaje jawnym historycznym odsyłaczem, nie dowodem.
- 12/12 testów lokalnych (nowe testy interpolacji, Haara,
  znaków). Kompilacja starego kontekstu AF-01–13,26,27:
  105 stron, 231 odsyłaczy i 112 zakładek; rozdział na s.97–105.
  Wszystkie strony przejrzane, brak przepełnień i nierozwiązanych
  lokalnych odsyłaczy. Produkcyjny CI oczekuje.

## Korekta CI po wcześniejszych migracjach
AF26 run 52083318977 zatrzymał się na starym oczekiwanym
inwentarzu (14–16 już przeniesione); nie była to niezgodność
dowodów. Przywrócono w generatorze kontekstu uwzględnienie
RTPC/FSG oraz zgodność dokładnych wejść z aktywnym katalogiem.
Trzy generacje kontekstów 26–28 przechodzą lokalnie.
W DT15–24 weryfikatory kwalifikowanych odsyłaczy uwzględniają
kanoniczne GMT04,10,11, zachowując istniejące mapy historyczne.
10/10 rzeczywistych skryptów weryfikacji uruchomiono lokalnie
do kroku kontroli odsyłaczy i wszystkie przeszły. Test zakresu
CI 24/24 PASS. Poprzednie naprawy RTPC, GWY, RU: produkcyjne
workflow 52083318932, 52083318909, 52083318958, 52083318876 PASS.
Pełna bramka AF 52083319001 nadal zawodzi na ostrzeżeniach
przepełnień w niezależnie rozwijanym HA, nie na spisie treści AF.
Przy końcowej migracji rozdzielić walidację własnego tomu od
niezależnych bramek HA/DT, nie ukrywając ich wyników.
