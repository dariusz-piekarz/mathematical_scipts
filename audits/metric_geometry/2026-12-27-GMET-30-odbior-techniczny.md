# GMET-30 — odbiór zakresowy

- Dokładny commit: 7bd687b187e96419228efac4e6985dee71cc6135.
- Metric geometry 52110073961 SUCCESS, artefakt 17976875872. Canonical 52110073946, chart 52110073913, notation 52110073905 SUCCESS.
- Application 52110073890: request-identity, windows-tests i index-and-test SUCCESS; reader-ui 161131232165 FAIL (TimeoutError scroll_into_view_if_needed 30 s, 404 wcześniej występujących rysunków LA-22/ALG-22/ALG-25). Nie jest to dowód regresji w GMET; pełnej aplikacyjnej bramki nie oznaczamy PASS. Pozostaje wspólny bloker przeglądarkowy.
- Lokalny kontekst 250 stron, 842 linki, kontrola wizualna 241–250.
- Dalsza rewalidacja wspólnej bramki: application 52111676193 na 9bd01530... i 52112626035 na 6e0e5640... SUCCESS. Blob GMET-30 jest niezmieniony; poprzedni timeout wspólnej bramki nie powtórzył się w tych przebiegach.
