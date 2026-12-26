# AZ1-42 — aktywacja (19.12.2026)

Baza: `c14734e15a62ba1566b7e2935171ba69675b46a7`. Zakres: wyłącznie AZ I; bez zmian matematyki i bez uruchamiania dodatkowej kompilacji.

## Świadectwa

- Przygotowanie: 2026-12-18-AZ1-42-preparation.md.
- Audyt naprawczy: 2026-12-18-AZ1-42-repair.md.
- Wspólny E3/DG-01: 2026-12-18-AZ1-42-e3-dg01.md, 11/11 jednostek, 9/9 dowodów, 4/4 sekcji, 0/0 samodzielnych przykładów; sprawdzenie konstrukcji i rachunków w dowodach.
- S3/R3: 2026-12-19-AZ1-42-s3-r3.md, R3 11/11 i S3 11/11, wprowadzenie oraz tekst ciągły 4/4 sekcji; zachowane poprzednie świadectwa.
- Szkic `0b166276704f60dad6ad124b8725d1d48b2386cd` → rozdział aktywny `4211c95875af495a0bc03592668b238388a3c468`. Zmieniono tylko pierwszy wiersz (komentarz). Równoważność bajtowa pozostałej treści potwierdzona testem. Szkic nadal poza katalogiem i masterem, zachowany do formalizacji.
- 16/16 właścicieli zgodnych z poprzednim świadectwem:
  - HA-12: `ff9c0e93d56aaa70b3604f38ebf1938aca05177b`.
  - AZ1-41: `f4b2203940cf7486402a69efa0132bf6f2820e1e`.
  - ME-14: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`.
  - AZ1-21: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`.
  - AZ1-10: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`.
  - AZ1-20: `1393eb8b87ef2386463e5034baa3a3abf2ec9288`.
  - AZ1-11: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`.
  - HA-03: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`.
  - HA-09: `3a512c37ff793c7773f9a18733521964ec11a80c`.
  - AZ1-19: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`.
  - ME-08: `f3b6b0a687891c507585dabd9738ef8acad83c7b`.
  - AZ1-09: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`.
  - ME-16: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`.
  - ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`.
  - ME-20: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`.
  - ME-21: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`.
  Statusy właścicieli ME bez awansu; użyte kontrakty niezmienione.

## Aktywacja i sprawdzenia

- Katalog, master, manifest AZ1 oraz cztery rejestry uzgodniono atomowo. 46/50 aktywnych; AZ1-42 po AZ1-41, pozycje PDF AZ1-47–50 = 43–46; identyfikatory i etykiety zachowane. E0, in_progress, DK-01 PASS na zgodnym blobie, CI/PDF/R/S unknown. Zachowano pozostałe świadectwa i statusy.
- Regresja zakresowa `python tools/tests/test_complex_analysis_i_final_scope.py -v`: 3/3 PASS, rzeczywiste 46 aktywnych rozdziałów i 17 zewnętrznych źródeł, parser i label_registry z przypiętego commitu, lokalne wycinki właściwych rejestrów. 16 etykiet, 45 kwalifikowanych, 13 lokalnych odsyłaczy AZ1-42; brak kolizji z innymi rozdziałami AZ I. Dwa wcześniejsze zewnętrzne źródła AA-10 i HA-06 sprawdzono w rzeczywistej bazie (inwentarz miał historyczne bloby).
- `python tools/generate_measure_manifests.py --check --book AZ1`: PASS na izolowanym lokalnym commicie zawierającym rzeczywiste źródła i katalog; wszystkie 46 skrótów SHA256 i rozmiarów zgodne.
- Terminologia: szukanie nietangenc/tangencjal w 46 aktywnych źródłach dało 0 trafień. Zachowano granice niestyczne.
- Workflow weryfikuje pozycje AUX 42–46. Produkcyjny CI/PDF i resolver jeszcze nieodebrane; oględziny PDF otwarte. AZ1-40 i jego otwarte formalne domknięcie bez zmian.
- Bez pełnego checkoutu i pełnej globalnej regresji; nie powtarzano matematyki, audytu naprawczego, E3/DG-01 ani S3/R3.

**AZ1-42 — Następnie:** odbiór automatycznego zakresowego CI/PDF i resolvera oraz formalizacja na aktualnych wejściach; po odbiorze wycofanie nieaktywnej kopii szkicu.
