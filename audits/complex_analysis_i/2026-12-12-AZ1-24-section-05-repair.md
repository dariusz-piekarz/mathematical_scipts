# AZ1-24 — audyt naprawczy sekcji 5

12.12.2026. Wejście 55a2a94e9a9d805ce86aef2bf46b3527e770c526, stary blob f1cc58e34ecb254b952917ec7c8a0c822e5cf948, commit źródłowy ef25a163126bbf2f5cb49b97b9db0332ff8a3f98, nowy blob e2f96508926c087c029af187c2f9d4c702c17643. Przydział właściciela AZ I bez zmian; sekcje 1–4 bajtowo identyczne (porównanie odczytanych blobów). Odczyt AGENTS, planu lokalnego, raportu szkicu i właściwych standardów.

## Pokrycie jednostek

- az1:def:fekete-configuration i tekst po definicji: R3 bez błędu zasadniczego; istnienie maksimum wynika z ciągłości na niepustym zwartym produkcie, dodatniość dokładnie przy co najmniej n różnych punktach. S3 naprawiono jawne hipotezy, dziedzinę i zakres współrzędnych, nazwę średnicy rzędu n, dopuszczenie powtórzeń i odróżnienie ciągu skończonego od zbioru.
- az1:thm:fekete-diameter-monotone (dowód 1/2): R3 bez błędu; usunięcie jednej współrzędnej liczy każdy czynnik n−1 razy, oba wykładniki są równe n(n−1)(n+1)/2, potęgowanie monotoniczne również przy zerze. S3 naprawiono parametry K,n, rząd konfiguracji oraz zachowanie kolejności współrzędnych.
- az1:def:transfinite-diameter i tekst po definicji: R3 poprawiono zakres wspólnego kontekstu i wyjaśniono wprost przypadek pusty oraz skończony. S3 jawna dziedzina i przeciwdziedzina d∞, odsyłacz do rodziny zbiorów zwartych, ograniczenie z D_K tylko dla niepustego K.
- az1:thm:transfinite-diameter-capacity (dowód 2/2): R3 bez błędu w tezie i zasadniczym dowodzie. Uzupełniono uzasadnienie mierzalności rzutów pary, stosowalność iterowanego Tonellego (również n=2), nieskończoną energię atomowych miar przez dodatnią masę punktu na przekątnej, jednoznaczność miary produktowej i całkę względem produktu miar Diraca oraz odjęcie skończonego przesunięcia po MCT. S3 doprecyzowano kwantyfikację n,i,j, typ S_n, produktowe σ-ciało, miary ν_n, zbieżny podciąg i typ I_m. Sprawdzono znaki obu nierówności i przypadki cap=0, d∞=0, K pustego, współczynnik m/n oraz kolejność granic. Nie użyto półciągłości nieobciętej energii dla ν_n.
- Kontekst sekcji: S3 i R3 doprecyzowano zakres niepustości, metrykę, σ-ciało i odziedziczone symbole, odróżniono oznaczenia obowiązujące także dla K pustego.

23 lokalne grupy zastąpień; 109 dodanych i 49 usuniętych wierszy w sekcji 5. Bez nowych twierdzeń, przykładów i zmiany tez; bez zaliczenia czystej stabilizacji. Audyt naprawczy 2/2 dowodów, 4/4 jednostek numerowanych oraz tekst ciągły. Łącznie 22/22 dowodów i 5/5 dotychczas napisanych sekcji po audycie naprawczym. Nie oznacza to ukończenia rozdziału.

## Zależności i technika

3/3 zgodne bloby bezpośrednich zależności sekcji:
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b (thm:mct);
- ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f (thm:product-measure-12, thm:tonelli-12);
- ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f (lem:compact-prob-22).
5/5 kwalifikowanych wystąpień sekcji 5 wskazuje te cztery istniejące cele. Statyka całego szkicu: 2567 wierszy według licznika tekstowego, 36 etykiet zachowanych w tej samej kolejności, 47/47 lokalnych ref, 44 atlasref (23 różne cele), bilans nawiasów i stos środowisk bez błędów. Odczyt zwrotny nowego bloba potwierdza zapis. Produkcyjny resolver, pełna historia archiwalna, CI/PDF, stabilizacje i formalne DK-01/E3/DG-01 pozostają otwarte. Brak checkoutu wykonawczego: kontrole tekstowe przez API. Bez aktywacji i zmian ITER6.

Następnie sekcja 6 — płaskie kryterium Wienera: sprawdzenie istniejącego pokrycia i ustalenie prawidłowej normalizacji pojemności względnej przed napisaniem dowodu.
