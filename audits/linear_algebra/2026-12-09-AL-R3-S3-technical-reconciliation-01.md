# AL — zbiorcze uzgodnienie R3/S3, odbiór techniczny 01 (09.12.2026)

Właściciel AL-DK01-R3S3-2026-12-09, zakres 28 aktywnych rozdziałów AL, bez przejmowania TS. Odczyt AGENTS.md §4.1a, §5.1, §6, instrukcji CI i pilotażu. Historyczne E3/DG-01 zachować, bez ponawiania odczytów matematycznych. Brak wykonawczego checkoutu repozytorium i narzędzi P2; użyto dotychczasowej procedury, API GitHub oraz kontroli JavaScript na przypiętych danych, nie deklaruje się wykonania P2.

## Uzgodnienie dowodów

Rejestry M/E na 561d2c93a2cf4648ae2d1dd705f034cf937a54f9: 28/28 verified i 28/28 E3, zgodne reviewed_blob 28/28. Raporty diagnostyczne AL-01, AL-02–04 (uzgodniona kolejka), AL-05–06, AL-07–08 oraz dalsze raporty par rozdziałów są podstawą pokrycia. Odczytano zestawienia 18 raportów napraw; ich końcowe bloby odpowiadały 28 źródłom na 561d2c9. Dodatkowa korekta terminologiczna AL-21 (poniżej) zmieniła wyłącznie jedno słowo, bez wpływu na dowód, hipotezy lub odsyłacze. Agregat 653/653 zgłoszeń, 622 wyłącznie S3, 31 R3+S3; rozdziały 28/28. Raporty w ostatniej kolumnie mają nazwę 2026-12-09-AL-<zakres>-R3-S3-repair.md. Tabela identyfikuje historyczne reviewed_blob oraz aktualne wejścia na ec0974363033a2b767457682e9901818ce3527ac; nie jest nowym rejestrem formalnych statusów ani dowodem aktualnego PDF.

| Rozdział | S3 | R3+S3 | Historyczny blob E/M | Blob wejścia CI 2 | Raport napraw |
|---|---:|---:|---|---|---|
| AL-01 | 11 | 1 | `8a6f013ac7452532378293eb6fc01029806e424b` | `c23cdc57f12d5737669fab1ef4cbd558e4bd9424` | AL-01-04 |
| AL-02 | 13 | 0 | `1c73ece0e8677c04b029b49effb15c2ee9608454` | `4e291e39c0c776ac1443f4a25380137c41ce347d` | AL-01-04 |
| AL-03 | 14 | 0 | `640ffe69fe40434bd0fac40e3cd0bf5200ca20ac` | `fce3bba2b01dfca4f7e0fd801bef29d4878eca76` | AL-01-04 |
| AL-04 | 10 | 2 | `c075855bcf6add675869b2af83c5b8c16e26f6ca` | `c5b14960111a7d307e3ff9eb02396131b0956a7a` | AL-01-04 |
| AL-05 | 12 | 0 | `f9d89ce11dc6a0b0118edc4a7b2dc6a8fd82dc84` | `ce54c806a22816b51bdeff322dbaab776f1f1cd2` | AL-05-08 |
| AL-06 | 13 | 1 | `c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508` | `b4d265c0973e71ac2b5181e3c4ff449961275f47` | AL-05-08 |
| AL-07 | 20 | 1 | `a46d4d5447752bef389a711697654c8de3bd95e0` | `0b4a34cd83d162153b28dac2c2cb144613d845ab` | AL-05-08 |
| AL-08 | 28 | 1 | `b7f12d0427b8c5746d760457231836c04198ee47` | `3d4b8e35e9e34a9862a3f694cc2eae52c00cf383` | AL-05-08 |
| AL-09 | 26 | 1 | `56f2b42851c26ce0d328e40c1a9e1d38e39e79d3` | `ac28fa4860d3eca24438e65eab8d3a958b0c7683` | AL-09 |
| AL-10 | 34 | 2 | `ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f` | `f85a9195b0ac27177a3a4b3bb1a003cd969b7b8d` | AL-10 |
| AL-11 | 34 | 2 | `ff1ca39cbd4b715c610635abe9ed8768206656d4` | `569958d13750da3a2c9b71d2fb2a898e44127988` | AL-11 |
| AL-12 | 27 | 2 | `171edf2ced4448e5c4c00f9c111edaaa930e51bc` | `b54051914767b60af4d130374d73bcf0132fc5c7` | AL-12 |
| AL-13 | 27 | 3 | `8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2` | `513fb3ab6cd811eb9d931ae8485f70268b1b6d89` | AL-13 |
| AL-14 | 35 | 1 | `bee81195df7b4f31eac0b4a1c75628bf0e68d3d7` | `38b59ecd39ae7f09516d79fa3bb283cba368c11e` | AL-14 |
| AL-15 | 38 | 1 | `0ebdd22af0b85d4b0f3449e257394c70258283eb` | `1131522b4942d748c9d8e5e94cc1a0a4d18022c4` | AL-15 |
| AL-16 | 34 | 0 | `77860af906f2b48f5d744d6cc52e762af83f8611` | `fe3437900b1899f83fad97659bd94cd43aece2bc` | AL-16 |
| AL-17 | 25 | 0 | `9a4e07619eda64faff518ce4a0813e0aefd56146` | `899ccfb69d8e6fc72e13c37c85ed8d452561c7ca` | AL-17-18 |
| AL-18 | 9 | 0 | `390c29d79128505a9a09a077d1c91efd63373a46` | `c7cc1f25bb74d61d31274725ffc57c370d29285d` | AL-17-18 |
| AL-19 | 25 | 0 | `f69eea630279c7d78d4b85dea9e5fe9293f66d22` | `528cc640884dd7e95a0b68fe115e07f1f452dcf8` | AL-19-20 |
| AL-20 | 17 | 0 | `5c175e72b264b00124b370fb703c6626f6e80abf` | `08423a0cff7acb0c97969b704f5000c235640d44` | AL-19-20 |
| AL-21 | 17 | 1 | `5585eb9cacb929cdb2e8aefc8469a94d7a3e7472` | `fd1e9513f387ba5d380e7c886a558e06b7d09f13` | AL-21-22 |
| AL-22 | 16 | 0 | `ff724e100a4af0c041132e93a2fa63dbfddd64fb` | `c2d1bb55d7398d243e9a5ba143f29e4e614c15c1` | AL-21-22 |
| AL-23 | 17 | 1 | `a893350161a66a54ba6d664a8738dd3409f07581` | `3658cf2db3afc3732e5d2967d2af9f0e6340121e` | AL-23-24 |
| AL-24 | 19 | 0 | `3a3b3bbe1087228d1bc098a14f8d6689047b4fb2` | `4b557f676b76ba14b6b74c5b1e804e4141d96654` | AL-23-24 |
| AL-25 | 22 | 2 | `88852ca138c0eb98b8c3e58073c84fed2b77b196` | `09ede1d6fa6c79768fb38419d2c4c4c8edf57e26` | AL-25 |
| AL-26 | 17 | 3 | `df790bb444afeefd295c86ff1d45bcb579f80a4f` | `2178db8bb0ffdefb8cebc6ccdc02b9bc82d2fd7d` | AL-26 |
| AL-27 | 32 | 3 | `172b74611e1607b8735286eabf841f19b17b2b60` | `bd03a676e0093cd3a0480253f086b2a250b82a09` | AL-27 |
| AL-28 | 30 | 3 | `85ad5c399efde42ac18ac22d7322fd2082e77a57` | `ed91c5e9aff52d813fb42c18e7bd196aa1750c2d` | AL-28 |

## Techniczny odbiór

- Manifest AL: 28 sum SHA-256 i rozmiarów przeliczono z danych base64 Git na 69b4ae2ccd9371bd6006d3b988addfcdfe12f4d1. Algorytm SHA-256 sprawdzony na wektorze abc; przed zapisem zweryfikowano aktualne bloby, rozmiary i kolejność katalogu. Zapis e665ef4360f5f571aee0a951bf597d9cffda710d. Nie wykonywano rzeczywistego Python CLI generatora; --check w CI jest nadal wymagane.
- Żądanie 561d2c93a2cf4648ae2d1dd705f034cf937a54f9, jedyny rodzic e665ef4360f5f571aee0a951bf597d9cffda710d. Workflow linear-algebra-chapter.yml (AL i TS są wspólnym zakresem kompilacji, brak izolowanego odbioru całego AL). Run 48314128084, job 148338833981: bramka żądania PASS, diagnostyka AL/TS PASS; FAIL w Validate linear algebra chapters, imports, catalog and terminology: AssertionError AL-21, wiersz 625, Use suma zbiorow. Kolejne testy i kompilacja pominięte. Nie uznawać tego przebiegu za odbiór.
- Przeskanowano 28/28 rozdziałów AL na 561d2c9 pod kątem obu reguł terminologicznych z tej bramki, z granicami słów Unicode. Jedno wystąpienie: „unię” w AL-21. Korekta w kontekście „sumę dostatecznie małych otoczeń wartości własnych”, bez zmiany matematycznej i z odczytem zapisanego patcha. Jednocześnie odświeżono odpowiednią sumę kontrolną manifestu. Commit aa88ca85c61ae9d486df555a404ba45e024a53a9, AL-21 blob fd1e9513f387ba5d380e7c886a558e06b7d09f13, manifest b1017b5b2dd049fe631f4faf7b07303c0b5b01cd.
- Ponowne żądanie ec0974363033a2b767457682e9901818ce3527ac, jedyny rodzic aa88ca85c61ae9d486df555a404ba45e024a53a9. Run AL/TS 48314769096, przy pierwszym odczycie queued; dodatkowa bramka terminologiczna 48314769400 queued. Oba żądania opublikowane jako osobne commity bez force, na potwierdzonym HEAD.

## Otwarte

Aktualny CI (w tym check manifestów), odbiór wizualny PDF, globalna kontrola zależności i spójności, w szczególności wpływ notacji śladu częściowego AL-10 i nowych doprecyzowań na zastosowania poza ich jednostkami, wykonawcza kontrola resolvera. Formalne rejestry M/E i kanoniczny rejestr pozostawione bez zmian: nie przepisywać dawnych odczytów na nowe bloby ani dawnych CI/PDF na nowe wejścia. Po uzyskaniu odpowiednich dowodów aktualizować wyłącznie wpisy AL z zachowaniem historii i zgodnie z bieżącym AGENTS.md. DK-01 pozostaje formalnie otwarte. Następny krok: odbiór run 48314769096, naprawy ewentualnych usterek technicznych i wizualny odbiór aktualnego PDF.
