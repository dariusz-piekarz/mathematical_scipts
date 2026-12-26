# LIE-01–17 — zbiorczy preflight techniczny po kampanii R3/S3 (09.12.2026)

Migawka b0c37ea95b314a3b55cd7702d6b0e4671cc61845. Wszystkie 17 źródeł zgodne z inwentaryzacją i wpisami M/E (01–09 consolidation_revalidation.source_blob, 10–17 pending_source_blob). 17/17 merytorycznie, 9/17 historyczne formalne DG-01/E3, 10–17 formalnie otwarte. Nie powtarzano odczytów matematycznych.

## Wykonawcze bramki
- Manifesty AA/TG/TR/LIE/DA: 48284703468 PASS, job 148236141683, head 7d688c191bdffe29d992bfd923d817df5c598efe. Porównanie drzew z migawką: brak zmian w pięciu aktywnych zestawach źródeł, manifestach, catalog/books.json i generatorze.
- Resolver/content-only: 48284941904 PASS, job 148237114421, head 6a0e00494c1b869af04277dcef90275a361d2210. 728 dokumentów, 18271 etykiet, zero nierozwiązanych wystąpień i niejednoznacznych odsyłaczy. Zakres DG nadal niepełny (20/36), nie jest to pełny odbiór aplikacji. Brak zmian między tym head i migawką w drzewach źródeł, szkiców, książek, współdzielonych plików, backend/config, latex, katalogach książek, nowych rozdziałów, migracji i rejestrze tematów.
- Kontekstowa bramka 48285090187 FAIL, job 148237503685: 8 REVIEW (DA-06 pięć, DA-07 jeden, AL-07 jeden, AL-10 jeden), bez trafień LIE. Nie przejmować cudzych zakresów.
- Wspólny pełny przebieg 48255310481 FAIL, job 148135464862, head 9457c2af2e416dea0f98e5f5d3fdd234e79dc838: wszystkie manifesty przeszły, 3730 testów, 11 niezaliczonych, kompilacja pominięta. Porównanie drzew: brak zmian w aktywnych źródłach AA, manifeście AA, testach test_abstract_algebra*, generatorze manifestów, latex i workflow aa-tg-validation od tego przebiegu do migawki. Nie ma dowodu usunięcia przyczyny.

## Konkretna blokada do rozliczenia przez właściciela AA / koordynatora
Cztery testy referencji AA-02/04/07/08; pięć testów liczników odsyłaczy AA-17/19 oraz interfejsów cross_aa06_07_15_41, cross_aa11_28, cross_aa12_17_23; dwa testy literalnych wzorców dowodów historycznych ch38 i ch40 (aktywnie AA-22/24): det(aI-C) i (2)=q^2 w zapisie TeX. Resolver PASS nie zastępuje niezależnej kontroli tych asercji. Zgłoszenia wymagają sprawdzenia aktualnych właścicieli etykiet, nowych odsyłaczy i równoważności konkretnych zapisów; nie wyłączać testów ani nie obniżać wymagań. Nie uruchomiono ponownie kosztownego pełnego CI na niezmienionych wejściach blokujących AA. Nie uruchomiono P2 ani nie oglądano aktualnego PDF. Nie awansowano statusów.

Następnie uzgodnienie naprawy 11 regresji w AA, pojedynczy znacznik aa-tg-validation na aktualnym dokładnym rodzicu, odbiór kompilacji do stabilizacji AUX/TOC, PDF LIE i aktualizacja technicznych dowodów M/E. Szkic 18 odroczony.
