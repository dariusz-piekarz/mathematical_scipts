# AP-01–06 — formalny odbiór lokalny E3/DG-01 (15)

12.12.2026. Kandydat 65f7c1b8403f9fd3348e89e79fc6f9e95ef7a779; nie jest to potwierdzenie scalenia. Odbiór historyczny i lokalny zachowano bez nowych rund. AP-01–04: raporty 14, 18, 19–26 i 32 dokumentują 7/7 łańcuchów historycznego E3/DG-01, 24/24 etapów 2+1 ośmiu grup adaptacji, lokalne rewalidacje DK-01 i zgodność czterech źródeł. AP-05: raport sceptyczny 06, 7/7 nowych dowodów, historyczne twierdzenie i przykład zachowane, ciało szkicu zgodne wg partii 11, korekta wyłącznie AL-06→LA-06 wg partii 12. AP-06: raport sceptyczny 08, 14/14 nowych/adaptowanych i 4/4 historyczne dowody, zgodność ciała wg partii 11. Przykłady 3+6+6+6+1+0=22; zachowane historyczne odbiory i lokalne naprawy R3/S3. AP-06 jest rozdziałem teoretycznym, z 18 dowodami, zakres przykładów pusty potwierdzony w odrębnym sceptycznym odbiorze; nie dodano nowych przykładów.

| Rozdział | Blob | Przykłady |
|---|---|---:|
| AP-01 | e3d64f8e2fcc48ece1747bbde75e5d6351a7048c | 3 |
| AP-02 | 8e3db6109456cea2e30f50360be24672cff09d8e | 6 |
| AP-03 | fab27aff85f00ad8f51f064afce1b47192234ec9 | 6 |
| AP-04 | 2b155a23e66525c6cdf9781efb5522801e7d97f2 | 6 |
| AP-05 | 51bad8d07f7e4f166b579dc60ff226485972984e | 1 |
| AP-06 | c3a50bae96c11f80748e707f8355b1b5c55ea2ce | 0 |

## Dowody wykonawcze
- CI 49011818880, job 150752672945 success, 3730/3730 regresji algebraicznych, manifesty i stabilizacja AUX/TOC; dokładna rewizja edfdf605d3d8b1fd8a2156f3f4c9c424eef472b3. Artefakt 16633146309, PDF 56 stron, 56/56 obejrzanych poglądowo (wcześniejszy zapis planu), SHA256 c115c8d8b86632cb6433783dac08c3f0a44955d801a0d965e57586733163f37f. Porównanie dwóch kompletnych drzew (8214/8277 wpisów) tej rewizji i 65f7c1b8403f9fd3348e89e79fc6f9e95ef7a779: 244 ścieżki AP, AA, LA, ALG, DA, KAT, wspólnych TeX, manifestu AP, aliasów i backendu, 0 zmian. Master AP i sześć źródeł identyczne. Nie powtarzano kompilacji/PDF. Pełne zadania aplikacyjne 49011818880 FAIL poza AP, nie nadaje się im PASS.
- Produkcyjny CI 49019107091, job 150776199130 PASS, 59/59 testów, syntetyczny merge f98acc5f582a0fc194dafa375beb08d6d5e3d9ef z bazą 4add6c8176b15407e4a6e57970d93aa3a7c021f9. Odczyt artefaktu 16635139937: references.passed=true, 0 blokad, 0 braków w obu indeksach, 28 zaakceptowanych przekierowań, 33 wystąpienia, 0 niezwiązanych istniejących defektów, 0 blokad terminologicznych. RTPC/FSG 49019106926 zatrzymał się przed kompilacją na starym porównaniu SHA zdarzenia. W 65f7c1b8403f9fd3348e89e79fc6f9e95ef7a779 poprawiono wyłącznie przypinanie rzeczywistych rodziców w scope, bez zmiany zadania kompilacji; nowy CI otwarty. Wcześniejszy 49015968762 success. Nie osłabiono ochrony gałęzi.
- Na zgodnych wejściach formalny lokalny E3 i DG-01 6/6, R/CI/PDF 6/6; wpisy AP w czterech rejestrach z zachowaniem historii i dowodów. Formalny odbiór lokalny nie jest jeszcze merge PR #25.
