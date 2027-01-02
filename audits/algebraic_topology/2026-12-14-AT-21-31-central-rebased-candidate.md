# AT-21–31 — uzgodniony kandydat na aktualnym ITER6 (14.12.2026)

Scalenie techniczne na wyłącznej gałęzi at-21-31-central-preflight-2026-12-14: 28d5c2c186d2ea08588e2fc9b8e29b27b38feb3e, rodzice 2674bf2c69ed7bea8d10c1e9760b6f0ce4f6118a i cf730ffda1bed1f8cbc5f75d7a501e2e409dabf0, drzewo e1c4b72750894d088f69e5c5d32cbbf88e7a8bf3. Wspólna baza 275eaaecb74029eb29ab2de89a6d327de76ec774. Aktualizacja ref bez force, z kontrolą poprzedniego SHA. ITER6 i gałąź AT-34 niezmieniane.

Porównanie kompletnych nietrunkowanych drzew trójstronne, wszystkie 9043 wpisy końcowego drzewa (bez katalogów) zgodne co do SHA, typu, trybu i ścieżki z oczekiwanym złożeniem. Delta AT względem przypiętego ITER6: 133 ścieżki. Jedyne cztery równoległe zmiany to rejestry; dla każdego potwierdzono identyczny porządek 37 książek, niezmienione klucze najwyższego poziomu, zgodność serializacji, zmiany ITER6 wyłącznie w complex_analysis_i i kandydata wyłącznie w algebraic_topology. Złożono obie partycje bez innych modyfikacji.
- catalog/audit_registry.json: e50c741fdee6a7842bd5bc675a234fea50900583
- catalog/example_detail_audit.json: bfb003f72187afd4b687fa95796c1665ff05095e
- catalog/global_detail_audit.json: b0bdcab748b98eefe6c5cf0fd0e216a9df84d3f4
- catalog/global_library_inventory.json: bea5f1350e4e18f22daa7a93760927df336f33cd

Zachowano wszystkie 11 blobów AT-21–31, 6 poprawionych plików regresji, historię audytów i osobny routing; pełne nowe wejścia AZ1-32/33 oraz RTPC-27 z przypiętego ITER6. W trakcie przygotowania ITER6 przesunął się o jeden raport RTPC (bez innych zmian od b8945d7), uwzględniono go w rodzicu cf730ffda1bed1f8cbc5f75d7a501e2e409dabf0. Nie ponawiano matematyki ani nie nadano statusów. Otwarta delta hipotez AT-29 (PR #57), trzy moduły ALG (#50/#52), wykonawczy resolver i CI/PDF. Następnie odebrać naprawy właścicieli, zweryfikować deltę nowych wejść i uruchomić jeden wspólny marker CI na przypiętej wersji. Nie przenosić automatycznie diagnostycznego wrappera na produkcję.
