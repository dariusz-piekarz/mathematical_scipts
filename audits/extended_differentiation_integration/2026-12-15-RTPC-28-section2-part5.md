# RTPC-28 — audyt naprawczy sekcji 2, partia 5 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja raportu 2026-12-15-RTPC-28-section2-part4.md, bez ponawiania dowodów charakteryzacji RNP. Blob wejściowy bf1a3a43a32ba9c5fdaf16ae6d5db6951a97b95a, końcowy 74dd90f4c87aaba6e8c6b48687422afc389dd615; commit b74636c880fc24a81cd9293193670ff7ae25a780.

- rtpc:cor:rnp-inheritance: R3 — jawne oszacowanie stałej Lipschitza po złożeniu z odwrotnością izomorfizmu oraz przejście do granicy ilorazów różnicowych przez ciągły operator liniowy; dla domkniętej podprzestrzeni wykorzystano zupełność, domkniętość i normę odziedziczoną. S3 — wspólne ciało skalarów, typ izomorfizmu i przestrzeni, jawne odsyłacze oraz zakres prawie wszędzie.
- ex:lipschitz-no-derivative15b: R3 — sprawdzono izometryczność krzywej t -> |t-s|, ewaluację w t i brak granicy dwustronnej; prawostronna granica punktowa poza t jest nieciągła, więc także brak granicy w normie supremum. S3 — typ krzywej, dopuszczalne przyrosty, ciało skalarów, typ i ciągłość ewaluacji, odsyłacze do wcześniejszego kontrprzykładu miarowego i charakteryzacji RNP.
- rtpc:ex:L1-no-RNP: R3 — sprawdzono izometryczność krzywej klas funkcji charakterystycznych, normę różnicy ilorazów dla h i h/2 równą 1, oraz brak gęstości Bochnera miary wektorowej A -> chi_A przez sprzeczność z różniczkowaniem jej funkcji pierwotnej. Jawnie dodano zerowanie na zbiorze pustym. S3 — ciało skalarów, sigma-algebra, klasy L1, parametry, dziedzina miary, typ gęstości i zapis całki Bochnera. Rachunków poprawnych nie zmieniano.

Trzy jednostki, jeden proof, dwa przykłady. Kontrola statyczna: etykiety zachowane, środowiska zbilansowane, wszystkie trzy cele odsyłaczy obecne w RTPC-28; tekst poza zakresem partii identyczny. Zależne bloby RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff i RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77 bez zmian. Nie uruchomiono resolvera globalnego ani CI/PDF.

Stan: 17/36 jednostek objętych audytem naprawczym, 14/27 dowodów, 3/5 przykładów. R3/S3 naprawy, nie czysty odczyt stabilizacyjny, 0/2. DG-01 in_progress, E0, bez awansu rejestrów i formalizacji.

**RTPC-28 — Następnie:** audyt naprawczy końcówki sekcji 2, partia 6 — reprezentacja całkowa krzywych Lipschitza, uwaga o twierdzeniu Rademachera i RNP oraz miara gradientowa funkcji BV. Bez ponawiania wcześniejszych partii.
