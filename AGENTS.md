# Global editorial rules for mathematical manuscripts

These instructions apply to **all Polish-language mathematical manuscripts** in this repository, including new chapter creation, revisions, audits, figure captions and cross-chapter merges.

Refer to [the Polish terminology standard](docs/pl/standardy_terminologiczne.md) for detailed rules.


## Obowiązkowy start i wznowienie każdej sesji pracy nad skryptami

Na początku każdego nowego czatu, wznowienia audytu lub zadania tworzenia albo poprawiania tekstu matematycznego odczytaj aktualną wersję niniejszego pliku z gałęzi roboczej oraz poniższe dokumenty. Nie polegaj wyłącznie na pamięci rozmów ani historycznych raportach. Reguła obowiązuje również przy skrótowym poleceniu kontynuacji.

- `application/docs/MATHEMATICAL_WRITING_GRANULARITY_STANDARD.md` — standard DG-01, konstrukcja tekstu, dowody, przykłady i rysunki.
- `docs/pl/standardy_terminologiczne.md`, `docs/pl/CI_STANDARDY_MATEMATYCZNE.md` — terminologia, notacja, całki i reguły kontroli CI.
- `docs/pl/AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md`, `docs/pl/AUDYT_PRZYKLADOW.md` — pełny audyt 2+1, osobny status E0–E3 i kolejka przykładów.
- Plan globalny, właściwy plan lokalny, aktualne rejestry audytowe i odpowiednie reguły szczegółowe (np. standard kodu przy listingach).

Przed zaliczeniem etapu porównaj aktualne bloby źródła i zależności z dowodami audytu. Jeśli dokumenty lub źródła nie są dostępne, zgłoś blokadę i nie przyznawaj niepotwierdzonego statusu. W razie wznowienia po zmianach stosuj aktualne zasady, a nie automatycznie poprzedni licznik.

## Koordynacja równoległych prac nad rozdziałami (06.12.2026)

- Jeden rozdział — jeden aktywny czat modyfikujący. Przed zapisem odczytaj aktualny plan lokalny, wskazanie właściciela zakresu i blob źródła. Nie rozpoczynaj równoległej rozbudowy tego samego rozdziału; samo polecenie kontynuacji nie uprawnia do przejęcia cudzej partii.
- Jeśli od poprzedniego zapisu inna sesja zmieniła rozdział, zatrzymaj edycję i ustal zakres konfliktu. Nie przechodź automatycznie do kolejnej sekcji, nie dopisuj równoległych dowodów i nie cofaj cudzych commitów. Sesja wyznaczona przez użytkownika do scalenia może uporządkować zastany materiał, zachowując etykiety, dowody i aktualny blob.
- Zapisuj aktywne przydziały i ograniczenia zakresu w planie lokalnym; zwalniaj przydział dopiero przy przekazaniu pracy lub zakończeniu zadania. To reguła koordynacyjna, nie techniczna blokada GitHub. Przed każdym zapisem sprawdź SHA aktualnego pliku; rozbieżność wymaga ponownego odczytu i uzgodnienia, nie wymuszonego nadpisania.

## Mandatory global library roadmap and audit inventory

Before adding, moving, splitting, merging, auditing or retiring mathematical material, consult [the global library plan](docs/pl/PLAN_GLOBALNY_BIBLIOTEKI_MATEMATYCZNEJ.md), [the chapter inventory](catalog/global_library_inventory.json), and the relevant local plan and audit reports. Search for the existing definition, theorem and proof across active and archived sources, identify its canonical owner, verify the hypotheses, source blob and audit status, and reuse stable labels and proofs. Do not equate the presence of a report or historical CI PASS with a current verified chapter. Preserve dependencies during migration and withdraw the old source only after the target, references, tests, CI and PDF have been checked. Update the roadmap or inventory with actual decisions, changed scope and verified audit evidence; leave unknown status explicit. The global plan does not authorize optional new topics or migrations listed as proposals.

## Definicje i notacja przed pierwszym użyciem (06.12.2026)

- Każde nowe pojęcie i każdy niestandardowy lub wieloznaczny symbol matematyczny zdefiniuj **przed pierwszym użyciem** w treści, twierdzeniu, dowodzie, przykładzie, rysunku lub podpisie. Jeśli definicja znajduje się wcześniej w Bibliotece, podaj jawny odsyłacz do niej przed użyciem i przypomnij znaczenie symbolu, gdy kontekst jest niejednoznaczny. Nie zakładaj znajomości mniej oczywistych oznaczeń ani nie wyjaśniaj ich dopiero po użyciu. Definicja operacji powinna określać jej argumenty, wynik i regułę działania; samo podanie nazwy nie wystarcza. Kontroluj kolejność definicji i pierwszych użyć podczas każdego audytu DG-01; wykryta luka wymaga lokalnej naprawy. Nie wprowadzaj nowych konwencji globalnych przez mechaniczną zamianę symboli.

## Globalna procedura dodawania nowego materiału (04.12.2026)

Decyzja użytkownika: kolejność obowiązuje wszystkie skrypty i wszystkie nowe partie materiału, także dopisywane do istniejącego rozdziału. Ma pierwszeństwo przed wcześniejszymi opisami kolejności audytów w zakresie rozbudowy; nie otwiera już zaliczonych rozdziałów.

1. Przygotuj materiał zgodnie z DG-01 i E3, bez nadawania statusów odbioru na etapie pisania. Zachowaj kanonicznych właścicieli wyników i stabilne etykiety.
2. Przeprowadź audyty naprawcze nowego zakresu, aż nie będzie koniecznych poprawek. Następnie wykonaj stabilizację (+2): dwa odrębne, kompletne, czyste odczyty po ostatniej istotnej poprawce na zgodnych źródłach i zależnościach. Audyt zawierający poprawkę nie liczy się jako czysty.
3. Dopiero po stabilizacji wykonaj odbiór merytoryczny E3 i DG-01. Wykorzystaj szczegółowe dowody pokrycia z dwóch odczytów, sprawdź braki i przypadki brzegowe. Nie powtarzaj mechanicznie całych audytów. Jeżeli pierwszy odbiór obu standardów jest czysty, przejdź dalej; może stanowić odrębne sceptyczne potwierdzenie istniejącej ścieżki 2+1, jeśli spełnia jej wymagania dowodowe. Nie dopisuj fikcyjnych wpisów. Istotna korekta cofa tylko dotknięty zakres do stabilizacji (+2), potem ponownie odbierz zmieniony zakres. Korekta czysto techniczna lub językowa bez zmiany znaczenia nie zeruje stabilizacji po udokumentowanym porównaniu.
4. Włącz odebrany materiał do skryptu, przeprowadź wymagany odbiór techniczny rozdziału (CI, kompilacja, kontrola PDF) i zaktualizuj właściwe rejestry oraz zależności. Nadaj formalne statusy E3 i DG-01 wyłącznie na podstawie wymaganych dowodów. Następnie przejdź do kolejnego planowanego rozdziału. Lokalnie sprawdzaj niezbędne odsyłacze i zależności na bieżąco; nie uruchamiaj po każdym rozdziale globalnego audytu spójności.
5. Globalny audyt spójności całego skryptu wykonaj dopiero po zakończeniu dodawania wszystkich rozdziałów z uzgodnionego zakresu rozbudowy i uzyskaniu przez wszystkie rozdziały skryptu statusów E3 oraz DG-01. Warunek dotyczy całego skryptu, nie pojedynczego rozdziału ani partii. Sprawdź również istotne zależności między skryptami: istnienie i semantyczną poprawność odsyłaczy, kolejność definicji, zgodność hipotez, brak logicznej cykliczności dowodów i definicji, brak nieuzasadnionych duplikatów, luki po migracjach, spójność notacji i terminologii. Rozróżnij odsyłacze tematyczne (ich cykle mogą być poprawne) od zależności logicznych (cykle niedopuszczalne). Kontroluj zależności na poziomie wyników, nie tylko rozdziałów.
6. Po globalnym audycie napraw wykryte problemy, ponów właściwe kontrole E3/DG-01 i stabilizację tylko w dotkniętym zakresie, jeżeli zmiana jest istotna, oraz odbierz technicznie zmienione wejścia i końcowy skrypt. Uaktualnij rejestry na aktualnych blobach. Nie powtarzaj poprawnych audytów ani kompilacji bez zmiany wejść lub uzasadnionej potrzeby; nie osłabiaj bramek i nie utożsamiaj odbioru merytorycznego z formalnym E3/DG-01. Wcześniejsze lekkie kontrole oraz uzasadnione celowane kompilacje pozostają dopuszczalne.

Dla samego audytu wcześniej istniejącego, nieposzerzanego materiału pozostają ważne wcześniejsze zasady bezpośredniego odbioru E3/DG-01, ponownego sprawdzania tylko poprawionego zakresu i wykorzystania udokumentowanych wcześniejszych audytów. Nie zmieniaj historycznych statusów wyłącznie z powodu niniejszej decyzji.

## Mandatory separation of mathematical review and technical CI (29.11.2026)

- **Mathematical manuscript acceptance remains 2+1:** two consecutive complete, independently conducted clean mathematical/editorial audits on unchanged audited sources and relevant mathematical dependencies, followed by a separate skeptical confirmation audit. All three cover correctness, hypotheses, completeness and detail of proofs and examples (DG-01), language, notation and relevant references. A necessary mathematical, substantive editorial, or semantic correction resets the clean-audit count for the affected scope; repeat until two clean audits plus a clean confirmation. Purely technical corrections do not reset this count only if a documented diff review establishes that mathematical meaning, proof, examples and reference targets are unchanged; if uncertain, re-audit the affected scope. Record the old and new blobs and the equivalence check. Optional proposals alone do not reset it. Do not equate repeated builds with independent audits or claim independent human review when none occurred.
- **Technical LaTeX acceptance:** normally defer full CI until the mathematical 2+1 audits are clean. During editing use cheap static checks of syntax, environments, macros and references. Earlier targeted builds or CI are appropriate when migrations, preamble/build changes, complex figures or dependencies warrant them; these do not replace the final valid evidence. After mathematical stabilization run one appropriate full CI for the final source and relevant build dependencies, correct technical defects and repeat until PASS, then inspect the final PDF visually. Reuse a successful run if the build inputs remain unchanged. Recompile after changes affecting output or dependencies, or after a failure; do not mechanically rerun identical successful CI for each audit. Do not cancel or weaken existing automatic safety/validation workflows solely because the review is not yet complete. Keep technical and mathematical status separate and document actual source blobs, report scope, CI run and PDF evidence. Preserve necessary internal LaTeX passes for references and existing independent example-detail requirements.
- This rule applies to every mathematical manuscript; the separate risk-based application development policy remains unchanged. It does not relax mathematical content, proof rigor, or safety requirements.

## Mandatory terminology

1. For set-theoretic union \(A\cup B\), write **„suma zbiorów”** or, when distinguishing it from an algebraic sum, **„suma mnogościowa”**. Do **not** write „unia” in Polish mathematical prose. Distinguish \(A\cup B\) from the algebraic sum \(U+W=\{u+w:u\in U,w\in W\}\).
2. For the equality \(\sum_{i=1}^{m} a_i v_i=0\) used to test linear independence, write **„warunek niezależności liniowej wektorów”**, **„równość z warunku niezależności liniowej”** or **„równość świadcząca o zależności”**. Do **not** call this a „relacja liniowa”. The ordinary mathematical word „relacja” remains valid for set-theoretic relations, equivalence relations and orders.

3. In Polish mathematical text, avoid the standalone English noun **„dual”**, including in section and theorem titles. Use **„przestrzeń dualna”**, **„przestrzeń sprzężona”** or **„przestrzeń funkcjonałów liniowych”**, as appropriate. Polish adjectives **„dualny/dualna/dualne”** are allowed, e.g. **„odwzorowanie dualne”**. Preserve stable LaTeX labels and references.


4. For polynomials, write **„wielomian rozkłada się nad \(K\) na czynniki liniowe”** or **„rozkłada się na czynniki nierozkładalne”**. Do not write **„wielomian rozszczepia się”**, **„rozszczepiony wielomian”** or **„rozszczepienie wielomianu”**. Reserve „rozszczepienie” for mathematically distinct contexts (e.g. split exact sequences), and do not rename historical LaTeX labels.

5. In Polish-language mathematical manuscripts, translate **chart** (a local coordinate chart on a manifold) as **„mapa”**, not **„karta”**. Write **„mapa współrzędnych”**, **„mapa lokalna”**, **„mapy atlasu”**, **„dziedzina mapy”**, **„zmiana map”**, with grammatically correct Polish inflections. Translate **mapping/map** (a function between spaces) as **„odwzorowanie”**, not „mapa”, unless the object truly is a coordinate chart. This rule applies to all Polish scripts, proofs, examples, headings, captions and audits. Preserve stable LaTeX labels and references; never perform blind substitutions that corrupt inflections or mathematical meaning.

6. For topological countability properties, use **„spełnia pierwszy aksjomat przeliczalności”** and **„spełnia drugi aksjomat przeliczalności”** (with appropriate inflections), not adjectival formulations **„pierwszoprzeliczalna / pierwszo przeliczalna”** or **„drugoprzeliczalna / drugo przeliczalna”**. Prefer the noun phrases **„pierwszy aksjomat przeliczalności”** and **„drugi aksjomat przeliczalności”** in headings, propositions, explanations and figures. Applies globally to all Polish math scripts. Preserve existing stable LaTeX labels and references.


7. For Polish set-theory manuscripts, **always spell out „liczba kardynalna”** with the correct grammatical case, number and feminine agreement: e.g. „liczba kardynalna Mahla”, „mierzalna liczba kardynalna”, „silnie nieosiągalna liczba kardynalna”, „słabo zwarta liczba kardynalna”. **Never shorten** this noun to „kardynał”, „kardynały” or their inflected forms in prose, headings or audits. Keep historical stable filenames and LaTeX labels unchanged.

## Preserve references and rigor

- Preserve existing stable `\label` names and corresponding `\ref` targets even if they contain an older word. Text, theorem titles, captions and prose should follow the current terminology.
- State all assumptions and quantify all objects explicitly. Justify every substantive proof step and special case.

### Mandatory proof-detail standard (all manuscripts and audits)

- The global detail re-audit registry is `catalog/global_detail_audit.json`; follow `docs/pl/AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md`. A historical PASS, proof count, or successful build cannot substitute for explicit proof/example coverage at the current source blob. Report uncovered units and keep the detail audit open. This applies also to remarks containing mathematical arguments, counterexamples and previously accepted chapters. Update the registry when a chapter is added or an audited source changes.

- Write complete, detailed proofs, at the level of chapter 01 of the differential geometry manuscript. Every mathematically substantive implication, intermediate estimate, construction, change of variables, limit, case distinction and application of a theorem must be written out and justified. Do not leave essential intermediate steps as exercises or omit them on the grounds that they are standard, analogous, obvious, or straightforward.
- When applying a previously established theorem, identify it, verify all hypotheses in the current setting, and explain exactly how its conclusion gives the desired step. Provide a stable cross-reference when available. Reuse proved results rather than unnecessarily repeating their entire proofs.
- For nontrivial calculations, display intermediate equalities or inequalities, identify the objects and domains involved, and explain why the transitions are valid. For existence constructions, justify existence, well-definedness, and every property used subsequently.
- Apply the same standard to examples and counterexamples. Explicitly handle exceptional, boundary, degenerate and zero-dimensional cases when relevant.
- During every audit, treat missing or unjustified substantive steps as actual defects requiring correction, not optional enrichment. Do not mark a chapter as stabilized merely because its final conclusions are correct or its LaTeX compiles. A clean audit must also verify the completeness of the proofs. If a full detailed audit is too large, divide it into consecutive bounded portions and keep the chapter open until all portions have been checked.
- Do not broaden an approved chapter's topical coverage merely to add material: focus audits on mathematical correctness, missing justifications, precise examples, language, reference integrity and build quality.
- For LaTeX chapters under `chapters/pl/`, keep chapter files independent of external graphics or code when self-contained TikZ can be used.

### Mandatory independent example-detail audit

- For all existing and new Polish manuscripts, follow [the example and counterexample standard](docs/pl/AUDYT_PRZYKLADOW.md) and maintain [the independent E0–E3 registry](catalog/example_detail_audit.json). This is separate from the general mathematical and proof-detail audit.
- Example-detail audit scheduling is deterministic: follow [the queue configuration](catalog/example_detail_queue.json) and use `node scripts/example_audit_queue.mjs` in a checkout (or reproduce the same selection from current catalog, registry and source blobs when a checkout is unavailable). Honor any user-selected `active_books` campaign and `bootstrap_enabled` flag before the default backlog. Work one book at a time in catalog chapter order; stop at the end of a bounded campaign and preserve deferred records. Current campaign: LST, MMT, then NSL only. If a complete critical example review finds every example already E3-quality without necessary corrections, record one `direct_e3_review` instead of stabilization audits. Otherwise retain the post-correction 2+1 route. Store mathematical evidence and technical acceptance separately, never credit a review containing necessary corrections as clean, and record actual blockers rather than silently skipping. Batch technical acceptance by book after direct review or mathematical stabilization; the selector never grants E3. For newly written material use the global procedure above; use the existing 2+1 evidence without duplicating reviews.
- Inspect every example and counterexample (including inline examples and worked calculations) against DG-01; record concrete omissions, reviewed scope and source blob. Prior PASS, example length and environment counts are not evidence of E3. New chapters start at E0; a changed E3 source must be revalidated. Full example-specific critical review (direct without stabilization if already E3-quality), CI and PDF inspection are required before awarding E3. Do not add a new example without user approval; report genuinely necessary missing examples with justification. Do not mark the general audit complete solely on the basis of E3.
- Do not add optional material without approval; fix necessary gaps in existing examples. Apply the standard to every branch and reconcile the registry with the canonical catalog on merges.

## Suggested additions during audits

- When auditing any mathematical manuscript, if a potentially valuable missing theorem, lemma, example, counterexample, explanation, drawing or connection is identified, **flag it separately as a proposal for the user to decide**. State why it would help and where it would fit; distinguish an essential omission from an optional enrichment.
- **Do not insert suggested new content into an audited, previously approved chapter without the user's explicit approval.** Suggestions alone do not reset the count of clean audits. A genuine mathematical mistake, unsupported argument, missing required hypothesis, or necessary correction does count as an audit finding and must be fixed.
- This rule applies to every manuscript in the repository and to subsequent writing and review work. Continue the planned audit after presenting such suggestions.

## Global code listings

- All manuscript and Atlas export preambles must use the generated global listings block in `latex/pl/code-listings.tex`. Use `language=Python` or `language=Julia` explicitly for source code. Preserve the aliases for existing listings. Run `python tools/sync_code_listings.py --check` in audits; regenerate with `--write` after changing the canonical style. See [code style standard](docs/pl/standard_kodu.tex.md). Check rendered code for line wrapping, highlighting and readability.

## Global terminology — hyperreal numbers

Use **„liczby hiperrzeczywiste”** (all inflections, including „liczb hiperrzeczywistych”, „ciało liczb hiperrzeczywistych” and „liczba hiperrzeczywista”), never „liczby hiperrealne”. This rule applies to all Polish mathematical manuscripts, plans, captions, and audits. Preserve existing stable labels and English identifiers.


## Obowiązkowa lista kontrolna migracji tomów i rozdziałów

Przy każdym podziale, scaleniu, przeniesieniu lub renumeracji sprawdź poniższe miejsca; aktualizuj tylko rzeczywiście dotknięte wpisy. Nie uznawaj migracji za zakończoną przed walidacją.

- `chapters/pl/<id>/`, `books/pl/<id>.tex`: kompletność treści, kolejność, etykiety, importy xr-hyper; usuń stare kopie po porównaniu treści.
- `catalog/books.json`, `catalog/global_library_inventory.json`: ścieżki, kolejność, liczby rozdziałów, aktualne bloby; zachowaj historyczne audyty jako dowody, nie nadawaj automatycznie PASS.
- `catalog/topic_registry.json`, `catalog/iteration_6_chapter_renames.json`, `catalog/new_chapters.json`, `catalog/*migration*.json`, `catalog/*audit*.json`, `catalog/example_detail_queue.json`: sprawdź aktywne odwołania, mapowanie starych ścieżek i statusy; nie przepisuj historii.
- `tools/generate_measure_manifests.py`, `catalog/<id>_manifest.json`: obsługa nowych tomów, generowanie i --check po zapisaniu źródeł; odroczenie manifestów jawnie oznacz jako oczekujące.
- `application/config/`, `application/data/AUDYT_ROZDZIALOW.csv`, `application/backend/`, `application/frontend/`, `application/scripts/`, `application/tests/`: sprawdź rejestry identyfikatorów, aliasy, indeksowanie, graf, odsyłacze i testy; indeksy generowane przebuduj właściwym narzędziem.
- `README.md`, `docs/`, `tests/`, `scripts/`, `.github/workflows/`: sprawdź listy tomów, stare ścieżki, testy regresji, filtry uruchomień, kolejność kompilacji, artefakty PDF.
- Wyszukaj stare ścieżki i identyfikatory w całym aktywnym repozytorium. Zachowaj stabilne etykiety LaTeX; sprawdź odsyłacze w obu kierunkach, brak duplikatów, zgodność katalogu z plikami oraz kompletność migracji.
- Uruchom testy i kompilację do stabilizacji aux; nie osłabiaj CI. Raportuj commit, wynik CI, odroczone kroki i ewentualne blokady. Nie ponawiaj audytów matematycznych wyłącznie z powodu przeniesienia identycznej treści.
