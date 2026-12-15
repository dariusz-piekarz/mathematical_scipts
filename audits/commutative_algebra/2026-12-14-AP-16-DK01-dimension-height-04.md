# AP-16 — czysty odczyt partii 03 i audyt naprawczy partii 04

AP-owner, nieaktywny szkic; AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. Źródło 762c1e313590690f548b0933f39423ed3a59f4b7 → f26f7b84d6dcb8d5c4082129e14d57761598b46d, commit 95c93bc60bedf347fd37146d1b87aae9a156a17b.

## Jednorazowy czysty odczyt partii 03
Wiersze 145–329 przed zmianą, bez dalszej edycji: ga:lem:local-hilbert-samuel-quotient, ga:lem:local-chain-hilbert-bound, ga:lem:local-system-parameters wraz z dowodami. R3 3/3, S3 3/3 PASS. Sprawdzono skończoność długości, Artin–Rees i zakres n-c, indukcję po długości łańcucha, niezerowość ilorazów, indukcję po wymiarze, przypadek pustego układu, podniesienie pierwiastnika. AP-10/14 bloby niezmienione.

## Audyt naprawczy kolejnej partii
| Jednostka z dowodem | R3 przed | S3 przed | Naprawa |
|---|---|---|---|
| ga:lem:local-primary-generator-bound | PASS | defekt | jawne r i generatory, e i b, wykładniki, liczba układów wykładników zamiast liczby różnych obrazów, surjekcja modułów, skończoność długości filtracji A/J^n |
| ga:thm:local-hilbert-samuel-dimension | PASS | defekt | pełny kontekst pierścienia, jawne J z układu parametrów i warunki zastosowania lematu |
| ga:cor:local-krull-height | PASS | defekt | lokalny zakres A, niezerowość i noetherowskość lokalizacji, obrazy generatorów, korespondencja i przecięcie ideałów pierwszych |

Trzy zmienione jednostki wymagają jednorazowego czystego odczytu. Przykład punktu wymiernego niezmieniony; jego R3/S3 i zastosowania do rozliczenia odrębnie, bez ponawiania historycznego rachunku.

## Zależności i pochodzenie
- AP-01 e3d64f8e2fcc48ece1747bbde75e5d6351a7048c: aa:def:ideal-radical i aa:tw:radical-intersection-primes.
- AP-09 a847a44ab9910c24b241e67ec9a9db5634cd5c11: ga:def:local-embedding-dimension, ga:st:local-maximal-generators, aa:cor:krull-height-local.
- AP-02 8e3db6109456cea2e30f50360be24672cff09d8e: aa:tw:prime-local-correspondence; AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9: aa:tw:noether-localizations. Odczytano fizyczne tezy i sprawdzono zastosowania.
- AP-10 17fcd41efc20f5a780647e71a12645988d8180f6 i AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad zgodne z partią 03.
- ALG-17 donor c4b9716fd0896836f5bb5c9699d6e0cd0444fd1d vs historyczny reviewed_blob 6def4b4e114f9f66318fe819943bca4063ad07af: trzy końcowe bloki dowodowe identyczne od etykiety do końca proof; trzy wcześniejsze lematy już potwierdzone. Twierdzenie o wielomianie identyczne po normalizacji dokładnie trzech odsyłaczy (dwa lokalne → AP-14, ALG-16 → AP-13); definicja funkcji identyczna. Tym samym siedem historycznych dowodów i definicja mają zgodność jednostkową w porównanych blokach, nie oznacza to aktualnego formalnego odbioru całego donora. Historyczny przykład identyczny poza przekierowaniem lokalnego odsyłacza do AP-14; dalsza kontrola adaptacji w AP-16 otwarta.

Zachowano 12 etykiet, 7 formalnych proof i 1 przykład; bez aktywacji, zmian aktywnego ALG, PR #54/#58, CI/PDF/resolvera i formalnych awansów. Odczyt ręczny przez API. Następnie jednorazowy odczyt trzech napraw oraz R3/S3 przykładu punktu wymiernego i rozliczenie pozostałych odsyłaczy; bez ponawiania rachunków historycznych.
