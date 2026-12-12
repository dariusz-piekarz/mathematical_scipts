# ALG — końcowa rewalidacja techniczna, etap 2 (08.12.2026)

Migawka 8349175c5a67c6fb388a47717e540bd5317ce1e3. TeX niezmieniony. Równoległe zmiany DA zachowane. Rewalidacja merytoryczna zakończona wcześniej, bez ponawiania pełnych E3/DG-01.

## Terminologia

Na podstawie logu 48012738784, job 147294352610, odczytano wszystkie 32 konteksty w aktualnych źródłach: ALG-21, 27 (wiersze 306,382,1047,1122,1191,1380,1446,1456,1462,1487,1490,1491,1496,1545,1547,1854,1871,1875,2272,2368,2973,3199,3204,3921,4909,5425,5808), ALG-24, 5 (202,253,274,275,838). Wszystkie dotyczą literalnych inkluzji podalgebr, podkrat, podprzestrzeni, ciał lub skalarów; odpowiadające morfizmy schematów odróżniane są od inkluzji pierścieni. Nie są błędnym tłumaczeniem embedding. Wprowadzono 32 odrębne uzasadnienia PASS powiązane z fingerprintem aktualnego źródła, bez zmiany poprzednich decyzji i bez modyfikacji reguły. Commit 5674b3d. Następny run 48018162262, job 147312246761: 0 nierozstrzygniętych ALG, 4 pozostałe wyłącznie DA-04/09 (globalny workflow FAIL; nie przypisujemy mu PASS).

## Rejestry i inwentaryzacja

W dwóch rejestrach formalnych E3 i DG-01 statusy wymagają również CI/PDF na aktualnym blobie. Dlatego nie przepisano reviewed_blob ani historycznych clean_audit_evidence, dependency_blobs, CI/PDF. W każdym rejestrze 17 rekordów otrzymało osobne consolidation_revalidation z aktualnym blobem, odbiorem merytorycznym, odniesieniem do odpowiedniego raportu oraz otwartym odbiorem technicznym. 5 rozdziałów z równoważnymi zmianami, 12 po lokalnym 2+1; uwaga rachunkowa ALG-06 1+1. 8 zgodnych reviewed_blob bez zmian. Inwentaryzacja: 20 blobów zaktualizowano, 5 zgodnych zachowano, 25/25 aktualnych; dodano informację o zakresie rewalidacji i zachowano historyczne audit_status (formalny odbiór rozliczany w dwóch właściwych rejestrach). Nie zmieniono rekordów innych książek ani globalnego snapshot_commit.

## CI

Manifesty 3/3 PASS (48012738363). Algebra books validation (ITER6) 48012738425 zakończone SUCCESS, 3730 testów OK, ale log kompilacji obejmuje AA, TG, DA, TR i LIE, NIE trzy tomy ALG. Nie jest to dowód aktualnego PDF ALG. Osobne końcowe CI ALG, ogląd PDF i uruchomienie resolvera pozostają otwarte. Uzgodnienie aliasów na aktualnym katalogu oraz odświeżenie reviewed_blob w obu rejestrach po technicznym odbiorze pozostają następnym etapem. Nie powtarzać audytów niezmienionego materiału.
