# AZ1-43 — aktywacja (20.12.2026)

Baza i rodzic: `9de99385ba1dd09c3143f7259a39c4ec4835a164`. Zakres: wyłącznie AZ I. Delta od sprawdzonej bazy `568b2044bdb633f969cccd7f482404444112e355` dotyczy tylko przygotowania TD4-19 i nie zmienia wejść AZ I.

## Świadectwa

- Przygotowanie: 2026-12-19-AZ1-43-preparation.md.
- Audyt naprawczy: 2026-12-20-AZ1-43-repair.md.
- E3/DG-01: 2026-12-20-AZ1-43-e3-dg01.md, 15/15 jednostek, 12/12 dowodów, tekst ciągły 4/4; direct E3 1/1 istniejącej konstrukcji (0 samodzielnych przykładów).
- DK-01: 2026-12-20-AZ1-43-s3-r3.md, R3 i S3 osobno 15/15 PASS.
- Szkic `262b06aeb16f7a7ec212ffa0b54981eaceec78ac` → aktywny blob `53b676f0db93df56b9e1a286131d7201f0709a43`. Zmieniono tylko pierwszy wiersz (komentarz); pozostałe bajty identyczne. Szkic zachowany do formalizacji.
- 18/18 właścicieli zgodnych z DK-01:
  - AZ1-42: `4211c95875af495a0bc03592668b238388a3c468`.
  - AZ1-21: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`.
  - AZ1-09: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`.
  - AZ1-38: `027731538aa77ff1f88fa6b10207f5f4f4e926a8`.
  - ME-08: `f3b6b0a687891c507585dabd9738ef8acad83c7b`.
  - AZ1-30: `4cd515ed574a6b4398244d5c9714148058ee8d03`.
  - AZ1-36: `1e646c4b27adfb1de2d23f45969f8b704c361a0d`.
  - AZ1-10: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`.
  - ME-16: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`.
  - ME-20: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`.
  - AZ1-19: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`.
  - HA-03: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`.
  - ME-21: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`.
  - AZ1-20: `1393eb8b87ef2386463e5034baa3a3abf2ec9288`.
  - ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`.
  - ME-17: `055bac887817f29c183970646777a497e22271d9`.
  - ME-14: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`.
  - ME-18: `e009b08a5d480c55402cbf29d717e9c74805d26a`.
  Statusy właścicieli bez awansu; użyte kontrakty niezmienione.

## Aktywacja i sprawdzenia

- Katalog, master, manifest AZ1 i cztery rejestry uzgodniono atomowo. 47/50 aktywnych; AZ1-43 na pozycji 43, AZ1-47–50 na pozycjach PDF 44–47. Zachowano identyfikatory i etykiety, zaktualizowano kontrolę AUX.
- E0, in_progress, DK-01 PASS na zgodnym źródle; formalne E3/DG-01 i R/CI/PDF/S pozostają otwarte. AZ1-40 i jego odrębna formalizacja bez zmian.
- Regresja zakresowa `python tools/tests/test_complex_analysis_i_final_scope.py -v`: 3/3 PASS, rzeczywiste 47 aktywnych źródeł i 19 zewnętrznych źródeł, parser i resolver z przypiętej bazy, lokalne wycinki właściwych rejestrów. 20 etykiet, 51/51 kwalifikowanych do 42 celów, 8/8 lokalnych odsyłaczy AZ1-43; brak kolizji z innymi rozdziałami AZ I.
- `python tools/generate_measure_manifests.py --check --book AZ1`: PASS na izolowanym lokalnym commicie zawierającym rzeczywiste 47 źródeł i katalog, 47/47 SHA256 i rozmiarów zgodnych. SHA256 rozdziału: `1620b0453b3afba41a9b64280e030a7465afa1a7e4bc114aab436bbe7cd49105`, 47862 bajty.
- Terminologia: 0 trafień nietangenc/tangencjal w aktywnych źródłach; zachowano granice niestyczne.
- Produkcyjny CI/PDF i resolver jeszcze nieodebrane; oględziny PDF otwarte. Bez pełnego checkoutu i globalnej regresji. Bez ponawiania zakończonych audytów matematycznych.

**AZ1-43 — Następnie:** odbiór automatycznego zakresowego CI/PDF i resolvera oraz formalizacja na aktualnych wejściach; po odbiorze wycofanie nieaktywnej kopii szkicu.
