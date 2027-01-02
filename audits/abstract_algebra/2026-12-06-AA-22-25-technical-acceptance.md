# AA-22–25 — odbiór techniczny, 2026-12-06

Wykorzystano merytoryczne 2+1 z 2026-12-05, w tym ponowną stabilizację AA-24. Nie powtarzano matematycznych odczytów. Na 0da76675cae108fea80ccac812285ddba3043f64 zweryfikowano zgodność 24 unikatowych ścieżek źródeł i istotnych zależności z zapisanymi dowodami 2+1: wszystkie bloby zgodne.

Manifest AA zaktualizowano w aa13bf5f907127ab5fec50a1ecfd39e34d233462. CI 47583329806: manifesty PASS, 3/3724 regresje FAIL z powodu nieaktualnych oczekiwań odsyłaczy AA-23 po dodaniu odsyłacza do twierdzenia Gaussa w AA-11. Naprawa trzech testów w b96f0e7bd72636acfa914375ced89127271929ec, bez zmian TeX; zachowano ścisłe oczekiwania zbioru/liczności odsyłaczy, dodano kontrolę właściciela etykiety. CI 47583514599, job 145873154766: wszystkie etapy PASS, w tym walidacja manifestów, regresje, kompilacja do stabilizacji aux i publikacja artefaktu.

Artefakt 15959617629 pobrano i rozpakowano. Wewnątrz validated-revision.txt wskazuje b96f0e7bd72636acfa914375ced89127271929ec. PDF AA: 215 stron, SHA-256 bec9770d169813ee8128469b41d3fd875d7f6b94e8c9abe0342e069a2a8efe0e. Wyrenderowano i obejrzano wszystkie 25 stron fizycznych 184–208 w pięciu arkuszach po pięć stron. Sprawdzono rozmieszczenie nagłówków, wzorów, tablicy orbit, rysunku osi w AA-23, podziały stron i marginesy; bez widocznego nakładania ani obcięcia. Ekstrakcja tekstu i położenia bloków: brak ??, znaków zastępczych i bloków poza marginesem 10 pt. Końcowy log AA bez dopasowań do bramki undefined refs/citations, multiply defined, rerun, missing aux, overfull, missing character i duplicate destination.

| Rozdział | Blob | Strony fizyczne | Odbiór E3/DG-01 |
|---|---|---|---|
| AA-22 | bdc116b28c4518d16167e295ef5fd15c055cdb9d | 184–188 | PASS |
| AA-23 | 89246f6082d4d103f9d43dcc6c9c5c628983b21e | 189–195 | PASS |
| AA-24 | 5966b50b98f2de8ae8c857f15af6707a38968f8a | 196–203 | PASS |
| AA-25 | 31086ba7943f63da334cfdf746db8b6ef6f23caf | 204–208 | PASS |

Odbiór dotyczy tej partii, nie globalnej spójności AA. Aktualizacja rejestrów stanowi odrębny zapis. AA-26 pozostaje do audytu. Bez nowych przykładów i zmian TeX.
