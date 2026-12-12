# DA — globalny audyt spójności, partia 24 (11.12.2026)

DA-owner. Migawka odczytu 1a171af9fcf7ce2a2082781c96324659154f0465. Kontynuacja partii 23 bez ponownego audytu E3/DG-01 i bez zmian źródeł matematycznych.

## AA-22/23 i ALG-04

AA-22 c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f, w.155: odsyłacz do geometrycznej wersji normalizacji dla nieskończonego ciała i dziedziny; aa:tw:noether-normalization w.157–239 ma własny dowód (aa:lem:noether-monic) dla dowolnego ciała i niezerowej algebry skończenie generowanej. ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52 w.816 jawnie oznacza powiązania tematyczne AA-24/22/23; tw:noether-norm w.1075–1132 ma dowód przez indukcję i tw:integrality-module, tw:dim-trdeg w.1327–1389 korzysta z lokalnej normalizacji, nieporównywalności i zachowania wymiaru w rozszerzeniu całkowitym. AA-23 c9487f8c6e9945cf403329eded4de3bfe7cf4785, aa:def:krull-dimension w.17–32 niezależna definicja; aa:uw:krull-transcendence-preview w.614–633 odsyłacz tematyczny do ALG-04, dolne oszacowanie i przypadki n=1,2 rozliczane lokalnie. Brak cyklu dowodowego w tych parach. Zbieżność zakresów normalizacji, tensora, płaskości i wymiaru stanowi materiał do późniejszego AP; nie rozpoczęto migracji.

## ALG-04 i ALG-14

ALG-14 5aa20bdc9769ea8718a03cf9e0032174356484ee. Siedem wystąpień kwalifikowanych do ALG-04: def:stalk (w.25), tw:affine-cech-exact (1047), tw:p1-coh (1655, wprowadzenie tematyczne), tw:loc-exact (2749), tw:serre-p1-explicit (3794, wprowadzenie tematyczne), sec:differentials (3818), st:kahler (3854). Odczytano ich kontekst oraz docelowe jednostki. ALG-04: tw:loc-exact w.423–444 dowód elementarny; tw:affine-cech-exact w.4703–4789 korzysta z dokładności lokalizacji, lokalnego kryterium zerowości i homotopii kontraktującej po lokalizacji w ideałach pierwszych. Nie zakłada znikania kohomologii snopów. st:kahler w.2752–2783 z własności uniwersalnej różniczek. def:stalk w.1714–1724 definicja. ALG-14 ga:thm:affine-cohomology-vanishing w.938–1064 korzysta z tw:affine-cech-exact, równoważności afinicznej z ALG-13 i indukcji po stopniu; ga:cor:separated-affine-cech w.1221–1280 korzysta z tego znikania i ga:thm:finite-acyclic-cech. ALG-13 104fae206491b106ef95928a1fb2da6f3437c015 ma odsyłacze do elementarnej dokładności lokalizacji, nie do twierdzenia o znikaniu z ALG-04. ALG-04 w.2936–2944 jawnie przyjmuje z ALG-14 znikanie, porównanie Čecha, acykliczność wiotkich, skończoność i cytowaną dualność. To rzeczywista zależność wyników o krzywych od ALG-14, nie odwrócenie dowodu tw:affine-cech-exact. ALG-04 tw:p1-coh w.3266–3320 korzysta z kompleksu Čecha, tw:serre-p1-explicit w.4147–4204 z tw:p1-coh. ALG-14 ga:thm:projective-twist-cohomology w.1729–1916 ma własny dowód z ga:lem:projective-twist-charts, znikania i porównania; nie odwołuje się do tw:p1-coh jako przesłanki. ga:thm:serre-projective w.2188–2308 korzysta z tego ogólnego rachunku, ga:thm:serre-generation i ALG-13/AA-13; ga:cor:serre-projective-scheme w.2310–2407 korzysta z twierdzeń lokalnych oraz ALG-13. ga:thm:flasque-acyclic w.519–585 ma odrębny dowód rezolwentowy, ga:thm:serre-duality-cited w.4414–4444 jest jawnie cytowane. Brak wykrytego koła w tych konkretnych ścieżkach. Nie jest to dowód acykliczności wszystkich wyników ALG-13/14/04 i ich dalszych przesłanek.

## Niekwalifikowane cele

W czterech KAT-19–22, trzech ALG-04/19/20 i czterech MOD-30/32/34/35 zidentyfikowano nielokalne etykiety ref/eqref/autoref/cref/Cref/pageref/nameref, porównując deklaracje w obrębie grup, następnie w plikach kandydatów. Wszystkie cele dodatkowe spoza grup odnaleziono; nie jest to pełny resolver ani dowód globalnej jednoznaczności.

KAT (15):
- KAT-03: cat:def:bifunctor, cat:ex:tensor-bifunctor;
- KAT-04: cat:def:horizontal, cat:thm:interchange, cat:prop:horizontal-assoc;
- KAT-06: def:produkt, cat:prop:product-functor, tw:produkt-unique;
- KAT-07: def:equalizer, def:coeq;
- KAT-11: def:exponential, cat:thm:exp-naturality;
- KAT-14: tw:adjoints-preserve;
- KAT-15: cat:def:em-algebra, def:monad.

ALG (6):
- ALG-00: ch:pierscienie;
- ALG-02: tw:bezout-general, ch:rzutowa, lem:artin-decomposition;
- ALG-03: ch:osobliwosci, tw:arithmetic-genus-plane.

MOD (28):
- MOD-20: thm:compactness;
- MOD-21: def:model-elementary-substructure, thm:model-iso-invariance, def:model-substructure, thm:model-tarski-vaught;
- MOD-22: lem:ls-formula-count, thm:downward-ls;
- MOD-23: def:ls-elementary-diagram, lem:ls-diagram-embedding;
- MOD-24: def:syntax-term, def:syntax-formula, thm:syntax-structural-induction-xlv;
- MOD-25: thm:sem-coincidence, def:sem-satisfaction, thm:sem-substitution, def:sem-entailment;
- MOD-28: thm:godel-completeness, lem:henkin-one-witness, ch:completeness;
- MOD-29: ex:mod-ultrapower-naturals;
- MOD-31: thm:mod-saturation-extension, thm:mod-saturation-finite-tuples, def:mod-saturation, ch:mod-saturation, def:mod-homogeneity, lem:mod-saturation-forth;
- MOD-33: lem:mod-mc-diagram-embedding;
- LST-29: lem:bpi-ultrafilter-criterion, blob ef181777bf9a5e7f1fcd069a5341e159b2926025.

Łącznie 49 nowych celów dodatkowych, 62 z grupą 13 AA/TG z partii 23. Właściciele pierwszej warstwy niekwalifikowanych celów rozpoznani w sprawdzonym wzorcu. Pozostaje rozliczyć dalsze kwalifikowane i niekwalifikowane zależności oraz ich zasięg, w tym CAT-23/24 (historyczne oznaczenia), i aktualny produkcyjny resolver. Bez ponawiania odebranych dowodów, bez zmian TeX, rejestrów i formalnych statusów. CI/PDF na nowym blobie DA-02 oraz pełny odbiór aplikacyjny nadal otwarte. AP po DA.
