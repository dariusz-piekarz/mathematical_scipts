# RTPC-27 — druga stabilizacja teorii sekcji 7, partia 2 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14. Poprzedni punkt wznowienia 13b394f76b3edee4a2288ec1eed3ab76831d247f (raport fc24f20c335ecc512f2b59b6430fba347d36d914). AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, wskazane standardy, plan globalny, inwentaryzacja i rejestry ponownie pobrane, bloby zgodne z poprzednim punktem. Raport naprawczy 28f6ff5f928295ab7b8f23a7485b04cd302c9d89, pierwszy odczyt f3d48a0f3aec19d5d0988f2a22c6bcfcad256571. Aktualne źródło ITER6 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 2797–2991 znakowo identyczne z wersją 36c0763063ce9d9b81cf9ad6abab0f542cc827de (blob 848c0f1d67394550d70a8de917c21c8ff1010b3e). Odczyt teorii obejmuje wyłącznie wiersze 2951–2990.

| Jednostka | R3 | S3 | Stabilizacja 2 |
|---|---|---|---|
| rem:birkhoff-domain15b | PASS | PASS | PASS |
| uwaga o zbieżności bezwarunkowej (wiersze 2975–2990) | PASS | PASS | PASS |

Pierwsza uwaga: poprawnie przeciwstawia dwa uprzednio odebrane przykłady tej samej reguły t↦e_t na różnych przestrzeniach z miarą. W obu słaba mierzalność i całkowalność Pettisa z zerowymi całkami są udokumentowane; w przypadku miary Lebesgue'a dowolnie małe komórki pozwalają na oszacowanie sum znaczonych w tej szczególnej ortogonalnej konstrukcji, natomiast miara zero-jedynkowa wymusza komórkę miary 1 w każdym przeliczalnym podziale. Tekst jawnie ogranicza tę obserwację do konkretnych przykładów, nie ustanawia ogólnego kryterium ani nie sugeruje, że miara Lebesgue'a wystarcza do równoważności całek. Cytowanie literatury zachowane bez zmiany; nie wykonywano osobnej weryfikacji bibliograficznej.

Druga uwaga: bezwzględna zbieżność szeregu w Banachu implikuje bezwarunkową zbieżność dzięki zupełności i oszacowaniu norm skończonych ogonów; kierunek odwrotny fałszywy w ogólności, zgodnie z udokumentowanym przykładem szeregu e_n/n w przestrzeni Hilberta z RTPC-23. Przywołany przykład rzeczywiście wykorzystuje tę samą serię dla całki Birkhoffa i rozbieżny szereg norm dla całki Bochnera. Uwaga nie utożsamia kryterium Bochnera z samą sumowalnością norm dowolnego szeregu, lecz wyjaśnia różnicę w tym kontekście. Brak odwrotnej implikacji Birkhoff–Pettis potwierdza drugi lokalny kontrprzykład, a wyjątek dla silnie mierzalnych funkcji wynika z poprzednio odebranego wniosku. Typy przestrzeni i kwantyfikatory odziedziczone jednoznacznie z kontekstu. Bez ponawiania rachunków przykładów lub szeregu.

4/4 różnych celów odsyłaczy teorii: lokalne ex:birkhoff-not-strong15b, ex:pettis-not-birkhoff15b (całe przykłady znakowo identyczne z pierwszym odczytem), cor:birkhoff-strong-pettis15b (wraz z dowodem znakowo identyczny); RTPC-23 39db9c77e4311609e37f6a24a9940400621965af (ex:birkhoff-not-bochner15b). Dodatkowe bloby zależności przykładów RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868 i FA-13 a929412e3ed8784163d6fd3101c468d518a836a3 potwierdzone zgodne. Bilans środowisk obu uwag PASS. Bez nowych defektów, zmian źródła, wykonawczego resolvera ani CI/PDF. Formalne E3/DG-01 nadal otwarte.

Pierwsza stabilizacja: 60/60 jednostek, 49/49 teorii, 39/39 dowodów, 11/11 przykładów. Druga stabilizacja: 30/49 teorii, 23/39 dowodów; sekcja 7 partia 2: 2/2 teorii, bez formalnych dowodów. Kontrprzykłady pozostają w trybie 1+1, sceptyczny odbiór otwarty.

**RTPC-27 — Następnie:** druga stabilizacja teorii sekcji 7, partia 3 — mnożniki skalarne całki Birkhoffa. Jedna jednostka i jeden dowód. Bez ponawiania wcześniejszych partii ani historycznych rachunków.
