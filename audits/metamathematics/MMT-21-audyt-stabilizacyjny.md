# MMT-21 — audyt stabilizacyjny źródeł

Stan: d2116341747f18546989bb4e896b17afac18763f.
Blob MMT-21: 647180df7868f79e1a767235b866d70ef7df2ae9.
Blob MMT-18 po korekcie: 8d11081b5c871147c4ecc6f769a8ffabb2a44615.

- Usunięto zależność dowodu lematu o dopisywaniu do kodu beta od wcześniejszej totalności silni i kodowania list: wspólna wielokrotność przez indukcję, Bézout przez najmniejszą dodatnią kombinację, CRT przez niezmiennik pary (A,P). Jawny kod jednoelementowy w dowodzie reprezentacji funkcji p.r.
- Ustalono w MMT-18 jednolitą prezentację predykatu dowodu (liniowy rachunek Hilberta, osobny znacznik aksjomatów PA, p.r. realizacja weryfikatora), zamiast zmieniać prezentację dopiero w MMT-21.
- Rozwinięto argument dla D2: niezmiennik akumulatora lokalnych testów, zgodność śladu z realizacją weryfikatora, kierunek od certyfikatu do lokalnych testów i z powrotem.
- Rozwinięto argument dla D3: wewnętrzna poprawność funkcji charakterystycznych ustalonych formuł ograniczonych; konstruktor dowodów skończonych przedziałów oraz łączenia dowodów instancji; zachowano dwa kompilatory polaryzacji.
- Sprawdzono dedukcję D2 z formalnego modus ponens i D3 z formalnej Sigma_1-zupełności.
- Kontrola strukturalna po zmianach: MMT-21 8 zachowanych etykiet, 23 odsyłacze; MMT-18 13 zachowanych etykiet, 31 odsyłaczy. Wszystkie cele istnieją i są jednoznaczne w MMT, brak błędów zagnieżdżenia środowisk, brak ćwiczeń.

Pozostaje odrębny audyt kontrolny argumentów po zmianach, w szczególności szczegółów wewnętrznej poprawności weryfikatora i kompilatorów. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji w Lean.
