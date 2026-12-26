# DA — globalny audyt spójności, partia 04 (10.12.2026)

DA-owner. Podstawa odczytu ad5bcc12e696c8964011e27e734adf251d3d54f9; uzgodnienie z równoległą pracą LIE na 9888aa4607dff80914f79ddee178cc703b12c486. Kontynuacja partii 03 bez nowych wyników, przykładów i ponawiania odebranych dowodów. Cztery jednoznaczne, odwracalne zamiany w trzech źródłach: odwrócenie przywraca stare źródła, listy deklaracji etykiet niezmienione.

- DA-01: c0d502ae1e1295121ed1b18bbe9ee745d37f6886 → a2d6edf529f67907c62a601032665960209a21e6; SHA256 97a03ad15ad4da6d943ebf2797d53a87a1375c316cbdd45c9601438bdc1bfd4f; 32127 bajtów.
- DA-03: 4150c5a7f52b67f6076a40adbf5d95c0253da741 → bd2c9858ccb986a83a06722adbcaf6b08b606451; SHA256 299d67b91f736db0cc477373b9de5dd6087e8a549123860b360409ca3e76eb5b; 24952 bajtów.
- DA-05: 727df7ec9ed0345022bdb511849dd683b7688179 → e640b1cef04d507838f25f5bc575cd2e753b734a; SHA256 7cdf0601b4eed437d3fcef1b7a5a3dcac68a77bb9908559b91801f18da59df53; 37137 bajtów.

Lokalna rewalidacja:
- DA-01 przed da:tw:transcendence-basis-derivation: jawny odsyłacz do AA-aa:def:alg-independent. Definicja określa B jako algebraicznie niezależny podzbiór L, z L algebraicznym nad K(B); dokładnie własność wykorzystywana w istniejącym dowodzie. R3 PASS, S3 PASS.
- DA-03, aa:prz:liouville-norm-sqrt: precyzyjny odsyłacz do aa:prz:derivative-algebraic-sqrt. Te same dane K=C(x), charakterystyka 0, alfa²=x²+1, jedyne przedłużenie derywacji; formuła D alfa=x/alfa ma ten sam zakres. R3 PASS, S3 PASS.
- DA-05, aa:prz:pv-erf-liouvillian: sprecyzowano analityczny zakres nieelementarności; lokalny wzór zespolony ograniczony do odpowiedniego rzeczywistego przedziału dawałby funkcję pierwotną zakazaną w DA-04. Nie wnioskowano o arbitralnym abstrakcyjnym rozszerzeniu elementarnym nad K bez osobnej redukcji. Wieża K(t,F), Dt/t=-2x, DF=t, wspólne stałe C, bez zmian. R3 PASS, S3 PASS.

Jednorazowy lokalny odczyt zmienionych fragmentów z kontekstami; AGENTS §5.1. Wcześniejszy formalny odbiór: audits/differential_algebra/2026-12-09-DA-01-14-final-technical-acceptance.md (CI 48321572831, PDF 16292379561), wpisy M/E dla starych blobów zachowane.

Manifest: przeliczono trzy wpisy SHA256 i rozmiar UTF-8, algorytm potwierdzony na trzech starych wpisach. Pozostałe wpisy bez zmian. Rejestry: historyczne reviewed_blob, E3/DG-01 i historyczne CI/PDF zachowane; kandydaci nowych blobów i lokalny dowód rewalidacji, technika stale. Nie zastępowano historycznych dependency_blobs. Pełne porównanie historycznych blobów i wpływ na dalsze jednostki otwarte. Brak wykonawczego checkoutu; nie uruchomiono walidatorów, resolvera, pełnego grep archiwów ani CI/PDF. Następnie uzgodnienie wpływu zależności na poziomie jednostek i DA-06–09; końcowe CI/PDF po globalnym audycie.
