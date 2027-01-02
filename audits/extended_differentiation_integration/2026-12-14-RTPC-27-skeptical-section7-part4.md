# RTPC-27 — sceptyczny odbiór sekcji 7, partia 4 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 9e39b6eea1e691f8a4f99662d5e81a78b9e684fd; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 3207–3331. Raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf, naprawa 8b01a7b7c1cb1f72b7c0ad3f0a8c14272615f64e, pierwsza stabilizacja a285aed109bb107cf23a106e57fb87455c1241d7, druga stabilizacja 14d7e5809f8d939e02c0ec6615c4a9bc63b69800, poprzedni punkt wznowienia 0a9f140424ebd898bdd4092a9eba1386ca559b19. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c; bloby standardów i planu zgodne z poprzednim punktem. Aktualny blob identyczny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| thm:birkhoff-vector-measure15b | PASS | PASS | PASS (2+1) |
| Tekst ciągły o nieskończonej wariacji | PASS | PASS | PASS (1+1, bez dodatkowej jednostki licznikowej) |

Hipotezy: zupełna dodatnia skończona miara, Banach nad R lub C, całkowalność Birkhoffa f. Ograniczenie do każdego mierzalnego A jest całkowalne w tym sensie na przestrzeni z miarą ograniczoną, również dla zbioru pustego; m_Bi ma zatem właściwą dziedzinę i wartości w X. Hierarchia całek zapewnia całkowalność Pettisa oraz równość m_Bi(A)=P_A(f) dla wszystkich A, nie jedynie dla S. Tożsamość miar przenosi zerowanie na zbiorze pustym i przeliczalną addytywność w normie oraz dokładny wzór na półwariację. Nie potrzeba silnej mierzalności ani całkowalności normy f. Półnorma q_f jest określona i skończona dzięki całkowalności Dunforda, wynikającej z hierarchii. Jednostajna bezwzględna ciągłość półwariacji wynika z twierdzenia o mierze Pettisa.

Dla A,B mierzalnych rozkład na część wspólną i obie różnice uzasadnia odjęcie wspólnego składnika przez skończoną addytywność. Reprezentacja Pettisa i nierówność trójkąta dla skalarnych całek po rozłącznych różnicach dają ograniczenie przez całkę modułu po różnicy symetrycznej; supremum po kuli jednostkowej funkcjonałów daje normę różnicy, także nad C i w przestrzeni zerowej. Nie zamienia się supremum z całką. Wybór delta w warunku jednostajnej bezwzględnej ciągłości zależy od epsilon i f, nie od poszczególnych zbiorów, dlatego wniosek dotyczy dwóch dowolnych ciągów A_n i B_n. Przypadki pustych zbiorów, miary zerowej i zerowej przestrzeni objęte założeniami. Brak nowych defektów.

Tekst ciągły: model atomowy, funkcja i przestrzeń wartości zgodne z wcześniejszym przykładem RTPC-23, którego wzór całek po wszystkich zbiorach identyfikuje miarę z lokalnym przykładem dokładnej półwariacji. Podział przez pierwsze N singletonów i resztę jest skończony, mierzalny i rozłączny. Udokumentowane wartości całek po singletonach oraz rozbieżność szeregu harmonicznego uzasadniają nieskończoną wariację; skończona półwariacja wynika z twierdzenia i skończoności q_f(S). Nie utożsamia się wariacji z półwariacją. Bez ponawiania historycznych rachunków i bez zwiększania mianownika formalnych przykładów.

Zależności zgodne z raportami stabilizacyjnymi: RTPC-23 39db9c77e4311609e37f6a24a9940400621965af, FA-06 4979dd42f42c84bc97491a79baff40933fc080a5. 12/12 różnych jawnych celów odsyłaczy rozpoznano źródłowo na podstawie bieżącego tekstu i zgodnych wcześniejszych odczytów, w tym osiem lokalnych. Jedna etykieta, jeden dowód, stos środowisk zbilansowany.

Rejestry i inwentaryzacja zgodne z poprzednim punktem: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez zmian źródła, przykładów, rejestrów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 7 partia 4: 1/1 jednostka i 1/1 dowód oraz dodatkowa uwaga rachunkowa; sekcja 7 ogółem 8/15 jednostek, 4/8 dowodów, 2/3 przykładów. Sceptyczny odbiór RTPC-27: 40/60 jednostek, 32/49 teorii, 25/39 dowodów, 8/11 formalnych przykładów. Sekcje 1–6 zakończone.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 7, partia 5 — półnorma całkowalności skalarnej, iloraz normowany i operator całkowania oraz istniejąca uwaga. Bez ponawiania wcześniejszych partii i historycznych rachunków.
