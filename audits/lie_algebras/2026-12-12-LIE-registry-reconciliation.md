# LIE — synchronizacja rejestrów dowodów zależności (12.12.2026)

LIE-owner; przypięte wejście ad2bbb741917f020b15f3db79d22656ec6acca67. Raporty uzgodnień: audits/lie_algebras/2026-12-12-LIE-dependency-blob-reconciliation-01.md oraz -02.md. Odczyt AGENTS, obowiązujących standardów, planu, czterech rejestrów oraz kompletnego drzewa Git (8137 wpisów). W M/E zachowano historyczne dependency_blobs, clean_audit_evidence, history_clean_audit_evidence, historical_material_coverage, reviewed_blob, daty i statusy. Wykorzystano istniejące pola revalidated_dependency_blobs, dependency_revalidations, dependency_revalidation_report, znane z innych tomów; nie utworzono konkurencyjnego rejestru. Aktualne mapy obejmują sumę wszystkich wcześniej zapisanych zależności, nie deklarację odkrycia wszystkich zależności niejawnych. Każde przejście wskazuje właściwy raport porównania; nie jest nowym audytem. Historyczny niepełny SHA AT-03 zachowany i jawnie powiązany z odzyskanym pełnym SHA.

- 646 wystąpień rozbieżności: 120 głównych i 526 zagnieżdżonych; 36/36 par pokrytych raportami, zero brakujących ścieżek.
- M: 27/27 rekordów, 188 aktualnych wpisów zależności, 125 różnych przejść na poziomie rozdziału, 286 wystąpień rozbieżności.
- E: 27/27 rekordów, 188 aktualnych wpisów zależności, 133 różnych przejść na poziomie rozdziału, 360 wystąpień rozbieżności.
- 12 historycznych reviewed_blob w każdym z M/E pozostaje jawnie różne od bieżącego źródła; istniejące candidate_blob i consolidation_revalidation zgodne z aktualnym źródłem. Bez przepisywania źródłowych dowodów.
- Inwentaryzacja 27/27 blobów zgodna z Git; dodano ścieżkę raportu do audit_candidates, bez zmiany statusu.
- Rejestr kanoniczny 27/27 linków M/E; CI i PDF po 23 lokalnych pass i 4 stale; nie zmieniano statusów ani dowodów. Globalny CI/PDF i resolver pozostają otwarte.
- Kontrole w pamięci na rzeczywistym drzewie Git, nie wykonanie repozytoryjnych walidatorów. Selektor E3 nadal może flagować stare clean_audit_evidence: zachowano prawdziwą historię, nie wytworzono fikcyjnych nowych odbiorów. Rozliczenie ewentualnego ograniczenia selektora należy do centralnego właściciela infrastruktury.

Następnie scalenie aktualnego ITER6 do kandydata z zachowaniem wpisów innych właścicieli, kontrola zmian zależności, końcowy CI/PDF, resolver i bramki. Bez zmian TeX i bez awansu statusów.
