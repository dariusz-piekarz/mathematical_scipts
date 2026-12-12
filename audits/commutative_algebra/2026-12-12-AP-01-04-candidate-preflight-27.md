# AP-01–04 — przekazanie i przygotowanie kandydata, partia 27

AP-owner; użytkownik potwierdził ograniczone przekazanie odpowiedzią „k” na prośbę z partii 26. Atomowy zapis trzech planów na ITER6: 6c4970227ad97c3407e9f95bc0d921417df45d71; migawka przed zapisem 70245c75fca2e07f8f3c6d3b4b4631be0a4c2160. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Przydział nie obejmuje innych zakresów AA/ALG ani nieprzekazanych importerów.

Na pełnym nietrunkowanym drzewie wejściowym potwierdzono 8/8 źródeł AA/ALG i 4/4 szkice względem raportu 26. Na 6c49702 pełne drzewo Git: 7756 wpisów typu blob, brak aktywnych chapters/pl/commutative_algebra/. Konfiguracja application/config/ALIASY_PO_SCALENIACH.json zachowuje blob 34106c0b3626abc4658534b90c8f21454671bfa6 z projektu 11. Nie zmieniano aliasów.

## Przyrostowa kontrola odsyłaczy

Porównanie 3641ab97364fec00ed209ee076305398f9821d70 -> 6c49702: 169 commitów, 77 zmienionych ścieżek, 22 TeX (18 aktywnych i 4 szkice AP). Wszystkie 18 aktywnych plików odczytano na przypiętej migawce w trzech partiach: AT-14/15 i AM2-05–20. Skan argumentów ref, eqref, autoref, pageref, atlasref względem starych nazw z 93 kwalifikowanych kluczy (z uwzględnieniem AA- i kwalifikacji ::) dał 0 nowych trafień. To skan leksykalny przyrostowy względem projektu 11, nie pełne ponowne przeszukanie 739 źródeł ani produkcyjny resolver. Cztery szkice zgodne z odbiorem 26. Stara mapa 82 wystąpień pozostaje podstawą kandydata, lecz nie jest jeszcze dowodem aktualnego działania resolvera.

## Kolejność kandydata

Gałąź ap-01-04-migration-candidate-2026-12-12 od commitu przekazania. Chronić 170 pozostałych etykiet i nieetykietowany materiał według raportów 12, 18–20 i 26. Przygotować fizyczne źródła i starych właścicieli jednocześnie; rozdziały nawigacyjne AA-12/14 są nadal propozycją techniczną. Nie usuwać pięciu odroczonych etykiet AA-13. Odróżnić fizyczne importy LaTeX od aliasów aplikacji. Zmapować 93 klucze do 82 celów, rozliczyć pięć aliasów DA oraz chronić nieprzenoszone regresje. Przed zapisem importerów poza przekazaniem uzgodnić ich właścicieli. Rejestracja AP w katalogu, masterze, parserze, manifestach, czterech rejestrach i routerze CI pozostaje otwarta. Manifesty generować z już zapisanego kandydata.

Brak checkoutu wykonawczego: nie wykonano resolvera, testów, kompilacji ani kontroli PDF. Nie nadawano formalnych statusów ani nie aktywowano AP. Następny krok: przygotowanie źródeł AP i zachowanych fragmentów AA/ALG w odrębnym kandydacie oraz rozliczenie importów i testów; przed integracją ponownie sprawdzić aktualne bloby ITER6.
