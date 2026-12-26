# AP-12 — formalny odbiór lokalny, partia 07 (13.12.2026)

Przypięty kandydat PR #44: 12291aa8b1bf42946087b72b86807e39d6ef3541; AP-12 69bd7e6e8c49d3ebfa6166620f2310fed44ac02f, DA-02 0803a5200ca8ca9124cb4ac877d891967e4f5a14, DA-10 cd440a872b04e6e2e3ee2f1626036a524183f93c, DA-19 5220e89c1d712145d47eae97395538014e380798 — wszystkie cztery bloby odczytano na kandydacie. Merytoryka AP-12: R3/S3 12/12, 3/3 nowych dowodów 2+1, 2/2 historyczne dowody DA zachowane, brak przykładów. Migracja: 20/20 pozostałych dowodów DA, zachowane etykiety, historyczne odczyty DA-02/10 zgodnie z raportami 05–06. Bez nowych audytów matematycznych.

## CI, PDF

[49153094196](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49153094196) PASS; job 151204251678: 3730/3730 testów, manifesty i stabilna kompilacja; job 151204251490: 10/10 testów migracji. Zweryfikowany commit fcd7b24423df9cf65fe5523e5c82eaf2b74372be różni się od kandydata tylko wrapperem i znacznikiem CI. Artefakt 16692354009, ZIP SHA256 3df2f9554ecd341b0e75d9eb93fce4b2117fcb4603e2fa0391309064f6920e21 zgodny, validated-revision.txt zgodny. Log gate PASS.

- AP: 104 strony, SHA256 ce8f78751322ca9aaeed4637434dae4eb807f8127c0f4e3f325a2b4c4b39ccff. Wizualnie strony fizyczne 1–4, 94–104 (AP-12 100–104): okładka 12 rozdziałów, spis treści, nagłówki, skład i końcówka bez usterek blokujących.
- DA: 195 stron, SHA256 1c1a916131f0363385ea239c199d6787c84cfbede55e1014b6764fa02a6eccaa. Wizualnie strony fizyczne 1–6, 16–21 (DA-02), 83–90 (DA-10), 166–195 (DA-19). Brak zaobserwowanych ucięć, nakładania i samotnego wiersza; ostatnia strona DA zawiera krótki kompletny akapit. Nie zmieniano składu dla samej oszczędności strony. Nie deklarowano nowej kontroli wizualnej wszystkich niezmienionych rozdziałów.

## Resolver i provenance

[49152069514](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49152069514) PASS; job 151200995603, artefakt 16692635604. Odczyt scoped-pr.json: full=true, 37 książek, 785 dokumentów zakresu, 2 zmienione, 0 blocking, 0 unrelated_existing, 0 approved_migrations. Nie jest potrzebny nowy rekord zatwierdzenia retargetingu w rozumieniu scoped_merge_gate: brak utrzymanego klucza referencji wymagającego niezależnej akceptacji. Dwie etykiety fizycznie przeniesione i cztery aliasy potwierdzone testem migracji; historyczne dowody i archiwum zachowane. Przypięta baza 9baa4b481b96961ab1105c671f9e42730b4945e6, synthetic merge 462b37a2e23516dc7504169a057a0d10ef28be52. Wszystkie 6 bramek PR PASS na tym kandydacie.

## Formalizacja i integracja

Cztery rejestry: formalne E3/DG-01/R/CI/PDF AP-12; rozliczenie aktualnych blobów DA-02/10/19 z zachowaniem historii odbiorów. Zakres zmian ograniczony do tych czterech rekordów w każdym rejestrze, S globalne odrębnie. Baza przesunięta o 3 commity do 5fcc88e4557fb361185df0705685b3daf1dc5711: wrapper RTPC/FSG, dokumentacja i narzędzia cache AM2, bez zmian źródeł AP/DA ani wejść ich kompilacji. Wymagane aktualne bramki PR po formalizacji i uwzględnieniu nowej bazy; nie scalać przed nimi. Nie zmieniano produkcyjnych workflow ani nie ponawiano matematyki. Następnie scalenie PR #44 i AP-13.
