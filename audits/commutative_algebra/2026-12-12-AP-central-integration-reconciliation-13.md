# AP-01–06 — centralny kandydat zakresowy, partia 13

Baza ITER6 cb02ec52f08a976c2200b26f6fec15bd3d7b53bf, kandydat AP adafff6b7502064129e327311a9bdef690c6216c, wspólny przodek 97847486d5d4238455e42e23171ecb6dd228f896. Pełne trzy drzewa Git (recursive, truncated=false): 129 zmienionych ścieżek AP, 92 ITER6, 7 wspólnych; brak wspólnych zmian plików źródłowych rozdziałów. Bez zmian źródeł AP, AA, ALG i DA względem odebranego kandydata AP. Zachowane wszystkie 85 wyłącznie docelowe zmiany. Wykluczono wrapper stagingu oraz historyczny marker aa-tg-validation (zachowano wersję bazy).

Pięć struktur JSON uzgodniono trójstronnie po kluczu książki. Zmiany bloków AP/AA/DA/ALG I–III i LIE/AT są rozłączne. Katalog 36 książek (LIE 27, AP 6); catalog_blob rejestru E wskazuje nowy katalog. Zachowano listę drafts z ITER6 w DG-01 i metadane zakresu AP inwentaryzacji. Uzgodnione bloby:
- .github/workflows/aa-tg-validation.yml: 3be085db157bf8f02ee033c7464fe99fc169ab38
- catalog/audit_registry.json: 03749ec3fdc4b0fb7e2dd28974d57c292bc99839
- catalog/books.json: dfeecf0cbb847ded3e44cb655ccdc895032e6cb2
- catalog/example_detail_audit.json: 0391e0fe9f0602ef840b19acf953ac3597d4d107
- catalog/global_detail_audit.json: 05ee87d8ed890929e07b75ef455362a10d962f09
- catalog/global_library_inventory.json: 6684402116296473fd8bbc734c37c7642177577e
- tools/test_ci_routing.py: 0e3d43ec99caa0baa61ef4fea54e9537ebe75903

Workflow aa-tg-validation zachowuje wszystkie kontrole i artefakty LA i CAT z bazy oraz dodaje AP (łącznie 8 książek, bez osłabienia bramki); test routingu łączy kontrakty LA, CAT, AT i AP. To rzeczywista zmiana infrastruktury, więc konieczny odbiór wykonawczy routingu i porównanie regresji na przypiętej bazie/kandydacie. Nie zaliczono ich statycznym uzgodnieniem. Poprzedni CI/PDF AP 49011818880 oraz raport partii 12 zachowano, nie deklaruje się zgodności wszystkich wejść kompilacji po rozszerzeniu wspólnego workflow. Wymagane formalne E3/DG-01 pozostają otwarte. Ochrony gałęzi nie zmieniono. Zadanie centralne #24.
