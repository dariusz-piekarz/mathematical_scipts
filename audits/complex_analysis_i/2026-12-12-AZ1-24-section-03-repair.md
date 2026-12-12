# AZ1-24 — audyt naprawczy sekcji 3

12.12.2026. Wejście 780c889c7bf6fb57651a090b33e5cb47d10af5df, stary blob 3b8cca4292cfad5c5e8c8c87bce63212bb70eebf, nowy d3832d52a6b42979166c6660764064dfc6648b8d. Sekcje 1–2 bajtowo identyczne. Odczyt AGENTS kandydata i ITER6 oraz standardów. Cztery bezpośrednie zależności sekcji 3 (AZ1-19, AZ1-22, ME-12, ME-20) zgodne z raportem szkicu; nowe odsyłacze istnieją w tych samych blobach. Bez produkcyjnego resolvera.

## Poprawki
1. S3-01: typ pojemności wewnętrznej
2. R3/S3-02: przedłużenie miary
3. R3/S3-03: znormalizowane ograniczenie i produkt
4. S3-04: zakres i znaczenie braku atomów
5. R3/S3-05: typ i miarowość przedłużenia
6. S3-06: odsyłacz do definicji P przed użyciem
7. R3-07: jawne dolne ograniczenie potencjału
8. S3-08: lokalny kontekst lematu
9. DG-09: hipotezy Tonellego
10. R3/DG-10: rozwinięcie wariacyjne
11. S3-11: definicja nośnika przed użyciem
12. DG-12: hipoteza przeliczalności i zawieranie nośnika
13. S3-13: jawne określenie dysku
14. R3-14: poprawny wybór przy nieosiąganym supremum
15. R3/S3-15: odległość od zbioru przed użyciem
16. S3-16: usunięcie powtórzonej definicji
17. DG/R3-17: pełne przejście Fubiniego dla harmoniczności
18. S3-18: typ maksimum i zmiennej
19. DG-19: ciągłość odległości
20. R3/DG-20: niepustość brzegu składowej
21. DG-21: jawne zastosowanie nieobciążania
22. R3/DG-22: równość prawie wszędzie z całki

## Odczyt jednostek i dowodów
- az1:def:inner-logarithmic-capacity: R3 bez defektu, S3 jawna dziedzina i przeciwdziedzina, pusty zbiór dopuszczalny w supremum. Prawie wszędzie względem pojemności wyłącznie dla borelowskiego zbioru wyjątkowego; nie utożsamia się pojemności wewnętrznej i zewnętrznej.
- az1:thm:log-capacity-monotonicity (1/6): R3/S3 doprecyzowano przedłużenie miary i jego przeliczalną addytywność. Jednoznaczność produktu, energia niezmieniona, porządek infimum i odwrócenie nierówności przez exp(-x), przypadek pusty, zgodność na zwartych.
- az1:thm:finite-energy-ignores-zero-capacity (2/6): R3/S3 doprecyzowano borelowskość i miarowość ograniczenia, produkt normalizowany, nieujemne jądro po przesunięciu, skończona energia normalizacji. Przeliczalna suma: dodatnia pojemność dałaby miarę skończonej energii na zwartym podzbiorze; sprzeczność z przeliczalną podaddytywnością. Brak atomów punktowych poprawny, także singleton i miara zerowa; kontekst uzupełniony.
- Tekst ciągły: R3/S3 uzupełniono przedłużenie przez zero i dolne ograniczenie W=-P, definicję nośnika przed pierwszym użyciem; nie zmienia się konwencji AZ1-22.
- az1:lem:mutual-energy-potential (3/6): R3 bez błędu zasadniczego, uzupełniono hipotezy Tonellego, skończona poprawka odjęta również dla +∞; S3 jawne K i miary.
- az1:thm:equilibrium-variational (4/6): R3/S3 doprecyzowano probabilistyczność kombinacji i rozkład produktu; cztery skończone całki, wielomian w t, granica t→0, odwrotność z dodatniości energii różnicy i osobny przypadek I(ν)=+∞. Nie ma nieuprawnionego różniczkowania nieskończonej energii.
- az1:lem:log-potential-maximum-support (5/6): R3/S3 uzupełniono definicję nośnika, wybór punktów przy supremum, definicję odległości, pełne przejście średniej harmonicznej pod całkę, ciągłość odległości, brzeg składowej. Kluczowy argument sprawdzony: brak atomów i zwartość dają jednostajnie małe masy dysków; najbliższy punkt p istnieje i δ>0, iloraz odległości ≤2, z dala od p ≤1+δ/(ρ−δ), różnica skończonych całek dopuszczalna; kontrola jednostajna od zewnątrz nie wymaga ciągłości potencjału na S. Harmoniczność na dopełnieniu i zanik ku −∞ przy nieskończoności dają osiągnięcie ewentualnego przekroczenia na zwartym H; składowa maksimum nie może być ani ograniczona (brzeg w S), ani nieograniczona. Nie znaleziono błędu zasadniczego.
- az1:thm:frostman-log-capacity (6/6): R3/S3 uzupełniono przejście od zerowej całki do równości μ-prawie wszędzie. W półciągłe z dołu, F_n zwarte, wariacja wyklucza dodatnią pojemność F_n, ich suma nieobciążana przez μ. W=v μ-prawie wszędzie daje W≤v na nośniku (otwarty zbiór W>v miałby dodatnią miarę). Lemat maksymalny stosowalny do bezatomowej miary masy 1. Znaki poprawne: W≤v wszędzie, W=v poza wyjątkiem na K, P≥−v=log cap(K). P rzeczywisty z dolnej granicy i konwencji AZ1-22.

Audyt naprawczy: 6/6 dowodów, 7/7 jednostek numerowanych oraz tekst ciągły, 22 lokalnych grup poprawek. Zachowano wszystkie 23 etykiet; 30 atlasref (19 celów), 23 lokalnych ref; kontrola statyczna składni i etykiet PASS. Nie zaliczono czystych odczytów, DK-01/E3/DG-01, kompilacji ani globalnej integracji. Bez nowych przykładów, bez aktywacji i zmian ITER6. Historia archiwalna pozostaje otwarta. Następnie sekcja 4: polarność i równoważność z pojemnością zero w odpowiednich klasach zbiorów.
