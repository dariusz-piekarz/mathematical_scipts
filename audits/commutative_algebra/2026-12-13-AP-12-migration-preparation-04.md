# AP-12 — przygotowanie migracji DA-19 (13.12.2026)

AP-owner; zakres pozostaje wyłącznie nieaktywny. ITER6 14f3ce2772edb95d9ec56fd1c1d6e74ea8454723; szkic d32e48e529ffb7b83c3980b3450654034f134ccb; DA-19 c3e85218031137391ea4d146570e58e951f454d8. Odczyt planu DA (8c586ce7e8bd565433e404da3aa51677a2f16c95) potwierdza DA-owner i własność eliminacji różniczkowej, ale nie zawiera zgody właściciela na przeniesienie tych dwóch jednostek. Plan AP potwierdza rozgraniczenie tematyki. Nie zmieniano aktywnego DA, nie przypisano zgody drugiemu właścicielowi.

## Mapa przeniesienia
Dwa wyniki zwykłej algebry: da:lem:rg-algebraic-saturation-elimination, da:st:rg-groebner-contraction. AP-12 preview zachowuje oryginalne etykiety zamiast tymczasowych ap:lem:saturation-elimination, ap:st:groebner-contraction; wewnętrzne ref AP przekierowano odpowiednio. Wersja odebrana szkicu pozostaje bez zmian. DA zachowuje wyniki różniczkowe, w szczególności da:thm:rg-component-contraction i da:cor:rg-system-contraction. Dwa usunięte z preview DA bloki zastąpiono odsyłaczami; odwołania do dowodu kontrakcji mają teraz jawny cel. DA master już importuje AP- przez xr-hyper; proponowany format ref zgodny z istniejącym DA-10 (AP-aa:tw:localization-saturation). Dwie kwalifikowane i dwie lokalne aliasy są tylko propozycją, bez kolizji z bieżącą konfiguracją (odczyt db19ba4984fb08126e319e9cee080239bf771a8a). Dotychczasowe cytowanie zewnętrzne algorytmu Buchbergera w DA pozostaje do uzgodnienia z właścicielem AP-11/DA; nie usuwano samodzielnych wyników różniczkowych.

## Skan i archiwa
Na przypiętej ITER6 sprawdzono 19/19 aktywnych rozdziałów DA, 11/11 AP, oba mastery, 11/11 szkiców DA oraz 10/10 plików TeX w archive/pl. W aktywnych źródłach tego zakresu: wyłącznie DA-19, dwie deklaracje i cztery istniejące ref (po dwa na etykietę), w historycznym szkicu DA-19 te same odwołania. Nie stwierdzono trafień w innych z tych plików. Wyszukiwarka GitHub zwróciła zero, lecz indeksuje gałąź domyślną, nie dowodzi kompletności ITER6. Globalne importery poza tym zakresem (inne skrypty, testy, konfiguracje, monolity) nadal otwarte. Checkout niemożliwy: DNS github.com w kontenerze niedostępny. Archiwum pre-ap-12 nie istnieje jeszcze; proponuje się kopię dokładnego obecnego blobu DA, zachować także historyczny szkic 3aca8305c7168d8e6776f2b7ff4af1bb554d8662 i raporty.

## Nieaktywne preview i kontrola zachowania
{
  "ap_proofs_identical": true,
  "moved_exact": true,
  "retained_DA_proofs_exact_after_ref_normalization": true,
  "DA_proofs_before": 22,
  "DA_proofs_after": 20,
  "DA_labels_before": 40,
  "DA_labels_after": 38,
  "AP_labels": 7,
  "DA_prefixed_refs": 7,
  "stale_local_refs": 0
}

Pięć dowodów AP zachowano znakowo; dwa przenoszone dowody DA znakowo identyczne. Wszystkie 20 pozostających dowodów DA identyczne po normalizacji wyłącznie kwalifikowanych ref. 40 -> 38 etykiet DA, 7 AP, brak lokalnych ref do usuniętych etykiet. W preview DA dwie nowe odsyłające wzmianki oraz jedna jawna referencja zastępująca „powyższy dowód”; 4 dotychczasowe ref przekwalifikowane. To kontrola tekstowa, nie formalny odbiór ani dowód działania resolvera/PDF.

## Integracja po zgodzie DA-owner
Master AP 11 -> 12 rozdziałów, katalog books i manifest AP/DA, cztery rejestry (audit_registry 2c7e4c8, global_detail_audit 8025e6a, example_detail_audit 4d30988, global_library_inventory d55b9c7) rozpoznane; każdy ma osobny rekord AP-11 i DA-19. AP-12 dodać bez statusów technicznych; w DA-19 zachować dowody historyczne z aktualizacją zakresu i ponownym rozliczeniem wyłącznie zmienionych interfejsów oraz CI/PDF. Historyczny rekord DG DA-19 wskazuje starsze bloby DA-02 (7b5a9be vs aktualny 0803a52) i DA-10 (e4c376a vs aktualny cd440a8); rozliczyć istniejące rewalidacje/migracje, nie zakładać zgodności ani nie powtarzać całej matematyki. Wykonać globalny skan, uzgodnić oba mastery, manifesty generate/--check, importerów, aliasy/provenance i testy zakresowe AP/DA oraz PDF. Nie scalać ani nie wycofywać źródła przed bramkami. Nie wykonywano żadnego dodatkowego audytu matematycznego. R3/S3 12/12 i 3/3 nowych dowodów po 2+1 na odebranym szkicu zachowane. Formalne E3/DG-01 AP-12 pozostają otwarte. Następnie uzyskać potwierdzenie DA-owner i domknąć globalny skan na właściwej gałęzi, dopiero potem atomowa migracja.
