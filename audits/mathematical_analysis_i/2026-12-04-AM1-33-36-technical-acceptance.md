# AM1-33–36 — odbiór techniczny E3 i DG-01

04.12.2026. Migawka 62360475f4d052d55886eb0cad02213fdd99af9c. CI [47424226379](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47424226379) zakończone success, commit 95266d1e068c59f601dd69d28c1cff76efc27137. Porównanie do 3659f735bc84d421fdb8c20fa9c7d79ef8938158 nie wykazało zmian w źródłach książki, jej workflow ani źródłach AF/ME/RTPC/GMT; zmiana preambuły aplikacji AM1 poza zakresem PDF książki. Następny commit 62360475f4d052d55886eb0cad02213fdd99af9c dodaje wyłącznie raport ALG. Cztery aktualne bloby źródłowe zgodne z rejestrami E i DG.

| Rozdział | Blob | Dowody | Jawne przykłady | Rysunki | Fizyczne strony PDF |
|---|---|---:|---:|---:|---|
| 33 | cae2e6fcc0cefa3824edf9494ddb119cd2885cae | 10 | 7 | 3 | 240–247 |
| 34 | 2aad88b9c12019f7f642796ebf8730125891ff18 | 27 | 0 | 23 | 248–270 |
| 35 | 2a1c2ccb96f98816403e0d8bf409d16651a0cdd8 | 20 | 9 | 2 | 271–283 |
| 36 | 0b6c415a0fe3b86b172209ed1e81e2fc82afa4db | 4 | 2 | 1 | 284–288 |

Wykorzystano raporty 2026-12-04-AM1-33-34-36-audyt.md, 2026-12-04-AM1-34-36-stabilizacja.md oraz 2026-12-04-AM1-34-35-potwierdzenie.md. Według tych raportów wszystkie cztery rozdziały mają stabilizację 2+1 (kontrola sceptyczna tego samego audytora, nie inna osoba). 61 dowodów, 18 jawnych przykładów, 29 rysunków; AM1-34 ponadto przykłady śródtekstowe oraz wcześniejsza kontrola numeryczna 5208 punktów wykresów. Nie powtarzano pełnych audytów.

Pobrano bezpośrednio ZIP artefaktu 15890197560; test integralności ZIP PASS. SHA256 ZIP: 9403a76bb90d08f075b72532393d6c3e7ce7d9621de7bd7ea1ab193a4eaf4e91 (zgodny z wcześniejszym raportem). SHA256 samego PDF: 4dbf8abbcd71d053bf6521cbd140cea6f64b66641cf85a6b1f219112c771d86c. PDF 288 stron; zakładki potwierdzają zakres 240–288 (drukowane 234–282). Wszystkie 49 stron wyrenderowano i obejrzano w sześciu arkuszach kontaktowych po 460 px szerokości na stronę. Sprawdzono skład, rozmieszczenie wykresów, podpisy i listing Simpsona. Ekstrakcja: brak ciągów ?? oraz bloków poza marginesami 20 pt poziomo i 10 pt pionowo. Nie jest to ponowna kontrola każdego znaku w dużym powiększeniu. CI i wizualna kontrola PDF PASS.

Wynik: formalne E3 i DG-01 dla AM1-33–36. Bez zmian TeX. AM1-18: E3 nadal oczekuje na decyzję o przykładzie pierwiastków zespolonych. Globalny audyt spójności pozostaje odrębny. AM2 bez zmian.
