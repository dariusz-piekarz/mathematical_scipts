# AP-01–04 — odbiór wykonawczy trzeciego CI i uzgodnienie ITER6, partia 4

AP-owner; AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Kandydat b89577991a68946e9c6b9482bea84094979df5f3; ITER6 0488dfc410ec22359097394554426cca38ae5539; wspólna baza 8d2fc00210a8c7fc60d43883c91fad724a9c08d0. Zakres przekazania z partii 27 bez rozszerzenia.

## CI
Trzeci przebieg 48976643063 na b89577991a68946e9c6b9482bea84094979df5f3, żądanie reviewed_sha c5ddf1e1cc93a2c2ce1c98c4042a7df12c20bab2. Algebra/validate PASS (job 150639527338: manifesty, 3730/3730 regresji, kompilacja do stabilizacji, artefakt 16617947417); reader-ui PASS (150639585011); request-identity PASS. Budowa indeksu i audyt odsyłaczy wykonane; końcowe bramki grafu i przeglądarki pominięte po regresji. Linux 1530 testów, 5 failures, 14 skip; Windows 1530 testów, 5 failures, 138 skip. Te same pięć testów w obu systemach:
- test_at_dg_pairwise_03_06_09_10: test_mayer_vietoris_boundary_is_constructed_not_asserted, test_merge_manifest_protects_all_unique_labels;
- test_at_dg_pairwise_06_09: test_relative_hurewicz_does_not_apply_five_lemma_to_pi2, test_singular_triangle_gives_correct_hurewicz_h1_signs;
- test_at_dg_pairwise_11_17: test_chain_contraction_sign_proof_is_explicit.
Nie wykryto porażek w testach AP; globalne CI FAIL. Pięć regresji rozliczyć z właścicielami AT/DG, bez osłabiania asercji. Poprzedni raport 03: wizualny odbiór AP 35 stron na 60dcc28; nowego artefaktu nie obejrzano w tej partii. Nie nadawano formalnego PASS.

## Uzgodnienie ITER6
Porównano trzy wersje czterech rejestrów na przypiętych commitach. Zmiany po stronie ITER6 i kandydata rozłączne na poziomie bloków książek; zachowano metadane kandydata. Wstawiono dokładne obiekty bloków ITER6: rejestr kanoniczny i inwentaryzacja — AT; M/E — AT oraz AM2. Osiem pozostałych zmienionych ścieżek ITER6 przeniesiono jako dokładne bloby, w tym aktualne AT-17, AM2-28, plany, raporty i znacznik AM2. Źródła AP/AA/ALG/DA niezmienione. Nie awansowano statusów. Porównanie jest techniczne, nie jest recenzją AT/AM2.

Następnie: kontrola końcowego PDF z trzeciego CI, rozliczenie regresji AT–DG z właścicielami, sprawdzenie nowych zmian ITER6 i właściwy odbiór wykonawczy aktualnych wejść; formalizacja rejestrów i usunięcie tymczasowego wrappera dopiero przed integracją produkcyjną. Nie powtarzać odebranych audytów matematycznych.
