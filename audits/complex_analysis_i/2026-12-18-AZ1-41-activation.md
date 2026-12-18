# AZ1-41 — aktywacja rozdziału (18.12.2026)

Baza: `9548858addfbf07cefcdc43c62e06a954b3d9af4`. Zakres: wyłącznie AZ I, bez zmian matematyki, bez uruchamiania własnego dodatkowego CI.

## Świadectwa

- Przygotowanie: 2026-12-18-AZ1-41-preparation.md.
- Audyt naprawczy: 2026-12-18-AZ1-41-repair.md.
- Wspólny E3/DG-01: 2026-12-18-AZ1-41-e3-dg01.md, 10/10 jednostek, 9/9 dowodów, 3/3 sekcji, 0/0 samodzielnych przykładów; sprawdzenie rachunków i konstrukcji.
- S3/R3: 2026-12-18-AZ1-41-s3-r3.md, R3 10/10 oraz S3 10/10, tekst ciągły 3/3 sekcji; zachowane poprzednie świadectwa.
- Szkic `7baa9fbcff383f73787ff51b15bc1678aeba555a` → rozdział aktywny `f4b2203940cf7486402a69efa0132bf6f2820e1e`. Zmieniono wyłącznie pierwszy wiersz (komentarz statusowy), co potwierdza test równoważności bajtowej pozostałego tekstu. Szkic wyłączony z katalogu i mastera, zachowany do formalizacji.
- 8/8 właścicieli zgodnych z poprzednim świadectwem:
  - AZ1-02: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`.
  - AZ1-05: `6222a5802e34522ed653c221130382be4ec78243`.
  - AZ1-08: `364977f823fb630b0b4527625b960e003c1d8ba8`.
  - AZ1-09: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`.
  - AZ1-11: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`.
  - AZ1-27: `36f80c73dc9607692892084528bd825f78ac022e`.
  - GT-18: `763d3fc7d3cd54aebbed88657e7de20f9310ee48`.
  - FA-05: `f2036e58a51c604c23a2a0d144770ba030181445`.
  GT-18 i FA-05 bez awansu ich M/E: używane kontrakty rozliczone w poprzednich raportach.

## Aktywacja i sprawdzenia

- Katalog, master, manifest AZ1 oraz cztery rejestry uzgodniono atomowo. 45/50 aktywnych; AZ1-41 po AZ1-40, pozycje PDF AZ1-47–50 = 42–45; ID i etykiety zachowane. Rejestry pozostawiają E0 i in_progress, DK-01 PASS na zgodnym blobie; brak formalnego E3/DG-01, techniczne statusy unknown. Zachowano wszystkie poprzednie świadectwa i statusy.
- Regresja zakresowa `python tools/tests/test_complex_analysis_i_final_scope.py`: 3/3 PASS, rzeczywiste 45 aktywnych rozdziałów i 8 zewnętrznych źródeł, parser i label_registry z przypiętego commitu, lokalne wycinki właściwych rejestrów (bez weryfikacji całej biblioteki). 14 etykiet, 27 kwalifikowanych, 5 lokalnych odsyłaczy AZ1-41, sprawdzona jednoznaczność i brak kolizji z innymi rozdziałami AZ I. Zachowanie sześciu dotychczasowych rozdziałów regresji.
- `python tools/generate_measure_manifests.py --check --book AZ1`: PASS na izolowanym lokalnym commicie zawierającym rzeczywiste źródła i katalog; wszystkie 45 skrótów SHA256 i rozmiarów zgodne.
- Dostosowano test zakresowy oraz dedykowany workflow (pozycje AUX, nazwa, artefakt). Automatyczny CI/PDF i produkcyjny resolver oczekują na wynik; nie przypisano im PASS. Oględziny PDF otwarte. AZ1-40: zachowano udany CI po korekcie i otwarte oględziny oraz formalizację.
- Nie wykonano pełnego checkoutu ani pełnej globalnej regresji. Bez ponawiania matematyki, dawnych odebranych E3/DG-01 i odrębnych kompilacji.

**AZ1-41 — Następnie:** odbiór automatycznego zakresowego CI/PDF, resolvera oraz formalizacja na aktualnych wejściach; po odbiorze wycofanie nieaktywnej kopii szkicu.
