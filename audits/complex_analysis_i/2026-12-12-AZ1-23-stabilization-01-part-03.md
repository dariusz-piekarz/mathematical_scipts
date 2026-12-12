# AZ1-23 — pierwsza stabilizacja, partia 3: sekcja 5

12.12.2026. Wejście 1ff6c9a351ca89af1d5f3f4a33796f052ba4a359; źródło 9533f3ff1739c0beef89c963f4fa55dc3b1e98c2. Odrębny od audytu naprawczego odczyt sekcji 5, czterech środowisk teoretycznych i trzech dowodów, tekstu ciągłego. Zależności zgodne z raportem naprawczym 03: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288; AZ1-22 8fd491133c4462f3b0939d95c2fedd8037502c88; PDE-03 2312e3e42efd784285c58712f17341ed886f5893; PDE-07 dfd8c662d38147ae1a02d655aafdb2d69e24dc22; ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c; ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| Kontekst dystrybucyjny | defekt uzasadnienia | defekt | dodano niepustość V zgodnie z PDE-07 i oszacowanie zapewniające ciągłość dystrybucji wyznaczonej przez skończoną miarę; do celowanego odczytu |
| Phi | PASS | PASS | znak -Δ, współczynnik 1/(2π), wartość reprezentanta w zerze, lokalna całkowalność |
| az1:def:regular-domain-green | PASS | PASS | wartości na domknięciu, biegun, normalizacja i reprezentant |
| az1:thm:regular-domain-green | PASS | PASS | g_w ciągła, rozwiązanie H_w harmoniczne, przesunięcie testu i znak; dodatniość przez zbiory poziomicowe otwarto-domknięte, bez zakładania spójności usuniętego punktu; Weyl i ciągłość reprezentantów, zerowe dane, jednoznaczność |
| az1:thm:regular-domain-green-continuity | PASS | PASS | jednolita odległość r od brzegu, jednostajna ciągłość danych, izometria operatora, wspólna ciągłość H_w(z), borelowska przekątna |
| az1:thm:regular-domain-green-representation | PASS | defekt | skończone oszacowanie modułu, ciągłość potencjału przez rozdzielenie osobliwości, miary z gęstościami i regularność na zwartym nośniku, poprawny znak ΔP; doprecyzowano typ klasycznego rozwiązania oraz skończoność potencjałów przed ich odejmowaniem. Tonelli i Fubini na skończonych borelowskich miarach, wszystkie przekroje całkowalne, przekątna zerowa, Weyl i jednoznaczność. Do celowanego odczytu |
| zgodność z dyskiem i ograniczenia zakresu | PASS | PASS | normalizacja i wartości brzegowe z AZ1-22, regularność przez AZ1-20; bez dodatkowych twierdzeń |

Cztery lokalne korekty. Czysty odczyt dwóch dowodów i definicji Greena, bez zmiany ich treści; nowa hipoteza V niepusty nie zmienia zastosowań dla U i C. Oszacowanie dystrybucji miary dotyczy reprezentacji, nie dwóch czystych dowodów. Pierwsza stabilizacja 13/14 dowodów, 22/23 środowisk teorii; kontekst dystrybucyjny i twierdzenie reprezentacyjne do jednego celowanego odczytu. Sekcje 1–4 zachowane bajtowo. 43/43 lokalnych ref, 16/16 różnych celów sekcji 5 sprawdzonych w źródłach, zbilansowane środowiska. Nie produkcyjny resolver. Następnie odczyt dwóch poprawionych jednostek i druga stabilizacja sekcji 1–2. Bez formalnego odbioru.
