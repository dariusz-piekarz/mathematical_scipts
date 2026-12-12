# ALG-19 — częściowy odbiór techniczny

Data 2026-12-05. Kanoniczny blob 1fd41293caa8024a513e6275efa6aa979bbc5403; integracja 25686f7932fdca9faeab139ad029e8b1c824cd68.

- Dedykowany ALG-19: run 47540775014 PASS; po korekcie ALG-18 run 47540938196 PASS.
- Globalny ALG: run 47540774958 PASS.
- Bramka notacyjna po korekcie ALG-18: 47540938371 PASS; ALG-18 47540938207 PASS.
- Artefakt 15940464995 z run 47540938196: PDF tomu II ma 254 strony. ALG-19 na stronach pliku 225–254 (30/30). Obejrzano trzy arkusze kontaktowe wszystkich stron tego zakresu: brak widocznych kolizji, urwanych fragmentów i pustych stron. Log: jeden overfull 0,54266 pt poza ALG-19; brak zgłoszeń undefined, multiply-defined, missing character, duplicate destination lub błędów LaTeX w przeszukanym logu. Odbiór dotyczy układu rozdziału, nie ponownego odczytu merytorycznego PDF.
- CI aplikacji 47540774862, job 145738314425: test_algebraic_geometry_graph.AlgebraicGeometryGraphTest.test_exact_reading_edges OK, 1419 testów, 7 failures, 12 skipped. Run 47541149590, job 145740483407: ten sam test ALG OK, 1419 testów, 11 failures, 12 skipped. Usterki w AT i testach przekrojowych (m.in. TOP-13 / LA-29::def:lin29-grass-taut); pełne CI aplikacji FAIL. Run 47540938267 anulowany. Run 47542835160 w toku przy odczycie.

Formalne E3/DG-01 pozostają otwarte. Raporty merytoryczne opisują zakres kontroli, a nie pełne niezależne ponowne dowody; nie przypisano im fikcyjnego pokrycia. W ALG-18 nowy blob 974c9e0b9f9134f498789319f0b907cd36e4335d po równoważnej korekcie językowej, CI PASS; historyczne dowody audytowe pozostają na poprzednich blobach do uzgodnienia, ponowna kontrola PDF ALG-18 nie została wykonana w tej iteracji. Globalny audyt logiczny pozostaje na końcu planu.
