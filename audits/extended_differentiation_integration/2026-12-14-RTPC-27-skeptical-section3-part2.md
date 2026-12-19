# RTPC-27 — sceptyczny odbiór sekcji 3, partia 2 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 ad6f72232fdcca473e66ef369f35aad06f537198; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 915–1370. Raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf, naprawa a7757d53249c26a57309fb55a567bb8d1d57fe44, pierwsza stabilizacja f22000201ea9d66a51be67d9e7aff5a269bfb82d, druga stabilizacja 85363d3044507b174add76ef6988ce877a4905c7, poprzedni punkt wznowienia c720b60532693a715b59100fdf983d4474dd67ef. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c. Początkowo sprawdzono starszą gałąź kontynuacji, ale właściwy aktualny odbiór wykonano na ITER6; blob zgodny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| def:vector-semivariation15b | PASS | PASS | PASS |
| rtpc:ex:ell2-exact-semivariation | PASS | PASS | PASS (1+1) |
| rtpc:thm:general-semivariation | PASS | PASS | PASS (2+1) |
| thm:pettis-semivariation15b | PASS | PASS | PASS (2+1) |
| thm:pettis-variation-bochner15b | PASS | PASS | PASS (2+1) |

Definicja: kula funkcjonałów niepusta także dla X=0; skalaryzacja jest przeliczalnie addytywna w R/C i ma skończoną wariację. Supremum w rozszerzonej półprostej nie zakłada z góry ograniczoności miary. Dominacja przez wariację nie implikuje addytywności półwariacji. Przykład l2: zachowano udokumentowane rachunki; przypadek pusty, nieskończony A, bezwzględna zbieżność skalarna i funkcjonał osiągający supremum także nad C są rozliczone. Nie zakłada się sumowalności norm miar atomów.

Twierdzenie ogólne: punktowa ograniczoność rodziny J_X(m(B)) wynika ze skończonej wariacji skalarnej, a X' jest Banachem; nie wymaga refleksywności X. Dolne oszacowanie przez normowanie, górne przez grupowanie znaków części rzeczywistej i urojonej; stałe 2 i 4 nie muszą być optymalne. Formuła supremum poprawna także gdy z_j=0, faza sprzężona odpowiada liniowości nad C. W argumencie ciągłości od góry użyto normowo zbieżnego szeregu, nie jego bezwzględnej zbieżności; rozłączne różnice są mierzalne, a ich normy oddzielone od zera przeczą addytywności przeliczalnej. Argument limsup przy dowolnej dodatniej mu używa wyłącznie sumowalnych miar A_n, monotoniczności oraz zerowania wariacji skalarnej na H; nie wymaga skończoności, sigma-skończoności ani zupełności mu.

Pettis: skalarna całkowalna gęstość, faza mierzalna z przypadkiem zerowym i jednostajna aproksymacja prostymi funkcjami z kuli skalarnej; brak zamiany supremum z całką. Każdy funkcjonał może mieć inny mnożnik; reprezentant należy do L∞. Jednostajna kontrola q_f z twierdzenia ogólnego oraz różnica charakterystyk o module najwyżej 1 dają ciągłość w metryce różnicy symetrycznej, bez założenia Bochnera.

Kryterium Bochnera: RN stosuje się do dwóch skończonych dodatnich miar z bezwzględną ciągłością; nierówność dla ustalonego funkcjonału wynika z testowania po wszystkich mierzalnych zbiorach. Nie wolno brać nieprzeliczalnej sumy zbiorów wyjątkowych: silna mierzalność zapewnia istotnie ośrodkową podprzestrzeń, przeliczalna rodzina normująca zapewnia wspólny zbiór zerowy, a przypadek Z=0 rozliczony osobno. Zupełność miary i silna mierzalność gwarantują mierzalność normy. Kryterium Bochnera daje całkowalność, wcześniejszy kierunek równość wariacji. Kontrprzykład e_t pokazuje istotność silnej mierzalności; wersja Birkhoffa zachowuje tę hipotezę. Nie potrzeba własności Radona–Nikodyma przestrzeni X.

Zależności zgodne z raportami stabilizacyjnymi: FA-06 4979dd42f42c84bc97491a79baff40933fc080a5, FA-10 b274553bd95a29c9ef8ee594b1460a25a1951c81, FA-13 a929412e3ed8784163d6fd3101c468d518a836a3, ME-16 9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8, ME-18 e009b08a5d480c55402cbf29d717e9c74805d26a, RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff, RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868. 20/20 różnych jawnych odsyłaczy rozpoznano z bieżącego tekstu i zgodnych wcześniejszych raportów. Pięć etykiet, stos środowisk zbilansowany; trzy dowody i jeden przykład. Rejestry: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez nowych defektów, zmian źródła, rejestrów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 3: 7/7 jednostek, 5/5 dowodów, 1/1 przykład sceptycznie odebrane. Sceptyczny odbiór RTPC-27: 18/60 jednostek, 15/49 teorii, 12/39 dowodów, 3/11 przykładów. Obie stabilizacje teorii i pierwszy odczyt przykładów zakończone.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 4 — twierdzenia graniczne, zbieżność skalarna i normowa całek, zbieżność względem półnormy całkowalności skalarnej i norma supremum po zbiorach. Trzy jednostki, dwa dowody. Bez ponawiania sekcji 1–3 i historycznych rachunków.
