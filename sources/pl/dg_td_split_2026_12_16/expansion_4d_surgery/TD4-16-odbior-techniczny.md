# TD4-16 — izolowany odbiór techniczny i przekazanie do aktywacji

17.12.2026 • kandydat źródłowy `7a24f87565ec16d456097298363d7e4d5ce0350b`, blob `db92bd7d0336471335c365e6b3b731da5fe60e69` (identyczny z odczytem S3/R3). Przy przekazaniu HEAD `47fc9c5c8ace6a2bd163e84316d296695bea2f95`: delta HA-01 i jego rejestry, bez zmian TD4 i wejść tego odbioru.

## Wyniki wykonane lokalnie

- [Recepta](preview_td4_16.py) i [szczegółowa metryka](TD4-16-preview-receipt.json). Wszystkie 19 przypiętych źródeł i źródło rozdziału zgodne bajtowo z dowodami audytów. Użyto rzeczywistej preambuły aktywnego mastera DG (blob `032f7312468b17391d7219f6505833eb9cdaa47d`), drukowej definicji atlasref z LA i kanonicznego bloku listingów. Numer 16 ustawiono tylko dla podglądu.
- Pierwsze uruchomienie zatrzymało się na braku lokalnej bazy wyszukiwania TeX (report.cls był obecny w instalacji). Przywrócono ścieżki wyszukiwania zainstalowanych zasobów i użyto prywatnego katalogu TEXMF z formatem pdflatex i mapą fontów z odbioru TD4-15. Nie zmieniano repozytorium ani bramek. Środowisko lokalne: pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), latexmk 4.86; nie jest to środowisko produkcyjnego workflow.
- Końcowy latexmk PASS, dwa przebiegi pdflatex, stabilne AUX/odsyłacze, zero blokujących diagnostyk końcowego logu (Overfull, błędy LaTeX, brakujące znaki, nierozpoznane lub zdublowane etykiety). PDF: 16 stron A4, 317521 bajtów. PDF SHA256 `bfc1e4d11ba8534744b97c4bd8aec30829f1a2ff65f3bef4244fe4c652ee1677`; log `a1a6a448aa140b6ade0ae5cf0146099becb90150cef4ba617d830484d826d0bf`; AUX `d1e363fdbc3e1094dd50ef6011ae4f5849bc222b26783579059c1c57fd52a2ea`; FLS `90567978ab97266af6b306c95fcd047971db14d85a6ecc297eb000e7fd4ebf0e`.
- Obejrzano wizualnie wszystkie 16 wyrenderowanych stron w czterech zestawach po cztery: s. 1–4 (dane normalne, orientacja, skręcenie i grupa podstawowa), 5–8 (meridian, Mayer–Vietoris, sygnatura, rim tori), 9–12 (iloraz rim tori, suma produktowa, szyjka Gompfa i McCarthy–Wolfson), 13–16 (Luttinger, lokalny symplektomorfizm, niezmienniki, przykład T⁴). Nagłówki, wzory, zakończenia bloków i przejścia między stronami mieszczą się w obszarze składu, bez dostrzeżonego ucięcia. Ekstrakcja: 16/16 stron niepustych, brak dosłownych „??” i znaków zastępczych.
- 21/21 etykiet jednoznacznych w AUX, 18/18 lokalnych ref, 20 atlasref do 16/16 różnych par rozdział + etykieta. 14 celów katalogowych (TOP/DG), dwa cele robocze TD4-15 (cztery wystąpienia) sprawdzone w tymczasowej przypiętej ścieżce. Nie jest to pełny resolver Atlasu: drukowy atlasref wyświetla opis, nie weryfikuje linkowania produkcyjnego.
- **Bez zmian w źródle TD4-16**; zachowane historyczne dowody audytu naprawczego, E3/DG-01 i S3/R3. Nie powtarzano matematyki, arytmetyki ani kompilacji niezwiązanych skryptów.

Uruchomienie na przypiętych wejściach z katalogu repozytorium (działający TeX Live, latexmk, pdfinfo, pdftotext):

```bash
python sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/preview_td4_16.py --root . --out /tmp/td4-16-preview
```

## Przekazanie do wspólnego odbioru

TD4-15 i TD4-16 są merytorycznie zakończone i mają izolowane podglądy PASS. Nadal nie istnieje aktywny master TD4, a tymczasowe kwalifikowane cele zostaną ustalone w atomowej aktywacji. Obowiązują warunki przekazania z [TD4-15](TD4-15-odbior-techniczny.md): właściwe ścieżki, katalog, aliasy, manifest, integracja aplikacji i testy, zakresowy produkcyjny CI/PDF oraz resolver na wspólnym kandydacie, formalizacja dopiero po dowodach. Nie zmieniono formalnych rejestrów i nie uruchomiono globalnego CI/resolvera. Przydział merytoryczny TD4-16 zwolniony; przekazanie centralne do kolejki aktywacji.

**Następnie TD4-17 (P0):** rozpoznanie istniejącego właściciela GT31/33, ALG06/08, TD4-15/16 i źródeł archiwalnych; dopiero potem przygotowanie włóknień Lefschetza, monodromii, E(n) i przykładów powierzchni Dolgacheva bez dublowania klasyfikacji algebraicznej.
